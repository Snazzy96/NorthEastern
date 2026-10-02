"""HW1 Problem 1 (Lemahieu 3.1E, Conan fitness): EER model + UML class diagram."""
from diagram_lib import Canvas

# ---------------- EER ----------------
c = Canvas(22, 15, "Problem 1 (3.1E) Conan: EER model")
c.entity("CENTER", 3.2, 12.6)
c.rel("HAS", 3.2, 10.4, ident=True)
c.entity("ROOM", 3.2, 8.2, weak=True)
c.rel("HELD_IN", 7.0, 8.2, ident=True)
c.entity("SESSION", 11.0, 8.2, weak=True)
c.entity("INDIVIDUAL_SESSION", 6.6, 4.6)
c.entity("GROUP_SESSION", 15.2, 4.6)
c.entity("PERSON", 6.6, 0.9)
c.entity("TRAINER", 18.6, 0.9)
c.rel("BOOKS", 6.6, 2.75)
c.rel("ATTENDS", 11.0, 2.75)
c.rel("SUPERVISES", 18.6, 2.75)

c.link("CENTER", "HAS", "1..N", None, side=-1)
c.link("ROOM", "HAS", "1..1", None, double=True, side=-1)
c.link("ROOM", "HELD_IN", "0..N", None)
c.link("SESSION", "HELD_IN", "1..1", None, double=True, side=-1)
c.spec("SESSION", ["INDIVIDUAL_SESSION", "GROUP_SESSION"], 11.0, 6.4, disjoint=True, total=True)
c.link("INDIVIDUAL_SESSION", "BOOKS", "1..1", None, side=-1)
c.link("PERSON", "BOOKS", "0..N", None, side=-1)
c.link("GROUP_SESSION", "ATTENDS", "1..N", None)
c.link("PERSON", "ATTENDS", "0..N", None, side=-1)
c.link("GROUP_SESSION", "SUPERVISES", "1..1", None, side=-1)
c.link("TRAINER", "SUPERVISES", "0..N", None, side=-1)
c.spec_single("PERSON", "TRAINER", total=False, label_side=-1)

c.attr("Name", 0.9, 13.7, "CENTER", key=True)
c.attr("Address", 5.8, 13.7, "CENTER")
c.attr("Number", 0.9, 9.2, "ROOM", partial=True)
c.attr("MaxCapacity", 1.0, 7.0, "ROOM")
c.attr("Date", 9.6, 10.0, "SESSION", partial=True)
c.attr("StartHour", 12.6, 10.0, "SESSION", partial=True)
c.attr("Type", 18.4, 5.6, "GROUP_SESSION")
c.attr("FirstName", 1.6, 2.0, "PERSON", key=True)
c.attr("FamilyName", 1.4, 0.9, "PERSON", key=True)
c.attr("BirthDate", 2.4, -0.2, "PERSON", key=True)
c.attr("Diploma", 21.0, 0.0, "TRAINER")
c.save("p1_eer.png", note="Cardinalities (Lemahieu): min..max next to an entity = how many relationship instances that entity takes part in. "
       "Double border = weak entity / identifying relationship, dashed underline = partial key. "
       "FirstName + FamilyName + BirthDate together form PERSON's key.")

# ---------------- UML ----------------
u = Canvas(22, 15, "Problem 1 (3.1E) Conan: UML class diagram")
u.uml_class("Center", 3.2, 12.6, ["- name: String", "- address: String"])
u.uml_class("Room", 3.2, 7.9, ["- number: Integer", "- maxCapacity: Integer"])
u.uml_class("Session", 11.2, 7.9, ["- date: Date", "- startHour: Time"], label="Session", abstract=True)
u.uml_class("IndividualSession", 6.8, 3.6)
u.uml_class("GroupSession", 15.4, 3.6, ["- type: String"])
u.uml_class("Person", 6.8, 0.0, ["- firstName: String", "- familyName: String", "- birthDate: Date"])
u.uml_class("Trainer", 18.6, -0.4, ["- diploma: String"])

u.assoc("Center", "Room", "1", "0..1", compose_at="Center", qualifier=("Center", "number"), side=-1)
u.assoc("Room", "Session", "1", "0..1", name="hosts", qualifier=("Room", "date, startHour"), name_off=(0.6, 0.3))
u.generalization("Session", ["IndividualSession", "GroupSession"], "{complete; disjoint}", bus_y=5.25)
u.assoc("IndividualSession", "Person", "*", "1", name="books", name_off=(0.55, 0), side=-1)
u.assoc("GroupSession", "Person", "*", "1..*", name="attends", name_off=(0, 0.3))
u.assoc("GroupSession", "Trainer", "*", "1", name="supervises", name_off=(0.85, 0), side=-1)
# Trainer IS-A Person: generalization drawn sideways (triangle at Person's right edge)
kind, px, py, pw, ph = u.shapes["Person"]; kind, tx, ty, tw, th = u.shapes["Trainer"]
from matplotlib.patches import Polygon
apex = (px + pw / 2, py); base_x = apex[0] + 0.38
u.ax.add_patch(Polygon([apex, (base_x, py + 0.24), (base_x, py - 0.24)], closed=True, fc="white", ec="black", lw=1.3, zorder=4))
u.ax.plot([base_x, tx - tw / 2], [py, py], color="black", lw=1.2, zorder=1)
u.ax.text(base_x + 0.2, py - 0.35, "{partial}", fontsize=u.fs - 2)
u.note(13.4, 13.6, "OCL constraints\n"
       "context GroupSession inv capacity:\n"
       "  self.person->size() <= self.room.maxCapacity\n"
       "context GroupSession inv notOwnTrainer:\n"
       "  self.person->excludes(self.trainer)")
u.save("p1_uml.png", note="Multiplicities sit at the far end of each association. Qualifier boxes (number; date, startHour) play the role of the "
       "weak-entity partial keys. UML has no key attributes, so Person's uniqueness (first name + family name + birth date) is a documented constraint.")
print("saved p1_eer.png p1_uml.png")
