# HomeRelay Milestone 5: Speaker Script

Read it out loud once before recording. It's written to be said, not read, so if a sentence feels stiff in your mouth, say it your way. The numbers in it all come from the real database and the Milestone 3 notebook, so keep those.

**Time budget (about 140 words a minute):**

| Part | What | Target | Words in script |
|---|---|---|---|
| I | Slides | 5:00 | ~690 (the rest is clicking and pauses) |
| II | MySQL Workbench demo | 3:50 | ~450 (the rest is clicking and results loading) |
| III | MongoDB Compass demo | 3:00 | ~320 (the rest is clicking, typing the filters, and the shell) |
| IV | Python app demo | 2:30 | ~280 (cells and charts take a few seconds each) |
| Close | Back to the last slide | 0:15 | ~30 |
| **Total** | | **~14:35** | leaves about 25 seconds of buffer under 15:00 |

Lines in *[brackets and italics]* are stage directions, don't say them. The clock marks are where you should roughly be when that section starts.

---

## Part I: Slides (0:00 to 5:00)

*[PowerPoint in Slide Show mode, full screen. Click to advance.]*

#### Slide 1, title (0:00)
Hi, I'm Alex Houston, and this is my final project presentation for DADS 6700. My project is HomeRelay, a database for rental repairs, from the moment a tenant reports a problem to the moment the vendor gets paid.

#### Slide 2, the problem (0:15)
About 46% of U.S. rental units are in small buildings, one to four units, and most of those owners handle repairs themselves. HomeRelay is a real startup I'm building for those landlords. Today their repairs run through texts, phone contacts, and a spreadsheet, and each user has a different problem. The landlord wants to know what's open, who's on it, and what it'll cost. The tenant wants to know somebody saw the report. And the vendor wants a clear offer that's easy to accept and bill.

#### Slide 3, requirements (0:55)
Here's the workflow. A tenant scans a QR code in their unit, that opens a ticket with a trade and an urgency, and the ticket gets offered to the landlord's vendors one at a time, in that landlord's calling order, until somebody accepts. Then the quote, then the invoice. The rule that shaped the whole design is the first one, every offer and response gets saved as its own record, because that history is what the vendor analytics run on.

#### Slide 4, EER (1:30)
This is the EER model from Milestone 2. I'll stick to the parts that drive the tables. Landlords, tenants, and vendors share the same contact fields, so they sit under an APP_USER superclass. It's total and overlapping, so every user has a role, and one person can have two, like a handyman who also owns a duplex. UNIT and DISPATCH_ATTEMPT are weak entity types, since unit 2B only means something inside its building. And WORKS_WITH is many to many, with the call order stored on the pair.

#### Slide 5, UML (2:05)
The UML class diagram is the same model. The weak entities show up as compositions with a qualifier, the two many to many relationships with attributes become association classes, and the yellow note has OCL rules the diagram can't draw, like only the assigned vendor can invoice a ticket.

#### Slide 6, mapping (2:25)
Now the relational model, which is the main part. For the superclass I used one table per class, all keyed on UserID, because one table with a type column can't hold someone who's both a landlord and a vendor. Weak entities take their owner's key plus their partial key, so a unit is PropertyID plus UnitNumber. One to many became a foreign key on the many side, many to many became bridge tables, photos and quote lines got their own tables, and FinalCost isn't stored, it's added up from the invoices.

#### Slide 7, relations part 1 (3:05)
That gives 14 relations. Underlined is the primary key, italic is a foreign key. The three role tables reuse UserID as both their primary key and a foreign key back to APP_USER. UNIT has the composite key, and TENANT points to it with both columns. LANDLORD_VENDOR is keyed on both IDs, and it also has a unique constraint on landlord plus call order, so a landlord can't put two vendors in the same spot.

#### Slide 8, relations part 2 (3:35)
The other six are the repair workflow. TICKET has two foreign keys that can be NULL on purpose. TenantID is empty when the landlord opened the ticket, and AssignedVendorID stays empty until someone accepts. DISPATCH_ATTEMPT is keyed on TicketID plus AttemptNo, so every offer gets its own row. Quotes and invoices each point to one ticket and one vendor.

#### Slide 9, normalization and constraints (4:00)
For normalization I started from the landlord's spreadsheet, one row per ticket. Photos and quote lines were lists in one cell, so moving them out gets to first normal form. The vendor's phone depends on the vendor, not the ticket, so vendor facts move out for second and third normal form, and all 14 end up in BCNF. In MySQL, the value rules are 20 CHECK constraints, and the rules that cross tables are five triggers, like refusing an offer to a vendor who isn't on that landlord's list.

#### Slide 10, demos (4:40)
That's the design. Next I'll switch to the live demos, nine queries in MySQL Workbench, then the MongoDB version, then the Python app. The data's synthetic, by the way, I generated it with a script.

*[Leave the slide show on slide 10, switch to Workbench with Alt+Tab.]*

---

## Part II: MySQL Workbench demo (5:00 to 8:50)

*[Workbench, connection "HomeRelay Local", m5_mysql_demo.sql open in one tab. For each query: click anywhere inside it, press Ctrl+Enter (runs just the statement under the cursor), let the result grid load, then talk. Scroll the editor so the query you're running sits near the top.]*

### Intro (5:00)
Here's Workbench, connected to my local MySQL 8.4 server. All nine queries are in this one tab, and they go from easy to hard. I'll run them one at a time.

### Q1, simple query (5:10)
*[Run Q1. 7 rows.]*
Query 1 is a simple one-table query, which tickets still need attention right now. FIELD sorts urgency by meaning instead of alphabetically, so the High ticket, a light fixture that sparks, comes first. Seven tickets are still open.

### Q2, aggregate (5:30)
*[Run Q2. 5 rows.]*
Query 2 is an aggregate. GROUP BY trade with COUNT, and SUM over a true or false test counts the emergencies. Plumbing and HVAC tie at 18 tickets, and all five emergencies are plumbing, which makes sense, water doesn't wait.

### Q3, inner join and outer join (5:55)
*[Run Q3. 10 rows. Point at tickets 56 and 58.]*
Query 3 has both kinds of join. The inner join to PROPERTY brings in the address, and the LEFT JOIN to APP_USER keeps tickets 56 and 58, which a landlord opened, so there's no tenant to match. With a plain join those two would just disappear.

### Q4, nested query (6:20)
*[Run Q4. 3 rows.]*
Query 4 is a nested query. One inner query lists every vendor who's been offered a job, the other lists everyone who's accepted one, and the outer query keeps vendors in the first list but not the second. Three vendors have never said yes.

### Q5, correlated query (6:45)
*[Run Q5. 10 rows.]*
Query 5 is correlated. The inner query reruns for every invoice, using that invoice's own trade, so each row gets compared to its own trade's average. Ten invoices came in at more than one and a half times that average, and the biggest is a 1,500 dollar plumbing job.

### Q6, greater than or equal to ALL (7:15)
*[Run Q6. 3 rows.]*
Query 6 uses greater than or equal to ALL. It counts tickets per property and keeps any property whose count is at least as big as every other one. Three properties tie at seven tickets, and that's why I used ALL instead of LIMIT 1, LIMIT would've hidden two of them.

### Q7, NOT EXISTS (7:45)
*[Run Q7. 4 rows.]*
Query 7 is NOT EXISTS. For each vendor on a landlord's list, it checks whether that landlord ever offered them a ticket. These four never got one. Dan Moreau is first on Priya Raman's list, but she hasn't had a plumbing job yet, so he's never been called.

### Q8, UNION (8:05)
*[Run Q8. 12 rows.]*
Query 8 is a UNION. The top half pulls quotes still waiting on approval, the bottom half pulls invoices that are pending or disputed, and the columns line up so it reads as one to-do list. Twelve money items are waiting on landlords, including one disputed invoice.

### Q9, subqueries in SELECT and FROM (8:30)
*[Run Q9. 10 rows.]*
Last one, query 9 has subqueries in SELECT and in FROM. The FROM subquery adds up each landlord's 2026 spend, and the two SELECT subqueries count each landlord's properties and open tickets, row by row. Paul Gagnon spent the most, and he's also a vendor, so that's the overlapping specialization from the EER showing up in real rows.

*[Switch to Compass.]*

---

## Part III: MongoDB Compass demo (8:50 to 11:50)

*[Compass already open and connected to HomeRelay Local (mongodb://localhost:27017). m5_mongodb_demo.js open in Notepad behind Compass, so you can Alt+Tab over and copy each query. The Filter, Project, and Sort text for Q1 and Q2 is in the comment lines right above each query.]*

### Intro and collections (8:50)
*[Click homerelay in the left sidebar. The collections list shows the document counts.]*
This is MongoDB Compass, connected to MongoDB on my laptop. For Milestone 4 I moved six of the MySQL tables into a database called homerelay, so here are the collections, 20 landlords, 22 properties, 20 vendors, 60 tickets, 89 dispatch attempts, and 53 invoices. It's the same data as MySQL.

### One document (9:15)
*[Click properties. Documents tab, list view. Expand the address on the first document.]*
Here's a property. In MySQL the street, city, state, and ZIP were four columns. Here they're one embedded address, since they always travel together. Vendors and tickets kept their own collections though, so a vendor's phone still lives in one place.

### Q1, simple query (9:40)
*[Still on properties. Paste the Q1 Filter, click Options, paste the Project, click Find. 2 documents.]*
Query 1 is the simple one, which properties are in Quincy. The filter uses dot notation, address.city, to reach inside the embedded address. Two come back, and property 22 has no PropertyName at all. In MySQL that was a NULL, here the field just isn't there.

### Q2, multiple conditions (10:10)
*[Click tickets, Documents tab. Paste the Q2 Filter, Project, and Sort, click Find, switch to Table view. 4 documents.]*
Query 2 has three conditions. Trade is plumbing or HVAC, urgency is Emergency or High, and the tenant rated the job 3 or lower. Four tickets match. Look at the vendor column, vendor 20 is on two of them, and that's Paul Gagnon, a general handyman, not a plumber. Vendor 37 is a handyman too. So for urgent water and heat jobs, a landlord probably wants a real tradesperson first on the list.

### Q3, aggregate (10:50)
*[Hover over HomeRelay Local in the sidebar, click the >_ icon, "Open MongoDB shell". Type use homerelay, Enter. Paste Q3, Enter. 4 documents.]*
The last one is an aggregate, in the shell built into Compass. It keeps the resolved tickets, groups them by urgency, and averages the hours from report to fix with dateDiff, plus the tenant rating. Emergencies get fixed in about six and a half hours, High in about a day, and Low takes about six days, so the urgency levels are working. Tenants who didn't rate are just left out of that average.

### Wrap (11:35)
So I'd keep MySQL as HomeRelay's main database, since the foreign keys and triggers protect the dispatch rules. MongoDB fits the looser data, like photos and quote lines that could sit inside the ticket as arrays.

*[Switch to Jupyter.]*

---

## Part IV: Python app demo (11:50 to 14:20)

*[Jupyter, Houston_Milestone3_HomeRelay_App.ipynb, kernel already restarted with outputs cleared. Run each cell with Shift+Enter as you get to it.]*

### Setup cells (11:50)
*[Run the imports cell, then the connection cell. Point at "Connected: True".]*
The last part is the Python app, the notebook from Milestone 3. It connects to the same MySQL database with mysql-connector-python, as homerelay_app, a user I made that can only run SELECT, since a reporting app shouldn't be able to change data.
*[Run the run_query cell.]*
This helper runs a query and loads the result into a pandas DataFrame, and each query below feeds one chart.

### Query 1 and the line chart (12:15)
*[Run the Query 1 cell, then the plot cell. Point at the March peak.]*
Query 1 counts tickets per month. On the chart, tickets spike in March, twelve of them, and five of those are HVAC, the end-of-winter heating calls. So the practical read for a landlord is to get the heat serviced in the fall.

### Query 2 and the bar chart (12:45)
*[Run the Query 2 cell and its plot. Point at the subquery in FROM, then the n labels.]*
Query 2 is average final cost by trade. FinalCost isn't stored, so the subquery in FROM adds up each ticket's invoices first. HVAC averages about 556 dollars and plumbing about 509, roughly twice a handyman job. I put n on each bar because appliance only has three tickets, so I wouldn't trust that bar much.

### Query 3 and the horizontal bar chart (13:20)
*[Run the Query 3 cell and its plot. Point at the red bars.]*
Query 3 is each vendor's acceptance rate. Red bars are vendors who take fewer than half their offers. Tony Amato took none of six. Every pass costs time, since the next vendor only hears about the job after that, so these three should move down the call order.

### Query 4 and the scatter plot (13:50)
*[Run the Query 4 cell, the plot, and the percent cell. Point above the dashed line.]*
Query 4 compares each ticket's first estimate to what it really cost. Above the dashed line means it cost more than the middle of the estimate. 27% of tickets came in above the top of their whole range, and the worst misses are HVAC jobs estimated around 575 dollars that came in between 750 and 1,200.
*[Run the close-connection cell.]*
That's the app, four queries and four charts straight off the MySQL database.

---

## Close (14:20 to 14:35)

*[Alt+Tab back to PowerPoint, go to slide 11.]*

#### Slide 11, closing
So that's HomeRelay, from an EER and UML model to 14 tables in MySQL, a MongoDB version, and an app that answers real landlord questions. Thanks for watching.

*[Stop recording.]*
