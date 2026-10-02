Last week I kept HAILED_RIDE and SHARED_RIDE as two separate entity types and said EER specialization looked like the cleaner fix. Here's how I'd do it.

I'd create a RIDE superclass that holds everything both services share: ride number, pick-up and drop-off time, pick-up and drop-off location, distance, and the derived duration. RIDE then specializes into RIDE_HAILING and RIDE_SHARING. The specialization is disjoint, since a ride is either hailed or shared, never both, and it's total, since Sober doesn't offer any other kind of ride. That's the opposite of the ARTIST example in the readings, which was overlapping and partial (Lemahieu et al., 2018).

The subclasses keep only what's specific to them. RIDE_HAILING gets number of passengers, request type {app, hand-wave}, and fee, plus its (1,1) link to the lead CUSTOMER. RIDE_SHARING keeps its many-to-many relationship with CUSTOMER, with the negotiated fee sitting on the relationship. The relationship to CAR moves up to RIDE, because every ride needs a car no matter which type it is, and both subclasses inherit it.

I'd also specialize CAR into SOBER_CAR and PRIVATE_CAR, again disjoint and total. Only PRIVATE_CAR has the owner relationship to CUSTOMER, so the (0,1) owner cardinality from my ER model becomes a cleaner (1,1) on the subclass. Anything about the registration, like the date the car joined the fleet, lives there too.

I looked at categorization and aggregation but don't think Sober needs them. Categorization fits when one subclass pulls from different superclasses, like the account holder that's either a person or a company. Every Sober customer is a person, so there's nothing to union. Aggregation would only help if something had to relate to a ride and car pair as one unit. ACCIDENT can just link to CAR and RIDE directly.

EER still can't show the six-passenger and ten-passenger limits or the rule about planting a tree after a customer's 20th shared ride, so those stay documented business rules next to the diagram. A UML class diagram gets closer here, since OCL lets you attach a rule like "a hailed ride has at most six passengers" directly to the class as a constraint.

Reference
Lemahieu, W., vanden Broucke, S., & Baesens, B. (2018). Principles of database management: The practical guide to storing, managing and analyzing big and small data. Cambridge University Press.
