# DADS 6700 Midterm Practice Set 1 — Conceptual Modeling with ER and EER
Source: Canvas file 44588496, announced 2026-10-11 (Dr. Herath Gedara). PDF beside this file. NOT graded (no Canvas assignment); answer key promised "in a few days"; more sets to come. Professor's framing: hand-drawn, no AI, "your reasoning is assessed, an answer with no justification scores nothing."

## Scenario: Coastline Film Services
Coordinates film/TV productions in Metro Vancouver. For each production: hires people, finds locations, arranges permits.
- **Productions:** production number, title, type (feature film / series / commercial).
- **People:** person number, name, DOB, phone numbers, home address. Union members also have a union membership number. Hired as crew members or performers. Crew members belong to a department (camera, lighting, sound); performers have an agent. Also records applicants never hired.
- **Hiring:** a person hired on a production has a daily rate agreed for that production, and a screen credit.
- **Reporting:** each crew member reports to a more senior crew member in the same department, except heads of department.
- **Shooting days:** each production plans Day 1, Day 2, ...
- **Locations:** location number, name, address. Owned by a private person, a business, or a municipality.
- **Permits:** to film at a location a production needs a permit from the municipality where the location sits. Permit number, start date, end date.
- **Location managers:** for every location a production uses, one crew member is the location manager for that production at that location.

## Part A: Reading a model
**Figure 1** (first draft): PRODUCTION(production number [key], title) —1..1— REQUESTS —0..N— PERMIT(permit number [key], start date, end date) —0..N— COVERS —1..1— LOCATION(location number [key], name). **Cardinality convention (verified against Lemahieu Ch 3 slides 19 and 21, 2026-10-11): LOOK-ACROSS.** The min..max written next to an entity is how many of THAT entity one instance on the other side relates to. So here: a PERMIT is requested by 1..1 PRODUCTION and a PRODUCTION requests 0..N PERMITs; a PERMIT covers 1..1 LOCATION and a LOCATION is covered by 0..N PERMITs. (HW1 used the opposite reading and the grader let it slide; the exam will not.)
- **A1(a)** State in plain language what each of the two cardinalities on COVERS means.
- **A1(b)** Is PERMIT a weak entity type? Explain, using Figure 1.
- **A2** Table: for each attribute of a person (person number, name, date of birth, age, phone numbers, home address, union membership number) give simple/composite, single/multi-valued, stored/derived, and "could it be the key? why or why not?" (last column carries most weight).

## Part B: Building the Coastline model
- **B1** Department: attribute of crew member or entity type? Decide, justify from scenario, say what new info would change it.
- **B2** Draw the hiring relationship type (people hired on productions), cardinalities, place daily rate and screen credit, justify placement.
- **B3** Model the reporting structure among crew members: roles, cardinalities, explain each.
- **B4** Model shooting days and their relation to productions. Show the key, explain notation chosen.
- **B5** Table 2: Harbour Lights / Water Street, Gastown / Priya Sandhu; Harbour Lights / Steveston Village / Daniel Wong; North Shore Mystery / Water Street / Daniel Wong; North Shore Mystery / Steveston / Priya Sandhu. Colleague proposes three binaries (production uses location; location managed by crew; production employs crew as location manager).
  - (a) Fill Table 3 with the pairs each binary stores; can the three binaries answer "who managed Steveston Village for Harbour Lights?" Explain.
  - (b) Draw how you would model location managers instead, cardinality on every participating entity type.
- **B6** Crew members and performers as kinds of person. Riley Chen was a stunt performer on one production and camera assistant on another.
  - (a) Decide disjointness and completeness constraints, justify each from scenario.
  - (b) Name one attribute/relationship that belongs to a subclass not PERSON, explain why.
- **B7** Ownership: colleague proposes OWNER with subclasses PERSON, BUSINESS, MUNICIPALITY. Evaluate; sketch the construct you'd use.
- **B8** For each rule, can an EER diagram express it? If yes name the construct; if no explain.
  1. Every production has at least one shooting day.
  2. A permit's end date must be on or after its start date.
  3. The location manager for a location must be a crew member hired on that production.
  4. A person can be hired as a crew member on one production and as a performer on another.
  5. A permit must be requested at least ten business days before the first shooting day at that location.
  6. A shooting day cannot exist without its production.
  7. A crew member must report to someone in the same department.

## Part C: Taking a position
- **C1** Figure 2: PRODUCTION —0..N— SHOOTS AT —1..N— LOCATION, the whole relationship boxed as aggregation **SHOOT**; SHOOT —1..1— ISSUED FOR —1..N— PERMIT(permit number, start date, end date). Each shoot has 1..N permits; each permit is issued for exactly one shoot. Which model, Figure 1 or Figure 2, would you choose? Justify.
- **C2** Teammate: specializing PERSON into CREW MEMBER and PERFORMER is unnecessary; one PERSON with a role attribute is simpler. Agree? Defend.

## Part D: Two more models to read
### D1 Valley Vines Tours
Winery tours from Kelowna. Customers are individuals or companies; they book places on a particular tour date. Each tour visits a set of wineries in a fixed order; each tour negotiates its own tasting fee with every winery. Each tour date is led by one guide; guides lead many tour dates.
**Figure 3:** CUSTOMER(customer number [key], phone numbers [multi-valued]) —1..1— MAKES —0..N— BOOKING(booking number [key], number of guests) —0..N— BOOKED FOR —1..1— TOUR DATE (weak entity, double box; attrs date [partial key, solid underline], tour code [DASHED underline = owner key borrowed from TOUR]); TOUR DATE —1..1— LEADS —1..1— GUIDE(guide ID, languages [multi-valued]); TOUR DATE —0..N— SCHEDULED (identifying, double diamond) —1..1— TOUR(tour code [key], name, price); TOUR —0..N— VISITS —1..N— WINERY(winery ID [key], name, tasting fee); VISITS has attr stop order. (Re-checked against the PDF 2026-10-25: tasting fee hangs off WINERY, not VISITS.) CUSTOMER specialization **d**, **t** (disjoint, total) into INDIVIDUAL(date of birth) and CORPORATE(company name).
- (a) Table 5, yes/no/cannot tell + the deciding part of the diagram:
  1. One booking covers two different tour dates.
  2. A tour exists with no tour dates scheduled yet.
  3. Two different tours each have a tour date on 12 August.
  4. A customer is recorded as both an individual and a company.
  5. A winery is in the database although no tour visits it.
- (b) Find two places where Figure 3 does not match how Valley Vines works; say how to correct each.
- (c) 65+ discount: where does customer age belong, and how should it be drawn?

### D2 Coast Minor Hockey League
Youth hockey, Burnaby/Coquitlam/Richmond. Everyone is a person; some take more than one role (a parent might coach one team and referee in another division). Each season a player plays for exactly one team and wears a jersey number on that team. Every game has a home team and an away team and is officiated by referees. Goals are numbered within each game.
**Figure 4:** PERSON(person ID [key], name, phone numbers [multi]) specialization **o**, **p** (overlapping, partial) into PLAYER(date of birth, age [dashed = derived]), COACH(certification level), REFEREE(referee grade). Ternary **PLAYS ON** among PLAYER —1..N—, SEASON(season ID [key]) —1..N—, TEAM(team ID [key], team name) —1..1—, with attr jersey number. TEAM —1..1— HOSTS —0..N— GAME; TEAM —1..1— PLAYS AWAY IN —0..N— GAME. GAME(game number [key], date). REFEREE —1..N— OFFICIATES —0..N— GAME. GAME —1..1— SCORED IN (identifying) —0..N— GOAL (weak; goal number [partial key], time, game number [DASHED underline = owner key borrowed from GAME]).
- (a) State in plain language each of the three cardinalities on PLAYS ON; which enforces "a player plays for exactly one team in a season"?
- (b) Board member: Figure 4 allows a team to play against itself. Right? Could any ER/EER construct prevent it?
- (c) Every game must have exactly two referees. Can Figure 4 express it? If not, how close can it get and what does the closest version cost?
- (d) Record which player scored each goal. Sketch the change, with cardinalities, explain.
