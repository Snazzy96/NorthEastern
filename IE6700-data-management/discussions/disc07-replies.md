## Reply 1 — Darlington Brown (entry 13155184)

Hi Darlington, your accident example made me rethink mine. I kept ACCIDENT as a weak entity under CAR, keyed on car ID plus accident number. That works for a single-car fender bender, but if two Sober cars hit each other, my design stores the date and location twice, once under each car, and nothing ties those two rows to the same crash. Your Accident table plus CarAccident fixes that. I'd also move damage amount onto CarAccident, since each car in the same crash takes a different amount of damage. You also named the same gap I hit from the other direction. Nothing makes every accident have at least one car, and in my model nothing makes every shared ride have at least one customer. Keys only enforce the side holding the foreign key (Lemahieu et al., 2018). Would you give Accident its own surrogate ID, or key it on something like date, time, and location?

Reference
Lemahieu, W., vanden Broucke, S., & Baesens, B. (2018). Principles of database management: The practical guide to storing, managing and analyzing big and small data. Cambridge University Press.

## Reply 2 — Naomi Malone (entry 13157090)

Hi Naomi, we landed in the same place on RIDE, superclass plus one table per subtype, and we both called out that keys alone let a ride show up in both subtypes or in neither. Where I split off was CAR. Since OTHER_CAR mostly just adds the owner, I collapsed it into one CAR table with a NOT NULL car type of {sober, private}. The nice side effect is that a single NOT NULL type column enforces disjoint and total on its own, every car gets exactly one type, so no trigger is needed. The cost is a nullable owner column that's empty for every Sober car. Your approach keeps subtype-specific relationships cleaner, which matters more for RIDE than for CAR. I also liked INVOLVED carrying damage amount per car, which beats my weak ACCIDENT for multi-car crashes. Did you consider a single table for CAR, or did the owner relationship push you to separate tables?

Reference
Lemahieu, W., vanden Broucke, S., & Baesens, B. (2018). Principles of database management: The practical guide to storing, managing and analyzing big and small data. Cambridge University Press.
