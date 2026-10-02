"""HW1 Problem 2 (Lemahieu 3.3E, Pizza Delivery with Entertainment): EER model + UML class diagram."""
from diagram_lib import Canvas

# ---------------- EER ----------------
c = Canvas(24, 17, "Problem 2 (3.3E) Pizza Delivery with Entertainment: EER model")
c.entity("USER", 12.0, 15.2)
c.entity("BUSINESS_OWNER", 3.6, 11.4)
c.entity("ENTERTAINER", 12.0, 11.4)
c.entity("HUNGRY_CUSTOMER", 20.0, 11.4)
c.spec("USER", ["BUSINESS_OWNER", "ENTERTAINER", "HUNGRY_CUSTOMER"], 12.0, 13.4, disjoint=False, total=True)

c.rel("OWNS", 3.6, 9.1)
c.entity("PIZZA_RESTAURANT", 3.6, 6.6)
c.rel("WORKS_FOR", 7.9, 9.0)
c.rel("FULFILLS", 12.0, 7.6)
c.entity("ENTERTAINMENT_ORDER", 12.0, 4.4)
c.rel("PLACES", 20.0, 9.1)
c.entity("ORDER", 20.0, 6.6)
c.spec_single("ORDER", "ENTERTAINMENT_ORDER", total=False, label_side=1)
c.rel("OFFERS", 3.6, 4.2, ident=True)
c.entity("PIZZA", 3.6, 1.6, weak=True)
c.rel("CONTAINS", 18.0, 1.6)

c.link("BUSINESS_OWNER", "OWNS", "0..N", None, side=-1)
c.link("PIZZA_RESTAURANT", "OWNS", "1..1", None, side=-1)
c.link("ENTERTAINER", "WORKS_FOR", "0..N", None, side=-1, d=0.7)
c.link("PIZZA_RESTAURANT", "WORKS_FOR", "0..N", None, side=-1, d=0.9)
c.link("ENTERTAINER", "FULFILLS", "0..N", None, side=1)
c.link("ENTERTAINMENT_ORDER", "FULFILLS", "1..1", None)
c.link("HUNGRY_CUSTOMER", "PLACES", "0..N", None, side=-1)
c.link("ORDER", "PLACES", "1..1", None)
c.link("PIZZA_RESTAURANT", "OFFERS", "0..N", None, side=-1)
c.link("PIZZA", "OFFERS", "1..1", None, double=True, side=-1)
c.link("ORDER", "CONTAINS", "1..N", None)
c.link("PIZZA", "CONTAINS", "0..N", None, side=-1)

c.attr("UserID", 7.0, 16.2, "USER", key=True)
c.attr("Name", 7.3, 15.0, "USER")
c.attr("Address", 16.8, 16.2, "USER")
c.attr("Birthday", 16.8, 15.0, "USER")
c.attr("LinkedIn", 3.6, 13.0, "BUSINESS_OWNER")
c.attr("StageName", 15.8, 11.4, "ENTERTAINER")
c.attr("Bio", 15.4, 10.3, "ENTERTAINER")
c.attr("PricePer30Min", 15.6, 9.2, "ENTERTAINER")
c.attr("DeliveryAddress", 22.0, 13.1, "HUNGRY_CUSTOMER")
c.attr("AvailableDays", 7.6, 10.6, "WORKS_FOR", multi=True)
c.attr("RestaurantID", -0.2, 9.0, "PIZZA_RESTAURANT", key=True)
c.attr("ZipCode", -0.4, 7.9, "PIZZA_RESTAURANT")
c.attr("Address", -0.4, 6.8, "PIZZA_RESTAURANT")
c.attr("Phone", -0.4, 5.7, "PIZZA_RESTAURANT")
c.attr("Website", 0.6, 4.6, "PIZZA_RESTAURANT")
c.attr("OpeningHours", 8.4, 5.6, "PIZZA_RESTAURANT", multi=True)
c.attr("Name", 0.0, 2.6, "PIZZA", partial=True)
c.attr("CrustStructure", 0.4, 0.4, "PIZZA")
c.attr("Price", 3.6, -0.3, "PIZZA")
c.attr("EntertainmentType", 8.2, 3.6, "ENTERTAINMENT_ORDER")
c.attr("Duration", 12.0, 2.6, "ENTERTAINMENT_ORDER")
c.attr("OrderID", 23.6, 8.0, "ORDER", key=True)
c.attr("OrderDateTime", 23.6, 6.9, "ORDER")
c.attr("LatestDeliveryTime", 23.4, 5.8, "ORDER")
c.attr("NumberOfPeople", 23.0, 4.6, "ORDER")
c.attr("Quantity", 18.0, 0.0, "CONTAINS")
c.save("p2_eer.png", note="min..max next to an entity = its participation (Lemahieu). Double oval = multi-valued attribute. Double border = weak entity / identifying "
       "relationship, dashed underline = partial key. RestaurantID is an assumed surrogate key (the case gives restaurants no identifier).")

# ---------------- UML ----------------
u = Canvas(24, 17, "Problem 2 (3.3E) Pizza Delivery with Entertainment: UML class diagram")
u.uml_class("User", 12.0, 15.0, ["- userID: Integer", "- name: String", "- address: String", "- birthday: Date"])
u.uml_class("BusinessOwner", 3.6, 10.8, ["- linkedIn: String"])
u.uml_class("Entertainer", 12.0, 10.6, ["- stageName: String", "- bio: String", "- pricePer30Min: Decimal"])
u.uml_class("HungryCustomer", 20.0, 10.8, ["- deliveryAddress: String"])
u.generalization("User", ["BusinessOwner", "Entertainer", "HungryCustomer"], "{complete; overlap}", bus_y=12.6)

u.uml_class("PizzaRestaurant", 3.6, 5.6, ["- zipCode: String", "- address: String", "- phone: String",
                                         "- website: String", "- openingHours: String [1..*]"])
u.uml_class("Pizza", 3.6, 0.4, ["- name: String", "- crustStructure: String", "- price: Decimal"])
u.uml_class("Order", 20.0, 5.6, ["- orderID: Integer", "- orderDateTime: DateTime", "- latestDeliveryTime: DateTime", "- numberOfPeople: Integer"])
u.uml_class("EntertainmentOrder", 12.0, 5.6, ["- entertainmentType: String", "- duration: Integer"])
u.uml_class("OrderLine", 12.6, 0.0, ["- quantity: Integer"])
u.uml_class("Availability", 7.6, 13.6, ["- days: Day [1..7]"])

u.assoc("BusinessOwner", "PizzaRestaurant", "1", "*", name="owns", name_off=(0.6, 0))
m_works = u.assoc("Entertainer", "PizzaRestaurant", "*", "*", name="works for", name_off=(0.2, 0.45))
u.assoc_class(m_works, "Availability")
u.assoc("Entertainer", "EntertainmentOrder", "1", "*", name="fulfills", name_off=(0.75, 0))
u.assoc("HungryCustomer", "Order", "1", "*", name="places", name_off=(0.6, 0))
u.assoc("PizzaRestaurant", "Pizza", "1", "0..1", compose_at="PizzaRestaurant", qualifier=("PizzaRestaurant", "name"), side=-1)
m_cont = u.assoc("Order", "Pizza", "*", "1..*", name="contains", name_off=(0, 0.3))
u.assoc_class(m_cont, "OrderLine")
# EntertainmentOrder IS-A Order: sideways triangle on Order's left edge
from matplotlib.patches import Polygon
k, ox, oy, ow, oh = u.shapes["Order"]; k, ex, ey, ew, eh = u.shapes["EntertainmentOrder"]
apex = (ox - ow / 2, ey); base_x = apex[0] - 0.38
u.ax.add_patch(Polygon([apex, (base_x, ey + 0.24), (base_x, ey - 0.24)], closed=True, fc="white", ec="black", lw=1.3, zorder=4))
u.ax.plot([base_x, ex + ew / 2], [ey, ey], color="black", lw=1.2, zorder=1)
u.ax.text(base_x - 0.1, ey + 0.4, "{partial}", fontsize=u.fs - 2, ha="right")
u.note(16.6, 2.9, "OCL constraints\n"
       "context EntertainmentOrder inv sameRestaurant:\n"
       "  self.pizza->forAll(p |\n"
       "    self.entertainer.pizzaRestaurant->includes(p.pizzaRestaurant))\n"
       "context Order inv deliveryAfterOrder:\n"
       "  self.latestDeliveryTime > self.orderDateTime")
u.save("p2_uml.png", note="Multiplicities sit at the far end of each association. The [name] qualifier on PizzaRestaurant is the UML version of the weak entity PIZZA. "
       "OrderLine and Availability are association classes (the association has its own variables).")
print("saved p2_eer.png p2_uml.png")
