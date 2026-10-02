## Reply 1 — Evan Chase (entry 13011923)

Hi Evan, splitting RIDE into Hail and Share cleaned up my model the same way, all the optional attributes that only applied to one ride type just go away. One thing I'd push on is user1 through user10 on the Share subclass. If those are attributes, every shared ride carries ten slots even when only two people are in the car, and there's nowhere to put each person's fee. I went with a many-to-many relationship between RIDE_SHARING and CUSTOMER instead, so each customer who books the ride gets one relationship instance and the negotiated fee sits on it. That also makes your num_of_ride_shares easy to get, it's just a count of those instances per user. The ten-passenger cap still has to be documented outside the diagram either way, since cardinalities only go up to N (Lemahieu et al., 2018). Did you keep fee on RIDE because you see it as one fee for the whole ride?

Reference
Lemahieu, W., vanden Broucke, S., & Baesens, B. (2018). Principles of database management: The practical guide to storing, managing and analyzing big and small data. Cambridge University Press.

## Reply 2 — Jesus Garcia (entry 13012355)

Hi Jesus, out of the posts I read, yours is the only one that used categorization, and it made me second-guess saying Sober didn't need it. Pulling REGISTERED CUSTOMER out of the union of Customer and Lead Customer works, and it's partial for the reason you gave, only some of them register a car. Where I landed differently is splitting Customer and Lead Customer in the first place. I kept one CUSTOMER entity type and let the role come from the relationship, lead customer on a hailed ride and booking customer on a shared ride. If someone hails one day and shares the next, your version would store them as two entities, so their ride history gets split. The tree count still works with one CUSTOMER, it just counts that person's shared-ride bookings. With one CUSTOMER, REGISTERED CUSTOMER could become a plain subclass instead of a category, since categorization is mainly for when the superclasses are different entity types (Lemahieu et al., 2018). I do like keeping damage amount on the Car and Accident relationship. If Sober ever needs multi-car accidents, that relationship only has to change to N:M and the attribute is already in the right place.

Reference
Lemahieu, W., vanden Broucke, S., & Baesens, B. (2018). Principles of database management: The practical guide to storing, managing and analyzing big and small data. Cambridge University Press.
