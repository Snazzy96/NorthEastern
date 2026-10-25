# HomeRelay reference model (the running example for every tutor session)

Figures: `diagrams/homerelay_eer.png` and `diagrams/homerelay_uml.png`. Scripts beside them, so any piece can be redrawn.

Cardinalities are **look-across** throughout: the number next to X says how many X each entity on the other side has (see the box in the cheatsheet, section 4).

This is a teaching model, not the live app's schema. It is deliberately built so that every construct the midterm can ask about appears once: a specialization, a weak entity (two of them), a recursive relationship, a ternary, a many-to-many with attributes, and a rule that EER cannot hold. When a practice question asks "would you model X as an attribute or an entity", you should be able to point at the HomeRelay equivalent.

## The scenario, written the way the exam writes them

HomeRelay helps small landlords handle maintenance. A landlord owns one or more properties; each property has one or more units, numbered within the property (unit 2B exists in many buildings). Tenants sign leases on units; a lease can have several tenants (roommates) and runs from a start date to an end date. A tenant opens maintenance tickets about the unit they live in. A ticket has a status and may be reopened: a follow-up ticket points back at the original. Everything said on a ticket is logged as numbered messages. Landlords keep their own list of vendors (plumbers, electricians), and a vendor can be on many landlords' lists. A vendor employs technicians. When a ticket is dispatched, one of the vendor's technicians is assigned to it on a date. Vendors send invoices for tickets. Everyone in the system is a person with a name, phone numbers and an email; a landlord has a tax ID, a tenant has an emergency contact. The same person can be a landlord in one building and a tenant in another, and some people in the system are neither yet.

## How I built it

**PERSON with an overlapping, partial specialization.** The scenario says the same person can be both a landlord and a tenant, so the specialization is **overlapping (o)**. It also says some people are neither yet (an applicant, a vendor's contact), so it is **partial (p)**. Name, PhoneNumbers (multi-valued, double ellipse) and Email sit on PERSON because every kind of person has them. TaxID goes on LANDLORD and EmergencyContact on TENANT because they only make sense for that role. This is the Riley Chen question from the practice set (B6) and the "role attribute would be simpler" argument (C2): a role attribute could not hold TaxID without leaving it null for every tenant, could not let OWNS hang off landlords only, and could not say "both".

**PROPERTY and UNIT.** A property has its own PropertyID. A unit does not: "unit 2B" repeats across buildings, so UNIT is **weak**, owned by PROPERTY through the identifying relationship HAS, with UnitNumber as the partial key. The 1..1 sits next to PROPERTY (each unit has exactly one property) and 1..N next to UNIT (each property has one or more units). Same structure as SHOOTING DAY under PRODUCTION (B4) and GOAL under GAME.

**LANDLORD owns PROPERTY.** 1..1 next to LANDLORD (each property has one owner of record) and 1..N next to PROPERTY (each landlord has at least one property; you are not a landlord in the app until you own something). If co-ownership mattered this would become M:N; the scenario does not mention it, so I kept it simple and said so.

**LEASE as an entity, not a relationship.** The obvious first draft is TENANT RENTS UNIT with start and end dates on the diamond. That breaks as soon as two roommates share one lease: each (tenant, unit) pair would carry its own copy of the dates. So LEASE is an entity with its own LeaseID. SIGNS is M:N: 1..N next to TENANT (each lease has one or more signers) and 0..N next to LEASE (each tenant has zero or more leases over time). COVERS: 1..1 next to UNIT (each lease has exactly one unit), 0..N next to LEASE (each unit has had zero or more leases). This is the "if it has its own facts and its own life, it is an entity" rule, the same reason HW1 wanted supervisor as an entity.

**TICKET.** OPENS: 1..1 next to TENANT (each ticket has exactly one opener), 0..N next to TICKET (each tenant has zero or more tickets). CONCERNS: 1..1 next to UNIT, 0..N next to TICKET. Status and OpenedAt are attributes. The ticket's unit should be a unit the tenant has a lease on, but EER cannot say that (it compares two relationship paths), so it is in the limitations list and as an OCL constraint in the UML.

**REOPENS, recursive.** Roles on the lines, numbers read across: 0..1 on the original role (each follow-up has at most one original) and 0..N on the follow-up role (each original has zero or more follow-ups). Same shape as crew members reporting to crew members (B3).

**MESSAGE, weak under TICKET.** Messages are numbered within a ticket (message 1, 2, 3 of ticket 9002), so SeqNo is a partial key and LOGGED is identifying. 1..1 next to TICKET (each message has exactly one ticket), 0..N next to MESSAGE (each ticket has zero or more messages).

**VENDOR, TECHNICIAN, and the ternary ASSIGNED.** EMPLOYS: 1..1 next to VENDOR (each technician has one employer), 1..N next to TECHNICIAN (each vendor has at least one technician). Dispatching is a triple: THIS ticket, THIS vendor, THIS technician, on a date. Three binaries would lose it: if two vendors each sent a technician to the same ticket, the pairs could not say who came from where (diagram (e), practice set B5). So ASSIGNED is ternary with AssignedOn on the diamond. All three sides are 0..N: each (vendor, technician) pair has 0..N tickets, each (ticket, technician) pair has 0..N vendors, each (ticket, vendor) pair has 0..N technicians.

Not drawn, on purpose: LANDLORD WORKS_WITH VENDOR (M:N with Preferred and Since). It is in concept diagram (d) and it is how the live app works. Vendors live on a landlord's list by design, so the relationship is many-to-many, with the per-landlord facts (preferred, since) on the diamond. I left it off the big figure only to keep the picture readable.

**INVOICE.** Has its own InvoiceNo, so it is a regular entity even though it cannot exist without a vendor. ISSUED_BY: 1..1 next to VENDOR (each invoice has one vendor), 0..N next to INVOICE (each vendor has many invoices). BILLS: 1..1 next to TICKET, 0..N next to INVOICE. See the limitations for what this cannot enforce.

## Limitations of the EER model (what I would write under the diagram)

1. **Ticket must be about the tenant's own unit.** EER cannot compare the ticket's CONCERNS path with the tenant's SIGNS/COVERS path. Documented; OCL in the UML.
2. **The invoice's vendor must be a vendor that was assigned to that ticket.** INVOICE relates to TICKET and to VENDOR separately, so nothing stops a plumber invoicing a ticket an electrician handled. The fix is **aggregation**: box (TICKET, DISPATCHED, VENDOR) as WORK_ORDER and bill the work order, exactly the Figure 2 move in practice set C1. Concept diagram (h) draws it.
3. **Lease end on or after lease start.** Rule between two attributes; EER has no place for it.
4. **A technician on an ASSIGNED triple must work for the vendor on that same triple.** Same problem as 1: compares two paths. OCL `self.technician.vendor = self.vendor`.
5. **One active lease per unit at a time.** Temporal rule; cardinalities count all leases ever, not current ones.
6. **No domains.** Rent must be positive, Status must be one of a list, Email must look like an email.
7. **History is lost.** If a vendor changes trade or a unit's rent changes, only the current value is kept.

## The UML version, and what changes

- Each entity type is a class, with typed attributes and no keys (uniqueness is a note).
- Multiplicities sit at the **far end**, which is the same place as the look-across EER numbers, so nothing moves. Next to Property on the owns line you read how many properties one landlord has (1..*). Next to Landlord you read how many landlords one property has (1).
- The two weak entities become **qualified associations** (Property[unitNumber], Ticket[seqNo]) drawn with **composition** diamonds, because a unit dies with its property and a message with its ticket. (Book Table 3.2 pairs a weak entity type with the qualified association only. The composition diamond is our extra.)
- The specialization becomes a generalization triangle labelled {partial; overlap}, the book's label style (Fig 3.38).
- The ternary becomes an Assignment class with three associations. UML can draw an n-ary diamond, but a class is what people use, and it makes the assignedOn attribute obvious.
- The rules EER could not hold are **OCL invariants** in the note box.

## Quick quiz on this model (answers in brackets)

1. Why is LEASE an entity and not an attribute-bearing relationship? [Roommates: one lease, many tenants, one set of dates.]
2. Is INVOICE weak? [No. It has InvoiceNo. Existence dependent is not the same as weak.]
3. What does the 1..N next to TECHNICIAN on EMPLOYS mean? [Each vendor has one or more technicians. Look across from VENDOR.]
4. What would make PERSON's specialization disjoint? [If the scenario said nobody can be both a landlord and a tenant.]
5. Which rule in the limitations list could be turned into a cardinality by restructuring? [Number 2, with aggregation.]
6. In the UML, which end of the opens line carries the `*`? [The Ticket end: one tenant opens * tickets.]

## Reference
Lemahieu, W., vanden Broucke, S., & Baesens, B. (2018). *Principles of database management: The practical guide to storing, managing and analyzing big and small data.* Cambridge University Press. Chapter 3.
