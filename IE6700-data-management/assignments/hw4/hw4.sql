-- Homework #4, DADS 6700, Alexander Houston
-- Problems 2 to 4 run on classicmodels (MySQL 8.4). 9.10E runs on a small test schema, see hw4_test_910E.sql

USE classicmodels;

-- Problem 2A: view of total shipped order value per customer
DROP VIEW IF EXISTS customer_order_value;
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

-- @@P2A_TOP5
SELECT customerNumber, customerName, totalOrderValue
FROM customer_order_value
ORDER BY totalOrderValue DESC
LIMIT 5;

-- @@P2A_CHECK
SELECT COUNT(*) AS customersInView,
       SUM(totalOrderValue = 0) AS customersWithNoShippedOrders
FROM customer_order_value;

-- Problem 2B: recursive query, all subordinates of Mary Patterson (employee 1056)
-- @@P2B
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

-- Problem 3: top 5 products by total profit
-- @@P3
SELECT D.productCode,
       SUM((D.priceEach - P.buyPrice) * D.quantityOrdered) AS totalProfit
FROM orderdetails D
JOIN products P ON P.productCode = D.productCode
GROUP BY D.productCode
ORDER BY totalProfit DESC
LIMIT 5;

-- Problem 4: stored procedures
DROP PROCEDURE IF EXISTS customers_details;
DROP PROCEDURE IF EXISTS In_process_order;
DROP PROCEDURE IF EXISTS office_insert;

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
