NOTE: I ran everything on my own MySQL 8.4 install, using the classicmodels script from Canvas. The instructions list two problems as "Problem 2," so I labeled them 2A (the view) and 2B (the recursive query) to keep them in the same order. Every output below is copied straight from MySQL.

# Problem 1: Chapter 9, Exercise 9.10E

> Write a recursive SQL query to list all prerequisite courses for the course "Principles of Database Management".

R: COURSE (__coursenr__, coursename, *profnr*)
R: PROFESSOR (__profnr__, profname)
R: PRE-REQUISITE (__*coursenr*__, __*pre-req-coursenr*__)

MySQL doesn't allow hyphens in a table or column name unless it's quoted, so I wrote PRE-REQUISITE as `PRE_REQUISITE` and pre-req-coursenr as `pre_req_coursenr`.

```sql 9.10E
WITH RECURSIVE prerequisites (coursenr) AS
(
  SELECT P.pre_req_coursenr
  FROM PRE_REQUISITE AS P, COURSE AS C
  WHERE P.coursenr = C.coursenr
    AND C.coursename = 'Principles of Database Management'
  UNION
  SELECT P.pre_req_coursenr
  FROM prerequisites AS R, PRE_REQUISITE AS P
  WHERE R.coursenr = P.coursenr
)
SELECT C.coursenr, C.coursename
FROM prerequisites AS R, COURSE AS C
WHERE R.coursenr = C.coursenr
ORDER BY C.coursenr;
```

This follows the same three parts as the book's SUBORDINATES example in Section 9.4. The anchor query finds the direct prerequisites of Principles of Database Management, joining to COURSE so I can look the course up by its name. The recursive query then takes every course already in the list and finds its prerequisites, so the second round picks up the prerequisites of the prerequisites, and it keeps going until a round adds nothing new. The last SELECT joins back to COURSE to show the names.

I used UNION instead of the book's UNION ALL on purpose. PRE-REQUISITE is an N:M relationship, so the same course can be a prerequisite along two different paths. With UNION ALL that course gets listed once for every path, and UNION removes the repeat.

The book doesn't give any rows for this schema, so I built a small test version. Principles of Database Management (300) needs Data Structures (200) and Introduction to Information Systems (210). Data Structures needs Introduction to Programming (100) and Discrete Mathematics (110), and 210 also needs 100, so 100 can be reached two ways. I also added Big Data Analytics (400), which has 300 as its prerequisite, and an unrelated course, to make sure neither one showed up.

```result
USE hw4_test;
WITH RECURSIVE prerequisites (coursenr) AS
( SELECT P.pre_req_coursenr FROM PRE_REQUISITE AS P, COURSE AS C
  WHERE P.coursenr = C.coursenr AND C.coursename = 'Principles of Database Management'
  UNION
  SELECT P.pre_req_coursenr FROM prerequisites AS R, PRE_REQUISITE AS P WHERE R.coursenr = P.coursenr )
SELECT C.coursenr, C.coursename FROM prerequisites AS R, COURSE AS C WHERE R.coursenr = C.coursenr ORDER BY C.coursenr;
```

All four prerequisites come back, Big Data Analytics and the unrelated course don't, and Introduction to Programming is only listed once. When I switched UNION to UNION ALL, it came back twice.

# Problem 2A: View of total shipped order value

```sql 2A view
CREATE VIEW customer_order_value AS
SELECT C.customerNumber, C.customerName,
       COALESCE(SUM(D.quantityOrdered * D.priceEach), 0) AS totalOrderValue
FROM customers C
LEFT OUTER JOIN orders O
       ON O.customerNumber = C.customerNumber
      AND O.status = 'Shipped'
LEFT OUTER JOIN orderdetails D
       ON D.orderNumber = O.orderNumber
GROUP BY C.customerNumber, C.customerName;
```

The dollar amount of an order isn't stored anywhere, so the view adds it up from orderdetails, quantity times price for each line. The question says the view should cover all customers, which is why I used LEFT OUTER JOINs and put the `status = 'Shipped'` check in the ON clause instead of a WHERE. A WHERE would drop every customer who has no shipped orders, but in the ON clause those customers stay in with nothing matched. SUM of nothing is NULL, so COALESCE turns it into 0. The view has all 122 customers, and 24 of them have 0 because they haven't had an order shipped.

```sql 2A top 5
SELECT customerNumber, customerName, totalOrderValue
FROM customer_order_value
ORDER BY totalOrderValue DESC
LIMIT 5;
```

```result
USE classicmodels;
SELECT customerNumber, customerName, totalOrderValue FROM customer_order_value ORDER BY totalOrderValue DESC LIMIT 5;
```

To double check the view, I also added up the shipped orders with a plain inner join and no view, and got the same five customers with the same totals.

# Problem 2B: Recursive query for all subordinates

```sql 2B
WITH RECURSIVE subordinates
  (employeeNumber, lastName, firstName, manager, level) AS
(
  SELECT employeeNumber, lastName, firstName, reportsTo, 1
  FROM employees
  WHERE employeeNumber = 1056
  UNION ALL
  SELECT E.employeeNumber, E.lastName, E.firstName, E.reportsTo, S.level + 1
  FROM subordinates AS S, employees AS E
  WHERE S.employeeNumber = E.reportsTo
)
SELECT * FROM subordinates
ORDER BY level, employeeNumber;
```

For the given employee I picked Mary Patterson, the VP of Sales, because she has people under her at two levels. I picked her by employeeNumber instead of by name like the book's Adams example, because there are three Pattersons in the table and a name isn't guaranteed to be unique. The anchor query returns Mary at level 1, the same way the book's version keeps Adams in the result. The recursive query joins each employee already in the list to anyone whose reportsTo matches them, adding 1 to the level each round. The manager column is reportsTo, the employee each person reports to.

UNION ALL is fine here, unlike 9.10E, because every employee has only one manager, so nobody can be reached two ways.

```result
USE classicmodels;
WITH RECURSIVE subordinates
  (employeeNumber, lastName, firstName, manager, level) AS
( SELECT employeeNumber, lastName, firstName, reportsTo, 1 FROM employees WHERE employeeNumber = 1056
  UNION ALL
  SELECT E.employeeNumber, E.lastName, E.firstName, E.reportsTo, S.level + 1 FROM subordinates AS S, employees AS E WHERE S.employeeNumber = E.reportsTo )
SELECT * FROM subordinates ORDER BY level, employeeNumber;
```

Mary has four direct reports at level 2, three sales managers and one sales rep, and 16 sales reps under them at level 3. The two employees who aren't under her are the President she reports to and the VP of Marketing.

# Problem 3: Top 5 products by total profit

```sql 3
SELECT D.productCode,
       SUM((D.priceEach - P.buyPrice) * D.quantityOrdered) AS totalProfit
FROM orderdetails D
JOIN products P ON P.productCode = D.productCode
GROUP BY D.productCode
ORDER BY totalProfit DESC
LIMIT 5;
```

The selling price is on each order line and the buying price is on the product, so I join orderdetails to products to get both on one row. Sell price minus buy price is the profit on one unit, and multiplying by quantityOrdered gives the profit for that order line. GROUP BY productCode adds the lines up per product, and ORDER BY with LIMIT 5 keeps the top five. The question doesn't say to only count shipped orders like Problem 2A does, so this counts every order line.

```result
USE classicmodels;
SELECT D.productCode, SUM((D.priceEach - P.buyPrice) * D.quantityOrdered) AS totalProfit FROM orderdetails D JOIN products P ON P.productCode = D.productCode GROUP BY D.productCode ORDER BY totalProfit DESC LIMIT 5;
```

# Problem 4: Stored procedures

All three are created in one script. MySQL normally ends a statement at the first semicolon, which would cut a procedure off partway through its body, so `DELIMITER //` switches the end marker to // while the procedures are created, and `DELIMITER ;` switches it back after.

```sql 4 create
DELIMITER //

CREATE PROCEDURE customers_details()
BEGIN
  SELECT * FROM customers;
END //

CREATE PROCEDURE In_process_order()
BEGIN
  SELECT DISTINCT C.customerNumber, C.customerName, C.phone
  FROM customers C
  JOIN orders O ON O.customerNumber = C.customerNumber
  WHERE O.status = 'In Process';
END //

CREATE PROCEDURE office_insert(IN p_officeCode VARCHAR(10),
                               IN p_city VARCHAR(50))
BEGIN
  INSERT INTO offices (officeCode, city, phone, addressLine1,
                       country, postalCode, territory)
  VALUES (p_officeCode, p_city, 'N/A', 'N/A', 'N/A', 'N/A', 'N/A');
END //

DELIMITER ;
```

## customers_details

```sql 4a call
CALL customers_details();
```

It returns the whole customers table, all 122 rows and 13 columns. Here are the first five rows and the first four columns, to fit the page:

```result
USE classicmodels;
SELECT customerNumber, customerName, contactLastName, contactFirstName FROM customers ORDER BY customerNumber LIMIT 5;
```

## In_process_order

```sql 4b call
CALL In_process_order();
```

The status is stored in orders, not customers, so the procedure joins the two. The data spells the status 'In Process' with a space, so matching 'In_process' the way the question writes it returns no rows. DISTINCT keeps a customer from being listed twice if they ever have more than one order in process. Right now each of these six customers has exactly one.

```result
USE classicmodels;
CALL In_process_order();
```

## office_insert

The question only gives an officeCode and a city, but the offices table also marks phone, addressLine1, country, postalCode, and territory as NOT NULL. Inserting just the two values fails with `ERROR 1364: Field 'phone' doesn't have a default value`. So the procedure takes officeCode and city as inputs and fills the other required columns with 'N/A' until the real details are known. addressLine2 and state allow NULL, so they're left out.

```sql 4c call
CALL office_insert('8', 'Seoul');
SELECT * FROM offices WHERE officeCode = '8';
```

```result
USE classicmodels;
START TRANSACTION;
CALL office_insert('8', 'Seoul');
SELECT * FROM offices WHERE officeCode = '8';
ROLLBACK;
```

I ran this test inside a transaction and rolled it back afterward, so the made-up Seoul office didn't stay in the table and offices is still at its original seven rows.

# Reference

REF: Lemahieu, W., vanden Broucke, S., & Baesens, B. (2018). *Principles of database management: The practical guide to storing, managing and analyzing big and small data*. Cambridge University Press. https://doi.org/10.1017/9781316888773
