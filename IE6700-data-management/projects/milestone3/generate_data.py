"""Generates homerelay_data.sql, the INSERT script for Step 2.

Seeded, so the same file comes out every run. The rows follow the Milestone 1 workflow:
a tenant reports a ticket, it's offered to the landlord's vendors one at a time,
the first to accept gets assigned, then quotes and the invoice come in.
Usage: python generate_data.py > homerelay_data.sql
"""
import random
from datetime import datetime, timedelta, date

random.seed(6700)
out = []
w = out.append


def q(v):
    if v is None:
        return "NULL"
    if isinstance(v, bool):
        return "TRUE" if v else "FALSE"
    if isinstance(v, (int, float)):
        return f"{v:.2f}" if isinstance(v, float) else str(v)
    if isinstance(v, datetime):
        return f"'{v:%Y-%m-%d %H:%M:%S}'"
    if isinstance(v, date):
        return f"'{v:%Y-%m-%d}'"
    return "'" + str(v).replace("'", "''") + "'"


def insert(table, cols, rows):
    w(f"INSERT INTO {table} ({', '.join(cols)}) VALUES")
    w(",\n".join("  (" + ", ".join(q(v) for v in r) + ")" for r in rows) + ";")
    w("")


# ------------------------------------------------------------------ users
NAMES = [
    "Maria Santos", "James O'Connor", "Priya Raman", "David Kim", "Linda Pham", "Robert Silva", "Angela Brooks",
    "Kevin Murphy", "Nadia Haddad", "Thomas Nguyen", "Grace Liu", "Brian Walsh", "Fatima Diallo", "Steven Rossi",
    "Helen Costa", "Marcus Johnson", "Erin McCarthy", "Samuel Okafor", "Julia Fernandes", "Paul Gagnon",      # 1-20 landlords (20 is also a vendor)
    "Dan Moreau", "Luis Ortega", "Chris Pelletier", "Tony Amato", "Ray Dubois", "Mike Sullivan", "Hector Ruiz",
    "Joe Kowalski", "Andre Baptiste", "Victor Lam", "Sean Fitzgerald", "Omar Farouk", "Nick Papadakis",
    "Eddie Cho", "Frank Medeiros", "Greg Tran", "Ivan Petrov", "Carlos Mendes", "Will Barrett",               # 21-39 vendors
    "Ashley Rivera", "Jordan Lee", "Tyler Bennett", "Mia Chen", "Noah Patel", "Emma Douglas", "Liam Foster",
    "Sofia Alvarez", "Ethan Wright", "Olivia Grant", "Lucas Moreira", "Chloe Martin", "Aiden Park", "Zoe Hughes",
    "Mason Reid", "Ava Thompson", "Isaac Cohen", "Lily Nakamura", "Owen Byrne", "Hannah Kaur", "Caleb Price",   # 40-60 tenants
]
users = []
for i, n in enumerate(NAMES, 1):
    first, last = n.lower().replace("'", "").split(" ", 1)
    users.append((i, n, f"617-555-{100 + i:04d}"[:12], f"{first}.{last.replace(' ', '')}@example.com"))

LANDLORDS = list(range(1, 21))
VENDORS = list(range(20, 40))                 # user 20 is a landlord who is also a handyman (overlapping)
TENANTS = list(range(40, 61)) + [5]           # user 5 is a landlord who rents an apartment elsewhere

landlord_rows = []
for u in LANDLORDS:
    status = random.choices(["Active", "Trial", "PastDue", "Cancelled"], [14, 3, 2, 1])[0]
    limit = random.choice([None, 300.00, 500.00, 750.00, 1000.00, 1500.00])
    landlord_rows.append((u, status, limit, limit is not None and random.random() < 0.6))

VENDOR_TRADE = {}
trades_cycle = (["Plumbing"] * 5 + ["Electrical"] * 4 + ["HVAC"] * 4 + ["Appliance"] * 3 + ["General"] * 4)
for u, t in zip(VENDORS[1:], trades_cycle[:-1]):
    VENDOR_TRADE[u] = t
VENDOR_TRADE[20] = "General"
vendor_rows = [(u, VENDOR_TRADE[u], random.random() < 0.45) for u in VENDORS]

# ------------------------------------------------------------------ properties and units
CITIES = [("Worcester", "01604"), ("Lowell", "01852"), ("Quincy", "02169"), ("Somerville", "02145"), ("Medford", "02155"),
          ("Malden", "02148"), ("Brockton", "02301"), ("Framingham", "01702"), ("Waltham", "02453"), ("Revere", "02151"),
          ("Dorchester", "02124"), ("Lynn", "01902")]
STREETS = ["Elm St", "Pleasant St", "Highland Ave", "Chestnut St", "Washington St", "Maple Ave", "Union St", "Park St",
           "Summer St", "Central St", "Prospect St", "Water St", "Oak St", "School St", "Winter St", "Spring St",
           "Main St", "Grove St", "Pearl St", "Hancock St", "Adams St", "Cedar St"]
UNIT_COUNTS = [3, 2, 1, 2, 3, 1, 2, 1, 1, 2, 3, 1, 1, 2, 1, 1, 2, 1, 1, 2, 3, 1]   # 3 = triple-decker, 2 = duplex
property_rows, unit_rows = [], []
qr_used = set()
for pid in range(1, 23):
    owner = pid if pid <= 20 else pid - 20    # landlords 1 and 2 own a second property
    city, zipc = CITIES[(pid * 5) % len(CITIES)]
    n = UNIT_COUNTS[pid - 1]
    name = {3: "Triple-decker", 2: "Duplex", 1: None}[n]
    name = f"{STREETS[pid - 1].split()[0]} {name}" if name else None
    property_rows.append((pid, owner, name, f"{random.randint(12, 480)} {STREETS[pid - 1]}", city, "MA", zipc))
    for k in range(1, n + 1):
        while True:
            qr = "HR-" + "".join(random.choice("ABCDEFGHJKLMNPQRSTUVWXYZ23456789") for _ in range(6))
            if qr not in qr_used:
                qr_used.add(qr)
                break
        unit_rows.append([pid, str(k), qr, False])

# tenants into units (some roommates, some vacant units)
units = [(u[0], u[1]) for u in unit_rows]
random.shuffle(units)
tenant_rows, tenant_unit = [], {}
slots = units[:18] + units[:3]               # 18 occupied units, 3 of them have roommates
for t, (pid, un) in zip(TENANTS[:21], slots):
    tenant_rows.append((t, pid, un, True))
    tenant_unit[t] = (pid, un)
tenant_rows.append((5, 12, "1", True))       # landlord 5 rents at property 12 (owned by landlord 12)
tenant_unit[5] = (12, "1")
if (12, "1") not in slots:
    slots.append((12, "1"))
tenant_rows[3] = (tenant_rows[3][0], tenant_rows[3][1], tenant_rows[3][2], False)   # one past tenant kept on file
inactive = {tenant_rows[3][0]}
occupied = set(slots)
for u in unit_rows:
    u[3] = (u[0], u[1]) in occupied

# ------------------------------------------------------------------ vendor lists
by_trade = {t: [v for v in VENDORS if VENDOR_TRADE[v] == t] for t in set(VENDOR_TRADE.values())}
lv_rows, vendor_list = [], {}
for ll in LANDLORDS:
    picks = [random.choice(by_trade["Plumbing"]), random.choice(by_trade["Electrical"]),
             random.choice(by_trade["HVAC"]), random.choice(by_trade["General"])]
    if random.random() < 0.5:
        picks.append(random.choice(by_trade["Appliance"]))
    if random.random() < 0.4:   # some landlords keep a backup plumber
        extra = random.choice([v for v in by_trade["Plumbing"] if v not in picks])
        picks.insert(1, extra)
    vendor_list[ll] = picks
    for order, v in enumerate(picks, 1):
        lv_rows.append((ll, v, order))
# every vendor works for at least one landlord (Milestone 2 rule 1)
listed = {r[1] for r in lv_rows}
for v in VENDORS:
    if v not in listed:
        ll = random.choice(LANDLORDS)
        vendor_list[ll].append(v)
        lv_rows.append((ll, v, len(vendor_list[ll])))

owner_of = {p[0]: p[1] for p in property_rows}
pv_rows = []
for pid in random.sample(range(1, 23), 16):
    ll = owner_of[pid]
    for prio, v in enumerate(random.sample(vendor_list[ll], random.choice([1, 1, 2])), 1):
        pv_rows.append((pid, v, prio))

# ------------------------------------------------------------------ tickets
PROBLEMS = {
    "Plumbing": [("Kitchen sink is leaking under the cabinet", 150, 350), ("Toilet keeps running", 120, 250),
                 ("No hot water in the bathroom", 250, 900), ("Water coming through the ceiling", 400, 1500),
                 ("Bathtub drain is clogged", 120, 280), ("Pipe burst in the basement", 600, 2000)],
    "Electrical": [("Outlets in the bedroom stopped working", 150, 400), ("Breaker keeps tripping", 150, 450),
                   ("Light fixture sparks when switched on", 200, 500), ("Doorbell not working", 80, 200)],
    "HVAC": [("No heat in the apartment", 300, 1200), ("Radiator is banging and leaking", 200, 600),
             ("AC unit not cooling", 250, 900), ("Thermostat screen is blank", 120, 300)],
    "Appliance": [("Fridge is not keeping food cold", 200, 700), ("Dishwasher leaks onto the floor", 150, 450),
                  ("Dryer runs but doesn't heat", 150, 400)],
    "General": [("Front door lock is sticking", 90, 250), ("Window won't close all the way", 100, 300),
                ("Smoke detector chirping", 60, 150), ("Cabinet door fell off", 80, 200), ("Stair railing is loose", 120, 350)],
}
URG_FOR = {"Water coming through the ceiling": "Emergency", "Pipe burst in the basement": "Emergency",
           "No heat in the apartment": "High", "Light fixture sparks when switched on": "High", "No hot water in the bathroom": "High"}
ACCEPT_P = {v: random.choice([0.25, 0.4, 0.55, 0.7, 0.9]) for v in VENDORS}
REPLY_MIN = {v: random.choice([8, 15, 25, 45, 90]) for v in VENDORS}

ticket_rows, attempt_rows, assign_updates, photo_rows = [], [], [], []
quote_rows, line_rows, invoice_rows = [], [], []
LINES = {"Plumbing": ["Labor", "Replacement valve", "Supply line and fittings", "Drain snaking"],
         "Electrical": ["Labor", "New outlet and wiring", "Breaker replacement", "Fixture"],
         "HVAC": ["Labor", "Service call", "Replacement part", "Refrigerant recharge"],
         "Appliance": ["Labor", "Replacement part", "Diagnostic fee"],
         "General": ["Labor", "Materials"]}

occupied_units = sorted(occupied)
N_TICKETS = 60
# more tickets in winter (heat, frozen pipes) and midsummer (AC), Jan 2 to Oct 31 2026
MONTH_W = {1: 10, 2: 9, 3: 6, 4: 5, 5: 4, 6: 5, 7: 7, 8: 6, 9: 4, 10: 4}
dates = []
for _ in range(N_TICKETS):
    m = random.choices(list(MONTH_W), list(MONTH_W.values()))[0]
    dates.append(datetime(2026, m, random.randint(2, 28), random.randint(6, 22), random.randint(0, 59)))
dates.sort()
HEAT = {"No heat in the apartment", "Radiator is banging and leaking", "Thermostat screen is blank"}
quote_id = invoice_id = 0
for tid in range(1, N_TICKETS + 1):
    pid, un = random.choice(occupied_units)
    ll = owner_of[pid]
    reported = dates[tid - 1]
    m = reported.month
    avail = [t for t in PROBLEMS if any(VENDOR_TRADE[v] == t for v in vendor_list[ll]) or t == "General"]
    tw = {"HVAC": 5 if m in (1, 2, 3, 7, 8) else 1, "Plumbing": 4 if m in (1, 2) else 3}
    trade = random.choices(avail, [tw.get(t, 2) for t in avail])[0]
    options = PROBLEMS[trade]
    if trade == "HVAC":   # heat problems in the cold months, AC in the warm ones
        options = [p for p in options if (p[0] in HEAT) == (m in (1, 2, 3, 4, 10))] or options
    desc, lo, hi = random.choice(options)
    urgency = URG_FOR.get(desc) or random.choices(["High", "Medium", "Low"], [2, 5, 3])[0]
    residents = [t for t, u in tenant_unit.items() if u == (pid, un) and t not in inactive]
    tenant = random.choice(residents) if residents and random.random() > 0.12 else None
    est = (float(lo), float(hi)) if random.random() > 0.1 else (None, None)

    # status: recent tickets are still in progress
    if tid > N_TICKETS - 3:
        status = random.choice(["Open", "Dispatching"])
    elif tid > N_TICKETS - 7:
        status = "Assigned"
    elif tid in (9, 23, 41):
        status = "Cancelled"
    else:
        status = "Resolved"

    candidates = [v for v in vendor_list[ll] if VENDOR_TRADE[v] == trade] + \
                 [v for v in vendor_list[ll] if VENDOR_TRADE[v] == "General" and trade != "General"]
    assigned = None
    t_off = reported + timedelta(minutes=random.randint(2, 20))
    if status != "Open":
        for n, v in enumerate(candidates, 1):
            last = n == len(candidates)
            if status == "Dispatching" and n == min(2, len(candidates)):
                attempt_rows.append((tid, n, v, t_off, None, None, None))
                break
            accept = random.random() < ACCEPT_P[v] or (last and status in ("Resolved", "Assigned"))
            if status in ("Cancelled", "Dispatching"):   # nobody has accepted these yet
                accept = False
            if accept and status != "Cancelled":
                resp = t_off + timedelta(minutes=max(2, int(random.gauss(REPLY_MIN[v], REPLY_MIN[v] / 3))))
                showed = True if status == "Resolved" else (False if tid == N_TICKETS - 5 else None)
                attempt_rows.append((tid, n, v, t_off, "Accepted", resp, showed))
                assigned = v
                break
            if random.random() < 0.5:
                attempt_rows.append((tid, n, v, t_off, "Passed", t_off + timedelta(minutes=random.randint(3, 40)), None))
            else:
                attempt_rows.append((tid, n, v, t_off, "NoReply", None, None))
            t_off = t_off + timedelta(minutes=30 if urgency == "Emergency" else 120)
            if status == "Cancelled" and n == 2:
                break

    resolved = rating = None
    if status == "Resolved":
        hours = {"Emergency": random.uniform(3, 12), "High": random.uniform(10, 40),
                 "Medium": random.uniform(24, 96), "Low": random.uniform(48, 200)}[urgency]
        resolved = reported + timedelta(hours=hours)
        rating = random.choices([5, 4, 3, 2, 1], [8, 6, 2, 1, 1])[0] if tenant and random.random() > 0.15 else None

    ticket_rows.append((tid, pid, un, tenant, None, desc, trade, urgency, status, est[0], est[1], reported, resolved, rating))
    if assigned:
        assign_updates.append((tid, assigned))
    for k in range(random.choice([0, 1, 1, 2])):
        photo_rows.append((tid, f"https://photos.homerelay.example/t{tid:03d}/{k + 1}.jpg"))

    # quotes for bigger jobs, the invoice once it's resolved
    final_base = random.uniform(lo * 0.85, hi * 1.25)
    if assigned and (hi >= 300 or random.random() < 0.3):
        quoters = [(assigned, "Approved" if status == "Resolved" else "Pending")]
        others = [v for v in candidates if v != assigned]
        if others and random.random() < 0.35:
            quoters.append((others[0], "Rejected"))
        for v, qs in quoters:
            quote_id += 1
            amt = round(final_base * (1 if v == assigned else random.uniform(1.1, 1.4)), -1)
            nlines = random.choice([2, 2, 3])
            names = ["Labor"] + random.sample(LINES[trade][1:], min(nlines - 1, len(LINES[trade]) - 1))
            cuts = sorted(random.sample(range(1, int(amt // 10)), len(names) - 1))
            parts = [b - a for a, b in zip([0] + cuts, cuts + [int(amt // 10)])]
            for ln, (nm, p) in enumerate(zip(names, parts), 1):
                line_rows.append((quote_id, ln, nm, float(p * 10)))
            quote_rows.append((quote_id, tid, v, float(sum(p * 10 for p in parts)), qs, (reported + timedelta(days=30)).date()))
            if v == assigned:
                final_base = sum(p * 10 for p in parts) * random.uniform(0.95, 1.12)
    if status == "Resolved":
        invoice_id += 1
        inv_status = random.choices(["Paid", "Approved", "Pending", "Disputed"], [14, 4, 3, 1])[0]
        invoice_rows.append((invoice_id, tid, assigned, round(final_base, 2), (resolved + timedelta(days=random.randint(0, 2))).date(), inv_status))

# a handful of extra invoices so INVOICE has ~30 rows (second visit on a resolved job)
for tid, *_ in random.sample([r for r in ticket_rows if r[8] == "Resolved"], 3):
    a = dict(assign_updates)[tid]
    res = ticket_rows[tid - 1][12]
    invoice_id += 1
    invoice_rows.append((invoice_id, tid, a, round(random.uniform(80, 220), 2), (res + timedelta(days=9)).date(), "Paid"))

# ------------------------------------------------------------------ write
w("-- HomeRelay sample data, Milestone 3 Step 2 (generated by generate_data.py, seed 6700)")
w("-- Loaded parents first so every foreign key already has its target row.")
w("USE homerelay;")
w("")
w("-- Rule 2 (total specialization): each user and their role rows go in together in one transaction")
w("START TRANSACTION;")
insert("APP_USER", ["UserID", "Name", "Phone", "Email"], users)
insert("LANDLORD", ["UserID", "SubscriptionStatus", "SpendingLimit", "ApprovalRequired"], landlord_rows)
insert("VENDOR", ["UserID", "Trade", "AfterHours"], vendor_rows)
w("-- Rule 1: landlords come in with their first property and unit")
insert("PROPERTY", ["PropertyID", "LandlordID", "PropertyName", "Street", "City", "State", "Zip"], property_rows)
insert("UNIT", ["PropertyID", "UnitNumber", "QRCode", "Occupied"], [tuple(u) for u in unit_rows])
insert("TENANT", ["UserID", "PropertyID", "UnitNumber", "IsActive"], tenant_rows)
w("COMMIT;")
w("")
insert("LANDLORD_VENDOR", ["LandlordID", "VendorID", "CallOrder"], lv_rows)
insert("PREFERRED_VENDOR", ["PropertyID", "VendorID", "Priority"], pv_rows)
w("-- Tickets start unassigned, the trigger for rule 5 blocks an assignment before a vendor accepts")
insert("TICKET", ["TicketID", "PropertyID", "UnitNumber", "TenantID", "AssignedVendorID", "Description", "Trade",
                  "Urgency", "Status", "EstLow", "EstHigh", "ReportedAt", "ResolvedAt", "Rating"], ticket_rows)
insert("TICKET_PHOTO", ["TicketID", "PhotoURL"], photo_rows)
insert("DISPATCH_ATTEMPT", ["TicketID", "AttemptNo", "VendorID", "OfferedAt", "Response", "RespondedAt", "ShowedUp"], attempt_rows)
w("-- Now each ticket can point at the vendor who accepted it")
for tid, v in assign_updates:
    w(f"UPDATE TICKET SET AssignedVendorID = {v} WHERE TicketID = {tid};")
w("")
insert("QUOTE", ["QuoteID", "TicketID", "VendorID", "QuoteAmount", "QuoteStatus", "ExpiresOn"], quote_rows)
insert("QUOTE_LINE_ITEM", ["QuoteID", "LineNo", "ItemDescription", "LineAmount"], line_rows)
insert("INVOICE", ["InvoiceID", "TicketID", "VendorID", "InvoiceAmount", "InvoiceDate", "InvoiceStatus"], invoice_rows)
print("\n".join(out))
