I'd populate Sober in the same order I created the tables, parents before children, since a foreign key can only point to a row that already exists.

CUSTOMER goes first because it has no foreign keys. CAR is next, since a private car's owner ID points to CUSTOMER. Then RIDE, which needs its car, and then RIDE_HAILING and RIDE_SHARING, whose ride numbers are foreign keys to RIDE. SHARED_RIDE_CUSTOMER has to wait for both of its parents, because it carries two foreign keys, ride number to RIDE_SHARING and customer ID to CUSTOMER. Those keys also keep bad rows out, a hailed ride's number gets rejected because it isn't in RIDE_SHARING. ACCIDENT goes last, and for accidents between rides I'd leave ride number out of the INSERT so it defaults to NULL. Like the textbook recommends, I'd name the columns in every INSERT instead of relying on column order (Lemahieu et al., 2018).

For completeness, I'd compare COUNT(*) for each table against the source records. COUNT on a single column skips NULLs, so comparing COUNT(*) to COUNT(registration date) for private cars shows whether any registration dates are missing. For correctness, MIN and MAX on fees, distance, and times catch values that pass the CHECK constraints but still look wrong, like a 300 km ride.

The most useful test queries go after the rules I said in Modules 7 and 8 the schema can't enforce:

- A LEFT OUTER JOIN from RIDE_SHARING to SHARED_RIDE_CUSTOMER, keeping rows where customer ID IS NULL, finds shared rides with no customers.
- Grouping SHARED_RIDE_CUSTOMER by ride number with HAVING COUNT(*) > 10 finds rides over the passenger cap.
- An inner join of RIDE_HAILING and RIDE_SHARING on ride number finds rides that are both. A LEFT OUTER JOIN from RIDE to both tables, where both sides come back NULL, finds rides that are neither.
- Grouping SHARED_RIDE_CUSTOMER by customer ID with HAVING COUNT(*) >= 20 lists who has earned a tree.

Except for the tree list, these should all come back empty, so any row is a problem to fix before real data goes in. I'd also try deleting a car that has rides, to make sure ON DELETE RESTRICT blocks it.

Did anyone load their test data in a different order, like turning foreign key checks off first?

Reference
Lemahieu, W., vanden Broucke, S., & Baesens, B. (2018). Principles of database management: The practical guide to storing, managing and analyzing big and small data. Cambridge University Press.
