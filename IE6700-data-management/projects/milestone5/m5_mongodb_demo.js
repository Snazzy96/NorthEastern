// HomeRelay Milestone 5: MongoDB demo (Part III of the video)
// Database: homerelay on mongodb://localhost:27017 (built in Milestone 4, 6 collections, 264 documents)
// Run the whole file to check it:  mongosh --quiet homerelay m5_mongodb_demo.js
//
// During the recording: Q1 and Q2 go in the Compass Documents tab (Filter / Project / Sort boxes,
// the exact text is in the comment above each one). Q3 gets pasted into the MongoDB shell tab in Compass,
// after typing: use homerelay

// ---- S1 Show the collections and how many documents each one has
// (in the Compass shell you can also just type: show collections)
print("-- S1 Collections and document counts");
db.getCollectionNames().sort().forEach(c => print(c.padEnd(18), db[c].countDocuments()));

// ---- S2 One property, to show the embedded address (it was 4 columns in the MySQL PROPERTY table)
print("-- S2 One property document (embedded address)");
printjson(db.properties.findOne({ PropertyID: 1 }, { _id: 0 }));

// ---- Q1 Simple query: which of our properties are in Quincy?
// Collection: properties
// Filter:  { "address.city": "Quincy" }
// Project: { _id: 0, PropertyID: 1, PropertyName: 1, address: 1 }
print("-- Q1 Simple query: properties in Quincy");
printjson(db.properties.find(
  { "address.city": "Quincy" },
  { _id: 0, PropertyID: 1, PropertyName: 1, address: 1 }
).toArray());

// ---- Q2 More complex query (three conditions): urgent water and heat jobs the tenant rated 3 or lower
// Collection: tickets
// Filter:  { Trade: { $in: ["Plumbing", "HVAC"] }, Urgency: { $in: ["Emergency", "High"] }, Rating: { $lte: 3 } }
// Project: { _id: 0, TicketID: 1, Description: 1, Trade: 1, Urgency: 1, AssignedVendorID: 1, Rating: 1 }
// Sort:    { Rating: 1, TicketID: 1 }
print("-- Q2 Multiple conditions: urgent plumbing/HVAC jobs rated 3 or lower");
printjson(db.tickets.find(
  { Trade: { $in: ["Plumbing", "HVAC"] }, Urgency: { $in: ["Emergency", "High"] }, Rating: { $lte: 3 } },
  { _id: 0, TicketID: 1, Description: 1, Trade: 1, Urgency: 1, AssignedVendorID: 1, Rating: 1 }
).sort({ Rating: 1, TicketID: 1 }).toArray());

// ---- Q3 Aggregate: for resolved tickets, how fast does each urgency level get fixed, and how happy were tenants?
// Paste into the Compass MongoDB shell tab (after: use homerelay)
print("-- Q3 Aggregate: resolved tickets by urgency, hours to fix and rating");
printjson(db.tickets.aggregate([
  { $match: { Status: "Resolved" } },
  { $group: {
      _id: "$Urgency",
      tickets: { $sum: 1 },
      avgHoursToFix: { $avg: { $dateDiff: { startDate: "$ReportedAt", endDate: "$ResolvedAt", unit: "hour" } } },
      avgRating: { $avg: "$Rating" }
  } },
  { $project: { _id: 0, urgency: "$_id", tickets: 1,
      avgHoursToFix: { $round: ["$avgHoursToFix", 1] }, avgRating: { $round: ["$avgRating", 1] } } },
  { $sort: { avgHoursToFix: 1 } }
]).toArray());
