// HW5 MongoDB queries, run in https://www.pdbmbook.com/playground (Restaurants database, MongoDB 8.2.12)
// 11.5E ran against a temporary db.books test collection that was dropped afterward

// 11.5E SQL
SELECT genre, SUM(nrPages) FROM books
GROUP BY genre
ORDER BY genre

// 11.5E aggregate
db.books.aggregate([
  { $group: { _id: "$genre", totalPages: { $sum: "$nrPages" } } },
  { $sort: { _id: 1 } }
]);

// 2a
db.people.aggregate([
  { $group: { _id: "$restaurant_id", averageRating: { $avg: "$rating" } } },
  { $sort: { _id: 1 } }
]).toArray();

// 2b
db.people.mapReduce(
  function() {
    emit(this.restaurant_id, this.rating);
  },
  function(restaurant_id, ratings) {
    var highest = ratings[0];
    ratings.forEach(function(r) {
      if (r > highest) highest = r;
    });
    return highest;
  },
  { out: { inline: 1 } }
);

// 3a
db.restaurants.mapReduce(
  function() {
    emit(this.location, 1);
  },
  function(location, counts) {
    var total = 0;
    counts.forEach(function(c) {
      total += c;
    });
    return total;
  },
  { out: { inline: 1 } }
);

// 3b
db.restaurants.aggregate([
  { $group: { _id: "$type_of_food", averageRating: { $avg: "$rating" } } },
  { $group: { _id: "$averageRating", types_of_food: { $push: "$_id" } } },
  { $sort: { _id: -1 } },
  { $limit: 1 }
]);

