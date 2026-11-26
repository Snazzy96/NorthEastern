"""Exports six HomeRelay tables from the Milestone 3 MySQL database to CSV for the MongoDB Compass import.

Dates are written as ISO 8601 with a Z (2026-01-04T20:58:00Z) so Compass can type them as Date and
MongoDB stores the same clock time MySQL had. NULLs are written as empty cells, and the Compass import
skips empty strings, so a missing value becomes a missing field instead of an empty one.
Usage: python export_csv.py <out_dir> [<out_dir2> ...]
"""
import csv
import os
import sys
import mysql.connector

QUERIES = {
    "landlords": """
        SELECT L.UserID AS LandlordID, U.Name, L.SubscriptionStatus, L.SpendingLimit,
               IF(L.ApprovalRequired, 'true', 'false') AS ApprovalRequired
        FROM LANDLORD L JOIN APP_USER U ON U.UserID = L.UserID
        ORDER BY L.UserID""",
    # dotted headers become an embedded address document on import
    "properties": """
        SELECT PropertyID, LandlordID, PropertyName,
               Street AS `address.street`, City AS `address.city`,
               State AS `address.state`, Zip AS `address.zip`
        FROM PROPERTY ORDER BY PropertyID""",
    "vendors": """
        SELECT V.UserID AS VendorID, U.Name, V.Trade,
               IF(V.AfterHours, 'true', 'false') AS AfterHours, U.Phone
        FROM VENDOR V JOIN APP_USER U ON U.UserID = V.UserID
        ORDER BY V.UserID""",
    "tickets": """
        SELECT TicketID, PropertyID, UnitNumber, TenantID, AssignedVendorID, Description,
               Trade, Urgency, Status, EstLow, EstHigh,
               DATE_FORMAT(ReportedAt, '%Y-%m-%dT%H:%i:%sZ') AS ReportedAt,
               DATE_FORMAT(ResolvedAt, '%Y-%m-%dT%H:%i:%sZ') AS ResolvedAt,
               Rating
        FROM TICKET ORDER BY TicketID""",
    "dispatch_attempts": """
        SELECT TicketID, AttemptNo, VendorID,
               DATE_FORMAT(OfferedAt, '%Y-%m-%dT%H:%i:%sZ') AS OfferedAt,
               Response,
               DATE_FORMAT(RespondedAt, '%Y-%m-%dT%H:%i:%sZ') AS RespondedAt,
               CASE ShowedUp WHEN 1 THEN 'true' WHEN 0 THEN 'false' END AS ShowedUp
        FROM DISPATCH_ATTEMPT ORDER BY TicketID, AttemptNo""",
    "invoices": """
        SELECT InvoiceID, TicketID, VendorID, InvoiceAmount,
               DATE_FORMAT(InvoiceDate, '%Y-%m-%dT00:00:00Z') AS InvoiceDate,
               InvoiceStatus
        FROM INVOICE ORDER BY InvoiceID""",
}

conn = mysql.connector.connect(host="127.0.0.1", user="root", password="", database="homerelay")
cur = conn.cursor()
for name, sql in QUERIES.items():
    cur.execute(sql)
    header = [d[0] for d in cur.description]
    rows = [["" if v is None else v for v in r] for r in cur.fetchall()]
    for out_dir in sys.argv[1:]:
        with open(os.path.join(out_dir, name + ".csv"), "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(header)
            w.writerows(rows)
    print(f"{name}.csv: {len(rows)} rows, {len(header)} columns")
conn.close()
