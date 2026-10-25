"""Concept diagrams for the 6700 midterm prep kit, all on HomeRelay. Run with anaconda python from this folder."""
from diagram_lib import Canvas

# ---------- (a) attribute types sampler ----------
c = Canvas(12, 8.5, "(a) Attribute types on TENANT", fs=11)
c.entity("TENANT", 6, 3.2)
c.attr("TenantID", 2.0, 5.3, "TENANT", key=True)
c.attr("Name", 6.0, 5.6, "TENANT")
c.attr("FirstName", 4.2, 6.6, "Name")  # composite parts hang off Name
c.attr("LastName", 7.8, 6.6, "Name")
c.attr("PhoneNumbers", 10.2, 5.3, "TENANT", multi=True)
c.attr("BirthDate", 2.0, 1.2, "TENANT")
c.attr("Age", 6.0, 0.6, "TENANT", derived=True)
c.attr("Email", 10.2, 1.2, "TENANT")
c.save("a_attribute_types.png", note="Underline = key. Double ellipse = multi-valued (a tenant has several phones). Dashed = derived (Age comes from BirthDate). "
       "Name is composite: FirstName and LastName hang off it. Email is unique but NOT the key: it changes, and a tenant may not have one.")

# ---------- (b) weak entity ----------
c = Canvas(12, 6, "(b) UNIT is a weak entity owned by PROPERTY")
c.entity("PROPERTY", 2.5, 3)
c.rel("HAS", 6.0, 3, ident=True)
c.entity("UNIT", 9.5, 3, weak=True)
c.link("PROPERTY", "HAS", "1..1", None)
c.link("UNIT", "HAS", "1..N", None, double=True, side=-1)
c.attr("PropertyID", 1.0, 4.9, "PROPERTY", key=True)
c.attr("Address", 4.0, 4.9, "PROPERTY")
c.attr("UnitNumber", 8.2, 4.9, "UNIT", partial=True)
c.attr("Bedrooms", 11.2, 4.9, "UNIT")
c.attr("Rent", 9.5, 1.1, "UNIT")
c.save("b_weak_entity.png", note="Unit 2B exists in many buildings, so UnitNumber only identifies a unit INSIDE its property: partial key (SOLID underline; the borrowed PropertyID, if drawn on UNIT, gets the dashed underline). "
       "Read across: the 1..1 next to PROPERTY says each unit has exactly one property; the 1..N next to UNIT says each property has one or more units. Weak entity check: the 1..1 sits next to the OWNER.")

# ---------- (c) recursive relationship with roles ----------
c = Canvas(12, 7, "(c) Recursive (unary) relationship with roles")
c.entity("TICKET", 6, 4.2)
c.rel("REOPENS", 6, 1.3)
c.attr("TicketID", 2.2, 5.6, "TICKET", key=True)
c.attr("OpenedAt", 6, 6.0, "TICKET")
c.attr("Status", 9.8, 5.6, "TICKET")
# two lines from the same entity to the same diamond, with role labels
c.ax.plot([4.9, 4.9], [3.8, 1.3], color="black", lw=1.2, zorder=1)
c.ax.plot([7.1, 7.1], [3.8, 1.3], color="black", lw=1.2, zorder=1)
c.ax.text(4.3, 2.9, "follow-up\n0..N", ha="center", fontsize=9, color="#1f3b8a", weight="bold")
c.ax.text(7.7, 2.9, "original\n0..1", ha="center", fontsize=9, color="#1f3b8a", weight="bold")
c.save("c_recursive_roles.png", note="Same entity type on both ends, so you MUST name the roles. Read across: the 0..1 on the original side says each follow-up has at most one original; "
       "the 0..N on the follow-up side says each original has 0 to many follow-ups. Same shape as EMPLOYEE supervises EMPLOYEE.")

# ---------- (d) binary M:N with relationship attribute ----------
c = Canvas(13, 6, "(d) Many-to-many with attributes on the relationship")
c.entity("LANDLORD", 2.5, 3)
c.rel("WORKS_WITH", 6.5, 3)
c.entity("VENDOR", 10.5, 3)
c.link("LANDLORD", "WORKS_WITH", "1..N", None)
c.link("VENDOR", "WORKS_WITH", "0..N", None, side=-1)
c.attr("LandlordID", 1.2, 4.9, "LANDLORD", key=True)
c.attr("VendorID", 11.8, 4.9, "VENDOR", key=True)
c.attr("Trade", 9.0, 4.9, "VENDOR")
c.attr("Preferred", 5.0, 1.0, "WORKS_WITH")
c.attr("Since", 8.0, 1.0, "WORKS_WITH")
c.save("d_mn_relationship_attrs.png", note="Preferred and Since describe the PAIR (this landlord with this vendor), not either one alone, so they sit on the diamond. "
       "Read across: 0..N next to VENDOR = each landlord has 0 to many vendors; 1..N next to LANDLORD = each vendor has at least one landlord (vendors are stored per landlord on purpose).")

# ---------- (e) ternary vs three binaries ----------
c = Canvas(26, 9.5, "(e) Ternary ASSIGNED vs three binaries")
c.entity("TICKET", 2.5, 6.5); c.entity("VENDOR", 10.5, 6.5); c.entity("TECHNICIAN", 6.5, 1.0)
c.rel("ASSIGNED", 6.5, 4.0)
c.link("TICKET", "ASSIGNED", "0..N", None, d=0.9, perp=0.4); c.link("VENDOR", "ASSIGNED", "0..N", None, side=-1, d=0.9, perp=0.4); c.link("TECHNICIAN", "ASSIGNED", "0..N", None)
c.attr("AssignedOn", 10.0, 3.2, "ASSIGNED")
c.ax.text(6.5, 7.9, "ONE ternary: each row is (ticket, vendor, technician)", ha="center", fontsize=11, weight="bold")
# right side: three binaries
c.entity("TICKET2", 16.5, 6.5, label="TICKET"); c.entity("VENDOR2", 24.5, 6.5, label="VENDOR"); c.entity("TECH2", 20.5, 1.0, label="TECHNICIAN")
c.rel("SENT_TO", 20.5, 6.5); c.rel("WORKED_BY", 17.8, 3.6, w=2.6); c.rel("EMPLOYS", 23.2, 3.6, w=2.4)
c.link("TICKET2", "SENT_TO", "0..N", None); c.link("VENDOR2", "SENT_TO", "0..N", None, side=-1)
c.link("TICKET2", "WORKED_BY", "0..N", None, side=-1); c.link("TECH2", "WORKED_BY", "0..N", None, side=-1)
c.link("VENDOR2", "EMPLOYS", "1..1", None); c.link("TECH2", "EMPLOYS", "1..N", None)
c.ax.text(20.5, 7.9, "THREE binaries: pairs only", ha="center", fontsize=11, weight="bold")
c.ax.plot([13.5, 13.5], [0, 7.4], color="grey", lw=1, ls=":")
c.save("e_ternary_vs_binaries.png", note="Ticket 17 went to Pipe Pros (tech Lee) and to Hank (tech Sam). The pairs say: 17-PipePros, 17-Hank, 17-Lee, 17-Sam, PipePros-Lee, Hank-Sam. "
       "Fine here, but if Sam also works for Pipe Pros the pairs can no longer tell you WHICH tech went on WHICH vendor's visit. Only the ternary keeps the triple together.")

# ---------- (f) specialization ----------
c = Canvas(15, 9.5, "(f) Specialization: overlapping/partial vs disjoint/total")
c.entity("PERSON", 4.0, 6.5)
c.entity("LANDLORD", 0.6, 2.6); c.entity("TENANT", 4.0, 2.6); c.entity("VENDOR_CONTACT", 7.6, 2.6)
c.spec("PERSON", ["LANDLORD", "TENANT", "VENDOR_CONTACT"], 4.0, 4.6, disjoint=False, total=False)
c.attr("PersonID", 1.6, 7.6, "PERSON", key=True); c.attr("Name", 6.4, 7.6, "PERSON")
c.attr("TaxID", 0.6, 1.1, "LANDLORD"); c.attr("LeaseStart", 4.0, 1.1, "TENANT"); c.attr("JobTitle", 7.6, 1.1, "VENDOR_CONTACT")
c.ax.text(4.0, 0.0, "o + p: a person can be several of these (a landlord who rents elsewhere is also a tenant),\nand some people are none yet (an applicant). Attributes that only fit one role go on the subclass.",
          ha="center", fontsize=9)
c.entity("TICKET", 12.2, 6.5)
c.entity("REPAIR", 10.6, 2.6); c.entity("INSPECTION", 13.9, 2.6)
c.spec("TICKET", ["REPAIR", "INSPECTION"], 12.2, 4.6, disjoint=True, total=True)
c.attr("TicketID", 10.6, 7.6, "TICKET", key=True)
c.attr("PartsCost", 10.6, 1.1, "REPAIR"); c.attr("Inspector", 13.9, 1.1, "INSPECTION")
c.ax.text(12.2, 0.0, "d + t: every ticket is exactly one kind.", ha="center", fontsize=9)
c.ax.plot([9.2, 9.2], [-0.3, 7.6], color="grey", lw=1, ls=":")
c.save("f_specialization.png", note="Circle letter = disjoint (d) or overlapping (o). Letter on the superclass line = total (t) or partial (p). "
       "The arc on each subclass line is the subset symbol: subclass is a subset of the superclass and inherits all its attributes and relationships.")

# ---------- (g) categorization ----------
c = Canvas(12, 8.5, "(g) Categorization (union type): PAYER is a PERSON or a COMPANY")
c.entity("PERSON", 2.5, 5.5); c.entity("COMPANY", 9.5, 5.5)
c.entity("PAYER", 6.0, 1.2)
c.cat("PAYER", ["PERSON", "COMPANY"], 6.0, 3.4, total=False)
c.attr("PersonID", 0.8, 6.8, "PERSON", key=True); c.attr("CompanyID", 11.2, 6.8, "COMPANY", key=True)
c.attr("PayerID", 2.6, 0.4, "PAYER", key=True); c.attr("Balance", 9.4, 0.4, "PAYER")
c.save("g_categorization.png", note="Specialization = ONE superclass splitting into kinds. Categorization = ONE subclass drawing from SEVERAL unrelated superclasses (the 'u' union). "
       "A payer is a person OR a company, never both at once. Partial here because not every person or company pays rent. Needs its own surrogate key since the superclass keys differ.")

# ---------- (h) aggregation ----------
c = Canvas(12, 9, "(h) Aggregation: a relationship treated as an entity")
c.entity("TICKET", 2.5, 7.0); c.rel("DISPATCHED", 6.0, 7.0); c.entity("VENDOR", 9.5, 7.0)
c.link("TICKET", "DISPATCHED", "0..N", None); c.link("VENDOR", "DISPATCHED", "0..N", None, side=-1)
c.aggregate("WORK_ORDER", ["TICKET", "DISPATCHED", "VENDOR"], pad=0.45)
c.rel("BILLED_BY", 6.0, 3.6)
c.entity("INVOICE", 6.0, 1.2)
c.link("WORK_ORDER", "BILLED_BY", "1..1", None)
c.link("INVOICE", "BILLED_BY", "0..N", None, side=-1)
c.attr("InvoiceNo", 2.3, 0.5, "INVOICE", key=True); c.attr("Amount", 9.7, 0.5, "INVOICE")
c.save("h_aggregation.png", note="An invoice is not for a ticket and not for a vendor, it is for THIS vendor's work on THIS ticket. Box the relationship, name it WORK_ORDER, "
       "and relate INVOICE to the box. Same move as the practice set's SHOOT = (PRODUCTION, LOCATION) with permits issued for a shoot.")

# ---------- (i) same model as EER and UML ----------
c = Canvas(13, 6, "(i-EER) Landlord works with Vendor, EER")
c.entity("LANDLORD", 2.5, 3); c.rel("WORKS_WITH", 6.5, 3); c.entity("VENDOR", 10.5, 3)
c.link("LANDLORD", "WORKS_WITH", "1..N", None); c.link("VENDOR", "WORKS_WITH", "0..N", None, side=-1)
c.attr("LandlordID", 1.2, 4.9, "LANDLORD", key=True); c.attr("VendorID", 11.8, 4.9, "VENDOR", key=True)
c.attr("Preferred", 5.0, 1.0, "WORKS_WITH"); c.attr("Since", 8.0, 1.0, "WORKS_WITH")
c.save("i_eer_side.png", note="Look across: the 0..N next to VENDOR = each landlord has 0 to many vendors; the 1..N next to LANDLORD = each vendor has 1 to many landlords.")

u = Canvas(13, 7, "(i-UML) The same model as a UML class diagram")
u.uml_class("Landlord", 2.5, 4.2, ["- landlordID: Integer", "- name: String"])
u.uml_class("Vendor", 10.5, 4.2, ["- vendorID: Integer", "- trade: String"])
mid = u.assoc("Landlord", "Vendor", "1..*", "*", name="works with", name_off=(0, 0.35))
u.uml_class("WorksWith", 6.5, 1.3, ["- preferred: Boolean", "- since: Date"])
u.assoc_class(mid, "WorksWith")
u.save("i_uml_side.png", note="UML multiplicity sits at the far end, the SAME place as the look-across EER number: next to Vendor you read how many vendors ONE landlord has (*), next to Landlord how many landlords ONE vendor has (1..*). "
       "The relationship attributes become an association class hung off the line with a dashed tie. No keys in UML; uniqueness is a constraint.")
print("concept diagrams done")
