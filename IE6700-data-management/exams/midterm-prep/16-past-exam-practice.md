# Past-exam practice: IE 6700 Fall 2021 and Summer 2 2021 finals, the midterm-relevant halves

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

# Summer 2 2021 final, the midterm-relevant half (P1 to P3, 55 of 100 points)

Source: IE 6700 Summer 2 2021 final (Course Hero, unlocked by Alex 2026-10-30; raw text and a description of the diagrams are git-ignored in `../past-exams/`). It has the same instructions block as Fall 2021. **The file has questions only, no solutions**, so the keys below are ours, built from the book.

**Biggest signal:** the Order_Information normalization question (S3b) appears on **both** 2021 finals almost word for word. Treat "unnormalized order with a customer group and a product group" as a near-certain question type.

## S1. Ternary to binaries with a weak entity (15 points)
Given: ternary BOOKING (attribute **price**) between TOURIST (TNR), HOTEL (HNR) and TRAVEL AGENCY (ANR), with 0..N on all three lines. The question spells out what the 0..Ns mean (fix two, count the third), for example "a tourist can use a particular travel agency to book 0 to N hotels."

**Key:**
- Turn BOOKING into a **weak entity type** (double rectangle) that keeps the attribute **price**.
- Connect it with **three binary identifying relationships** (double diamonds): TOURIST–BOOKING, HOTEL–BOOKING, AGENCY–BOOKING.
- Cardinalities, using the look-across reading:
  - Next to each owner: **1..1**. Each booking has exactly one tourist, one hotel and one agency.
  - Next to BOOKING on each line: **0..N**. A tourist, hotel or agency can have zero or more bookings.
- Key of BOOKING = TNR + HNR + ANR, all borrowed from the owners (dashed underline). It has no partial key of its own. Say this out loud on the exam: "one booking per tourist, hotel and agency combination, the same as the ternary."
- Why nothing is lost: the weak entity's key is the full triple, so every combination the ternary allowed is still allowed. The 0..N on the owner sides keeps the original "0 to N" freedom.
- **The trap answer:** three plain binaries (TOURIST–HOTEL, TOURIST–AGENCY, HOTEL–AGENCY) do lose meaning. You can't tell which agency booked which hotel for which tourist, and price has nowhere to live. If they ask "why not just three binaries", that's the answer.

## S2. HR UML: count, identify, map (20 points)
The diagram is **book Figure 3.40** exactly. The book itself says "six classes including two association classes (Manages and Works_On)".

What the diagram shows:

| Association | Multiplicities |
|---|---|
| Works In | EMPLOYEE 1..* to 1 DEPARTMENT |
| Manages (association class, StartDate) | EMPLOYEE 1 to 0..1 DEPARTMENT |
| Works_On (association class, Hours) | EMPLOYEE * to * PROJECT, unidirectional |
| In Charge Of | DEPARTMENT 1 to * PROJECT, unidirectional |
| Shared aggregation | DEPARTMENT to LOCATION 1..* |
| Shared aggregation | PROJECT to LOCATION 1..1 |
| Unary supervision on EMPLOYEE | supervisor *, supervisee 0..1 |

- **Classes [1]:** **6.** EMPLOYEE, DEPARTMENT, PROJECT, LOCATION, plus association classes Manages and Works_On. Write "6 (4 + 2 association classes)" so you're safe either way.
- **Association classes [2]:** Manages (StartDate) and Works_On (Hours).
- **Qualified associations [2]:** **none.** There's no qualifier box on any class.
- **Mapping [15].** PK underlined, FK in italics.
  - DEPARTMENT(<u>DNR</u>, Dname, *MgrSSN*, MgrStartDate)
    - MgrSSN refers to SSN in EMPLOYEE, **NOT NULL** because each department has exactly 1 manager.
    - Add **UNIQUE** on MgrSSN to keep "an employee manages 0..1 department".
    - The association class attribute StartDate rides along in the same table.
  - EMPLOYEE(<u>SSN</u>, Ename, Street, City, ..., *DNR*, *SupervisorSSN*)
    - Address_Domain is composite, so flatten it into its parts.
    - DNR refers to DEPARTMENT, **NOT NULL** (Works In: exactly 1 department).
    - SupervisorSSN refers to SSN in EMPLOYEE, **NULL ALLOWED** (0..1 supervisor).
  - PROJECT(<u>PNR</u>, Pname, *DNR*, *Lname*)
    - DNR refers to DEPARTMENT, NOT NULL (In Charge Of: exactly 1 department).
    - Lname refers to LOCATION, NOT NULL (exactly 1 location).
  - WORKS_ON(<u>*SSN*, *PNR*</u>, Hours): M:N, so it gets its own relation. Both FKs are NOT NULL because they're part of the PK.
  - LOCATION(<u>Lname</u>)
  - DEPT_LOCATION(<u>*DNR*, *Lname*</u>): M:N, so it gets its own relation. Both FKs are NOT NULL.
- **Loss of semantics** (list them, this is where people drop points):
  - Department has **at least 1 employee** (the min 1 in Works In 1..*) is lost.
  - Department has **at least 1 location** (1..*) is lost.
  - **Methods** (get/set) and **access modifiers** (private -, public +) are lost, because the relational model has no behavior.
  - **Unidirectional navigation** is lost, because foreign keys work both ways.
  - **Shared aggregation** (a location survives deleting its department or project) is only partly kept. Use no ON DELETE CASCADE from the dept/project side, but the whole-part meaning itself is gone.
  - Other business rules aren't enforced: a manager should work in the department they manage, and an employee can't supervise themself (a CHECK could catch that one).
  - Practical note worth one line: EMPLOYEE.DNR and DEPARTMENT.MgrSSN are both NOT NULL and point at each other. Neither row can be inserted first unless one constraint is deferred.

## S3. Normalization to 3NF (20 points)

### S3a. Sales_Report(SalesPersonNumber, SalesPersonName, SalesArea, (CustomerNumber, CustomerName), Warehouse(WarehouseNumber, WarehouseLocation, SalesAmount)) (10 points)
This is the classic textbook sales report: one salesperson, then a list of customer lines, each with a warehouse and a sales amount. The grouping is ambiguous, so **write your assumptions first.** That's what earns the points here.

Assumptions:
- Each customer line has one warehouse and one sales amount.
- A customer is always served from one warehouse: CustomerNumber → WarehouseNumber.
- SalesAmount depends on the salesperson and customer together.

Steps:
- **1NF:** pull out the repeating customer group, carrying the original key.
  - SALESPERSON(<u>SalesPersonNumber</u>, SalesPersonName, SalesArea)
  - SALES(<u>*SalesPersonNumber*, CustomerNumber</u>, CustomerName, WarehouseNumber, WarehouseLocation, SalesAmount)
- **2NF:** CustomerNumber → CustomerName, WarehouseNumber, WarehouseLocation is a partial dependency.
  - CUSTOMER(<u>CustomerNumber</u>, CustomerName, WarehouseNumber, WarehouseLocation)
  - SALES(<u>*SalesPersonNumber*, *CustomerNumber*</u>, SalesAmount)
- **3NF:** CustomerNumber → WarehouseNumber → WarehouseLocation is a transitive dependency.
  - WAREHOUSE(<u>WarehouseNumber</u>, WarehouseLocation)
  - CUSTOMER(<u>CustomerNumber</u>, CustomerName, *WarehouseNumber*)
- **Final, 4 relations:** SALESPERSON, CUSTOMER, WAREHOUSE, SALES. All FKs NOT NULL.

**If you assume a customer can be served by different warehouses,** WarehouseNumber moves into the SALES key instead: SALES(<u>*SalesPersonNumber*, *CustomerNumber*, *WarehouseNumber*</u>, SalesAmount), and CUSTOMER becomes just (CustomerNumber, CustomerName). Either answer scores if the assumption is written down.

### S3b. Order_Information (10 points)
Same as **P2c above**: four relations CUSTOMER, ORDER, PRODUCT, ORDER_LINE. Two small differences: the price is called ProductSalesPrice, and OrderQuantity sits inside the product group. Quantity still ends up in ORDER_LINE because it depends on order + product together.

---

## What the book's own solutions add (6.2E to 6.5E)
- "Semantics the EER model can't enforce": answer in **four labeled buckets**: temporal, consistency across multiple relationship types, integrity rules (domains, value ranges, formats), behavior (procedures). Give 1 to 2 examples each.
- Every FK line follows the pattern "X: foreign key refers to Y in relation Z: NULL not allowed, on delete/update cascade". Adding the delete/update action is cheap extra polish.
- 6.2E (Flight): the solution goes 1NF, then 2NF, then BCNF in two steps (pilot, then airplane), and ends at the same five relations as our key C2.
- 6.5E (driving school): its mapping and its "lost" list match our key E1 line for line, including that the overlapping, partial instructor specialization is "perfectly mapped".
