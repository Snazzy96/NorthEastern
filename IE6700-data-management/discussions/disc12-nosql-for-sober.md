# Disc 12 initial post: Choosing a NoSQL DBMS for Sober (DRAFT, not posted)

Prompt: Sober goes global and moves to a horizontally scalable NoSQL database. How would you choose a NoSQL DBMS? Which is a better fit for Sober, MongoDB or Neo4j? 200-400 words.
Due: initial post Thu Dec 3 11:59 pm ET (Fri Dec 4 12:59 pm KST), replies Dec 6.
Body word count (excluding the reference list): see bottom.

---

I'd choose a NoSQL DBMS for Sober the way I'd pick any tool, by starting with the queries the app runs thousands of times a minute and checking which data model answers them without joins. Chapter 11 is clear that "NoSQL" covers very different systems, so the label alone doesn't narrow much. The checks I'd run are how the data is shaped and queried, how easily it splits across servers, and how much consistency each kind of record actually needs.

For Sober's core workload, MongoDB is the better fit. The textbook's Sober scenario blames its slowdown on joins across normalized tables while thousands of people hail cabs at once. In my Module 8 schema a shared ride is spread across RIDE, RIDE_SHARING, SHARED_RIDE_CUSTOMER, and CAR. In MongoDB that becomes one ride document with the car details and an embedded array of riders and their negotiated fees, so the app reads or writes one document instead of four tables. A document store hashes each item's key to decide which server holds it, so ride documents spread across shards as Sober adds servers in new countries. The flexible schema also lets the mobile team add beta feature fields without waiting on the database administrators.

It also fixes a rule my relational design couldn't hold. The ten-passenger cap was a row count, so it needed a trigger. With the riders in one document, an update can add a rider only when the array has fewer than ten, all in a single write.

Neo4j is great when the relationships are the question, like which customers keep sharing rides together. But splitting a graph across servers cuts the edges between them, so Neo4j mostly scales by copying the whole graph to more servers, which helps reads more than the constant writes of a global ride app. The textbook lands in the same place, MongoDB for live operations and a graph database later for marketing analysis (Lemahieu et al., 2018, Chapter 11).

The tradeoff is consistency. Most NoSQL systems give up ACID for BASE and eventual consistency, so like the textbook I'd keep payments and fees on the relational database and let MongoDB handle bookings and ride status.

Would anyone shard rides by city instead of a hashed key?

Reference
Lemahieu, W., vanden Broucke, S., & Baesens, B. (2018). Principles of database management: The practical guide to storing, managing and analyzing big and small data. Cambridge University Press.

---

Body word count: 373 (post text only, excluding the reference list and this header). voice-check lists (TELLS + SLOP) + semicolon/heading/bold scan: CLEAN.
