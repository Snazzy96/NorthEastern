I'd start by pulling the nouns out of the requirements and asking which ones Sober actually needs to store facts about. That gives me CUSTOMER, CAR, HAILED_RIDE, SHARED_RIDE, and ACCIDENT as the entity types.

Both ride types share most of their attributes: pick-up and drop-off time, pick-up and drop-off location, distance, and fee. Location works as a composite attribute (street, city, or GPS coordinates), and ride duration is a derived attribute, since it's just drop-off time minus pick-up time. Hailed rides also get number of passengers and request type, where the domain for request type is only {app, hand-wave}. I'd keep the two ride types separate for now because the rules are different, and it looks like next module's EER specialization is the cleaner way to handle that.

The relationships are where the two services really split. A hailed ride has exactly one lead customer (1,1), and a customer can lead 0 to N rides. A shared ride is many-to-many with CUSTOMER, and the negotiated fee belongs on that relationship, not on the ride, because each customer's share changes with how many people are in the cab. That's the same idea as the quantity sitting on the relationship in the wine purchase order example from the readings. Every ride is also linked to one CAR, a car can have 0 to N rides, and since people can register their own cars, a car has 0 or 1 private owner (0 for Sober's own fleet).

ACCIDENT is a weak entity type. An accident number doesn't mean anything without knowing which car it happened to, so its key borrows the car ID, and it's existence-dependent on CAR. Date, location, and damage amount are its attributes.

A few rules don't fit in the diagram: max six passengers per hailed ride, max ten per shared ride, and the tree after 20 shared rides. ER cardinalities only go up to 1 or N, so those have to be written down as documented limitations, which is what the Phases of Database Design reading says to do. The number of shared rides per customer could still be a derived attribute on CUSTOMER though.

I see the same pattern in HomeRelay, a vendor's quote depends on both the repair job and the vendor, so it belongs between them, not on either one.
