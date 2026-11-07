"""Runs the same HW3 tests as test_hw3.py, but on the local MySQL 8.4 server instead of SQLite.

test_hw3.py builds each sample database through db() and reads results through q(), so this file swaps
those two for MySQL versions and reuses every test and expected result as is. Each problem gets a
fresh scratch database (hw3_test), dropped at the end. 4.1b also runs verbatim here, since MySQL has > ALL.

Run with Anaconda python (needs mysql-connector-python):  python test_hw3_mysql.py
"""
import decimal
import sys
import mysql.connector
import test_hw3 as T


def _clean(rows):
    # MySQL returns NUMERIC/DECIMAL as Decimal, SQLite as float. Convert so the shared checks compare the same way.
    return [tuple(float(v) if isinstance(v, decimal.Decimal) else v for v in r) for r in rows]


class Con:
    """Just enough of the sqlite3 connection interface for test_hw3.py: execute(...).fetchall()."""

    def __init__(self):
        self.c = mysql.connector.connect(host="127.0.0.1", port=3306, user="root", password="", autocommit=True)
        cur = self.c.cursor()
        cur.execute("DROP DATABASE IF EXISTS hw3_test")
        cur.execute("CREATE DATABASE hw3_test")
        cur.execute("USE hw3_test")
        cur.close()

    def execute(self, sql, params=None):
        cur = self.c.cursor()
        cur.execute(sql, params or ())
        rows = _clean(cur.fetchall()) if cur.with_rows else []
        cur.close()

        class R:
            def fetchall(self_inner):
                return rows
        return R()


def db(ddl, rows):
    con = Con()
    for stmt in [s.strip() for s in ddl.split(";") if s.strip()]:
        con.execute(stmt)
    for table, data in rows.items():
        for r in data:
            con.execute(f"INSERT INTO {table} VALUES ({','.join(['%s'] * len(r))})", r)
    return con


T.db = db
T.q = lambda con, sql: con.execute(sql).fetchall()

if __name__ == "__main__":
    srv = mysql.connector.connect(host="127.0.0.1", user="root", password="")
    print("MySQL", srv.server_info, "| sql blocks found:", len(T.SQL))
    srv.close()
    for t in (T.test_problem1, T.test_problem2, T.test_problem3, T.test_problem4):
        try:
            t()
        except Exception as e:
            T.check(t.__name__, False, f"EXCEPTION {type(e).__name__}: {e}")
    # 4.1b exactly as submitted (SQLite couldn't run > ALL, MySQL can)
    con = db(T.EMP_DDL, T.EMP_ROWS)
    got = sorted(T.q(con, T.SQL["4.1b"]))
    T.check("4.1b-verbatim", got == sorted([("Clark",), ("Davis",), ("Evans",), ("Green",), ("Lee",), ("Owen",), ("Price",)]),
            "the submitted > ALL query itself, 7 rows")
    con.execute("DROP DATABASE hw3_test")
    for part, ok, note in T.RESULTS:
        print(f"{'PASS' if ok else 'FAIL'}  {part:14s} {note}")
    fails = sum(not ok for _p, ok, _n in T.RESULTS)
    print(f"\n{len(T.RESULTS) - fails}/{len(T.RESULTS)} passed on MySQL")
    sys.exit(1 if fails else 0)
