# Problem 1. Chapter 3, 3.1E (Conan fitness centers)

## EER model

[Figure: p1_eer.png]

### How I built it

**CENTER and ROOM.** A center is identified by its name and has an atomic address. Room numbers only mean something inside one center (room 1 exists in every center), so ROOM is a weak entity type with Number as its partial key, owned by CENTER through the identifying relationship HAS. Every center has one or more rooms, so CENTER is 1..N, and every room belongs to exactly one center, 1..1. MaxCapacity is a normal attribute of ROOM.

**SESSION is also weak.** The case gives sessions no ID, but it does say that at a given start hour on a given day, at most one session can start in a given room of a given center. That rule is basically the key: a session is identified by its room (which already carries the center) plus its date and start hour. So SESSION is a weak entity owned by ROOM through HELD_IN, with Date and StartHour as the partial key. A room can host 0..N sessions over time.

**Specialization of SESSION.** SESSION specializes into INDIVIDUAL_SESSION and GROUP_SESSION. It's **total** (every session is one of the two) and **disjoint** (a session can't be both). Only GROUP_SESSION has the extra Type attribute (aerobics, bodystyling), and only group sessions get a trainer, so the subclasses keep those things off the sessions where they don't apply.

**PERSON and TRAINER.** A person is identified by first name, family name and birth date together. TRAINER is a subclass of PERSON with the Diploma attribute. It's **partial**, because most people aren't trainers. I made TRAINER a subclass instead of a separate entity type because the case says the same person can be a trainer in one session and a participant in another, so it has to be the same entity playing two roles. People with no sessions yet (prospects) and trainers who haven't supervised anything (interns) are allowed because PERSON's and TRAINER's participation minimums are 0.

**Relationships per subclass.** I tied the relationships to the subclasses instead of to SESSION, since that's where the cardinalities differ:
- BOOKS: an individual session is booked by exactly one person (1..1), a person can book 0..N individual sessions.
- ATTENDS: a group session has 1..N participants (I'm assuming a group session isn't recorded if nobody signs up), a person attends 0..N group sessions.
- SUPERVISES: every group session has exactly one trainer (1..1), a trainer supervises 0..N group sessions. Individual sessions have no trainer, which the model enforces just by not linking INDIVIDUAL_SESSION to TRAINER.

### Limitations of the EER model
1. **Room capacity isn't enforced.** Nothing stops a group session from having more participants than its room's MaxCapacity. Cardinalities can only say 1..N, not "at most MaxCapacity".
2. **A trainer could attend their own session.** The model allows the same person to be linked to a group session through both ATTENDS and SUPERVISES.
3. **No double booking across rooms.** The weak key stops two sessions starting at the same time in the same room, but it doesn't stop one person from booking two sessions at the same hour in different rooms or centers, or a trainer from supervising two at once.
4. **Sessions only have a start hour, no end time or duration**, so overlapping sessions in the same room (one at 9:00 running long, one at 9:30) can't be detected.
5. **Domains aren't shown.** For example, StartHour should be within opening hours and MaxCapacity should be a positive number.
6. **Temporal changes are lost.** If a room's capacity changes or a trainer's diploma is updated, the model only keeps the current value, which matters for old sessions.

## UML class diagram

[Figure: p1_uml.png]

### How it maps from the EER model
- Entity types become classes, attribute types become variables. UML doesn't have key attributes, so the PERSON key (first name, family name, birth date) turns into a documented uniqueness rule.
- The two weak entities become **qualified associations**: Center[number] gives at most one Room, and Room[date, startHour] gives at most one Session. Center to Room is also a **composition** (filled diamond), because a room can't exist without its center and belongs to only one.
- Session is abstract (italic) with the generalization marked {complete; disjoint}, and Trainer is a subclass of Person with {partial}.
- Multiplicities go on the far end of each association, so "Person 1 ... * IndividualSession" reads as each individual session has one person and a person can have many individual sessions.

### What UML handles better, and its limitations
- **OCL fixes two of the EER gaps.** The note on the diagram adds a class invariant that a group session's participant count is at most the room's maxCapacity, and one that the trainer isn't also a participant. EER has no equivalent.
- **Still not captured:** the double-booking rule across rooms (it's possible in OCL but gets complicated, and is usually left to the application), the missing session duration, and the history of changes.
- **No real keys.** The qualifiers act as keys for navigation, but a UML class diagram never says what makes a Person unique, so that rule lives only in documentation (or an OCL constraint).
- UML can show methods (for example a getter for available spots), but nothing in the case needs them yet, so I left the method compartments empty.
