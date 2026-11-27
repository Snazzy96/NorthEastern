-- HomeRelay, Milestone 5 MySQL demo (DADS 6700), Alexander Houston
-- Nine queries, easier to harder, each one a question a landlord actually asks.
-- Run them one at a time in MySQL Workbench: click inside a query, then Ctrl+Enter.
USE homerelay;

-- Q1 Simple query: which tickets still need attention right now?
SELECT TicketID, Description, Urgency, Status, ReportedAt
FROM TICKET
WHERE Status IN ('Open', 'Dispatching', 'Assigned')
ORDER BY FIELD(Urgency, 'Emergency', 'High', 'Medium', 'Low'), ReportedAt;

-- Q2 Aggregate query: how many tickets come in for each trade, and how many were emergencies?
SELECT Trade,
       COUNT(*) AS Tickets,
       SUM(Urgency = 'Emergency') AS Emergencies
FROM TICKET
GROUP BY Trade
ORDER BY Tickets DESC;

-- Q3 Inner join + outer join: every ticket that isn't resolved, with the address and who reported it
--    (the LEFT JOIN keeps tickets a landlord opened, where there's no tenant to join to)
SELECT T.TicketID, P.Street, P.City, T.UnitNumber,
       COALESCE(U.Name, '(landlord)') AS ReportedBy, T.Description, T.Status
FROM TICKET T
JOIN PROPERTY P ON P.PropertyID = T.PropertyID
LEFT JOIN APP_USER U ON U.UserID = T.TenantID
WHERE T.Status <> 'Resolved'
ORDER BY T.TicketID;

-- Q4 Nested query (IN / NOT IN): which vendors have been offered jobs but never accepted a single one?
SELECT U.Name AS Vendor, V.Trade
FROM VENDOR V
JOIN APP_USER U ON U.UserID = V.UserID
WHERE V.UserID IN (SELECT VendorID FROM DISPATCH_ATTEMPT)
  AND V.UserID NOT IN (SELECT VendorID
                       FROM DISPATCH_ATTEMPT
                       WHERE Response = 'Accepted')
ORDER BY V.Trade, U.Name;

-- Q5 Correlated query: which invoices came in at more than 1.5 times the average invoice for that same trade?
--    (the inner query reruns for each row, using that row's trade)
SELECT I.InvoiceID, T.TicketID, T.Trade, I.InvoiceAmount
FROM INVOICE I
JOIN TICKET T ON T.TicketID = I.TicketID
WHERE I.InvoiceAmount > 1.5 * (SELECT AVG(I2.InvoiceAmount)
                               FROM INVOICE I2
                               JOIN TICKET T2 ON T2.TicketID = I2.TicketID
                               WHERE T2.Trade = T.Trade)
ORDER BY T.Trade, I.InvoiceAmount DESC;

-- Q6 >= ALL: which property has had the most repair tickets? (>= ALL keeps ties, LIMIT 1 would hide them)
SELECT P.PropertyID, P.Street, P.City, COUNT(*) AS Tickets
FROM TICKET T
JOIN PROPERTY P ON P.PropertyID = T.PropertyID
GROUP BY P.PropertyID, P.Street, P.City
HAVING COUNT(*) >= ALL (SELECT COUNT(*)
                        FROM TICKET
                        GROUP BY PropertyID)
ORDER BY P.PropertyID;

-- Q7 NOT EXISTS: vendors on a landlord's list who have never been offered one of that landlord's tickets
--    (limited to three landlords to keep it on one screen)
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

-- Q8 Set operation (UNION): one to-do list of money items still waiting on the landlord,
--    quotes not yet approved plus invoices that are pending or disputed
SELECT 'Quote' AS ItemType, Q.QuoteID AS ItemID, Q.TicketID, U.Name AS Vendor,
       Q.QuoteAmount AS Amount, Q.QuoteStatus AS ItemStatus
FROM QUOTE Q
JOIN APP_USER U ON U.UserID = Q.VendorID
WHERE Q.QuoteStatus = 'Pending'
UNION
SELECT 'Invoice', I.InvoiceID, I.TicketID, U.Name,
       I.InvoiceAmount, I.InvoiceStatus
FROM INVOICE I
JOIN APP_USER U ON U.UserID = I.VendorID
WHERE I.InvoiceStatus IN ('Pending', 'Disputed')
ORDER BY ItemType DESC, Amount DESC;

-- Q9 Subqueries in SELECT and FROM: landlord summary, top 10 by 2026 repair spend
--    (the FROM subquery adds up spend per landlord, the SELECT subqueries count properties and open tickets per row)
SELECT U.Name AS Landlord,
       (SELECT COUNT(*) FROM PROPERTY P2 WHERE P2.LandlordID = L.UserID) AS Properties,
       (SELECT COUNT(*)
        FROM TICKET T2
        JOIN PROPERTY P3 ON P3.PropertyID = T2.PropertyID
        WHERE P3.LandlordID = L.UserID
          AND T2.Status IN ('Open', 'Dispatching', 'Assigned')) AS OpenTickets,
       S.Jobs,
       S.TotalSpend,
       L.SpendingLimit
FROM LANDLORD L
JOIN APP_USER U ON U.UserID = L.UserID
JOIN (SELECT P.LandlordID,
             COUNT(DISTINCT I.TicketID) AS Jobs,
             SUM(I.InvoiceAmount) AS TotalSpend
      FROM INVOICE I
      JOIN TICKET T ON T.TicketID = I.TicketID
      JOIN PROPERTY P ON P.PropertyID = T.PropertyID
      WHERE YEAR(I.InvoiceDate) = 2026
      GROUP BY P.LandlordID) S ON S.LandlordID = L.UserID
ORDER BY S.TotalSpend DESC
LIMIT 10;
