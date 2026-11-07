-- 9.10E test schema (made-up rows). Hyphens are not allowed in plain MySQL names,
-- so PRE-REQUISITE becomes PRE_REQUISITE and pre-req-coursenr becomes pre_req_coursenr.
DROP DATABASE IF EXISTS hw4_test;
CREATE DATABASE hw4_test;
USE hw4_test;

CREATE TABLE PROFESSOR (
  profnr   INT PRIMARY KEY,
  profname VARCHAR(50) NOT NULL
);

CREATE TABLE COURSE (
  coursenr   INT PRIMARY KEY,
  coursename VARCHAR(60) NOT NULL,
  profnr     INT,
  FOREIGN KEY (profnr) REFERENCES PROFESSOR (profnr)
);

CREATE TABLE PRE_REQUISITE (
  coursenr         INT,
  pre_req_coursenr INT,
  PRIMARY KEY (coursenr, pre_req_coursenr),
  FOREIGN KEY (coursenr) REFERENCES COURSE (coursenr),
  FOREIGN KEY (pre_req_coursenr) REFERENCES COURSE (coursenr)
);

INSERT INTO PROFESSOR VALUES (1, 'Lemahieu'), (2, 'Smith');

INSERT INTO COURSE VALUES
  (100, 'Introduction to Programming', 2),
  (110, 'Discrete Mathematics', 2),
  (200, 'Data Structures', 2),
  (210, 'Introduction to Information Systems', 1),
  (300, 'Principles of Database Management', 1),
  (400, 'Big Data Analytics', 1),
  (150, 'Art History', 2);

-- 300 needs 200 and 210, 200 needs 100 and 110, 210 also needs 100 (two paths to 100),
-- 400 needs 300 (above it, must not show up), 150 is unrelated
INSERT INTO PRE_REQUISITE VALUES
  (300, 200), (300, 210),
  (200, 100), (200, 110),
  (210, 100),
  (400, 300);

-- @@P910E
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

-- @@P910E_UNIONALL (same query with UNION ALL, to show the duplicate)
WITH RECURSIVE prerequisites (coursenr) AS
(
  SELECT P.pre_req_coursenr
  FROM PRE_REQUISITE AS P, COURSE AS C
  WHERE P.coursenr = C.coursenr
    AND C.coursename = 'Principles of Database Management'
  UNION ALL
  SELECT P.pre_req_coursenr
  FROM prerequisites AS R, PRE_REQUISITE AS P
  WHERE R.coursenr = P.coursenr
)
SELECT C.coursenr, C.coursename
FROM prerequisites AS R, COURSE AS C
WHERE R.coursenr = C.coursenr
ORDER BY C.coursenr;
