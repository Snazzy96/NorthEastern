# Problem 2. Chapter 3, 3.3E (Pizza Delivery with Entertainment)

## EER model

[Figure: p2_eer.png]

### How I built it

**USER and its three roles.** Every account holder is a USER (unique UserID, name, address, birthday). After signing up, users pick one of three options, so USER specializes into BUSINESS_OWNER (LinkedIn account), HUNGRY_CUSTOMER (delivery address) and ENTERTAINER (stage name, short bio, price per 30 minutes). I made it **total**, since the app makes every user choose an option, and **overlapping**, since nothing in the case stops a restaurant owner from also ordering a pizza or an entertainer from being a customer. If the client confirmed a user can only ever pick one, I'd switch it to disjoint.

**Restaurants and pizzas.** A business owner owns 0..N restaurants and each restaurant has exactly one owner (1..1). The case doesn't give restaurants an identifier, so I added RestaurantID as a surrogate key. Opening hours are **multi-valued** (different hours on different days). PIZZA is a **weak entity** owned by PIZZA_RESTAURANT through the identifying relationship OFFERS. The case is clear that two margaritas from different restaurants are different pizzas even at the same price, so the pizza name is only a partial key, and the full key borrows the restaurant. Crust structure and price are normal attributes.

**Orders.** A hungry customer places 0..N orders, and each order belongs to exactly one customer (1..1). ORDER has its own OrderID plus order date/time, latest delivery time and number of people. CONTAINS links ORDER to PIZZA: an order is for 1..N pizzas, a pizza can be in 0..N orders, and I put Quantity on the relationship so "3 margaritas" doesn't need three rows.

**Entertainment orders.** ENTERTAINMENT_ORDER is a **partial** specialization of ORDER (not every order is one) that adds entertainment type and duration. Each one is fulfilled by exactly one entertainer (1..1), and an entertainer can fulfill 0..N.

**Where entertainers work.** WORKS_FOR is many-to-many between ENTERTAINER and PIZZA_RESTAURANT, and availability sits on the relationship as a multi-valued AvailableDays attribute, because an entertainer can be free Mondays at one restaurant and Fridays at another. It doesn't belong on ENTERTAINER alone.

### Limitations of the EER model
1. **Matching the entertainer to the order isn't enforced.** Nothing makes the entertainer on an entertainment order actually work for the restaurant the pizzas come from, or be available on that day.
2. **One restaurant per order isn't enforced.** In practice one delivery comes from one restaurant, but CONTAINS allows pizzas from several restaurants in the same order. If the app needs that rule, it has to be documented next to the diagram.
3. **Time rules.** Latest delivery time should be after the order time, and number of people and quantity should be at least 1. ER can't express ranges or comparisons between attributes.
4. **Derived values aren't modeled.** The entertainment price depends on duration times the entertainer's price per 30 minutes, and the order total depends on quantity times price. I could add them as derived attributes, but the formulas themselves aren't part of the diagram.
5. **Price history.** If a restaurant changes a pizza's price, old orders would show the new price, since the model only stores the current one.
6. **The role choice.** The total specialization says every user has a role, but it can't capture the sign-up flow (a user picking a role at a specific moment).

## UML class diagram

[Figure: p2_uml.png]

### How it maps from the EER model
- The USER specialization becomes a generalization with **{complete; overlap}**, and EntertainmentOrder generalizes to Order with **{partial}**.
- PIZZA as a weak entity becomes a **qualified association** PizzaRestaurant[name] to Pizza (at most one pizza per name in a restaurant), drawn as a **composition** because a pizza belongs to exactly one restaurant and goes away with it.
- The two relationship attributes become **association classes**: OrderLine (quantity) on Order to Pizza, and Availability (days) on Entertainer to PizzaRestaurant.
- openingHours stays a multi-valued variable with multiplicity [1..*]. Multiplicities go on the far end, so "HungryCustomer 1 ... * Order" means each order has one customer.

### What UML handles better, and its limitations
- **OCL closes the biggest EER gap.** The note on the diagram has an invariant saying every pizza on an entertainment order must come from a restaurant the entertainer works for, and one saying the latest delivery time has to be after the order time.
- **Still awkward:** checking the entertainer's available day against the order date needs the day of the week from a DateTime, which OCL can express but it gets messy, and in practice I'd leave it to the app. The one-restaurant-per-order rule would need another OCL invariant.
- **No keys again.** UML drops the key attributes, so OrderID and UserID being unique, and RestaurantID itself, are documentation rather than part of the diagram.
- **Methods are possible but not needed yet.** A real build would probably add something like calculateTotal() on Order, which is a place UML can go that EER can't, but the case doesn't ask for any behavior.
