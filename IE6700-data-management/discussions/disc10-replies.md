# Disc 10 replies

## Reply 1, Jen-Hsuan Peng (entry 13267630)

Hi Jen-Hsuan, I went with EXISTS for the both-services question, but your INTERSECT idea reads cleaner, and MySQL supports it in version 8.0.31 and up. It would just be the lead customer IDs from the hailing table INTERSECT the customer IDs from the shared ride table, which says "in both lists" almost word for word. I also liked the accident cost idea, since it ties the query to an actual fleet decision. One thing I'd think about is what the average is compared against. If it's every car's average across the whole fleet, the subquery runs once and isn't really correlated. It becomes correlated when the inner query depends on the outer row, like comparing each accident's damage to the average for that same car, which would flag the unusually expensive accidents per car (Lemahieu et al., 2018). Which version were you picturing?

## Reply 2, Rita Mildred Nabweteme (entry 13267746)

Hi Rita, we both ended up at UNION ALL for counting rides across the two tables, and I like that you tagged each row with a ride type first, since the SUM(CASE ...) step then gets both counts in one pass instead of two separate queries. Two small things I'd check before running it. A couple of the string literals are missing their closing quote ('hailing and 'sharing in the subquery), and ride_sharing and ride_hailing in the THEN lines need quotes too, otherwise MySQL reads them as column names. Curly quotes from a word processor can also trip it up, so straight quotes are safer. The other is the design. In my schema a shared ride has several riders, so the customer IDs live in a separate table instead of on the ride itself, and the shared half of the UNION would pull from there. How did you store riders on a shared ride?
