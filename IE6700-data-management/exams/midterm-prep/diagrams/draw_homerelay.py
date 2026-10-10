"""HomeRelay reference model for midterm prep: full EER + UML class diagram."""
from diagram_lib import Canvas

# ================= EER =================
c = Canvas(33, 29, "HomeRelay reference EER model", fs=11)

# people
c.entity("PERSON", 12, 27)
c.attr("PersonID", 6.5, 27.9, "PERSON", key=True)
c.attr("Name", 6.5, 26.1, "PERSON")
c.attr("PhoneNumbers", 17.8, 27.9, "PERSON", multi=True)
c.attr("Email", 17.5, 26.1, "PERSON")
c.entity("LANDLORD", 4, 22.5)
c.entity("TENANT", 14, 22.5)
c.spec("PERSON", ["LANDLORD", "TENANT"], 12, 24.8, disjoint=False, total=False)
c.attr("TaxID", 0.3, 23.6, "LANDLORD")
c.attr("EmergencyContact", 18.8, 23.6, "TENANT")

# property side
c.rel("OWNS", 4, 19)
c.entity("PROPERTY", 4, 15.5)
c.rel("HAS", 4, 12, ident=True)
c.entity("UNIT", 4, 8.5, weak=True)
c.link("LANDLORD", "OWNS", "1..1", None)
c.link("PROPERTY", "OWNS", "1..N", None, side=-1)
c.link("PROPERTY", "HAS", "1..1", None)
c.link("UNIT", "HAS", "1..N", None, double=True, side=-1)
c.attr("PropertyID", 0.3, 16.6, "PROPERTY", key=True)
c.attr("Address", 0.3, 14.4, "PROPERTY")
c.attr("UnitNumber", 0.3, 9.6, "UNIT", partial=True)
c.attr("Bedrooms", 0.3, 7.4, "UNIT")
c.attr("Rent", 4, 6.3, "UNIT")

# lease
c.rel("SIGNS", 14, 19)
c.entity("LEASE", 14, 15.5)
c.rel("COVERS", 9, 12)
c.link("TENANT", "SIGNS", "1..N", None)
c.link("LEASE", "SIGNS", "0..N", None, side=-1)
c.link("LEASE", "COVERS", "0..N", None, side=-1)
c.link("UNIT", "COVERS", "1..1", None, side=-1)
c.attr("LeaseID", 10.5, 16.8, "LEASE", key=True)
c.attr("StartDate", 17.6, 16.8, "LEASE")
c.attr("EndDate", 18.0, 14.4, "LEASE")

# tickets
c.rel("OPENS", 19, 19)
c.entity("TICKET", 24, 15.5)
c.rel("CONCERNS", 14, 12)
c.link("TENANT", "OPENS", "1..1", None, side=-1, d=1.4)
c.link("TICKET", "OPENS", "0..N", None, side=-1)
c.link("TICKET", "CONCERNS", "0..N", None, side=-1)
c.link("UNIT", "CONCERNS", "1..1", None, side=-1, d=1.6)
c.attr("TicketID", 21, 18.2, "TICKET", key=True)
c.attr("OpenedAt", 24.5, 18.4, "TICKET")
c.attr("Status", 27.6, 17.7, "TICKET")
# recursive REOPENS with roles (hand-drawn fork to the right)
c.rel("REOPENS", 30, 15.5)
c.ax.plot([25.15, 30], [15.78, 16.0], color="black", lw=1.2, zorder=1)
c.ax.plot([25.15, 30], [15.22, 15.0], color="black", lw=1.2, zorder=1)
c.ax.text(27.3, 16.45, "original 0..1", fontsize=9, color="#1f3b8a", weight="bold", ha="center")
c.ax.text(27.3, 14.45, "follow-up 0..N", fontsize=9, color="#1f3b8a", weight="bold", ha="center")

# messages (weak under ticket)
c.rel("LOGGED", 28.5, 12.5, ident=True)
c.entity("MESSAGE", 28.5, 9, weak=True)
c.link("TICKET", "LOGGED", "1..1", None, side=-1, d=1.5)
c.link("MESSAGE", "LOGGED", "0..N", None, double=True, side=-1)
c.attr("SeqNo", 31.6, 10, "MESSAGE", partial=True)
c.attr("Body", 31.6, 8, "MESSAGE")

# ternary assignment
c.rel("ASSIGNED", 24, 10.5)
c.entity("VENDOR", 19, 6)
c.entity("TECHNICIAN", 29, 6)
c.rel("EMPLOYS", 24, 6)
c.link("TICKET", "ASSIGNED", "0..N", None, side=-1)
c.link("VENDOR", "ASSIGNED", "0..N", None, side=-1)
c.link("TECHNICIAN", "ASSIGNED", "0..N", None)
c.attr("AssignedOn", 20.6, 10.2, "ASSIGNED")
c.link("VENDOR", "EMPLOYS", "1..1", None)
c.link("TECHNICIAN", "EMPLOYS", "1..N", None, side=-1)
c.attr("VendorID", 19.5, 8.3, "VENDOR", key=True)
c.attr("Trade", 21.3, 4.6, "VENDOR")
c.attr("TechID", 31.6, 7.2, "TECHNICIAN", key=True)
c.attr("Skill", 31.6, 4.8, "TECHNICIAN")

# invoices
c.rel("BILLS", 16, 6)
c.entity("INVOICE", 16, 1.5)
c.rel("ISSUED_BY", 19, 3.5)
c.link("TICKET", "BILLS", "1..1", None, d=0.9)
c.link("INVOICE", "BILLS", "0..N", None, side=-1)
c.link("VENDOR", "ISSUED_BY", "1..1", None, side=-1)
c.link("INVOICE", "ISSUED_BY", "0..N", None, side=-1)
c.attr("InvoiceNo", 12.4, 2.5, "INVOICE", key=True)
c.attr("Amount", 12.4, 0.5, "INVOICE")
c.attr("Paid", 16, -0.6, "INVOICE")

c.save("homerelay_eer.png", note="Look-across notation (Lemahieu slides): the min..max next to entity X = how many X one instance on the OTHER side has. Weak entity: the 1..1 sits next to the owner. Double box/diamond = weak entity + identifying "
       "relationship; dashed underline = partial key. o/p circle = overlapping, partial specialization. ASSIGNED is a ternary (ticket, vendor, technician) with AssignedOn on the diamond.")

# ================= UML =================
u = Canvas(30, 24, "HomeRelay reference UML class diagram", fs=11)
u.uml_class("Person", 11, 21.5, ["- personID: Integer", "- name: String", "- phoneNumbers: String[1..*]", "- email: String"])
u.uml_class("Landlord", 4, 16.5, ["- taxID: String"])
u.uml_class("Tenant", 13, 16.5, ["- emergencyContact: String"])
u.generalization("Person", ["Landlord", "Tenant"], "{incomplete, overlapping}", bus_y=18.6)

u.uml_class("Property", 4, 11.5, ["- propertyID: Integer", "- address: String"])
u.uml_class("Unit", 4, 6.0, ["- unitNumber: String", "- bedrooms: Integer", "- rent: Decimal"])
u.assoc("Landlord", "Property", "1..*", "1", name="owns", compose_at=None, name_off=(0.9, 0))
u.assoc("Property", "Unit", "1", "1..*", name="", compose_at="Property", qualifier=("Property", "unitNumber"), side=-1)

u.uml_class("Lease", 9.5, 12.5, ["- leaseID: Integer", "- startDate: Date", "- endDate: Date"])
u.assoc("Tenant", "Lease", "1..*", "*", name="signs", name_off=(0.8, 0))
u.assoc("Lease", "Unit", "*", "1", name="covers", name_off=(0, 0.4))

u.uml_class("Ticket", 22, 16.5, ["- ticketID: Integer", "- openedAt: DateTime", "- status: String"])
u.assoc("Tenant", "Ticket", "1", "*", name="opens", name_off=(0, 0.35))
u.assoc("Ticket", "Unit", "*", "1", name="concerns", name_off=(2.5, -0.9))
# recursive

_k, _tx, _ty, _tw, _th = u.shapes["Ticket"]; _rx = _tx + _tw / 2
u.ax.plot([_rx, _rx + 2.2, _rx + 2.2, _rx], [_ty + 0.5, _ty + 0.5, _ty - 0.5, _ty - 0.5], color="black", lw=1.2, zorder=1)
u.ax.text(_rx + 0.15, _ty + 0.75, "0..1 original", fontsize=8.5, color="#1f3b8a", weight="bold", va="center")
u.ax.text(_rx + 0.15, _ty - 0.75, "* followUp", fontsize=8.5, color="#1f3b8a", weight="bold", va="center")
u.ax.text(_rx + 2.4, _ty, "reopens", fontsize=9, style="italic", ha="left", va="center")

u.uml_class("Message", 27, 11.5, ["- seqNo: Integer", "- body: String"])
u.assoc("Ticket", "Message", "1", "*", compose_at="Ticket", qualifier=("Ticket", "seqNo"), side=-1)

u.uml_class("Vendor", 15, 3.0, ["- vendorID: Integer", "- trade: String"])
u.uml_class("Technician", 27, 3.0, ["- techID: Integer", "- skill: String"])
u.assoc("Vendor", "Technician", "1", "1..*", name="employs", name_off=(0, 0.35))
u.uml_class("Assignment", 22, 9.0, ["- assignedOn: Date"])
u.assoc("Ticket", "Assignment", "1", "*", side=-1)
u.assoc("Vendor", "Assignment", "1", "*")
u.assoc("Technician", "Assignment", "1", "*", side=-1)

u.uml_class("Invoice", 8, 3.0, ["- invoiceNo: Integer", "- amount: Decimal", "- paid: Boolean"])
u.assoc("Invoice", "Vendor", "*", "1", name="issued by", name_off=(0, 0.35))
u.assoc("Invoice", "Ticket", "*", "1", name="bills", name_off=(-0.7, 0.3), side=-1)

u.note(0.5, 1.3, "OCL\ncontext Lease inv dates: self.endDate >= self.startDate\ncontext Ticket inv sameUnit:\n  self.tenant.lease.unit->includes(self.unit)\ncontext Assignment inv sameVendor:\n  self.technician.vendor = self.vendor")
u.save("homerelay_uml.png", note="UML multiplicities sit at the far end, the same place as the look-across EER numbers, so the two diagrams agree number for number. The ternary ASSIGNED becomes an Assignment class with three associations (UML can draw an n-ary diamond, but "
       "a class is what people actually use). Filled diamonds = composition: a unit cannot outlive its property, a message cannot outlive its ticket. OCL carries the rules EER cannot.")
print("homerelay diagrams done")
