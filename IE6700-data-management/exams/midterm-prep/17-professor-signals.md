# What the professor's own materials say will matter (read 2026-10-30)

Sources:
- Week 7 Faculty Connect deck "The Relational Model (Part 2)", 47 slides
- "Additional Normalization Examples with Solution" (8 examples)
- "DADS 6700 - Normalization Examples" (solutions to the deck's examples)
- Empwr.ai summary of the Oct 21 Classroom Connect, which explicitly lists "Midterm Format" and "Quiz Preparation" as topics

All four came from Canvas announcements on Oct 26. The text was extracted in the browser because Chrome blocks repeat downloads.

## 1. His normalization answer template. Follow it word for word, because it's how he writes his own solutions.
1. Check every assumption and write down every functional dependency.
2. **1NF:** composite or multi-valued attributes? If yes, it's not 1NF. Flatten composites, and pull multi-valued groups into their own relation carrying the original key.
3. **2NF:** list **all candidate keys** and **all non-prime attributes**. Shortcut: if there are no non-prime attributes, or every candidate key is a single attribute, it's already 2NF. Otherwise look for partial dependencies and decompose.
4. **3NF:** shortcut: one non-prime attribute or none means it's already 3NF. Otherwise look for a transitive dependency on the primary key and decompose.
5. **BCNF:** any non-trivial FD whose left side is not a superkey? Decompose.
6. **4NF:** any multi-valued dependency (two independent multi-valued facts about the same key)? Split it.

**His phrasing to copy:**
- "It is in 1NF as there is no composite, no multi-valued attribute type."
- "{X, Y} is the primary key and only candidate key."
- "Non-prime attribute types: ..."
- "X → Y partial functional dependency because ..."
- "We need to decompose the relation: ..."
- "These relations are in 4NF already."

**His instruction wording:** "Determine whether the relation is unnormalized, in 1NF, 2NF, 3NF, BCNF, or 4NF. If it is not in 4NF, convert it to a set of relations in 4NF." Expect to go **all the way to 4NF**, not stop at 3NF.

## 2. The 8 worked examples. Assume exam questions look like these.
| # | Relation | Answer in one line |
|---|---|---|
| 1 | TimeSheet(Date, Employee#, HoursWorked, EmpName) | Not 2NF (Employee# → EmpName). Split off Employee. Then 4NF. |
| 2 | City-Rainfall(Month, Day, Year, Amount) | Already 4NF (trick question: nothing to do) |
| 3 | BankAccount(Account#, OwnerSSN, OwnerName, Balance) | 2NF because the key is single, not 3NF (Account# → OwnerSSN → OwnerName). Split off Customer. |
| 4 | School(ClassCode, ClassName, Credits, Student(StudentID, Grade, StudentName, MajorCode, MajorName)) | Unnormalized. Ends as Class / Student / Major / Grade. |
| 5 | Supplies(PartNumber, Description, SupplierName, SupplierAddress, Price) | Not 2NF, two partial dependencies. Ends as Supplier / Part / Part_Price. |
| 6 | EmployeeWork(EmployeeName, ProjectName, Task, Office, Floor, Phone) | 2NF, then 3NF (Office → Floor, Phone), then **4NF**: tasks are independent of projects, so split into EmployeeTask + EmployeeProject. |
| 7 | Project + employee data shown as **tables with sample rows** (project code, employee no., name, dept no., dept name, hourly rate) | 1NF, then 2NF (Project / Assignment(code, emp, rate) / Employee), then 3NF (split off Department). **A normalization question can arrive as a data table, not a schema line.** |
| 8 | DogTraining(DogID, DogName, OwnerName, ClassID, TrainerID, TrainerName) | Not 2NF. Then 3NF, but **not BCNF** because TrainerID → ClassID and TrainerID is prime but not a superkey. Split into DogTraining(DogID, TrainerID) + TrainerClass(TrainerID, ClassID). **His BCNF trap.** |

The deck also has the Flight example (book 6.2E) and a 4NF example R1(course, instructor, textbook), which splits into (course, textbook) and (course, instructor).

## 3. Things he stressed out loud (Classroom Connect, Oct 21)
- **The four relational constraints, by name and definition:** domain (atomic, single value), key (every relation has a key), entity integrity (PK not NULL), referential integrity (FK has the PK's domain and either matches a PK value or is NULL). Very likely a short-answer question.
- **Why the FK goes on the N side:** putting PONR in SUPPLIER would break the **domain constraint**, because one supplier has many POs. Use that exact reason.
- **M:N becomes a new relation** whose PK combines both FKs. Notation: PK underlined, FK in italics.
- **Anomalies from the unnormalized SUPPLIES table:** update (address repeated), insert (a new supplier with no products can't go in, because the PK parts can't be NULL), delete (removing a supplier loses product data). Know all three with that example.
- **Functional dependency, prime vs non-prime, full vs partial.** Examples: SSN → ENAME; PNUMBER → {PNAME, PLOCATION}; {SSN, PNUMBER} → HOURS.
- **A student asked "how do you tell which cardinalities a relational model represents?"** The answer was pushed to office hours. A question about this exact gap is likely: for each relationship, say which of the four cardinalities survive the mapping. Our `16-past-exam-practice.md` P1(b) drills it.
- **Informal design guidelines** (slide 19): meaningful relation names, don't mix attributes of several entity types in one relation, avoid excessive NULLs (move optional attributes like SUPTWITTER to their own relation).
- **FD exercise he left open** (slide 22): find the FDs and candidate keys in Car(RegNo, EngineNo, Model, Color) and Course(CourseID, InstructorID, RoomNo, TimeSlot). Car has two candidate keys, RegNo and EngineNo, which is the "alternative key" idea.
- **Midterm logistics he gave:** it opens after Wednesday, Oct 28, and you have a few days to complete it.

## 4. Oct 28 Classroom Connect + Office Hours (summaries posted Oct 29, Canvas files 44945662 and 44945663). These are the most recent and most direct signals.
- **Format:** about 8 structured questions, **no MCQs**, "not similar to the quizzes". Answers are **typed on screen**, and **no diagram drawing** is expected.
- **Question types he named:** an ER diagram with follow-up questions (interpretation); identify **super keys, candidate keys, primary keys and prime attributes** from scenarios plus assumptions; normalize an unnormalized relation; convert an ER/conceptual model to relational and **list the unsatisfied requirements**. "Very similar to the practice questions."
- **UML:** "very low priority, no major questions."
- **Keys come only from the stated assumptions.** Supplies with a *unique* supplier address has two CKs, {PartNumber, SupplierName} and {PartNumber, SupplierAddress}. Price is then the only non-prime, so it's 2NF and 3NF, but SupplierName -> SupplierAddress breaks BCNF. (The Additional Examples PDF's #5 says "one name and one address" instead, and gets a not-2NF answer. The wording flips it.)
- **Live examples:**
  - Employee(SSN, EName, DNR, DName, MgrSSN) is not 3NF.
  - Supplier(SupNr, SupName unique, ProdNr, Qty) has 2 CKs and is not BCNF.
  - Student hobbies x languages is not 4NF (10 x 7 = 70 rows).
  - Course/instructor/textbook is not 4NF.
- **Mapping:** no option satisfies everything. Avoid NULL-heavy tables, pick the option that satisfies the most, and document what isn't satisfied.
- **Notation:** underline = PK, italics = FK. Don't invent a mark for "prime but not PK".
- **Cheat sheet** may be typed or printed.
- Full text of the 8 Additional Normalization Examples is now in `19-drill-runbook.md` Block 2.
