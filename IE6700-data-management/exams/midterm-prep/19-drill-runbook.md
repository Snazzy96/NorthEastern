# Drill runbook for Sat Oct 31 (the one file to load at session start)

> **Nov 1 restart: read `21-HANDOFF-READ-FIRST.md` BEFORE this file.** It holds the live session state (what's done, miss log, next step = mapping). This runbook is now the drill bank.

**Countdown:** the midterm locks Mon Nov 2, 1:59 pm KST. Alex is cramming all day Sat + Sun and taking it Mon 10-11 am KST (going in to work late). 120 min in one sitting; starting by 11:00 still leaves about a 1 h buffer.

## What the professor said on Oct 28 (overrides older guesses)
Source: his Classroom Connect and Office Hours summaries, posted Oct 29 (Canvas files 44945662 and 44945663).
- **About 8 structured questions. NO multiple choice.** He said it's "not similar to the quizzes".
- **Answers are typed on screen. No diagram drawing.**
- The questions will be "very similar to the practice questions", meaning Practice Set 1 and the normalization examples.
- What he expects:
  1. **Interpret an ER/EER diagram** and answer follow-up questions.
  2. **Identify super keys, candidate keys, the primary key and prime attributes** from a scenario plus assumptions.
  3. **Normalize an unnormalized relation** from its assumptions, all the way through BCNF and 4NF.
  4. **Convert an ER/conceptual model to a relational model and list the unsatisfied requirements.**
- **UML: "very low priority, no major questions."**
- Candidate keys must be **deduced from the stated assumptions**, never picked arbitrarily.
- Notation: underline = PK, italics = FK. Don't invent a mark for "prime but not in the PK".
- Mapping choice: no mapping satisfies everything. Pick the option that satisfies the most, avoid NULL-heavy tables, and **list what it can't enforce**.
- A cheat sheet may be typed or printed.

## Speed protocol (how tomorrow runs)
- **Alex answers typed, in exam style**, because the real exam is typed. Shorthand is fine:
  - `EMP(SSN PK, Name, DNR FK->DEPT NN)`, where NN = NOT NULL and N = NULL allowed.
  - `A,B -> C` for functional dependencies.
  - `CK: {A,B}, {A,C}` for candidate keys.
- **Claude grades from this file and the keys it points to.** All of them are loaded at session start, so there's no searching mid-drill. Each reply is ✅/❌ per checkpoint, the one fix, then the next prompt.
- Commands: `next`, `hint`, `key` (show the full answer), `skip`, `harder`, `why`.
- Figures: `exams/midterm-prep/drill/figs/` (open `drill/index.html` in a browser on the second screen). Claude names the file to look at.
- Session start, Claude reads: this file, `16-past-exam-practice.md`, `03-practice-set1-worked-key.md`, `assignments/hw2/hw2-text.md`, and `12-practice-set2-key.md` lines 1-140 and 212-480. No other reads.

## CRAM MODE (set 2026-10-30)
Alex has watched about 3 lecture videos, so he's starting close to zero.
- **Schedule:** all day Sat Oct 31, all day Sun Nov 1, then the exam **Mon Nov 2 morning KST** (it locks 1:59 pm, takes 120 min in one sitting, no re-entry).
- **Mode:** **buddy mode, teach then drill.** Each block opens with a 10-15 min mini-lesson built on the matching cheat-sheet section, then a worked example done together, then drills he does himself. Not Socratic, there's no time for it.
- **The cheat sheet is the strategy:** 4 sides are allowed (`14-cheat-sheet.docx`, typed or printed is OK). Teach him to *use* it during the exam, not to memorize it. At each block's end, check that the procedure he just used is on the sheet in a form he can follow cold.
- **Cheat sheet ledger:** log every cheat-sheet change Alex asks for (or that a miss reveals) in `20-cheat-sheet-ledger.md` as we go. Don't rebuild the docx mid-drill; apply all at once Sun night before printing.
- **Plain words:** no acronyms in teaching or prompts (Alex asked Oct 31). Say "functional dependency", "candidate key", etc.
- LockDown Browser + Tech Check: ✅ already done (Alex confirmed Oct 31, did it the week before). Don't ask again.

## Block plan
| Day | Block | Time | Items |
|---|---|---|---|
| Sat AM | 0 Setup | 10 min | LockDown Browser + Tech Check |
| Sat AM | 1 Keys | 1 h | Lesson: FD, superkey, candidate key, prime. Then K1 to K7. |
| Sat midday | 2 Normalization | 3 h | Lesson: his 6-step template. Walk through N1 and N3 together, then N4 to N9 solo, with N5a/N5b as a pair. |
| Sat PM | 4 Mapping | 2 h | Lesson: cheat-sheet C9 table + FK placement + NULL rules. M5 (HR) together, M1 solo. |
| Sun AM | 3 Read ER/EER | 1.5 h | Lesson: look-across cardinality, weak entity, specialization p/t d/o. Then E3, E1, E2. |
| Sun midday | 4 Mapping cont. | 1.5 h | M2 to M4 solo, with the "can't enforce" 4-bucket list |
| Sun PM | 2 Normalization cont. | 1 h | N10, N11, N12/N13 (4NF), N14 |
| Sun PM | 5 Theory | 30 min | T1 to T8 rapid fire |
| Sun PM | 6 Mini-mock | 1 h | One each from blocks 1 to 4, cold, timed, graded |
| Sun night | Print | 15 min | Print the cheat sheet double-sided. Last edits from the day's misses. |
| Mon AM | Warm-up | 20 min (about 9:30) | One K and one N drill, then LockDown check, exam start 10-11, hard latest 11:30 |

---

## Block 1: Keys (super / candidate / primary / prime)
Definitions to be able to say cold:
- A **superkey** is any attribute set that determines every attribute (no duplicate rows possible).
- A **candidate key** is a minimal superkey: drop any attribute and it stops being a superkey.
- The **primary key** is the candidate key you choose. The other candidate keys are **alternative keys**.
- A **prime** attribute is part of *any* candidate key. A **non-prime** attribute is part of none.

**K1. Car(RegNo, EngineNo, Model, Color).** Assume each car has a unique registration number and a unique engine number.
- FDs: RegNo -> EngineNo, Model, Color. EngineNo -> RegNo, Model, Color.
- CKs: {RegNo}, {EngineNo}. PK: RegNo. Alternative key: EngineNo.
- Prime: RegNo, EngineNo. Non-prime: Model, Color.
- Superkeys: any set that contains RegNo or EngineNo, for example {RegNo, Color} or {RegNo, EngineNo, Model}.
- Normal form: BCNF, because both determinants are keys.
- Trap: {RegNo, EngineNo} is a superkey but NOT a candidate key, because it isn't minimal.

**K2. CourseOffering(CourseID, InstructorID, RoomNo, TimeSlot).** Assume each course has one instructor, one room and one time slot. A room hosts one course per time slot. An instructor teaches one course per time slot.
- FDs: CourseID -> all. {RoomNo, TimeSlot} -> CourseID. {InstructorID, TimeSlot} -> CourseID.
- CKs: {CourseID}, {RoomNo, TimeSlot}, {InstructorID, TimeSlot}.
- Prime: all four attributes. Non-prime: none.
- Normal form: BCNF, because every determinant is a superkey.
- The point: change one assumption (say a course meets in several slots) and the keys change. Always quote the assumption you used.

**K3. Supplies(PartNumber, Description, SupplierName, SupplierAddress, Price), the "unique address" version.** The professor's deck says a supplier has a unique name **and a unique address**. A part has one description, and parts and suppliers are M:N.
- FDs: PartNumber -> Description. SupplierName -> SupplierAddress. SupplierAddress -> SupplierName. {PartNumber, SupplierName} -> Price.
- CKs: {PartNumber, SupplierName}, {PartNumber, SupplierAddress}.
- Prime: PartNumber, SupplierName, SupplierAddress. Non-prime: Description, Price.
- 1NF yes. 2NF: no, because PartNumber -> Description is a partial dependency. Split Part(PartNumber, Description). What's left, Supplies(PartNumber, SupplierName, SupplierAddress, Price), has only Price as non-prime, so it's 2NF and 3NF.
- BCNF: **no.** SupplierName -> SupplierAddress, and SupplierName is not a superkey. Split Supplier(SupplierName, SupplierAddress) and keep Supplies(PartNumber, SupplierName, Price).
- Office hours confirmed this exact reasoning on Oct 28.

**K4. SupplierProduct(SupNr, SupName, ProdNr, Quantity)** (his Oct 28 live example). Supplier names are unique.
- CKs: {SupNr, ProdNr}, {SupName, ProdNr}. The only non-prime attribute is Quantity.
- 2NF and 3NF: yes.
- BCNF: no, because SupNr -> SupName and SupNr is not a superkey.
- Fix: Supplier(SupNr, SupName) and SupplierProduct(SupNr FK, ProdNr, Quantity).

**K5. DogTraining keys** (his example #8). The FDs are {DogID, ClassID} -> TrainerID and TrainerID -> ClassID.
- CKs: {DogID, ClassID}, {DogID, TrainerID}. Prime: DogID, ClassID, TrainerID.

**K6. Superkey counting.** R(A, B, C, D) with candidate key A only. List the superkeys.
- Every set that contains A: A, AB, AC, AD, ABC, ABD, ACD, ABCD. That's 8, or 2^(n-1).

**K7. Employee(SSN, EName, DNR, DName, MgrSSN)** (his Oct 28 3NF example).
- CK: {SSN}, so it's 2NF automatically. Not 3NF: SSN -> DNR -> DName, MgrSSN is a transitive dependency.
- Fix: Employee(SSN, EName, DNR FK) and Department(DNR, DName, MgrSSN).

## Block 2: Normalization (always use his template: 1NF, 2NF, 3NF, BCNF, 4NF)
His wording: "Determine whether the relation is unnormalized, in 1NF, 2NF, 3NF, BCNF, or 4NF. If it is not in 4NF, convert it to a set of relations in 4NF."

**Grade every answer on 5 checkpoints:**
1. Assumptions turned into FDs.
2. All CKs and the non-prime attributes listed.
3. Each violation named with its FD ("X -> Y partial because...").
4. Decomposition with PKs and FKs.
5. A closing line: "these are in 4NF".

| # | Relation + assumptions (the prompt) | Key |
|---|---|---|
| N1 | TimeSheet(Date, Employee#, HoursWorked, EmpName). An employee has a unique # and one name. HoursWorked is per employee per date. | 1NF. CK {Date, Employee#}. Not 2NF: Employee# -> EmpName is partial. Split TimeSheet(Date, Employee#, HoursWorked) and Employee(Employee#, EmpName). Both 4NF. |
| N2 | City-Rainfall(Month, Day, Year, Amount). Amount is the precipitation for a date. | Already 4NF. Trick question: write "already 4NF" and say why: one non-prime attribute, fully dependent on the key. |
| N3 | BankAccount(Account#, OwnerSSN, OwnerName, Balance). An account has one owner, an owner can have many accounts, an owner has one name. | 2NF because the key is a single attribute. Not 3NF: Account# -> OwnerSSN -> OwnerName is transitive. Customer(OwnerSSN, OwnerName) and BankAccount(Account#, OwnerSSN FK, Balance). 4NF. |
| N4 | School(ClassCode, ClassName, Credits, Student(StudentID, Grade, StudentName, MajorCode, MajorName)). Students and classes are M:N, a student has one major and one name, a major has one name. | Unnormalized: multi-valued and composite. 1NF: Class(ClassCode, ClassName, Credits) and Student(StudentID, ClassCode, Grade, StudentName, MajorCode, MajorName). 2NF: StudentID -> name and major are partial, so Student(StudentID, StudentName, MajorCode, MajorName) and Grade(StudentID, ClassCode, Grade). 3NF: StudentID -> MajorCode -> MajorName, so Major(MajorCode, MajorName). Final: Class, Student(StudentID, StudentName, MajorCode FK), Major, Grade. 4NF. |
| N5a | Supplies(PartNumber, Description, SupplierName, SupplierAddress, Price). A supplier has **one** name and one address. | Additional Examples PDF version. CK {PartNumber, SupplierName}. Not 2NF: PartNumber -> Description and SupplierName -> SupplierAddress are both partial. Supplier(SupplierName, SupplierAddress), Part(PartNumber, Description), Part_Price(PartNumber, SupplierName, Price). 4NF. |
| N5b | Same relation, but the supplier has a **unique** name and a **unique** address. | See K3: it IS 2NF/3NF after splitting Part, and fails BCNF. **The word "unique" flips the answer.** Read assumptions word by word. |
| N6 | EmployeeWork(EmployeeName, ProjectName, Task, Office, Floor, Phone). Employees and projects are M:N. Tasks are independent of projects, employees and tasks are M:N. An employee has one office, an office has one floor and one phone. | Not 2NF: EmployeeName -> Office, Floor, Phone. Employee(EmployeeName, Office, Floor, Phone) plus EmployeeWork(EmployeeName, ProjectName, Task). 3NF: Office -> Floor, Phone, so Office(Office, Floor, Phone) and Employee(EmployeeName, Office FK). BCNF ok. **Not 4NF:** EmployeeName ->> Task, independent of project. Split EmployeeTask(EmployeeName, Task) and EmployeeProject(EmployeeName, ProjectName). |
| N7 | **Data table** (below). An employee works on many projects, a project has many employees, an employee is in one department, the hourly rate is per employee per project. | Project(ProjectCode, ProjectName, ProjectManager, ProjectBudget), Assignment(ProjectCode FK, EmployeeNo FK, HourlyRate), Employee(EmployeeNo, EmployeeName, DeptNo FK), Department(DeptNo, DeptName). Name the 2NF step (project and employee attributes are partial on {ProjectCode, EmployeeNo}) and the 3NF step (EmployeeNo -> DeptNo -> DeptName). |
| N8 | DogTraining(DogID, DogName, OwnerName, ClassID, TrainerID, TrainerName). A dog attends many classes. In a given class a dog always has the same trainer. A trainer works in one class, and a class can have several trainers. A dog has one name and one owner. | Not 2NF: DogID -> DogName, OwnerName and TrainerID -> TrainerName. Dog(DogID, DogName, OwnerName), Trainer(TrainerID, TrainerName), DogTraining(DogID, ClassID, TrainerID). 3NF yes. **Not BCNF:** TrainerID -> ClassID, where TrainerID is prime but not a superkey. Final: DogTraining(DogID, TrainerID) and TrainerClass(TrainerID, ClassID). 4NF. |
| N9 | Flight (his Example 1 = book 6.2E). Assumptions: unique flight number, passenger name and pilot name. One airline per flight. Flights and passengers M:N. One pilot per flight. One airplane per flight. Flight(Flightnumber, Flighttime, airline(airlinename), passenger(passengername, gender, date of birth), pilot(pilotname, gender, date of birth), departure_city, arrival_city, airplane(planeID, type, seats)) | 1NF: flatten, CK {Flightnumber, passengername}. 2NF: Flight(Flightnumber, Flighttime, airlinename, pilotname, departure_city, arrival_city, planeID, type, seats), Pilot(pilotname, gender, dob), Passenger(passengername, gender, dob), Flight_Passenger(Flightnumber, passengername). 3NF: planeID -> type, seats, so Airplane(planeID, type, seats). The full key is in `12-practice-set2-key.md` C2. |
| N10 | Order_Information (on both 2021 finals) | `16` P2c: CUSTOMER, ORDER, PRODUCT, ORDER_LINE. |
| N11 | Sales_Report (Summer 2021 final) | `16` S3a. Assumptions first. |
| N12 | Student(StudentID, Hobby, Language). Hobbies and languages are independent. | Keys and BCNF are fine, because all attributes are prime. **Not 4NF:** StudentID ->> Hobby and StudentID ->> Language. Split StudentHobby and StudentLanguage. Why it matters: 10 hobbies x 7 languages = 70 rows. |
| N13 | CourseMaterial(Course, Instructor, Textbook). The textbooks are fixed per course regardless of instructor. | Not 4NF. Split (Course, Instructor) and (Course, Textbook). |
| N14 | `12-practice-set2-key.md` C1 Pedal Pushers and C3 (find the BCNF violation) | Keys at L212 and L311. |

**N7 data table (type it out for him):**

| Project Code | Project Name | Project Manager | Project Budget | Employee No. | Employee Name | Dept No. | Dept Name | Hourly Rate |
|---|---|---|---|---|---|---|---|---|
| PC010 | Reservation System | Mr. Ajay | 120500 | S100 | Mohan | D03 | Database | 21.00 |
| PC010 | Reservation System | Mr. Ajay | 120500 | S101 | Vipul | D02 | Testing | 16.50 |
| PC010 | Reservation System | Mr. Ajay | 120500 | S102 | Riyaz | D01 | IT | 22.00 |
| PC011 | HR System | Mrs. Charu | 500500 | S103 | Pavan | D03 | Database | 18.50 |
| PC011 | HR System | Mrs. Charu | 500500 | S104 | Jitendra | D02 | Testing | 17.00 |
| PC011 | HR System | Mrs. Charu | 500500 | S315 | Pooja | D01 | IT | 23.50 |
| PC012 | Attendance System | Mr. Rajesh | 710700 | S137 | Rahul | D03 | Database | 21.50 |
| PC012 | Attendance System | Mr. Rajesh | 710700 | S218 | Avneesh | D02 | Testing | 15.50 |
| PC012 | Attendance System | Mr. Rajesh | 710700 | S109 | Vikas | D01 | IT | 20.50 |

## Block 3: Read an ER/EER diagram (typed answers)
Every answer is a full sentence using the look-across rule: the number next to X = how many X the other side has. Example: "each session is organized by exactly one course".

| # | Figure | Ask | Key |
|---|---|---|---|
| E1 | his Practice Set 1, Part A | A1(a) the COVERS cardinalities, A1(b) is PERMIT weak, A2 attribute types | `03` L42-85 |
| E2 | his Practice Set 1, Part D | D1 Valley Vines and D2 Coast Minor Hockey: find the mismatches with the story | `03` L241-291 |
| E3 | `figs/rq6.11-course-admin-ER.jpeg` | Read each relationship aloud in sentences. Which are M:N? Which entity is existence-dependent? | `16` P1 |
| E4 | `figs/fig3.30-HR-EER.jpeg` | What do the specialization and the aggregation (ALLOCATION) mean? What is partial specialization? | `14-cheat-sheet.md` L101-103 |
| E5 | `figs/ex6.3E-electricity.jpeg` | Read PRODUCER-RESELLER "Sells", the CUSTOMER specialization (p, d) and the POWER PLANT specialization | `hw2-text.md` L83-150 |
| E6 | `figs/ex6.4E-airline.jpeg` | Read the PILOT (1..3) assignment, EMPLOYEE p/d, Is_valid_for | `hw2-text.md` L151-220 |

## Block 4: Map to relational + list unsatisfied requirements
Grade on these checkpoints:
- PK underlined, FK in italics.
- NOT NULL or NULL ALLOWED on every FK.
- M:N becomes its own relation.
- The specialization option is named, and the choice is justified.
- The "can't enforce" list uses the 4 buckets: temporal, consistency across relationships, domain/integrity rules, behavior. Also list min-1 losses and the total/disjoint losses.

| # | Figure | Key |
|---|---|---|
| M1 | `figs/rq6.11-course-admin-ER.jpeg` | `16` P1, including which cardinalities survive |
| M2 | `figs/ex6.3E-electricity.jpeg` | `hw2-text.md` L106-150 (his graded HW2) |
| M3 | `figs/ex6.4E-airline.jpeg` | `hw2-text.md` L177-220 |
| M4 | `figs/ex6.5E-driving-school.jpeg` | `12-practice-set2-key.md` E1, L409-479 |
| M5 | `figs/fig3.21-HR-ER.jpeg` | `14-cheat-sheet.md` C7 |
| M6 (stretch) | `figs/fig3.44-Sober-EER.jpeg` | `14-cheat-sheet.md` C8 |

## Block 5: Short theory (typed, 2 to 4 lines each)
- **T1. The four relational constraints:**
  - domain (atomic, single value)
  - key (every relation has one)
  - entity integrity (PK not NULL)
  - referential integrity (an FK matches an existing PK value, or is NULL)
- **T2. The three anomalies, with the Supplies example:**
  - update: the address is repeated
  - insert: a supplier with no product can't go in, because a PK part would be NULL
  - delete: removing the last product loses the supplier
- **T3.** Why the FK goes on the N side: on the 1 side it would need several values, which breaks the **domain** constraint.
- **T4.** Trivial vs non-trivial FD: trivial means Y is a subset of X.
  - BCNF rule: every non-trivial X -> Y has X as a superkey.
- **T5.** Multi-valued dependency X ->> Y: X determines a *set* of Y values, independent of the other attributes. This is the test for 4NF.
- **T6.** Partial vs transitive dependency, and which normal form each one breaks:
  - partial (a non-prime attribute depends on part of a key) breaks 2NF
  - transitive (a non-prime attribute depends on another non-prime) breaks 3NF
- **T7.** Three-layer architecture and logical vs physical data independence. Key: `13-mock-exam-C-key.md` L436.
- **T8.** Why no mapping satisfies everything. Name 3 typical losses:
  - min 1 on the N side
  - total/disjoint specialization
  - a cardinality on an M:N relation that is greater than 1

## Dropped or low priority (per Oct 28)
- UML (Summer 2021 P2, the Sober UML): skim only, don't drill.
- Book multiple-choice review questions: concept refresh only, since the exam has no MC.
- Ternary to weak entity (Summer 2021 P1): be able to *describe* it in text. One drill at most.
