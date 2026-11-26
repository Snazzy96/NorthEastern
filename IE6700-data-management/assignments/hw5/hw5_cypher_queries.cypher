// HW5 Cypher queries, run in https://www.pdbmbook.com/playground (4 = Beer database, 5 = Book club database)

// 4a
MATCH (p:Person)-[:LIKES]->(b:Beer)-[:ISTYPE]->(t:BeerType)
WHERE p.name = 'Seppe'
RETURN DISTINCT t.name AS beerType
ORDER BY beerType;

// 4b
MATCH (s:Person)-[:LIKES]->(:Beer)-[:ISTYPE]->(t:BeerType),
      (b:Person)-[:LIKES]->(:Beer)-[:ISTYPE]->(t)
WHERE s.name = 'Seppe' AND b.name = 'Bart'
RETURN DISTINCT t.name AS beerType
ORDER BY beerType;

// 4c
MATCH (br:Brewery)-[:BREWS]->(b:Beer)<-[:LIKES]-(p:Person),
      (b)-[:ISTYPE]->(t:BeerType)
WHERE br.name = 'Brouwerij Lupus' AND p.name = 'Seppe'
RETURN b.name AS name, b.year AS year, t.name AS type;

// 5a
MATCH (user:Reader)-[:FRIEND_OF]-(friend:Reader)
WHERE user.name = 'Bart Baesens'
RETURN user.name AS name, count(friend) AS NumberOfFriends;

// 5b
MATCH (r1:Reader)-[:FRIEND_OF]-(r2:Reader),
      (r1)-[:LIKES]->(b:Book)<-[:LIKES]-(r2)
WHERE r1.name < r2.name
WITH r1, r2, count(b) AS commonBooks
WHERE commonBooks > 1
RETURN r1.name AS friend1, r2.name AS friend2, commonBooks
ORDER BY commonBooks DESC;

// 5c
MATCH (me:Reader)-[:FRIEND_OF]-(friend:Reader)-[:LIKES]->(b:Book)-[:IS_GENRE]->(g:Genre)
WHERE me.name = 'Seppe vanden Broucke'
RETURN g.name AS genre, count(*) AS timesLiked
ORDER BY timesLiked DESC;

