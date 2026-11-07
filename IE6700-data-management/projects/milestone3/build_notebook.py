"""Builds Houston_Milestone3_HomeRelay_App.ipynb (Step 4). Run with Anaconda python, then execute with nbconvert.
Usage: python build_notebook.py <out.ipynb>
"""
import sys
import nbformat as nbf

nb = nbf.v4.new_notebook()
cells = []
md = lambda s: cells.append(nbf.v4.new_markdown_cell(s.strip()))
code = lambda s: cells.append(nbf.v4.new_code_cell(s.strip()))

md("""
# HomeRelay Analytics App (Milestone 3, Step 4)
Alexander Houston, DADS 6700

This notebook connects to the HomeRelay database on my own MySQL 8.4 server, runs four SQL queries,
loads each result into a pandas DataFrame, and plots it. Each plot answers one of the questions a landlord
asked for in Milestone 1: when repairs pile up, what each trade costs, which vendors actually accept jobs,
and how close the first estimate lands to the final bill.
""")

code("""
# mysql.connector is Oracle's own Python driver for MySQL (pip install mysql-connector-python)
import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt

# a slightly bigger default font so the plots stay readable when they're shrunk into the paper
plt.rcParams.update({"font.size": 11, "figure.dpi": 150})
""")

md("""
## Connecting to the database
The app logs in as `homerelay_app`, a user I made in the DDL script that can only run SELECT on the homerelay
database. A reporting app never needs to change data, so it shouldn't be able to.
""")

code("""
# Connection details for the local server (MySQL 8.4 on this machine)
config = {
    "host": "127.0.0.1",
    "port": 3306,
    "user": "homerelay_app",
    "password": "HomeRelay#M3",
    "database": "homerelay",
}
conn = mysql.connector.connect(**config)
print("Connected:", conn.is_connected(), "| MySQL server version:", conn.server_info)
""")

code("""
def run_query(sql):
    # Runs one SELECT and returns the rows as a DataFrame, with the column names MySQL sends back
    cur = conn.cursor()
    cur.execute(sql)
    df = pd.DataFrame(cur.fetchall(), columns=cur.column_names)
    cur.close()
    return df
""")

md("""
## Query 1: Tickets reported each month
""")

code("""
monthly = run_query('''
    SELECT DATE_FORMAT(ReportedAt, '%Y-%m') AS Month,
           COUNT(*) AS Tickets,
           SUM(Trade = 'HVAC') AS HVACTickets
    FROM TICKET
    GROUP BY Month
    ORDER BY Month
''')
# SUM of a true/false test comes back as a Decimal, so turn the counts into plain integers
monthly[["Tickets", "HVACTickets"]] = monthly[["Tickets", "HVACTickets"]].astype(int)
monthly
""")

code("""
fig, ax = plt.subplots(figsize=(7, 3.8))
ax.plot(monthly["Month"], monthly["Tickets"], marker="o", linewidth=2, label="All tickets")
ax.plot(monthly["Month"], monthly["HVACTickets"], marker="s", linestyle="--", label="Heating and AC (HVAC) tickets")
ax.set_title("Repair Tickets Reported per Month, 2026", fontsize=13)
ax.set_xlabel("Month reported")
ax.set_ylabel("Number of tickets")
ax.set_ylim(bottom=0)
ax.legend()
ax.grid(alpha=0.3)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
""")

md("""
Tickets spike in March, and HVAC accounts for 5 of those 12, mostly heating calls at the end of a long winter.
The rest of the year runs at about 3 to 7 tickets a month. For a landlord this is the case for getting the heating
serviced in the fall, before the busiest stretch.
""")

md("""
## Query 2: Average final cost by trade
FinalCost isn't stored (it's derived in Milestone 2), so the query adds up each ticket's invoices first.
""")

code("""
by_trade = run_query('''
    SELECT T.Trade,
           COUNT(*) AS Tickets,
           ROUND(AVG(F.FinalCost), 2) AS AvgFinalCost
    FROM TICKET T
    JOIN (SELECT TicketID, SUM(InvoiceAmount) AS FinalCost
          FROM INVOICE
          GROUP BY TicketID) F ON F.TicketID = T.TicketID
    GROUP BY T.Trade
    ORDER BY AvgFinalCost DESC
''')
by_trade["AvgFinalCost"] = by_trade["AvgFinalCost"].astype(float)
by_trade
""")

code("""
fig, ax = plt.subplots(figsize=(6.4, 3.6))
bars = ax.bar(by_trade["Trade"], by_trade["AvgFinalCost"], color="#4C72B0")
# label each bar with how many tickets it's based on, so a small group doesn't look as solid as a big one
for bar, n in zip(bars, by_trade["Tickets"]):
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 8, f"n = {n}", ha="center", fontsize=10)
ax.set_title("Average Final Repair Cost by Trade", fontsize=13)
ax.set_xlabel("Trade")
ax.set_ylabel("Average final cost (USD)")
plt.tight_layout()
plt.show()
""")

md("""
HVAC and plumbing jobs cost the most on average, around $500 or more, while general handyman work is about half
that. Appliance only has a few tickets, so its bar is the least reliable of the five.
""")

md("""
## Query 3: Vendor acceptance rate
""")

code("""
vendors = run_query('''
    SELECT U.Name AS Vendor, V.Trade,
           COUNT(*) AS Offers,
           ROUND(100 * SUM(D.Response = 'Accepted') / COUNT(*), 0) AS AcceptRatePct
    FROM DISPATCH_ATTEMPT D
    JOIN VENDOR V ON V.UserID = D.VendorID
    JOIN APP_USER U ON U.UserID = V.UserID
    GROUP BY U.Name, V.Trade
    HAVING COUNT(*) >= 4
    ORDER BY AcceptRatePct
''')
vendors["AcceptRatePct"] = vendors["AcceptRatePct"].astype(float)
vendors
""")

code("""
fig, ax = plt.subplots(figsize=(6.6, 4.2))
labels = vendors["Vendor"] + " (" + vendors["Trade"] + ")"
# red for vendors who take fewer than half of their offers
colors = ["#C44E52" if r < 50 else "#55A868" for r in vendors["AcceptRatePct"]]
ax.barh(labels, vendors["AcceptRatePct"], color=colors)
# print the percentage at the end of each bar, so a 0% vendor still shows up
for y, r in enumerate(vendors["AcceptRatePct"]):
    ax.text(r + 1, y, f"{r:.0f}%", va="center", fontsize=9)
ax.set_title("Share of Job Offers Each Vendor Accepted (4 or more offers)", fontsize=13)
ax.set_xlabel("Offers accepted (%)")
ax.set_ylabel("Vendor (trade)")
ax.set_xlim(0, 110)
plt.tight_layout()
plt.show()
""")

md("""
Three plumbing and electrical vendors accept fewer than half of the jobs they're offered, and one plumber
accepted none of six offers. Every pass costs time, since the next vendor on the list only hears about it after the first
one passes or times out. A landlord should move these vendors down their call order.
""")

md("""
## Query 4: First estimate versus final cost
""")

code("""
estimates = run_query('''
    SELECT T.TicketID, T.Trade, T.EstLow, T.EstHigh, SUM(I.InvoiceAmount) AS FinalCost
    FROM TICKET T
    JOIN INVOICE I ON I.TicketID = T.TicketID
    WHERE T.EstLow IS NOT NULL
    GROUP BY T.TicketID, T.Trade, T.EstLow, T.EstHigh
''')
estimates[["EstLow", "EstHigh", "FinalCost"]] = estimates[["EstLow", "EstHigh", "FinalCost"]].astype(float)
# the midpoint of the estimated range is the single number a landlord would plan around
estimates["EstMid"] = (estimates["EstLow"] + estimates["EstHigh"]) / 2
estimates.head()
""")

code("""
fig, ax = plt.subplots(figsize=(7.4, 4.8))
for trade, group in estimates.groupby("Trade"):
    ax.scatter(group["EstMid"], group["FinalCost"], label=trade, s=45, alpha=0.8)
top = max(estimates["EstMid"].max(), estimates["FinalCost"].max()) * 1.05
ax.plot([0, top], [0, top], color="gray", linestyle="--", label="Final cost = estimate")
ax.set_title("First Estimate (Midpoint) vs. Final Cost per Ticket", fontsize=13)
ax.set_xlabel("Estimated cost, midpoint of range (USD)")
ax.set_ylabel("Final cost from invoices (USD)")
ax.set_xlim(0, top)
ax.set_ylim(0, top)
ax.legend(title="Trade", loc="upper left", bbox_to_anchor=(1.02, 1))  # outside the plot so no point is hidden
plt.tight_layout()
plt.show()
""")

code("""
over = (estimates["FinalCost"] > estimates["EstHigh"]).mean() * 100
print(f"{len(estimates)} tickets with an estimate, {over:.0f}% ended up above the top of their estimated range")
""")

md("""
Points above the dashed line are jobs that cost more than the middle of their estimate, and about a quarter of
the tickets ended up above the top of their whole range. The biggest misses are HVAC jobs estimated around $575
that came in between $750 and $1,200. Those are the jobs most likely to push past a landlord's spending limit,
so the estimate range for HVAC should probably be wider.
""")

code("""
# Close the connection when the app is done
conn.close()
print("Connection closed")
""")

nb["cells"] = cells
nb["metadata"] = {"kernelspec": {"display_name": "Python 3 (ipykernel)", "language": "python", "name": "python3"},
                  "language_info": {"name": "python"}}
nbf.write(nb, sys.argv[1])
print("wrote", sys.argv[1], len(cells), "cells")
