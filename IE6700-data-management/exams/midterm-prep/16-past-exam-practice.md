# Past-exam practice: IE 6700 Fall 2021 final, the midterm-relevant half

Source: IE 6700 Fall 2021 final (Course Hero, unlocked by Alex 2026-10-28; raw text git-ignored in `../past-exams/`). Its instructions match our midterm's word for word (120 min, 2 A4 sheets both sides, no electronics, "clear, with good organization"), so treat its Problems 1 and 2 as the best preview we have. Problems 3 and 4 were SQL, Cypher and MongoDB (not on the midterm).

**Weights on that exam:** mapping 25 of 100, normalization 25 of 100 (6 + 6 + 13). Expect the same two skills to carry real weight on ours.

Questions are paraphrased. Keys are ours, checked against the book (Ch 6) and the book's own solutions for 6.2E to 6.5E.

---

## P1. Map an ER model to tables (25 points: 20 mapping + 5 "which cardinalities survive")

The diagram is the textbook's **review question 6.11** figure (course administration, PDF p368 to 369). Look-across reading:

- COURSE (cnb, cname). SESSION (location, date). TEACHER (tnb, tname). STUDENT (snb, sname).
- **organizes:** 1..1 next to COURSE, 0..N next to SESSION. Each session belongs to exactly one course, a course has zero or more sessions.
- **prerequisites:** recursive on COURSE, 0..N on both lines.
- **qualified:** COURSE 0..N, TEACHER 0..N. M:N.
- **teaches:** 1..N next to TEACHER, 0..N next to SESSION. Each session has at least one teacher, a teacher teaches zero or more sessions. M:N.
- **enrollment:** 0..N on both sides, with the attribute **result**. M:N.

**(a) Mapping.** PK underlined, FK in italics. The session key isn't readable in the scan, so we assume a session number and say so on the exam.

- COURSE(<u>cnb</u>, cname)
- TEACHER(<u>tnb</u>, tname)
- STUDENT(<u>snb</u>, sname)
- SESSION(<u>sessnb</u>, location, date, *cnb*)
  - cnb refers to cnb in COURSE, **NOT NULL** (each session has exactly one course)
- PREREQUISITE(<u>*cnb*, *prereq_cnb*</u>)
  - both refer to cnb in COURSE, NOT NULL
- QUALIFIED(<u>*cnb*, *tnb*</u>)
  - cnb refers to COURSE, tnb refers to TEACHER, both NOT NULL
- TEACHES(<u>*sessnb*, *tnb*</u>)
  - sessnb refers to SESSION, tnb refers to TEACHER, both NOT NULL
- ENROLLMENT(<u>*sessnb*, *snb*</u>, result)
  - sessnb refers to SESSION, snb refers to STUDENT, both NOT NULL

**(b) Which cardinalities survive.**

| Relationship | Survive | Lost |
|---|---|---|
| organizes (1:N) | 4 of 4 | none. The NOT NULL FK gives the 1..1, and the course side is 0..N anyway |
| prerequisites (M:N) | 4 of 4 | none, all minimums are 0 |
| qualified (M:N) | 4 of 4 | none |
| teaches (M:N) | 3 of 4 | **min 1 next to TEACHER**: a session with no teacher can be inserted |
| enrollment (M:N) | 4 of 4 | none |

**Also not enforceable, in ER or in tables:** a teacher may only teach sessions of courses they are qualified for. That's consistency across two relationship types (teaches and qualified).

**Book question 6.11** asks "which statement is NOT correct?" The answer is **(a)**. It claims all four cardinalities of teaches survive, but the min 1 is lost.

---

## P2. Normalization to 3NF

**Answer template (use it every time):** state the key, list the functional dependencies, name the violation (partial or transitive), decompose, then mark PK and FK in every result relation.

### P2a. StudentEnrollment(StudentID, StudentName, ProgramID, ProgramName, EnrollDate) (6 points)
Assumption: students and programs are M:N.
- Key: (StudentID, ProgramID). FDs: StudentID → StudentName. ProgramID → ProgramName. (StudentID, ProgramID) → EnrollDate.
- **Partial dependencies**, so it's not 2NF.
- STUDENT(<u>StudentID</u>, StudentName)
- PROGRAM(<u>ProgramID</u>, ProgramName)
- ENROLLMENT(<u>*StudentID*, *ProgramID*</u>, EnrollDate), both FKs NOT NULL
- All three are in 3NF.

### P2b. FacultyDirectory(FacultyID, FacultyName, DepartmentID, DepartmentName, DepartmentHeadID) (6 points)
Assumptions: a faculty member works in one department, a department has many faculty and one head. The exam text says "DepartmentID is a foreign key referring to FacultyID". That's a typo: it's **DepartmentHeadID** that refers to FacultyID. Say so in one line.
- Key: FacultyID. FDs: FacultyID → FacultyName, DepartmentID. DepartmentID → DepartmentName, DepartmentHeadID.
- **Transitive dependency** (FacultyID → DepartmentID → DepartmentName, DepartmentHeadID), so it's not 3NF.
- FACULTY(<u>FacultyID</u>, FacultyName, *DepartmentID*), DepartmentID refers to DEPARTMENT, NOT NULL
- DEPARTMENT(<u>DepartmentID</u>, DepartmentName, *DepartmentHeadID*), DepartmentHeadID refers to FacultyID in FACULTY, NOT NULL

### P2c. Unnormalized Order_Information(OrderID, OrderDate, Customer(CustomerID, CustomerName, CustomerAddress), Product(ProductID, ProductDescription, ProductFinish, ProductStandardPrice), OrderQuantity) (13 points)
Assumptions: a customer has many orders, an order has exactly one customer, orders and products are M:N.
- **1NF:** Product is a repeating group (many products per order), and Customer is composite. Flatten Customer and pull Product out.
  - ORDER(<u>OrderID</u>, OrderDate, CustomerID, CustomerName, CustomerAddress)
  - ORDER_LINE(<u>*OrderID*, ProductID</u>, ProductDescription, ProductFinish, ProductStandardPrice, OrderQuantity)
- **2NF:** in ORDER_LINE, ProductID → description, finish and price. That's a partial dependency on half the key.
  - PRODUCT(<u>ProductID</u>, ProductDescription, ProductFinish, ProductStandardPrice)
  - ORDER_LINE(<u>*OrderID*, *ProductID*</u>, OrderQuantity). Quantity depends on the whole key.
- **3NF:** in ORDER, OrderID → CustomerID → CustomerName, CustomerAddress. That's a transitive dependency.
  - CUSTOMER(<u>CustomerID</u>, CustomerName, CustomerAddress)
  - ORDER(<u>OrderID</u>, OrderDate, *CustomerID*), CustomerID refers to CUSTOMER, NOT NULL
- **Final, 4 relations:** CUSTOMER, ORDER, PRODUCT, ORDER_LINE. Show all three stages, because that's where the 13 points are.

---

## What the book's own solutions add (6.2E to 6.5E)
- "Semantics the EER model can't enforce": answer in **four labeled buckets**: temporal, consistency across multiple relationship types, integrity rules (domains, value ranges, formats), behavior (procedures). Give 1 to 2 examples each.
- Every FK line follows the pattern "X: foreign key refers to Y in relation Z: NULL not allowed, on delete/update cascade". Adding the delete/update action is cheap extra polish.
- 6.2E (Flight): the solution goes 1NF, then 2NF, then BCNF in two steps (pilot, then airplane), and ends at the same five relations as our key C2.
- 6.5E (driving school): its mapping and its "lost" list match our key E1 line for line, including that the overlapping, partial instructor specialization is "perfectly mapped".
