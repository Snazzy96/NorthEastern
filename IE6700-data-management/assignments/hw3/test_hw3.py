"""Tests every HW3 query against small SQLite sample databases.

The SQL is read straight out of hw3-text.md (```sql <ID> blocks), so what gets
tested is exactly what goes in the doc. Each problem gets a fresh in-memory DB.
Expected results are hand-picked from the sample data (with the edge cases noted
next to the rows) and, for the GPA/average parts, recomputed in plain Python.

Run with Anaconda python (sqlite 3.51):  python test_hw3.py
"""
import os, re, sqlite3, sys

HERE = os.path.dirname(os.path.abspath(__file__))
MD = open(os.path.join(HERE, "hw3-text.md"), encoding="utf-8").read()
SQL = {m.group(1): m.group(2).strip() for m in
       re.finditer(r"```sql (\S+)\n(.*?)\n```", MD, re.S)}

RESULTS = []  # (part, ok, note)


def check(part, ok, note=""):
    RESULTS.append((part, bool(ok), note))


def db(ddl, rows):
    con = sqlite3.connect(":memory:")
    con.execute("PRAGMA foreign_keys = ON")
    con.executescript(ddl)
    for table, data in rows.items():
        for r in data:
            con.execute(f"INSERT INTO {table} VALUES ({','.join('?' * len(r))})", r)
    return con


def q(con, sql):
    return con.execute(sql).fetchall()


def approx_rows(a, b, nd=4):
    norm = lambda rs: sorted(tuple(round(v, nd) if isinstance(v, float) else v for v in r) for r in rs)
    return norm(a) == norm(b)


# ---------------------------------------------------------------- Problem 1
WINE_DDL = """
CREATE TABLE SUPPLIER (SUPNR CHAR(4) NOT NULL PRIMARY KEY, SUPNAME VARCHAR(40) NOT NULL,
  SUPADDRESS VARCHAR(50), SUPCITY VARCHAR(20), SUPSTATUS SMALLINT);
CREATE TABLE PRODUCT (PRODNR CHAR(6) NOT NULL PRIMARY KEY, PRODNAME VARCHAR(60) NOT NULL UNIQUE,
  PRODTYPE VARCHAR(10) CHECK (PRODTYPE IN ('white','red','rose','sparkling')), AVAILABLE_QUANTITY INTEGER);
CREATE TABLE SUPPLIES (SUPNR CHAR(4) NOT NULL, PRODNR CHAR(6) NOT NULL, PURCHASE_PRICE DOUBLE(8,2),
  DELIV_PERIOD INT, PRIMARY KEY (SUPNR, PRODNR),
  FOREIGN KEY (SUPNR) REFERENCES SUPPLIER (SUPNR), FOREIGN KEY (PRODNR) REFERENCES PRODUCT (PRODNR));
CREATE TABLE PURCHASE_ORDER (PONR CHAR(7) NOT NULL PRIMARY KEY, PODATE DATE, SUPNR CHAR(4) NOT NULL,
  FOREIGN KEY (SUPNR) REFERENCES SUPPLIER (SUPNR));
CREATE TABLE PO_LINE (PONR CHAR(7) NOT NULL, PRODNR CHAR(6) NOT NULL, QUANTITY INTEGER,
  PRIMARY KEY (PONR, PRODNR), FOREIGN KEY (PONR) REFERENCES PURCHASE_ORDER (PONR),
  FOREIGN KEY (PRODNR) REFERENCES PRODUCT (PRODNR));
"""
WINE_ROWS = {
    "SUPPLIER": [("21", "Deliwines", "240, Avenue of the Americas", "New York", 20),
                 ("32", "Best Wines", "660, Market Street", "San Francisco", 90),
                 ("37", "Ad Fundum", "82, Wacker Drive", "Chicago", 95),
                 ("52", "Spirits & co.", "928, Strip", "Las Vegas", None),
                 ("68", "The Wine Depot", "132, Montgomery Street", "San Francisco", 10),
                 ("69", "Vinos del Mundo", "4, Collins Avenue", "Miami", 92),
                 ("84", "Wine Trade Logistics", "100, Rhode Island Avenue", "Washington", 92),
                 ("94", "The Wine Crate", "330, McKinney Avenue", "Dallas", 75)],
    # inserted out of order on purpose; zero padded CHAR so text order = number order
    "PRODUCT": [("0900", "Chateau Cheval Blanc", "rose", 4), ("0119", "Chateau Miraval", "rose", 126),
                ("0468", "Chateau Margaux", "red", 147), ("0185", "Chateau Petrus", "red", 5),
                ("0977", "Chateau Batailley", "red", 21), ("0178", "Meerdael", "white", 136),
                ("0300", "Chateau des Rontets", "white", 12), ("0212", "Billecart-Salmon", "sparkling", 141),
                ("0199", "Jacques Selosse", "sparkling", 96)],
    "SUPPLIES": [("21", "0119", 15.99, 1), ("37", "0119", 14.00, 2),            # pair on 0119
                 ("21", "0178", None, None), ("37", "0178", 16.99, 4), ("68", "0178", 17.99, 5),  # 3 pairs, one NULL price
                 ("21", "0468", 14.99, 1), ("32", "0468", 15.00, 2),            # pair on 0468
                 ("32", "0300", 30.00, 2),                                      # only supplier, no pair
                 ("94", "0212", 8.00, 3)],                                      # only supplier, no pair
    "PURCHASE_ORDER": [("1511479", "2015-03-24", "32"), ("1511480", "2015-03-24", "37"),
                       ("1511481", "2015-03-25", "37"), ("1511482", "2015-03-25", "94"),
                       ("1511483", "2015-03-26", "68")],
    "PO_LINE": [("1511479", "0119", 2), ("1511480", "0178", 5), ("1511481", "0468", 3),
                ("1511482", "0212", 1), ("1511483", "0178", 4)],
}


def test_problem1():
    con = db(WINE_DDL, WINE_ROWS)
    got = q(con, SQL["7.3E"])
    exp = [("0119", "21", 15.99, "37", 14.0), ("0178", "21", None, "37", 16.99),
           ("0178", "21", None, "68", 17.99), ("0178", "37", 16.99, "68", 17.99),
           ("0468", "21", 14.99, "32", 15.0)]
    check("7.3E", approx_rows(got, exp), f"{len(got)} pairs, NULL price kept, no self/mirror pairs")

    got = q(con, SQL["7.9E"])
    exp = [("21", "Deliwines"), ("52", "Spirits & co."), ("69", "Vinos del Mundo"), ("84", "Wine Trade Logistics")]
    check("7.9E", sorted(got) == sorted(exp), f"{len(got)} suppliers with no PURCHASE_ORDER rows")

    got = q(con, SQL["7.16E"])
    check("7.16E", sorted(got) == [("0119",), ("0178",), ("0185",)], f"got {sorted(r[0] for r in got)}")


# ---------------------------------------------------------------- Problem 2
UNI_DDL = """
CREATE TABLE department (dept_name VARCHAR(20) PRIMARY KEY, building VARCHAR(15), budget NUMERIC(12,2));
CREATE TABLE course (course_id VARCHAR(8) PRIMARY KEY, title VARCHAR(50), dept_name VARCHAR(20),
  credits NUMERIC(2,0), FOREIGN KEY (dept_name) REFERENCES department (dept_name));
CREATE TABLE instructor (ID VARCHAR(5) PRIMARY KEY, name VARCHAR(20) NOT NULL, dept_name VARCHAR(20),
  salary NUMERIC(8,2), FOREIGN KEY (dept_name) REFERENCES department (dept_name));
CREATE TABLE section (course_id VARCHAR(8), sec_id VARCHAR(8), semester VARCHAR(6), year NUMERIC(4,0),
  building VARCHAR(15), room_number VARCHAR(7), time_slot_id VARCHAR(4),
  PRIMARY KEY (course_id, sec_id, semester, year),
  FOREIGN KEY (course_id) REFERENCES course (course_id) ON DELETE CASCADE);
CREATE TABLE teaches (ID VARCHAR(5), course_id VARCHAR(8), sec_id VARCHAR(8), semester VARCHAR(6),
  year NUMERIC(4,0), PRIMARY KEY (ID, course_id, sec_id, semester, year),
  FOREIGN KEY (course_id, sec_id, semester, year) REFERENCES section (course_id, sec_id, semester, year),
  FOREIGN KEY (ID) REFERENCES instructor (ID));
CREATE TABLE student (ID VARCHAR(5) PRIMARY KEY, name VARCHAR(20) NOT NULL, dept_name VARCHAR(20),
  tot_cred NUMERIC(3,0), FOREIGN KEY (dept_name) REFERENCES department (dept_name));
CREATE TABLE takes (ID VARCHAR(5), course_id VARCHAR(8), sec_id VARCHAR(8), semester VARCHAR(6),
  year NUMERIC(4,0), grade VARCHAR(2), PRIMARY KEY (ID, course_id, sec_id, semester, year),
  FOREIGN KEY (course_id, sec_id, semester, year) REFERENCES section (course_id, sec_id, semester, year),
  FOREIGN KEY (ID) REFERENCES student (ID));
CREATE TABLE prereq (course_id VARCHAR(8), prereq_id VARCHAR(8), PRIMARY KEY (course_id, prereq_id),
  FOREIGN KEY (course_id) REFERENCES course (course_id) ON DELETE CASCADE,
  FOREIGN KEY (prereq_id) REFERENCES course (course_id));
CREATE TABLE grade_points (grade VARCHAR(2) PRIMARY KEY, points REAL);
-- points is REAL, not NUMERIC(2,1): SQLite's NUMERIC affinity stores 4.0 as integer 4, and then
-- SUM(int)/SUM(int) does integer division (3.6 -> 3). MySQL's / always returns a decimal, so
-- REAL is the closer stand-in for how the GPA division behaves in MySQL.
"""
UNI_ROWS = {
    "department": [("Comp. Sci.", "Taylor", 100000), ("Physics", "Watson", 70000),
                   ("Biology", "Watson", 90000), ("History", "Painter", 50000)],
    "course": [("CS-101", "Intro. to Computer Science", "Comp. Sci.", 4),
               ("CS-315", "Robotics", "Comp. Sci.", 3),
               ("CS-347", "Database System Concepts", "Comp. Sci.", 3),
               ("CS-319", "Image Processing", "Comp. Sci.", 3),        # never offered
               ("PHY-101", "Physical Principles", "Physics", 3),        # 3 credits but not Comp. Sci.
               ("PHY-201", "Quantum Mechanics", "Physics", 4),
               ("BIO-399", "Computational Biology", "Biology", 3),      # never offered
               ("HIS-351", "World History", "History", 3)],
    "instructor": [("10101", "Srinivasan", "Comp. Sci.", 65000), ("45565", "Katz", "Comp. Sci.", 75000),
                   ("83821", "Brandt", "Comp. Sci.", 92000), ("22222", "Einstein", "Physics", 95000),
                   ("33456", "Gold", "Physics", 95000),                  # tied with Einstein for top salary
                   ("32343", "El Said", "History", 60000)],
    "section": [("CS-101", "1", "Autumn", 2009, "Packard", "101", "H"),
                ("CS-101", "2", "Autumn", 2009, "Packard", "101", "F"),
                ("CS-347", "1", "Autumn", 2009, "Taylor", "3128", "A"),
                ("PHY-101", "1", "Autumn", 2009, "Watson", "100", "A"),
                ("CS-315", "1", "Spring", 2010, "Watson", "120", "D"),
                ("PHY-101", "1", "Spring", 2010, "Watson", "100", "B"),
                ("PHY-201", "1", "Spring", 2010, "Watson", "100", "C"),
                ("HIS-351", "1", "Spring", 2010, "Painter", "514", "C"),
                ("CS-101", "1", "Autumn", 2010, "Packard", "101", "H")],
    "teaches": [("10101", "CS-101", "1", "Autumn", 2009), ("45565", "CS-101", "2", "Autumn", 2009),
                ("10101", "CS-347", "1", "Autumn", 2009), ("22222", "PHY-101", "1", "Autumn", 2009),
                ("10101", "CS-315", "1", "Spring", 2010),
                ("33456", "PHY-101", "1", "Spring", 2010),               # same course, NOT Einstein
                ("22222", "PHY-201", "1", "Spring", 2010),               # Einstein's second section
                ("32343", "HIS-351", "1", "Spring", 2010), ("45565", "CS-101", "1", "Autumn", 2010)],
    "student": [("00128", "Zhang", "Comp. Sci.", 102), ("12345", "Shankar", "Comp. Sci.", 32),
                ("19991", "Brandt", "History", 80), ("23121", "Chavez", "Physics", 60),
                ("44553", "Peltier", "Physics", 56), ("45678", "Levy", "Physics", 110),
                ("54321", "Williams", "Comp. Sci.", 100),                # exactly 100, not > 100
                ("55739", "Sanchez", "Biology", 38),
                ("70557", "Snow", "Physics", 0)],                        # never took a course
    "takes": [
        # Autumn 2009: CS-101/1 = 3, CS-101/2 = 3 (tie for max), CS-347/1 = 2, PHY-101/1 = 2
        ("00128", "CS-101", "1", "Autumn", 2009, "A"), ("12345", "CS-101", "1", "Autumn", 2009, "A"),
        ("54321", "CS-101", "1", "Autumn", 2009, "B+"),
        ("19991", "CS-101", "2", "Autumn", 2009, "B"), ("55739", "CS-101", "2", "Autumn", 2009, "C"),
        ("45678", "CS-101", "2", "Autumn", 2009, "A-"),
        ("00128", "CS-347", "1", "Autumn", 2009, "A-"), ("12345", "CS-347", "1", "Autumn", 2009, "A-"),
        ("44553", "PHY-101", "1", "Autumn", 2009, "B"), ("23121", "PHY-101", "1", "Autumn", 2009, "C+"),
        # Spring 2010: CS-315 has 5 (bigger, but wrong term)
        ("00128", "CS-315", "1", "Spring", 2010, "A"), ("12345", "CS-315", "1", "Spring", 2010, "B"),
        ("54321", "CS-315", "1", "Spring", 2010, "B-"), ("19991", "CS-315", "1", "Spring", 2010, "A"),
        ("55739", "CS-315", "1", "Spring", 2010, "B"),
        ("45678", "PHY-101", "1", "Spring", 2010, "B+"),                 # Gold's section, not Einstein's
        ("44553", "PHY-201", "1", "Spring", 2010, "A"),                  # Peltier has Einstein twice
        ("19991", "HIS-351", "1", "Spring", 2010, "A"),
        # Autumn 2010: CS-101/1 has 4 (bigger, but wrong year)
        ("44553", "CS-101", "1", "Autumn", 2010, "B"), ("23121", "CS-101", "1", "Autumn", 2010, "F"),
        ("45678", "CS-101", "1", "Autumn", 2010, "A"), ("54321", "CS-101", "1", "Autumn", 2010, "A")],
    "prereq": [("CS-347", "CS-101"), ("CS-315", "CS-101")],
    "grade_points": [("A", 4.0), ("A-", 3.7), ("B+", 3.3), ("B", 3.0), ("B-", 2.7),
                     ("C+", 2.3), ("C", 2.0), ("F", 0.0)],
}


def py_gpa(rows):
    credits = {c[0]: c[3] for c in rows["course"]}
    pts = dict(rows["grade_points"])
    tot, cred = {}, {}
    for sid, cid, *_rest, grade in rows["takes"]:
        tot[sid] = tot.get(sid, 0) + credits[cid] * pts[grade]
        cred[sid] = cred.get(sid, 0) + credits[cid]
    return tot, cred


def test_problem2():
    con = db(UNI_DDL, UNI_ROWS)

    got = q(con, SQL["2.1a"])
    check("2.1a", sorted(got) == sorted([("Robotics",), ("Database System Concepts",), ("Image Processing",)]),
          "3 CS courses with 3 credits, PHY-101 (3 cr, Physics) excluded")

    sql_b = SQL["2.1b"]
    got = q(con, sql_b)
    nodistinct = q(con, sql_b.replace("SELECT DISTINCT", "SELECT"))
    check("2.1b", sorted(got) == [("23121",), ("44553",)] and len(nodistinct) == 3,
          "Peltier once (twice without DISTINCT), Levy (Gold's PHY-101) excluded")

    got = q(con, SQL["2.1c"])
    check("2.1c", sorted(r[1] for r in got) == ["Einstein", "Gold"], "tie at 95000, both returned")

    got = q(con, SQL["2.1d"])
    check("2.1d", got == [(3,)], f"got {got}, Spring 2010 (5) and Autumn 2010 (4) ignored")

    got = q(con, SQL["2.1e"])
    check("2.1e", sorted(got) == [("CS-101", "1", "Autumn", 2009, 3), ("CS-101", "2", "Autumn", 2009, 3)],
          "both tied sections returned")

    tot, cred = py_gpa(UNI_ROWS)
    got = q(con, SQL["2.2a"])
    check("2.2a", abs(got[0][0] - 36.1) < 1e-9 and abs(tot["12345"] - 36.1) < 1e-9,
          f"got {got[0][0]:.2f} (4x4.0 + 3x3.7 + 3x3.0 = 36.1)")

    got = q(con, SQL["2.2b"])
    check("2.2b", abs(got[0][0] - 3.61) < 1e-9, f"got {got[0][0]:.4f} (36.1 / 10)")

    got = q(con, SQL["2.2c"])
    exp = [(sid, tot[sid] / cred[sid]) for sid in tot] + [("70557", None)]
    check("2.2c", approx_rows(got, exp) and len(got) == len(UNI_ROWS["student"]),
          f"{len(got)} rows = every student, Snow (no courses) has NULL GPA")

    con.execute(SQL["2.3a"])
    sal = dict(q(con, "SELECT name, salary FROM instructor"))
    check("2.3a", all(abs(sal[n] - v) < 1e-6 for n, v in
                      {"Srinivasan": 71500, "Katz": 82500, "Brandt": 101200, "Einstein": 95000,
                       "Gold": 95000, "El Said": 60000}.items()), "3 CS raised 10%, others untouched")

    con.execute(SQL["2.3b"])
    left = sorted(r[0] for r in q(con, "SELECT course_id FROM course"))
    check("2.3b", left == sorted(c[0] for c in UNI_ROWS["course"] if c[0] not in ("CS-319", "BIO-399")),
          "deleted CS-319 and BIO-399 only")

    con.execute(SQL["2.3c"])
    new = q(con, "SELECT ID, name, dept_name, salary FROM instructor WHERE salary = 10000")
    check("2.3c", sorted(new) == [("00128", "Zhang", "Comp. Sci.", 10000), ("45678", "Levy", "Physics", 10000)],
          "Zhang (102) and Levy (110) added, Williams (exactly 100) not")


# ---------------------------------------------------------------- Problem 3
BANK_DDL = """
CREATE TABLE branch (branch_name VARCHAR(15) PRIMARY KEY, branch_city VARCHAR(30), assets NUMERIC(16,2));
CREATE TABLE customer (customer_name VARCHAR(20) PRIMARY KEY, customer_street VARCHAR(30), customer_city VARCHAR(30));
CREATE TABLE loan (loan_number VARCHAR(10) PRIMARY KEY, branch_name VARCHAR(15), amount NUMERIC(12,2));
CREATE TABLE borrower (customer_name VARCHAR(20), loan_number VARCHAR(10), PRIMARY KEY (customer_name, loan_number));
CREATE TABLE account (account_number VARCHAR(10) PRIMARY KEY, branch_name VARCHAR(15), balance NUMERIC(12,2));
CREATE TABLE depositor (customer_name VARCHAR(20), account_number VARCHAR(10), PRIMARY KEY (customer_name, account_number));
"""
BANK_ROWS = {
    "branch": [("Downtown", "Brooklyn", 9000000), ("Perryridge", "Horseneck", 1700000)],
    "customer": [("Smith", "Main", "Harrison"), ("Jones", "Main", "Harrison"),
                 ("Lindsay", "Main", "Harrison"),
                 ("Hayes", "Main", "Brooklyn"),          # same street, different city
                 ("Curry", "North", "Harrison"),         # same city, different street
                 ("Adams", "Spring", "Pittsfield"), ("Johnson", "Alma", "Palo Alto"),
                 ("Turner", "Putnam", "Stamford")],
    "loan": [("L-15", "Perryridge", 1500), ("L-16", "Perryridge", 1300), ("L-17", "Downtown", 1000),
             ("L-23", "Downtown", 2000)],
    "borrower": [("Smith", "L-23"), ("Hayes", "L-15"), ("Adams", "L-16"), ("Jones", "L-17")],
    "account": [("A-101", "Downtown", 500), ("A-201", "Perryridge", 900), ("A-215", "Downtown", 700),
                ("A-102", "Perryridge", 400), ("A-305", "Downtown", 350), ("A-222", "Perryridge", 750)],
    "depositor": [("Johnson", "A-101"), ("Johnson", "A-201"),   # two accounts, should list once
                  ("Smith", "A-215"), ("Hayes", "A-102"), ("Turner", "A-305"), ("Lindsay", "A-222")],
}


def test_problem3():
    con = db(BANK_DDL, BANK_ROWS)
    got = q(con, SQL["3a"])
    check("3a", sorted(got) == [("Johnson",), ("Lindsay",), ("Turner",)] and "EXCEPT" in SQL["3a"],
          "Johnson once, Smith/Hayes (both) and Adams/Jones (loan only) out")
    got = q(con, SQL["3b"])
    check("3b", sorted(got) == [("Jones",), ("Lindsay",), ("Smith",)],
          "Hayes (same street, other city) and Curry (same city, other street) out")


# ---------------------------------------------------------------- Problem 4
EMP_DDL = """
CREATE TABLE employee (employee_name VARCHAR(20) PRIMARY KEY, street VARCHAR(30), city VARCHAR(30));
CREATE TABLE works (employee_name VARCHAR(20) PRIMARY KEY, company_name VARCHAR(30), salary NUMERIC(10,2));
CREATE TABLE company (company_name VARCHAR(30), city VARCHAR(30), PRIMARY KEY (company_name, city));
CREATE TABLE manages (employee_name VARCHAR(20) PRIMARY KEY, manager_name VARCHAR(20));
"""
FBC, SBC = "First Bank Corporation", "Small Bank Corporation"
WORKS = [  # (name, company, salary)
    ("Adams", FBC, 10000),     # exactly 10000, not > 10000
    ("Brown", FBC, 12000), ("Clark", FBC, 95000),   # Clark manager: 104500 > 100k -> 3%
    ("Davis", FBC, 90000),     # manager: 99000 -> 10%
    ("Evans", FBC, 91000),     # manager: 100100 > 100k -> 3%, current salary under 100k (the trap)
    ("Fox", FBC, 50000), ("Jones", FBC, 30000),
    ("Green", FBC, 120000),    # manager already over 100k -> 3%
    ("Hill", SBC, 40000), ("Irwin", SBC, 60000), ("King", SBC, 75000),
    ("Lee", "Mega Corp", 76000), ("Moore", "Mega Corp", 75000),   # Moore ties Small Bank's max
    ("Nash", "Mega Corp", 20000), ("Owen", "Mega Corp", 80000),   # Owen is a manager, wrong company
    ("Price", "Mega Corp", 85000), ("Quinn", "Mega Corp", 30000), ("Reed", "Mega Corp", 30000),
    ("Stone", "Mega Corp", 40000),                                # Mega has 8, ties First Bank's 8
    ("Ueda", "Tiny Startup", 70000),                              # avg 70000 > First Bank 62250
    ("Vigil", "Even Co", 62250),                                  # avg exactly equal, not higher
]
EMP_ROWS = {
    "employee": [(n, f"{i} Main St", "Newtown" if n == "Davis" else "Harrison") for i, (n, _c, _s) in enumerate(WORKS)],
    "works": WORKS,
    "company": [(SBC, "Boston"), (SBC, "Chicago"),
                (FBC, "Boston"), (FBC, "Chicago"), (FBC, "New York"),   # covers both -> yes
                ("Mega Corp", "Boston"),                                # only one -> no
                ("Tiny Startup", "Chicago"), ("Tiny Startup", "Boston"),  # exactly both -> yes
                ("Even Co", "Denver")],
    "manages": [("Brown", "Clark"), ("Fox", "Davis"), ("Jones", "Evans"), ("Adams", "Green"),
                ("Nash", "Owen"), ("Hill", "Irwin")],
}


def test_problem4():
    con = db(EMP_DDL, EMP_ROWS)
    got = q(con, SQL["4.1a"])
    exp = [r for r in q(con, "SELECT * FROM employee") if r[0] in
           ("Brown", "Clark", "Davis", "Evans", "Fox", "Jones", "Green")]
    check("4.1a", sorted(got) == sorted(exp), "7 rows, Adams (exactly 10000) excluded")

    # 4.1b: SQLite has no > ALL, so the submitted form can't run here. Verify the logic two ways.
    sub = SQL["4.1b"]
    verbatim_ok = True
    try:
        q(con, sub)
    except sqlite3.OperationalError:
        verbatim_ok = False
    as_max = sub.replace("> ALL (SELECT salary", "> (SELECT MAX(salary)")
    as_notexists = ("SELECT employee_name FROM works w WHERE NOT EXISTS (SELECT * FROM works s "
                    "WHERE s.company_name = 'Small Bank Corporation' AND s.salary >= w.salary)")
    exp = sorted([("Clark",), ("Davis",), ("Evans",), ("Green",), ("Lee",), ("Owen",), ("Price",)])
    a, b = sorted(q(con, as_max)), sorted(q(con, as_notexists))
    check("4.1b", "> ALL" in sub and a == exp and b == exp,
          f"verbatim in SQLite: {'ran' if verbatim_ok else 'syntax error (no ALL)'}, MAX and NOT EXISTS "
          "equivalents both give 7 rows, Moore (tie at 75000) out")

    got = q(con, SQL["4.1c"])
    check("4.1c", sorted(got) == sorted([(FBC,), (SBC,), ("Tiny Startup",)]), "FBC (superset) + Tiny (exact), Mega (Boston only) out")

    got = q(con, SQL["4.1d"])
    check("4.1d", sorted(got) == [(FBC,), ("Mega Corp",)], "tie at 8 employees, both returned")

    got = q(con, SQL["4.1e"])
    fbc = [s for _n, c, s in WORKS if c == FBC]
    avgs = {}
    for _n, c, s in WORKS:
        avgs.setdefault(c, []).append(s)
    exp = sorted((c,) for c, v in avgs.items() if sum(v) / len(v) > sum(fbc) / len(fbc))
    check("4.1e", sorted(got) == exp == [("Tiny Startup",)], "Even Co (equal to 62250) out")

    con.execute(SQL["4.2a"])
    cities = dict(q(con, "SELECT employee_name, city FROM employee"))
    check("4.2a", cities["Jones"] == "Newtown" and list(cities.values()).count("Newtown") == 2,
          "only Jones changed (Davis already lived there)")

    before = dict(q(con, "SELECT employee_name, salary FROM works"))
    con.execute(SQL["4.2b"])
    after = dict(q(con, "SELECT employee_name, salary FROM works"))
    exp = dict(before, Clark=95000 * 1.03, Davis=90000 * 1.10, Evans=91000 * 1.03, Green=120000 * 1.03)
    ok = all(abs(after[n] - exp[n]) < 1e-6 for n in exp)
    check("4.2b", ok and "CASE" in SQL["4.2b"],
          "Clark 97850, Davis 99000, Evans 93730, Green 123600, Owen/Irwin/non-managers untouched")
    # sanity: the wrong reading (check the CURRENT salary) would have given Evans 100100
    wrong = 91000 * 1.10
    check("4.2b-trap", abs(after["Evans"] - wrong) > 1, "test data catches the before/after-raise mistake")


if __name__ == "__main__":
    expected_ids = ["7.3E", "7.9E", "7.16E", "2.1a", "2.1b", "2.1c", "2.1d", "2.1e", "2.2a", "2.2b", "2.2c",
                    "2.3a", "2.3b", "2.3c", "3a", "3b", "4.1a", "4.1b", "4.1c", "4.1d", "4.1e", "4.2a", "4.2b"]
    missing = [i for i in expected_ids if i not in SQL]
    print("sqlite", sqlite3.sqlite_version, "| sql blocks found:", len(SQL), "| missing:", missing or "none")
    for t in (test_problem1, test_problem2, test_problem3, test_problem4):
        try:
            t()
        except Exception as e:
            check(t.__name__, False, f"EXCEPTION {type(e).__name__}: {e}")
    for part, ok, note in RESULTS:
        print(f"{'PASS' if ok else 'FAIL'}  {part:10s} {note}")
    fails = sum(not ok for _p, ok, _n in RESULTS)
    print(f"\n{len(RESULTS) - fails}/{len(RESULTS)} passed")
    sys.exit(1 if fails or missing else 0)
