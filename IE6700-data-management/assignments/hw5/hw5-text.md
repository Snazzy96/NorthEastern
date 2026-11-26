NOTE: I ran every query in the textbook's online playground (pdbmbook.com/playground), using the Restaurants database for the MongoDB problems and the Beer and Book club databases for the Cypher problems. Before writing anything I looked at a few documents and nodes in each one to get the real field names. Every output below is copied from the playground. A couple of the results are long, so I laid those tables out in side-by-side columns to save space.

# Problem 1: Chapter 11, Exercise 11.5E

> Besides map-reduce, MongoDB has an "aggregate" command that runs a pipeline of stages (filtering, limiting, grouping, and sorting). Could the query below be written as an aggregate command instead of a map-reduce pipeline? For which types of queries would aggregation become harder in MongoDB?

```code 11.5E SQL
SELECT genre, SUM(nrPages) FROM books
GROUP BY genre
ORDER BY genre
```

Yes. This query only groups, sums, and sorts, and the aggregation pipeline has a stage for each of those, so it doesn't need map-reduce at all. Assuming each book document has a genre and an nrPages field like the books in the chapter:

```code 11.5E aggregate
db.books.aggregate([
  { $group: { _id: "$genre", totalPages: { $sum: "$nrPages" } } },
  { $sort: { _id: 1 } }
]);
```

The `$group` stage does the job of GROUP BY. Its `_id` is the field we group on, and `$sum` adds up nrPages inside each group, which is the same work the reduce function does in the map-reduce version. `$sort` with `_id: 1` puts the genres in A to Z order like ORDER BY genre. It's the same kind of `$group` query the book runs in Section 11.3.2 to total pages per author.

The playground doesn't have a books collection, so I made a small one in my playground session using the page counts from the book's map-reduce walkthrough in Section 11.3.3 (education 120, 200, and 20, thriller 100, drama 500, fantasy 20 and 10). I ran the query and then dropped the collection.

```table
_id | totalPages
drama | 500
education | 340
fantasy | 30
thriller | 100
```

These are the same totals the book's map-reduce example ends up with. Aggregation gets harder in a few kinds of queries:

1. When the data is spread over more than one collection. Document stores don't have relations between collections like tables do (Section 11.3.3), and every stage works on the documents coming out of the stage before it. MongoDB does have a `$lookup` stage that pulls in matching documents from a second collection, but the more collections a query needs, the more it turns into the relational joins document stores were built to avoid.
2. When the calculation isn't one of MongoDB's built in operators. Aggregation only gives you the operators that ship with it (`$sum`, `$avg`, `$max`, and so on). With map-reduce you write the map and reduce functions yourself in JavaScript, so any logic works. Exercise 11.2E is a good example: the map function has to emit a record for every pair of people someone follows, which is an easy loop in JavaScript but awkward to build out of fixed stages.
3. When the data is nested. If each book has a list of genres, like the books in the chapter's map-reduce example, each book first has to be split into one document per genre (MongoDB's `$unwind` stage) before `$group` can count it under every genre. In a map function that's just a forEach over this.genres.

# Problem 2: Restaurants database, "people" collection

The people collection has one document per rating, with name, restaurant_id, and rating fields. There are 125 documents covering 98 different restaurants, and every rating is a whole number from 3 to 6.

## (a) Average rating for each restaurant_id without map-reduce

```code 2a
db.people.aggregate([
  { $group: { _id: "$restaurant_id", averageRating: { $avg: "$rating" } } },
  { $sort: { _id: 1 } }
]).toArray();
```

`$group` puts all the ratings with the same restaurant_id into one group and `$avg` averages the rating field inside each group, so it works like `SELECT restaurant_id, AVG(rating) FROM people GROUP BY restaurant_id` in SQL. In the output, `_id` is the restaurant_id because that's the field we grouped on. `$sort` just orders the restaurants by id. The playground only shows the first 20 documents of a result and then asks you to type "it" for more, so I added `.toArray()` at the end to get all 98 back at once.

With 125 ratings over 98 restaurants, at least 71 restaurants only have one rating, so for most of them the average is just that one rating. The decimals like restaurant 51 (4.666...) are the ones with several ratings.

```table cols=3 @outputs/t2a.txt
```

## (b) Highest rating for each restaurant_id with map-reduce

```code 2b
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
```

This follows the map and reduce prototypes the book gives for MongoDB in Section 11.3.3. The map function runs once for each document and emits the restaurant_id as the key and that document's rating as the value. MongoDB then groups the emitted values by key and hands each restaurant's list of ratings to the reduce function, which walks through the list and keeps the biggest one. It's basically exercise 11.1E, a MAX instead of the AVG and SUM examples in the chapter.

The reduce function returns one number, the same kind of value the map function emits. That matters because of the two rules the book gives for reduce: it has to output the same structure as map, and it has to give the right answer even if MongoDB calls it more than once on partial results. The max of a few partial maxes is still the overall max, so both rules hold, which makes this easier than the book's average example where the reduce had to carry a count along. `out: { inline: 1 }` shows the results on screen instead of writing them into a new collection.

The playground runs MongoDB 8.2, so it printed "DeprecationWarning: Collection.mapReduce() is deprecated. Use an aggregation instead." above the results, but the query still ran fine. Each row came back as `{ _id: restaurant_id, value: highest rating }` in no particular order, so I sorted the table below by restaurant_id to make it easier to read. To double check it, I ran the same thing as an aggregate with `$max` and got the same 98 values.

```table cols=3 @outputs/t2b.txt
```

# Problem 3: Restaurants database, "restaurants" collection

The restaurants collection has 259 documents with the fields _id, address, location, name, outcode, postcode, rating, and type_of_food.

## (a) Count of restaurants for each location with map-reduce

```code 3a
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
```

This is the same pattern as the book's word count example. The map function emits each restaurant's location with a 1, and the reduce function adds up the 1s for each location. The reduce returns a number just like the map emits, so adding up partial totals still gives the right total. Every document gets emitted on its own, which means the two identical 23rd Street Pizza documents (_id 3 and 4) both count and Fallowfield comes back as 2, the way the question wants.

The result has 147 locations and the counts add up to 259, so every restaurant was counted once. London has the most at 37, then Birmingham with 9. Like in 2(b), mapReduce returned the rows unsorted and with the playground's deprecation warning on top, so I sorted the table alphabetically by location.

Precautions: location is free text, so a couple of places are spelled two ways and get counted separately, 'Tyne and Wear' and 'Tyne And Wear' (1 each), and 'West Bromich' (2) and 'West Bromwich' (1). I left the counts the way the data has them, since the question asks for a count per location value, but on real data I would clean those up first.

```table cols=3 @outputs/t3a.txt
```

## (b) Type of food with the highest average rating without map-reduce

```code 3b
db.restaurants.aggregate([
  { $group: { _id: "$type_of_food", averageRating: { $avg: "$rating" } } },
  { $group: { _id: "$averageRating", types_of_food: { $push: "$_id" } } },
  { $sort: { _id: -1 } },
  { $limit: 1 }
]);
```

The first `$group` averages the rating for each type_of_food, same idea as 2(a). My first version just sorted those averages from high to low and kept the top one with `$limit: 1`, and the playground returned only Mexican at 5.5. When I took the limit off, four types were tied at 5.5 (Bangladeshi, Breakfast, Burgers, and Mexican), so `$limit: 1` was just picking one of them. To return every type tied for the top, the second `$group` groups the types by their average, and `$push` puts the names that share the same average into one list. Sorting that by average from high to low and keeping the first group gives the highest average along with every type that has it.

```table
_id | types_of_food
5.5 | [ 'Mexican', 'Burgers', 'Bangladeshi', 'Breakfast' ]
```

Four restaurants have the text 'Not yet rated' as their rating instead of a number. `$avg` skips values that aren't numbers, so those restaurants don't pull their type's average down to 0. Breakfast is one of them, it has two restaurants but only one is rated, so its 5.5 comes from a single rating. Bangladeshi and Mexican also have just one rated restaurant each, and Burgers has two. So these four really are the highest averages, but they're based on very few restaurants. The best average among types with more than two rated restaurants is Curry, at about 5.07 over 92 rated restaurants.

# Problem 4: Beer database (Cypher)

Running `MATCH (a)-[r]->(b)` on the whole graph showed how it's laid out: `(Person)-[:LIKES]->(Beer)`, `(Beer)-[:ISTYPE]->(BeerType)`, and `(Brewery)-[:BREWS]->(Beer)`. Beer nodes have name, alcohol, and year properties, and Person, BeerType, and Brewery nodes only have a name. The people are stored by first name, so Seppe is 'Seppe' and Bart is 'Bart'.

## (a) Beer types that Seppe liked

```code 4a
MATCH (p:Person)-[:LIKES]->(b:Beer)-[:ISTYPE]->(t:BeerType)
WHERE p.name = 'Seppe'
RETURN DISTINCT t.name AS beerType
ORDER BY beerType;
```

The pattern starts at Seppe, follows LIKES to every beer he liked, then follows ISTYPE to each beer's type. DISTINCT matters here because Seppe liked several beers of the same type (seven abdij beers, for example), and without it each type would show up once for every beer.

```table
beerType
abdij
amber
blond
bruin
geuze
tripel
wit
```

## (b) Beer types that both Seppe and Bart liked

```code 4b
MATCH (s:Person)-[:LIKES]->(:Beer)-[:ISTYPE]->(t:BeerType),
      (b:Person)-[:LIKES]->(:Beer)-[:ISTYPE]->(t)
WHERE s.name = 'Seppe' AND b.name = 'Bart'
RETURN DISTINCT t.name AS beerType
ORDER BY beerType;
```

Both patterns end at the same variable `t`, so a type only comes back if there's a path to it from Seppe and also a path to it from Bart, which basically makes it an intersection. They don't have to have liked the same beer, just a beer of that type. Seppe's seven types from 4(a) and Bart's eight types overlap on these four. I also checked the stricter reading where they both like the same beer, and they only share one, De Koninck Triple d'Anvers, which is a blond. I went with the type reading since the question asks about beer types.

```table
beerType
abdij
blond
tripel
wit
```

## (c) Name, year, and type of the beers brewed by Brouwerij Lupus that Seppe liked

```code 4c
MATCH (br:Brewery)-[:BREWS]->(b:Beer)<-[:LIKES]-(p:Person),
      (b)-[:ISTYPE]->(t:BeerType)
WHERE br.name = 'Brouwerij Lupus' AND p.name = 'Seppe'
RETURN b.name AS name, b.year AS year, t.name AS type;
```

The beer sits in the middle of the first pattern, with Brouwerij Lupus brewing it on one side and Seppe liking it on the other, and the second pattern picks up its type. Brouwerij Lupus brews five beers in the database (Wolf 6, Wolf 8, Wolf 9, Wolf Carte Blanche, and Odlo Hivernum), and Wolf 6 is the only one Seppe liked.

```table
name | year | type
Wolf 6 | 2015 | blond
```

# Problem 5: Book club database (Cypher)

This is the book club graph from Section 11.5.2, with Reader, Book, and Genre nodes connected by FRIEND_OF, LIKES, and IS_GENRE. The question calls the friendship relationship FRIENDS_OF, but in the playground it's FRIEND_OF, so that's what the queries use. The book also points out that the direction used in the CREATE statements doesn't matter for this graph, so the FRIEND_OF patterns below have no arrow and pick up a friendship no matter which way it was stored.

## (a) Count of all of Bart Baesens's friends, only if at least one FRIEND_OF relationship exists

```code 5a
MATCH (user:Reader)-[:FRIEND_OF]-(friend:Reader)
WHERE user.name = 'Bart Baesens'
RETURN user.name AS name, count(friend) AS NumberOfFriends;
```

The wording comes from option (a) of multiple choice question 11.8. I used a plain MATCH because it only returns a row when the whole pattern is found, so if Bart had no FRIEND_OF relationships the query would return nothing at all, which is the "only if at least one exists" part. An OPTIONAL MATCH, like the one in 11.8, would still return a row with a count of 0 when nothing matches. I don't need a GROUP BY because Cypher groups by every returned column that isn't an aggregate, so `count(friend)` is counted per name. Bart's four friends are Seppe vanden Broucke, Wilfried Lemahieu, Jenny Jennifers, and Mike Smith.

```table
name | NumberOfFriends
Bart Baesens | 4
```

## (b) All friends that have more than one book in common

```code 5b
MATCH (r1:Reader)-[:FRIEND_OF]-(r2:Reader),
      (r1)-[:LIKES]->(b:Book)<-[:LIKES]-(r2)
WHERE r1.name < r2.name
WITH r1, r2, count(b) AS commonBooks
WHERE commonBooks > 1
RETURN r1.name AS friend1, r2.name AS friend2, commonBooks
ORDER BY commonBooks DESC;
```

The first pattern finds two readers who are friends, and the second finds a book they both like. WITH counts the common books for each pair before the second WHERE, because like the book shows with common_genres, you can't filter on a count in a WHERE that comes before the count is defined. Since the friendship pattern has no direction, every pair matches twice (Bart with Wilfried, then Wilfried with Bart), so `r1.name < r2.name` keeps only one of the two. Bart and Wilfried share My First Book, Where are my Keys?, and A Kiss too Far, and Bart and Seppe share My First Book and Database Management. That lines up with the book's common_likes example for Bart. The other pairs of friends have one book in common or none, so they drop out.

```table
friend1 | friend2 | commonBooks
Bart Baesens | Wilfried Lemahieu | 3
Bart Baesens | Seppe vanden Broucke | 2
```

## (c) Genres the friends of Seppe vanden Broucke like, with how many times they liked a book of that genre

```code 5c
MATCH (me:Reader)-[:FRIEND_OF]-(friend:Reader)-[:LIKES]->(b:Book)-[:IS_GENRE]->(g:Genre)
WHERE me.name = 'Seppe vanden Broucke'
RETURN g.name AS genre, count(*) AS timesLiked
ORDER BY timesLiked DESC;
```

The pattern goes from Seppe to each of his friends, to every book that friend likes, to each genre of that book. `count(*)` counts one row per friend, book, and genre, so each time a friend liked a book in a genre adds one to that genre, and Cypher groups by genre on its own. A book with more than one genre counts once for each of them, so A Kiss too Far adds one to humor, romance, and thriller. Seppe's friends are Bart, Elvis, Marc, Robert, and Wilfried, and thriller and detective are tied at 5.

```table
genre | timesLiked
humor | 10
education | 9
romance | 6
thriller | 5
detective | 5
fantasy | 2
```

# Reference

REF: Lemahieu, W., vanden Broucke, S., & Baesens, B. (2018). *Principles of database management: The practical guide to storing, managing and analyzing big and small data*. Cambridge University Press. https://doi.org/10.1017/9781316888773

REF: Lemahieu, W., vanden Broucke, S., & Baesens, B. (n.d.). *Online playground*. Principles of Database Management. Retrieved November 27, 2026, from https://www.pdbmbook.com/playground
