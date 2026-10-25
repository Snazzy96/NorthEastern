NOTE: Notation used in every relation below: the primary key is underlined and foreign keys are in italics, so a column that's part of the primary key and also a foreign key is both underlined and italic. Primary key columns are always NOT NULL because of the entity integrity constraint, so the NOT NULL declarations I list are the ones on top of that.

# Problem 1: Exercise 6.1E (Library database)

> A library database records the authors and the publisher of each book. Normalize R (ISBN, title, author(name, date_of_birth), publisher(name, address(streetnr, streetname, zipcode, city)), pages, price) and indicate the primary and foreign keys. Then extend the model so one book can have multiple publishers, and say where number_of_copies goes.

## Functional dependencies from the assumptions

The exercise doesn't list the functional dependencies, so I pulled them out of the assumptions:

- Each book has a unique ISBN and only one publisher, so ISBN -> title, pages, price, publisher_name.
- Each publisher has a unique name and only one address, so publisher_name -> streetnr, streetname, zipcode, city.
- Each author has a unique name, so author_name -> date_of_birth.
- A book can have multiple authors and an author can write more than one book, so ISBN doesn't determine author_name and author_name doesn't determine ISBN. Only the pair {ISBN, author_name} identifies one book and author combination.

The problem with R as given is that author is a multi-valued nested attribute (a list of name and birth date pairs inside one book row), and publisher is a composite attribute with another composite (address) inside it. Neither is atomic, so R breaks the domain constraint and isn't even in 1NF yet.

## Step 1: First normal form

Publisher is single-valued for a book (each book has one publisher), so I just flatten it into its simple parts, the same way a composite attribute gets flattened in mapping. Author is multi-valued, so it moves out into its own relation together with the ISBN of the book it came from. The key of that new relation is ISBN plus author_name, because one book has several authors and one author shows up on several books.

R: R1 (__ISBN__, title, publisher_name, streetnr, streetname, zipcode, city, pages, price)
R: R2 (__*ISBN*__, __author_name__, date_of_birth)
FK: FK ISBN references R1

Every cell now holds one atomic value, so both relations are in 1NF.

## Step 2: Second normal form

2NF only matters when the key is composite. R1's key is ISBN by itself, so it can't have a partial dependency and it's already in 2NF.

R2's key is {ISBN, author_name}, but date_of_birth depends on author_name alone (author_name -> date_of_birth). That's a partial dependency. In practice an author with 12 books in the library has their birth date stored 12 times (update anomaly), and I can't record an author until one of their books is in the library (insertion anomaly). So the partial dependency gets split out:

R: AUTHOR (__author_name__, date_of_birth)
R: BOOK_AUTHOR (__*ISBN*__, __*author_name*__)
FK: FK ISBN references R1, FK author_name references AUTHOR

## Step 3: Third normal form

R1 still has a transitive dependency: ISBN -> publisher_name and publisher_name -> streetnr, streetname, zipcode, city. The address is a publisher fact sitting in a book table. A publisher with 500 books has its address stored 500 times, moving offices means 500 updates (update anomaly), I can't add a publisher that has no books yet (insertion anomaly), and deleting a publisher's last book wipes out its address (deletion anomaly). I move the determinant and its dependents into their own relation:

R: PUBLISHER (__publisher_name__, streetnr, streetname, zipcode, city)
R: BOOK (__ISBN__, title, pages, price, *publisher_name*)
FK: FK publisher_name references PUBLISHER, NOT NULL (every book has exactly one publisher)

AUTHOR has a single non-key attribute and BOOK_AUTHOR has none, so neither can have a transitive dependency. Both are already in 3NF.

## Step 4: BCNF check

For BCNF every determinant has to be a candidate key. In BOOK the only determinant is ISBN, in PUBLISHER it's publisher_name, in AUTHOR it's author_name, and BOOK_AUTHOR is all key with no other dependency inside it. So all four relations are in BCNF.

One thing I checked and left alone: in a lot of countries the zipcode determines the city (zipcode -> city). The assumptions don't say that, so I kept the address together in PUBLISHER. If the library did want to rely on it, PUBLISHER would have a transitive dependency and I'd split out ZIPCODE (zipcode, city) with zipcode as a foreign key in PUBLISHER. Each publisher has only one address, so the extra redundancy is small either way.

## Final normalized model

R: BOOK (__ISBN__, title, pages, price, *publisher_name*)
R: PUBLISHER (__publisher_name__, streetnr, streetname, zipcode, city)
R: AUTHOR (__author_name__, date_of_birth)
R: BOOK_AUTHOR (__*ISBN*__, __*author_name*__)

Primary and foreign key relationships:

- BOOK.publisher_name references PUBLISHER.publisher_name, NOT NULL
- BOOK_AUTHOR.ISBN references BOOK.ISBN
- BOOK_AUTHOR.author_name references AUTHOR.author_name

Every fact is stored once now: book facts in BOOK, publisher addresses in PUBLISHER, birth dates in AUTHOR, and the many-to-many "who wrote what" in BOOK_AUTHOR. The keys can't force every book to have at least one author though, a book with no BOOK_AUTHOR rows is still allowed.

## Extension: a book with multiple publishers

If one book can have several publishers, ISBN no longer determines publisher_name, so publisher_name can't stay as a single foreign key column in BOOK (it would need a list in one cell, which breaks 1NF again). BOOK and PUBLISHER become many-to-many, the same shape as BOOK and AUTHOR, so I drop publisher_name from BOOK and add a bridge relation:

R: BOOK (__ISBN__, title, pages, price)
R: BOOK_PUBLISHER (__*ISBN*__, __*publisher_name*__, number_of_copies)
FK: FK ISBN references BOOK, FK publisher_name references PUBLISHER

PUBLISHER, AUTHOR and BOOK_AUTHOR stay the same.

number_of_copies goes in BOOK_PUBLISHER. The number of copies is a fact about one book from one specific publisher, so it depends on the whole key {ISBN, publisher_name}, which is a full dependency. In BOOK it couldn't say how many copies came from each publisher, and in PUBLISHER it would change from book to book. It's the same move as putting a relationship attribute on an M:N table. (If the library only ever wanted one total count per book no matter the publisher, then ISBN -> number_of_copies and it would sit in BOOK instead.)

The trade-off: before, the NOT NULL on BOOK.publisher_name guaranteed every book had a publisher. With the bridge table a book can exist with no BOOK_PUBLISHER rows, so "at least one publisher per book" isn't enforced by the keys anymore.

# Problem 2: Exercise 6.3E (Electricity market)

> Given the EER model for an electricity market: (a) discuss some examples of semantics that can't be enforced by the EER model, and (b) map the model to a relational model, discuss the possible loss of semantics, clearly indicate the primary-foreign key relationships and specify NOT NULL declarations where necessary.

## How I read the EER model

Cardinalities are read look-across, like in the course slides: the min..max next to an entity type says how many of that entity type one instance on the other side is linked to.

- **Sells (M:N):** ELECTRICITY PRODUCER (1..m), ELECTRICITY RESELLER (0..n). Each reseller buys from one or more producers, each producer sells to zero or more resellers.
- **Owns (M:N):** ELECTRICITY PRODUCER (0..n), POWER PLANT (1..m). Each producer owns one or more plants, each plant is owned by zero or more producers.
- **Regulates (1:N):** LOCAL REGULATOR (1..1), POWER PLANT (0..n). Each plant has exactly one regulator, a regulator covers zero or more plants.
- **Has_contract_with (1:N):** ELECTRICITY RESELLER (1..1), CUSTOMER (0..n). Each customer has a contract with exactly one reseller, a reseller has zero or more customers.
- POWER PLANT specializes into GAS, WIND and NUCLEAR, and CUSTOMER specializes into RESIDENTIAL and BUSINESS. Both specializations are partial (p) and disjoint (d).

## (a) Semantics the EER model can't enforce

1. **The regulator has to match the plant's province.** LOCAL REGULATOR is identified by Province and POWER PLANT has a Location, but nothing in the model says a plant's regulator is the one for the province the plant is actually in. A plant could be linked to another province's regulator.
2. **Capacity limits.** A producer can't sell more electricity than its plants generate (the MW/H of the plants it owns), and a reseller can't promise its customers more than it buys. Cardinalities count links, they can't compare amounts.
3. **Ownership shares.** A plant can have several owners through Owns, but there's no attribute for each owner's share, so a rule like "the shares of one plant add up to 100%" can't even be stated.
4. **Contract type has to fit the customer type.** If, for example, business contracts are only for BUSINESS customers, the model can't tie the value of Contract Type to the subclass the customer is in.
5. **Value ranges.** MW/H, Number of Employees, Household size and the numbers of pipelines, mills and reactors should all be positive, and VAT Number should follow a valid format. The EER model shows that the attributes exist, not their allowed values.
6. **History.** A customer can switch resellers, but Has_contract_with has no start or end date, so only the current contract is kept and old ones are lost.

## (b) Relational model

The mapping choices I made:

- Every entity type becomes a relation with its own key. I renamed the plain "ID" keys to CustomerID and PlantID so they're readable once they show up as foreign keys somewhere else.
- Regulates and Has_contract_with are 1:N, so the foreign key goes on the N side, POWER_PLANT and CUSTOMER. The 1..1 sits next to LOCAL REGULATOR and ELECTRICITY RESELLER, so every plant and every customer must have one, which makes both foreign keys NOT NULL.
- Sells and Owns are M:N, so each becomes its own relation with the two foreign keys together as the primary key.
- For both specializations I used one relation for the superclass plus one relation per subclass, where the subclass key is also a foreign key to the superclass. The "subclass tables only" option is out because the specializations are partial, a plant that isn't gas, wind or nuclear would have nowhere to go. The single table with a type column would also work for disjoint subclasses, but then Household size, VAT Number and the three plant counts would all have to allow NULL. With separate subclass tables I can declare those attributes NOT NULL, so a business customer always has a VAT number.

R: ELECTRICITY_PRODUCER (__ProducerName__, Location)
R: ELECTRICITY_RESELLER (__BrandName__, NumberOfEmployees, Manager)
R: LOCAL_REGULATOR (__Province__, Manager)
R: POWER_PLANT (__PlantID__, Location, MWH, *Province*)
R: GAS (__*PlantID*__, NumberOfPipelines)
R: WIND (__*PlantID*__, NumberOfMills)
R: NUCLEAR (__*PlantID*__, NumberOfReactors)
R: CUSTOMER (__CustomerID__, ContractType, *BrandName*)
R: RESIDENTIAL (__*CustomerID*__, HouseholdSize)
R: BUSINESS (__*CustomerID*__, VATNumber)
R: SELLS (__*ProducerName*__, __*BrandName*__)
R: OWNS (__*ProducerName*__, __*PlantID*__)

Primary and foreign key relationships:

- POWER_PLANT.Province references LOCAL_REGULATOR.Province, **NOT NULL** (Regulates, each plant has exactly one regulator)
- CUSTOMER.BrandName references ELECTRICITY_RESELLER.BrandName, **NOT NULL** (Has_contract_with, each customer has exactly one reseller)
- GAS.PlantID, WIND.PlantID and NUCLEAR.PlantID each reference POWER_PLANT.PlantID
- RESIDENTIAL.CustomerID and BUSINESS.CustomerID each reference CUSTOMER.CustomerID
- SELLS.ProducerName references ELECTRICITY_PRODUCER.ProducerName, SELLS.BrandName references ELECTRICITY_RESELLER.BrandName
- OWNS.ProducerName references ELECTRICITY_PRODUCER.ProducerName, OWNS.PlantID references POWER_PLANT.PlantID

Other NOT NULL declarations:

- NumberOfPipelines, NumberOfMills, NumberOfReactors, HouseholdSize and VATNumber are NOT NULL. A row in a subclass table only exists because the plant or customer is that type, so its attribute should always be filled in. VATNumber is also an alternative key, since two businesses don't share a VAT number, so I'd declare it UNIQUE as well.
- ContractType is NOT NULL, every customer has a contract so it always has a type.

## Loss of semantics

- **Minimum of 1 on Sells is lost.** The EER model says every reseller buys from at least one producer (1..m next to ELECTRICITY PRODUCER). In the tables a reseller row can exist with no SELLS rows at all, and keys can't force at least one.
- **Minimum of 1 on Owns is lost.** Every producer should own at least one plant (1..m next to POWER PLANT), but a producer row can exist with no OWNS rows.
- **Disjointness is lost.** Nothing stops the same PlantID from showing up in both GAS and NUCLEAR, or the same CustomerID in both RESIDENTIAL and BUSINESS. The 'd' in the EER model isn't enforced by any key.
- **What does carry over:** the two 1..1 participations, because a NOT NULL foreign key forces every plant to have a regulator and every customer to have a reseller. The 0..n sides need nothing, and the partial specializations are fine since a plant or customer with no subclass row is just a plain row in the superclass table.

The lost rules, plus everything in part (a), would have to be enforced later with checks or triggers in the DBMS or in the application.

# Problem 3: Exercise 6.4E (Airline business)

> Given the EER model for an airline business: (a) discuss some examples of semantics that can't be enforced by the EER model, and (b) map the model to a relational model, discuss the possible loss of semantics, clearly indicate the primary-foreign key relationships and specify NOT NULL declarations where necessary.

## How I read the EER model

Same look-across reading as Problem 2:

- **Employs (1:N):** AIRPORT (1..1), EMPLOYEE (0..n). Each employee works for exactly one airport, an airport employs zero or more employees.
- **Belongs_to (1:N):** AIRPORT (1..1), PLANE (0..n). Each plane belongs to exactly one airport, an airport has zero or more planes.
- **Is_served_by (1:N):** PLANE (1..1), FLIGHT (0..n). Each flight is served by exactly one plane, a plane serves zero or more flights.
- **Buys (1:N):** CUSTOMER (1..1), TICKET (0..n). Each ticket is bought by exactly one customer, a customer buys zero or more tickets.
- **Is_assigned_to, pilots (M:N):** PILOT (1..3), FLIGHT (0..n). Each flight has one to three pilots, a pilot is assigned to zero or more flights.
- **Is_assigned_to, stewards (M:N):** STEWARD(ESS) (1..n), FLIGHT (0..n). Each flight has one or more stewards, a steward is assigned to zero or more flights.
- **Is_valid_for (M:N):** FLIGHT (1..n), TICKET (1..m). Each ticket is valid for one or more flights (a ticket with a connection covers two), and each flight has one or more tickets.
- EMPLOYEE specializes into PILOT, STEWARD(ESS) and FLIGHT PLANNER, partial (p) and disjoint (d). The subclasses have no attributes of their own, but PILOT and STEWARD(ESS) each have their own relationship with FLIGHT.

## (a) Semantics the EER model can't enforce

1. **Seats.** The number of tickets valid for a flight shouldn't be more than the NumberOfSeats of the plane serving that flight. The cardinality says 1..m tickets, it can't say "at most the seats on that plane."
2. **A ticket's route has to match its flights.** The ticket's Departure should be the first flight's departure and its Destination the last flight's destination, and the flights on one ticket have to connect (one flight's destination is the next one's departure). Nothing links the ticket's attributes to the flights' attributes.
3. **Departure and Destination aren't tied to AIRPORT.** In this model they're plain attributes on FLIGHT and TICKET, so nothing says they have to be airports in the database, or that a flight's departure and destination are different.
4. **No double booking.** A pilot or steward can't work two flights at the same time, and a plane can't serve two flights at once. FLIGHT doesn't even have a date or time, and even if it did, cardinalities can't express "no overlap."
5. **AirMiles should follow from the tickets.** Number of AirMiles is stored as a plain number, so nothing keeps it in line with the flights the customer actually bought tickets for.
6. **Value ranges.** Price and NumberOfSeats should be positive, Year of production can't be in the future, and the airport code has to be exactly three letters.

## (b) Relational model

The mapping choices I made:

- Every entity type becomes a relation. I renamed the plain "ID" keys to EmployeeID, CustomerID, PlaneID, FlightID and TicketID, and the 3 Letter Abbreviation to AirportCode.
- Employs, Belongs_to, Is_served_by and Buys are all 1:N with a 1..1 next to the "one" side, so each becomes a NOT NULL foreign key on the N side: AirportCode in EMPLOYEE and PLANE, PlaneID in FLIGHT and CustomerID in TICKET.
- The two Is_assigned_to relationships and Is_valid_for are M:N, so each one becomes its own relation with the two foreign keys together as the primary key. The two Is_assigned_to relationships have the same name in the diagram, so I called their tables PILOT_ASSIGNMENT and STEWARD_ASSIGNMENT.
- For the specialization I used one relation for EMPLOYEE plus one relation per subclass. Subclass tables only is out because the specialization is partial (an employee who's none of the three would have nowhere to go). The single table with an EmployeeType column was the other option and it's simpler since the subclasses have no attributes, but then PILOT_ASSIGNMENT's foreign key would point at EMPLOYEE, and as far as the keys are concerned a flight planner could be assigned to fly the plane. With a PILOT table, PILOT_ASSIGNMENT references PILOT, so only an employee registered as a pilot can be assigned as one, and the same goes for stewards. I kept a FLIGHT_PLANNER table too so the fact that someone's a planner is still recorded, even though it has no relationships.

R: AIRPORT (__AirportCode__, Name, Location)
R: EMPLOYEE (__EmployeeID__, DateOfBirth, HomeAddress, *AirportCode*)
R: PILOT (__*EmployeeID*__)
R: STEWARD (__*EmployeeID*__)
R: FLIGHT_PLANNER (__*EmployeeID*__)
R: PLANE (__PlaneID__, Type, YearOfProduction, NumberOfSeats, *AirportCode*)
R: FLIGHT (__FlightID__, Departure, Destination, *PlaneID*)
R: CUSTOMER (__CustomerID__, Name, NumberOfAirMiles)
R: TICKET (__TicketID__, Departure, Destination, Price, *CustomerID*)
R: PILOT_ASSIGNMENT (__*EmployeeID*__, __*FlightID*__)
R: STEWARD_ASSIGNMENT (__*EmployeeID*__, __*FlightID*__)
R: VALID_FOR (__*TicketID*__, __*FlightID*__)

Primary and foreign key relationships:

- EMPLOYEE.AirportCode references AIRPORT.AirportCode, **NOT NULL** (Employs, each employee works for exactly one airport)
- PLANE.AirportCode references AIRPORT.AirportCode, **NOT NULL** (Belongs_to, each plane belongs to exactly one airport)
- FLIGHT.PlaneID references PLANE.PlaneID, **NOT NULL** (Is_served_by, each flight has exactly one plane)
- TICKET.CustomerID references CUSTOMER.CustomerID, **NOT NULL** (Buys, each ticket has exactly one buyer)
- PILOT.EmployeeID, STEWARD.EmployeeID and FLIGHT_PLANNER.EmployeeID each reference EMPLOYEE.EmployeeID
- PILOT_ASSIGNMENT.EmployeeID references PILOT.EmployeeID, PILOT_ASSIGNMENT.FlightID references FLIGHT.FlightID
- STEWARD_ASSIGNMENT.EmployeeID references STEWARD.EmployeeID, STEWARD_ASSIGNMENT.FlightID references FLIGHT.FlightID
- VALID_FOR.TicketID references TICKET.TicketID, VALID_FOR.FlightID references FLIGHT.FlightID

Other NOT NULL declarations: Departure and Destination on FLIGHT and TICKET, Price on TICKET and NumberOfSeats on PLANE. A flight or ticket without a route, or a ticket without a price, doesn't make sense, and the seat count is what the seat rule in part (a) would be checked against.

## Loss of semantics

- **The 1..3 on pilots is lost at both ends.** A flight can end up with zero rows in PILOT_ASSIGNMENT (no pilot) or four. The primary key only stops the same pilot from being listed twice on one flight. The maximum of 3 is the kind of rule the relational model has no key for at all, it needs a check or trigger.
- **The minimum of 1 steward per flight is lost.** A flight with no STEWARD_ASSIGNMENT rows is allowed.
- **Both minimums on Is_valid_for are lost.** A ticket with no VALID_FOR rows (valid for no flight) and a flight with no tickets are both allowed, even though the EER model says 1..n and 1..m.
- **Disjointness is lost.** The same EmployeeID could show up in both PILOT and STEWARD, the keys don't stop it.
- **What does carry over:** the four 1..1 participations through the NOT NULL foreign keys, all the 0..n sides, and the partial specialization, since an employee with no subclass row is still a valid EMPLOYEE row.

Like Problem 2, the lost cardinalities and the rules from part (a) would have to be added later as checks or triggers, or handled by the application.

# Reference

REF: Lemahieu, W., vanden Broucke, S., & Baesens, B. (2018). *Principles of database management: The practical guide to storing, managing and analyzing big and small data*. Cambridge University Press. https://doi.org/10.1017/9781316888773
