I'd map my Sober EER model using the step-by-step approach from Chapter 6, then handle the specializations.

CUSTOMER becomes its own relation keyed on customer ID. ACCIDENT was a weak entity under CAR, so its primary key is car ID plus accident number, and car ID is also a foreign key back to CAR. Since I linked accidents to rides too, ACCIDENT also gets a ride number foreign key, nullable because a car can get hit between rides.

I'd use two different options for the specializations. RIDE is disjoint and total, but its subclasses have different relationships, so I'd use one relation for the superclass and one per subclass. RIDE holds the shared columns plus car ID as a NOT NULL foreign key, since every ride has exactly one car. RIDE_HAILING and RIDE_SHARING each use the ride number as their primary key, which is also a foreign key to RIDE. RIDE_HAILING gets the lead customer ID, NOT NULL. The many-to-many between RIDE_SHARING and CUSTOMER becomes its own relation, SHARED_RIDE_CUSTOMER, keyed on ride number (a foreign key to RIDE_SHARING, so hailed rides can't get one) plus customer ID, with the negotiated fee stored there.

CAR is also disjoint and total, but PRIVATE_CAR only adds an owner and a registration date, so I'd collapse it into one CAR relation with a NOT NULL car type attribute {sober, private} and nullable owner ID and registration date columns. That type column still enforces disjoint and total. The cost is NULLs for every Sober-owned car.

Some cardinalities survive the mapping and some don't. An "exactly one" survives as a NOT NULL foreign key, and the six-passenger limit on a hailed ride is just a check on one column. What doesn't survive is any minimum of one on the many side. Nothing stops a shared ride with zero rows in SHARED_RIDE_CUSTOMER, and the ten-passenger cap is a row count, so no key or column constraint can hold it. For RIDE, nothing stops a ride number from showing up in both subclass tables or in neither, so disjoint and total are lost there. Those, plus the tree after 20 shared rides, would need triggers or application code (Lemahieu et al., 2018).

For anyone who used a single RIDE table with a type attribute, how did you handle the lead customer column being empty for every shared ride?

Reference
Lemahieu, W., vanden Broucke, S., & Baesens, B. (2018). Principles of database management: The practical guide to storing, managing and analyzing big and small data. Cambridge University Press.
