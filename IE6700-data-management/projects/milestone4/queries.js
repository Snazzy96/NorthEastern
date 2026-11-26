// HomeRelay Milestone 4: MongoDB queries (run in MongoDB Compass, checked in mongosh)
// Database: homerelay. Collections imported from the Milestone 3 MySQL tables.
// Run the whole file with: mongosh homerelay queries.js

// Q1 Tickets that still need attention (filter, projection, sort)
// Compass Documents tab: Filter, Project, and Sort boxes
printjson(db.tickets.find(
  { Status: { $in: ["Open", "Dispatching", "Assigned"] } },
  { _id: 0, TicketID: 1, Description: 1, Trade: 1, Urgency: 1, Status: 1, ReportedAt: 1 }
).sort({ ReportedAt: 1 }).toArray());

// Q2 Bills of $500 or more since June 1 (numeric threshold and date condition)
// Compass Documents tab: Filter, Project, and Sort boxes
printjson(db.invoices.find(
  { InvoiceAmount: { $gte: 500 }, InvoiceDate: { $gte: ISODate("2026-06-01") } },
  { _id: 0, InvoiceID: 1, TicketID: 1, InvoiceAmount: 1, InvoiceDate: 1, InvoiceStatus: 1 }
).sort({ InvoiceAmount: -1 }).toArray());

// Q3 Vendor scorecard ($group, $lookup, $unwind, $project)
// Compass Aggregations tab on dispatch_attempts
printjson(db.dispatch_attempts.aggregate([
  { $group: {
      _id: "$VendorID",
      offers: { $sum: 1 },
      accepted: { $sum: { $cond: [{ $eq: ["$Response", "Accepted"] }, 1, 0] } }
  } },
  { $match: { offers: { $gte: 5 } } },
  { $lookup: { from: "vendors", localField: "_id", foreignField: "VendorID", as: "vendor" } },
  { $unwind: "$vendor" },
  { $project: {
      _id: 0, name: "$vendor.Name", trade: "$vendor.Trade", offers: 1, accepted: 1,
      acceptPct: { $round: [{ $multiply: [{ $divide: ["$accepted", "$offers"] }, 100] }, 0] }
  } },
  { $sort: { acceptPct: 1, name: 1 } }
]).toArray());

// Q4 Repair bills by size band ($switch, $group)
// Compass Aggregations tab on invoices
printjson(db.invoices.aggregate([
  { $project: {
      InvoiceAmount: 1,
      band: { $switch: {
        branches: [
          { case: { $lt: ["$InvoiceAmount", 250] }, then: "1. Under $250" },
          { case: { $lt: ["$InvoiceAmount", 500] }, then: "2. $250 to $499" },
          { case: { $lt: ["$InvoiceAmount", 1000] }, then: "3. $500 to $999" }
        ],
        default: "4. $1,000 and up"
      } }
  } },
  { $group: { _id: "$band", invoices: { $sum: 1 }, total: { $sum: "$InvoiceAmount" } } },
  { $project: { invoices: 1, total: { $round: ["$total", 2] } } },
  { $sort: { _id: 1 } }
]).toArray());
