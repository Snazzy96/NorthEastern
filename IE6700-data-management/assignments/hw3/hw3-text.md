NOTE: I wrote every query in standard SQL that runs in MySQL 8. I also tested each one on small sample tables I made up for each schema, with edge cases like salary ties and a course that was never offered, to make sure the result was what the question actually asked for.

# Problem 1: Chapter 7 exercises (wine supplier database)

All three exercises use the book's supplier database:

R: SUPPLIER (__SUPNR__, SUPNAME, SUPADDRESS, SUPCITY, SUPSTATUS)
R: PRODUCT (__PRODNR__, PRODNAME, PRODTYPE, AVAILABLE_QUANTITY)
R: SUPPLIES (__*SUPNR*__, __*PRODNR*__, PURCHASE_PRICE, DELIV_PERIOD)
R: PURCHASE_ORDER (__PONR__, PODATE, *SUPNR*)
R: PO_LINE (__*PONR*__, __*PRODNR*__, QUANTITY)

## 7.3E

> Write an SQL query that retrieves all pairs of suppliers who supply the same product, along with their product purchase price if applicable.

```sql 7.3E
SELECT S1.PRODNR,
       S1.SUPNR AS SUPNR_1, S1.PURCHASE_PRICE AS PRICE_1,
       S2.SUPNR AS SUPNR_2, S2.PURCHASE_PRICE AS PRICE_2
FROM SUPPLIES S1, SUPPLIES S2
WHERE S1.PRODNR = S2.PRODNR
  AND S1.SUPNR < S2.SUPNR;
```

I join SUPPLIES with itself on PRODNR, so every row pairs up two suppliers of the same product. The `S1.SUPNR < S2.SUPNR` condition is the same trick as the book's Q29, it drops a supplier paired with itself and keeps each pair once instead of twice. A supplier with no known price is still in SUPPLIES, so the pair still shows up with a NULL price, which is how I read "if applicable."

## 7.9E

> Write an SQL query using EXISTS to retrieve the supplier numbers and names of all suppliers that do not have any outstanding orders.

```sql 7.9E
SELECT R.SUPNR, R.SUPNAME
FROM SUPPLIER R
WHERE NOT EXISTS
      (SELECT *
       FROM PURCHASE_ORDER PO
       WHERE PO.SUPNR = R.SUPNR);
```

Every row in PURCHASE_ORDER is an outstanding order, so a supplier with no outstanding orders is one whose SUPNR never shows up there. The subquery is correlated on `R.SUPNR`, so it runs once per supplier, and NOT EXISTS is only TRUE when it comes back empty.

## 7.16E

> Write a correlated SQL query to retrieve the three lowest product numbers.

```sql 7.16E
SELECT P1.PRODNR
FROM PRODUCT P1
WHERE 3 >
      (SELECT COUNT(*)
       FROM PRODUCT P2
       WHERE P2.PRODNR < P1.PRODNR);
```

This is the book's Q41 flipped around. For each product the subquery counts how many product numbers are smaller than it, the lowest has 0 below it, the second lowest has 1 and the third lowest has 2, so keeping the ones where the count is under 3 gives exactly the three lowest. PRODNR is the primary key, so there can't be ties and the result is always three rows (as long as there are at least three products).

# Problem 2: University database

## 2.1 (a)

> Find the titles of courses in the Comp. Sci. department that have 3 credits.

```sql 2.1a
SELECT title
FROM course
WHERE dept_name = 'Comp. Sci.'
  AND credits = 3;
```

Everything I need is in course, so it's just two filters on one table. The department name has to match the stored value exactly, 'Comp. Sci.' with both periods and the space.

## 2.1 (b)

> Find the IDs of all students who were taught by an instructor named Einstein, with no duplicates in the result.

```sql 2.1b
SELECT DISTINCT tk.ID
FROM instructor i, teaches te, takes tk
WHERE i.ID = te.ID
  AND te.course_id = tk.course_id
  AND te.sec_id = tk.sec_id
  AND te.semester = tk.semester
  AND te.year = tk.year
  AND i.name = 'Einstein';
```

A section is identified by course_id, sec_id, semester and year together, so I match teaches to takes on all four. Matching on course_id alone would also pull in students who took the same course from a different instructor in another term. DISTINCT is there because a student who had Einstein for two sections would otherwise show up twice.

## 2.1 (c)

> Find all instructors earning the highest salary (there may be more than one with the same salary).

```sql 2.1c
SELECT ID, name, dept_name, salary
FROM instructor
WHERE salary = (SELECT MAX(salary)
                FROM instructor);
```

The subquery finds the top salary once, then the outer query returns every instructor who earns exactly that, so if two people are tied they both come back. Sorting by salary and taking the first row would quietly drop anyone tied for first.

## 2.1 (d)

> Find the maximum enrollment, across all sections, in Autumn 2009.

```sql 2.1d
SELECT MAX(enrollment) AS max_enrollment
FROM (SELECT course_id, sec_id, COUNT(ID) AS enrollment
      FROM takes
      WHERE semester = 'Autumn' AND year = 2009
      GROUP BY course_id, sec_id) AS sec_enrollment;
```

A section's enrollment is the number of takes rows for it, so the inner query counts students per section in Autumn 2009 and the outer query takes the biggest count. Semester and year are already fixed by the WHERE, so grouping by course_id and sec_id is enough to keep the sections apart. MySQL requires an alias on a subquery in FROM, which is why it's named sec_enrollment.

## 2.1 (e)

> Find the sections that had the maximum enrollment in Autumn 2009.

```sql 2.1e
SELECT course_id, sec_id, semester, year, COUNT(ID) AS enrollment
FROM takes
WHERE semester = 'Autumn' AND year = 2009
GROUP BY course_id, sec_id, semester, year
HAVING COUNT(ID) = (SELECT MAX(enrollment)
                    FROM (SELECT COUNT(ID) AS enrollment
                          FROM takes
                          WHERE semester = 'Autumn' AND year = 2009
                          GROUP BY course_id, sec_id) AS sec_enrollment);
```

I reused the 2.1 (d) query as the subquery in HAVING, so a section is kept when its count equals the max. If two sections tie for the top enrollment they both come back. I listed all four key columns so each row names one specific section.

## 2.2 (a)

> Given a relation grade_points (grade, points) that converts letter grades to numbers, where grade points for a section = course credits times the points for the grade, find the total grade points earned by the student with ID 12345 across all courses taken.

```sql 2.2a
SELECT SUM(c.credits * gp.points) AS total_grade_points
FROM takes t, course c, grade_points gp
WHERE t.course_id = c.course_id
  AND t.grade = gp.grade
  AND t.ID = '12345';
```

takes has the grade but not the credits, so I join course for the credits and grade_points to turn the letter into points. Each row is one course for this student, credits times points is that course's grade points, and SUM adds them up. ID is a varchar in the university schema, so 12345 goes in quotes.

## 2.2 (b)

> Find the grade-point average (GPA) for the same student, that is, total grade points divided by the total credits for the associated courses.

```sql 2.2b
SELECT SUM(c.credits * gp.points) / SUM(c.credits) AS GPA
FROM takes t, course c, grade_points gp
WHERE t.course_id = c.course_id
  AND t.grade = gp.grade
  AND t.ID = '12345';
```

It's the same join as 2.2 (a), the only change is dividing by the total credits. Both sums run over the same rows, so the credits on the bottom are exactly the credits of the courses that earned the points on top.

## 2.2 (c)

> Find the ID and the grade-point average of every student.

```sql 2.2c
SELECT t.ID, SUM(c.credits * gp.points) / SUM(c.credits) AS GPA
FROM takes t, course c, grade_points gp
WHERE t.course_id = c.course_id
  AND t.grade = gp.grade
GROUP BY t.ID
UNION
SELECT s.ID, NULL
FROM student s
WHERE NOT EXISTS (SELECT *
                  FROM takes t
                  WHERE t.ID = s.ID);
```

Dropping the ID filter and grouping by `t.ID` gives one GPA per student. The join only finds students who've taken at least one course though, so I added the UNION part to bring in the students with no courses, with a NULL GPA since they don't have one yet. That way "every student" really is every row in student.

## 2.3 (a)

> Increase the salary of each instructor in the Comp. Sci. department by 10%.

```sql 2.3a
UPDATE instructor
SET salary = salary * 1.10
WHERE dept_name = 'Comp. Sci.';
```

Multiplying by 1.10 keeps each person's current salary and adds 10% on top in one step. The WHERE limits it to Comp. Sci., without it every instructor in the school would get the raise.

## 2.3 (b)

> Delete all courses that have never been offered (that is, do not occur in the section relation).

```sql 2.3b
DELETE FROM course
WHERE course_id NOT IN (SELECT course_id
                        FROM section);
```

A course has been offered if at least one section row has its course_id, so I delete the ones that never show up there. NOT IN is safe here because course_id is part of section's primary key and can't be NULL (one NULL in that list would make NOT IN match nothing at all).

## 2.3 (c)

> Insert every student whose tot_cred attribute is greater than 100 as an instructor in the same department, with a salary of $10,000.

```sql 2.3c
INSERT INTO instructor (ID, name, dept_name, salary)
SELECT ID, name, dept_name, 10000
FROM student
WHERE tot_cred > 100;
```

INSERT with a SELECT adds one instructor row for every student the SELECT returns, so I don't need a separate VALUES line per person. The student's ID, name and dept_name carry over as is and the salary is the constant 10000 for all of them. It's strictly greater than 100, so a student with exactly 100 credits isn't added.

# Problem 3: Bank database

## 3 (a)

> Find all customers of the bank who have an account but not a loan (use EXCEPT).

```sql 3a
SELECT customer_name
FROM depositor
EXCEPT
SELECT customer_name
FROM borrower;
```

Having an account means showing up in depositor and having a loan means showing up in borrower, so EXCEPT takes the account holders and removes anyone who's also a borrower. EXCEPT works on sets, so a customer with several accounts is only listed once. (MySQL supports EXCEPT starting with version 8.0.31.)

## 3 (b)

> Find the names of all customers who live on the same street and in the same city as "Smith".

```sql 3b
SELECT c.customer_name
FROM customer c, customer s
WHERE s.customer_name = 'Smith'
  AND c.customer_street = s.customer_street
  AND c.customer_city = s.customer_city;
```

I join customer with itself, s is Smith's row and c is every customer, and I match on both street and city because the same street name can show up in two different cities. Smith shows up in the result too, since Smith lives at Smith's own address. Adding AND c.customer_name <> 'Smith' would leave Smith out if the question only wants the neighbors.

# Problem 4: Employee database

## 4.1 (a)

> Find the names, street addresses, and cities of residence of all employees who work for First Bank Corporation and earn more than $10,000.

```sql 4.1a
SELECT e.employee_name, e.street, e.city
FROM employee e, works w
WHERE e.employee_name = w.employee_name
  AND w.company_name = 'First Bank Corporation'
  AND w.salary > 10000;
```

The address is in employee and the company and salary are in works, so I join the two on employee_name and filter on the works columns. "More than $10,000" is strictly greater, so someone making exactly 10000 is left out.

## 4.1 (b)

> Find all employees in the database who earn more than each employee of Small Bank Corporation.

```sql 4.1b
SELECT employee_name
FROM works
WHERE salary > ALL (SELECT salary
                    FROM works
                    WHERE company_name = 'Small Bank Corporation');
```

`> ALL` means the salary has to beat every salary in the subquery list, which is the same as beating Small Bank's highest salary. Small Bank's own employees drop out on their own since nobody earns more than themselves, and someone tied with Small Bank's top earner doesn't count either.

## 4.1 (c)

> Assume companies may be located in several cities. Find all companies located in every city in which Small Bank Corporation is located.

The figure has company_name as the primary key of company, which would only allow one city per company, so for this part I'm assuming company holds one row per company and city pair.

```sql 4.1c
SELECT DISTINCT S.company_name
FROM company S
WHERE NOT EXISTS
      (SELECT city
       FROM company
       WHERE company_name = 'Small Bank Corporation'
       EXCEPT
       SELECT city
       FROM company T
       WHERE T.company_name = S.company_name);
```

For each company S, the subquery takes Small Bank's cities and removes the cities S is in. If nothing is left over, S is in every one of Small Bank's cities and NOT EXISTS is TRUE. DISTINCT is there because a company now has one row per city. Small Bank itself comes back too, since it's always located in all of its own cities.

## 4.1 (d)

> Find the company that has the most employees.

```sql 4.1d
SELECT company_name
FROM works
GROUP BY company_name
HAVING COUNT(employee_name) = (SELECT MAX(num_employees)
                               FROM (SELECT COUNT(employee_name) AS num_employees
                                     FROM works
                                     GROUP BY company_name) AS company_size);
```

Same pattern as 2.1 (e), I count employees per company and keep the companies whose count equals the biggest one. employee_name is the key of works, so each person works for one company and nobody gets counted twice. If two companies tie for the most employees they both come back.

## 4.1 (e)

> Find those companies whose employees earn a higher salary, on average, than the average salary at First Bank Corporation.

```sql 4.1e
SELECT company_name
FROM works
GROUP BY company_name
HAVING AVG(salary) > (SELECT AVG(salary)
                      FROM works
                      WHERE company_name = 'First Bank Corporation');
```

The subquery gets First Bank's average salary once, then HAVING compares each company's own average against it. It has to be HAVING and not WHERE because each company's AVG(salary) only exists after the rows are grouped. First Bank drops out on its own since its average isn't higher than itself.

## 4.2 (a)

> Modify the database so that Jones now lives in Newtown.

```sql 4.2a
UPDATE employee
SET city = 'Newtown'
WHERE employee_name = 'Jones';
```

Where someone lives is stored in employee, so that's the table to change. employee_name is the primary key, so the WHERE only touches Jones's row.

## 4.2 (b)

> Give all managers of First Bank Corporation a 10 percent raise unless the salary becomes greater than $100,000, in which case give only a 3 percent raise (use CASE).

```sql 4.2b
UPDATE works
SET salary = CASE
                 WHEN salary * 1.10 > 100000 THEN salary * 1.03
                 ELSE salary * 1.10
             END
WHERE company_name = 'First Bank Corporation'
  AND employee_name IN (SELECT manager_name
                        FROM manages);
```

A manager is anyone listed as a manager_name in manages, and the company filter keeps it to the ones who work for First Bank, so only those salaries change. The CASE checks the salary after the 10% raise, because the question says to switch to 3% when the salary would become more than $100,000, not when it already is. Doing it in one UPDATE with CASE also means every manager is judged on their original salary, instead of two separate updates where the first one changes salaries before the second one checks them.

# Reference

REF: Lemahieu, W., vanden Broucke, S., & Baesens, B. (2018). *Principles of database management: The practical guide to storing, managing and analyzing big and small data*. Cambridge University Press. https://doi.org/10.1017/9781316888773
REF: Silberschatz, A., Korth, H. F., & Sudarshan, S. (2011). *Database system concepts* (6th ed.). McGraw-Hill.
