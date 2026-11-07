-- HomeRelay queries, Milestone 3 Step 3. Easier to harder.
USE homerelay;

-- Q1. Which tickets still need attention right now? (one table, filter and sort)
SELECT TicketID, Description, Urgency, Status, ReportedAt
FROM TICKET
WHERE Status IN ('Open', 'Dispatching', 'Assigned')
ORDER BY FIELD(Urgency, 'Emergency', 'High', 'Medium', 'Low'), ReportedAt;

-- Q2. How many tickets come in for each trade, and how many were emergencies? (GROUP BY)
SELECT Trade,
       COUNT(*) AS Tickets,
       SUM(Urgency = 'Emergency') AS Emergencies
FROM TICKET
GROUP BY Trade
ORDER BY Tickets DESC;

-- Q3. Every ticket that isn't resolved, with the address and who reported it (3 tables, LEFT JOIN keeps landlord-opened tickets)
SELECT T.TicketID, P.Street, P.City, T.UnitNumber,
       COALESCE(U.Name, '(landlord)') AS ReportedBy, T.Description, T.Status
FROM TICKET T
JOIN PROPERTY P ON P.PropertyID = T.PropertyID
LEFT JOIN APP_USER U ON U.UserID = T.TenantID
WHERE T.Status <> 'Resolved'
ORDER BY T.TicketID;

-- Q4. Vendor scorecard: acceptance rate and average time to accept (4 tables, HAVING)
SELECT U.Name AS Vendor, V.Trade,
       COUNT(*) AS Offers,
       SUM(D.Response = 'Accepted') AS Accepted,
       ROUND(100 * SUM(D.Response = 'Accepted') / COUNT(*), 0) AS AcceptRatePct,
       ROUND(AVG(CASE WHEN D.Response = 'Accepted'
                      THEN TIMESTAMPDIFF(MINUTE, D.OfferedAt, D.RespondedAt) END), 0) AS AvgMinutesToAccept
FROM DISPATCH_ATTEMPT D
JOIN VENDOR V ON V.UserID = D.VendorID
JOIN APP_USER U ON U.UserID = V.UserID
GROUP BY U.Name, V.Trade
HAVING COUNT(*) >= 4
ORDER BY AcceptRatePct DESC, Offers DESC;

-- Q5. Repair spend per landlord in 2026 against their spending limit (5 tables)
SELECT U.Name AS Landlord,
       L.SpendingLimit,
       COUNT(DISTINCT I.TicketID) AS JobsBilled,
       SUM(I.InvoiceAmount) AS TotalSpend,
       ROUND(MAX(I.InvoiceAmount), 2) AS LargestInvoice,
       SUM(I.InvoiceAmount > L.SpendingLimit) AS InvoicesOverLimit
FROM INVOICE I
JOIN TICKET T ON T.TicketID = I.TicketID
JOIN PROPERTY P ON P.PropertyID = T.PropertyID
JOIN LANDLORD L ON L.UserID = P.LandlordID
JOIN APP_USER U ON U.UserID = L.UserID
WHERE YEAR(I.InvoiceDate) = 2026
GROUP BY U.Name, L.SpendingLimit
ORDER BY TotalSpend DESC
LIMIT 10;

-- Q6. Vendors on a landlord's list who have never been offered one of that landlord's tickets
--     (anti-join with NOT EXISTS and a correlated subquery)
SELECT LU.Name AS Landlord, VU.Name AS Vendor, V.Trade, LV.CallOrder
FROM LANDLORD_VENDOR LV
JOIN APP_USER LU ON LU.UserID = LV.LandlordID
JOIN APP_USER VU ON VU.UserID = LV.VendorID
JOIN VENDOR V ON V.UserID = LV.VendorID
WHERE LV.LandlordID IN (1, 2, 3)
  AND NOT EXISTS (SELECT *
                  FROM DISPATCH_ATTEMPT D
                  JOIN TICKET T ON T.TicketID = D.TicketID
                  JOIN PROPERTY P ON P.PropertyID = T.PropertyID
                  WHERE D.VendorID = LV.VendorID
                    AND P.LandlordID = LV.LandlordID)
ORDER BY Landlord, LV.CallOrder;

-- Q7. How close does the first estimate land to the final bill, by trade?
--     FinalCost is derived from INVOICE (Milestone 2), so a CTE adds it up per ticket first.
WITH final_cost AS (
  SELECT TicketID, SUM(InvoiceAmount) AS FinalCost
  FROM INVOICE
  GROUP BY TicketID
)
SELECT T.Trade,
       COUNT(*) AS ResolvedTickets,
       ROUND(AVG(F.FinalCost), 2) AS AvgFinalCost,
       SUM(F.FinalCost BETWEEN T.EstLow AND T.EstHigh) AS WithinEstimate,
       SUM(F.FinalCost > T.EstHigh) AS OverEstimate,
       ROUND(100 * SUM(F.FinalCost BETWEEN T.EstLow AND T.EstHigh) / COUNT(*), 0) AS PctWithin
FROM TICKET T
JOIN final_cost F ON F.TicketID = T.TicketID
WHERE T.EstLow IS NOT NULL
GROUP BY T.Trade
ORDER BY PctWithin DESC;
