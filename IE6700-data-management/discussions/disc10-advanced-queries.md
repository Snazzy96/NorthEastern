Most of these questions need data from more than one table, so I'd build them on my Module 8 schema with the nested queries, EXISTS, and ALL from this module.

For customers who used both services, my design matters. A hailed ride only records its lead customer, while shared rides list every rider in SHARED_RIDE_CUSTOMER. So "used both" really means led at least one hailed ride and rode on at least one shared ride. I'd write it with two correlated EXISTS subqueries:

```
SELECT C.CUSTOMER_ID, C.NAME
FROM CUSTOMER C
WHERE EXISTS (SELECT * FROM RIDE_HAILING H WHERE H.LEAD_CUSTOMER_ID = C.CUSTOMER_ID)
AND EXISTS (SELECT * FROM SHARED_RIDE_CUSTOMER S WHERE S.CUSTOMER_ID = C.CUSTOMER_ID);
```

Each subquery checks the current customer from the outer query, which is what makes them correlated (Lemahieu et al., 2018). Changing the second one to NOT EXISTS gives the hailing-only customers, who'd be the obvious target for a shared ride promo.

For the cars used the most, every ride has exactly one car, so it's a GROUP BY on RIDE. The catch is that MySQL won't nest aggregates like MAX(COUNT(*)), so to get the top car with ties included, I'd compare each car's count against every car's count with ALL:

```
SELECT CAR_ID, COUNT(*) AS RIDES
FROM RIDE
GROUP BY CAR_ID
HAVING COUNT(*) >= ALL (SELECT COUNT(*) FROM RIDE GROUP BY CAR_ID);
```

Customers with the most rides is trickier, because a customer's rides live in two places. I'd stack the lead customer IDs from RIDE_HAILING and the customer IDs from SHARED_RIDE_CUSTOMER with UNION ALL, then count per customer and reuse the same >= ALL pattern. It has to be UNION ALL. Plain UNION drops duplicate rows, and the same customer ID showing up more than once is exactly what I'm counting.

For the other end, a LEFT OUTER JOIN from CAR to RIDE with COUNT(ride number) shows cars that haven't been used at all, which is a real fleet decision, since an idle Sober car still costs money.

Did anyone find a cleaner way to count rides per customer when the riders are split across two tables?

Reference
Lemahieu, W., vanden Broucke, S., & Baesens, B. (2018). Principles of database management: The practical guide to storing, managing and analyzing big and small data. Cambridge University Press.
