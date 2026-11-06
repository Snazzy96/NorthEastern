# Disc 9 replies

## Reply 1, Daniel Kaplan (entry PARENT_DK)

Hi Daniel, we landed on the same parents-first order, and I like that you'd switch to a CSV load for bigger batches, since typing out INSERTs stops being realistic past a few dozen rows. One thing I'd check on your last query. GROUP BY ride_no HAVING COUNT(*) < 2 on SHARES only sees rides that already have at least one row there, so a shared ride with zero customers never makes it into a group and slips through. A LEFT OUTER JOIN from RIDE_SHARING to SHARES fixes that, since every shared ride stays in the result. Then grouping by ride number with HAVING COUNT(customer number) < 2 catches both cases, because COUNT on a column skips NULLs, so an empty ride comes back as 0 instead of disappearing (Lemahieu et al., 2018). Did you set the minimum at two because a ride with one person is really just a hailed ride?

## Reply 2, Thwisha (entry PARENT_TH)

Hi Thwisha, your point that matching totals don't prove the right records got loaded is something I'd skipped, a table can have the right count and still hold the wrong rows. I think your request type query has a small off-by-one though. HAVING COUNT(*) > 2 keeps groups with three or more, so your own test case, two app requests at 20 and 30, would get filtered out instead of showing a count of 2 and an average of 25. For "at least twice" it'd be >= 2. Your LEFT JOIN for rides without a car is a good pattern too. Since CarNumber is already a foreign key, the DBMS should reject those rows on insert, so I'd point the same pattern at a rule the keys can't hold, like a LEFT JOIN from RideSharing to RideParticipation where the customer is NULL, to find shared rides with nobody on them. How were you planning to check that every accident has at least one car?
