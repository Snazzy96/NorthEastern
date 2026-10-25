"""Milestone 2 EER model for HomeRelay (look-across cardinalities, Lemahieu notation).

Look-across: the min..max next to entity X = how many X one instance on the other side has.
Partial key of a weak entity = solid underline; the owner's borrowed key = dashed underline.
"""
from diagram_lib import Canvas

c = Canvas(42, 31, None, fs=13)
c.ax.set_ylim(-5.2, 31.2)

# ---------- users and the specialization ----------
c.entity("APP_USER", 21, 30)
c.attr("UserID", 15.5, 30.8, "APP_USER", key=True)
c.attr("Name", 15.5, 29.2, "APP_USER")
c.attr("Phone", 26.5, 30.8, "APP_USER")
c.attr("Email", 26.5, 29.2, "APP_USER")
c.entity("TENANT", 6, 25)
c.entity("LANDLORD", 21, 25)
c.wide_entity("VENDOR", 34, 25, 8)
c.spec("APP_USER", ["TENANT", "LANDLORD", "VENDOR"], 21, 27.6, disjoint=False, total=True)
c.attr("IsActive", 1.2, 26.0, "TENANT")
c.attr("SubscriptionStatus", 15.0, 24.0, "LANDLORD")
c.attr("SpendingLimit", 15.0, 23.0, "LANDLORD")
c.attr("ApprovalRequired", 15.0, 22.0, "LANDLORD")
c.attr("Trade", 40.8, 26.3, "VENDOR")
c.attr("AfterHours", 40.8, 23.7, "VENDOR")

# landlord's own vendor list: M:N, calling order on the pair
c.rel("WORKS_WITH", 26, 25, w=2.8)
c.link("LANDLORD", "WORKS_WITH", "1..N", None)
c.link_pt("WORKS_WITH", (30, 25), None, "0..N")
c.attr("CallOrder", 23.9, 23.1, "WORKS_WITH")

# ---------- property, unit, tenant ----------
c.rel("OWNS", 21, 21.5)
c.entity("PROPERTY", 21, 18)
c.link("LANDLORD", "OWNS", "1..1", None, side=-1)
c.link("PROPERTY", "OWNS", "1..N", None, side=-1)
c.attr("PropertyID", 16.2, 19.0, "PROPERTY", key=True)
c.attr("PropertyName", 16.2, 17.3, "PROPERTY")
c.attr("Address", 24.6, 16.5, "PROPERTY")
for lbl, x, y in (("Street", 22.2, 15.1), ("City", 24.2, 14.7), ("State", 26.2, 14.7), ("Zip", 28.1, 15.1)):
    c.attr(lbl, x, y, "Address")

c.rel("PREFERRED_AT", 27.2, 20.4, w=3.1)
c.link("PROPERTY", "PREFERRED_AT", "0..N", None)
c.link_pt("PREFERRED_AT", (30.8, 24.6), None, "0..N", side=-1)
c.attr("Priority", 27.4, 22.5, "PREFERRED_AT")

c.rel("HAS", 15.5, 15.5, ident=True)
c.entity("UNIT", 10, 13, weak=True)
c.link("PROPERTY", "HAS", "1..1", None, side=-1)
c.link("UNIT", "HAS", "1..N", None, double=True)
c.attr("UnitNumber", 4.9, 14.0, "UNIT", key=True)
c.attr("PropertyID ", 4.9, 12.2, "UNIT", partial=True)
c.attr("QRCode", 9.0, 10.9, "UNIT")
c.attr("Occupied", 6.0, 10.4, "UNIT")

c.rel("LIVES_IN", 6, 19.5)
c.link("TENANT", "LIVES_IN", "0..N", None)
c.link("UNIT", "LIVES_IN", "1..1", None, side=-1)

# ---------- tickets ----------
c.entity("TICKET", 17, 7)
c.rel("FOR", 13.7, 10.1)
c.link("UNIT", "FOR", "1..1", None, side=-1)
c.link("TICKET", "FOR", "0..N", None, side=-1)
c.rel("REPORTS", 1.4, 8.6)
c.link("TENANT", "REPORTS", "0..1", None, side=-1, d=0.9)
c.link("TICKET", "REPORTS", "0..N", None, side=-1, d=1.0)
c.attr("TicketID", 11.6, 5.1, "TICKET", key=True)
c.attr("Description", 12.1, 3.9, "TICKET")
c.attr("Photos", 13.6, 2.9, "TICKET", multi=True)
c.attr("Trade ", 14.9, 2.4, "TICKET")
c.attr("Urgency", 18.0, 2.1, "TICKET")
c.attr("Status", 19.9, 2.4, "TICKET")
c.attr("ReportedAt", 16.0, 9.6, "TICKET")
c.attr("ResolvedAt", 18.4, 10.6, "TICKET")
c.attr("Rating", 20.8, 10.2, "TICKET")
c.attr("FinalCost", 6.4, 6.4, "TICKET", derived=True)
c.attr("EstimatedCost", 6.8, 4.6, "TICKET")
c.attr("EstLow", 4.8, 3.3, "EstimatedCost")
c.attr("EstHigh", 7.9, 3.2, "EstimatedCost")

c.rel("ASSIGNED_TO", 31.0, 13.2, w=3.0)
c.link("TICKET", "ASSIGNED_TO", "0..N", None, side=-1, d=0.9)
c.link_pt("ASSIGNED_TO", (32.0, 24.6), None, "0..1", side=-1)

# dispatch attempts: weak under TICKET, each offered to one VENDOR
c.rel("TRIES", 22.4, 7.0, ident=True)
c.entity("DISPATCH_ATTEMPT", 28, 7, weak=True)
c.link("TICKET", "TRIES", "1..1", None)
c.link("DISPATCH_ATTEMPT", "TRIES", "0..N", None, double=True, side=-1)
c.rel("OFFERED_TO", 34.0, 9.4, w=2.8)
c.link("DISPATCH_ATTEMPT", "OFFERED_TO", "0..N", None, side=-1)
c.link_pt("OFFERED_TO", (34.0, 24.6), None, "1..1", side=-1, d=0.7)
c.attr("AttemptNo", 24.8, 9.0, "DISPATCH_ATTEMPT", key=True)
c.attr("TicketID ", 27.2, 9.6, "DISPATCH_ATTEMPT", partial=True)
c.attr("OfferedAt", 30.0, 10.2, "DISPATCH_ATTEMPT")
c.attr("Response", 25.0, 5.2, "DISPATCH_ATTEMPT")
c.attr("RespondedAt", 28.0, 4.9, "DISPATCH_ATTEMPT")
c.attr("ShowedUp", 31.2, 5.2, "DISPATCH_ATTEMPT")

# quotes (line items = multi-valued composite) and invoices
c.entity("QUOTE", 27, 1.0)
c.rel("QUOTED_ON", 23.2, 2.3, w=2.7)
c.link("TICKET", "QUOTED_ON", "1..1", None, side=1, d=1.9)
c.link("QUOTE", "QUOTED_ON", "0..N", None)
c.rel("QUOTED_BY", 36.0, 2.2, w=2.7)
c.link("QUOTE", "QUOTED_BY", "0..N", None, side=-1)
c.link_pt("QUOTED_BY", (36.0, 24.6), None, "1..1", side=-1, d=0.7)
c.attr("QuoteID", 23.3, 0.2, "QUOTE", key=True)
c.attr("QuoteAmount", 24.0, -1.1, "QUOTE")
c.attr("QuoteStatus", 27.0, -1.6, "QUOTE")
c.attr("ExpiresOn", 30.0, -1.2, "QUOTE")
c.attr("LineItems", 31.6, 0.1, "QUOTE", multi=True)
c.attr("ItemDescription", 31.0, -2.6, "LineItems")
c.attr("LineAmount", 34.4, -2.2, "LineItems")

c.entity("INVOICE", 12, -2.0)
c.rel("BILLED_ON", 16.4, 0.0, w=2.6)
c.link("TICKET", "BILLED_ON", "1..1", None, side=-1, d=1.6)
c.link("INVOICE", "BILLED_ON", "0..N", None, side=-1)
c.attr("InvoiceID", 7.2, -1.0, "INVOICE", key=True)
c.attr("InvoiceAmount", 7.0, -2.6, "INVOICE")
c.attr("InvoiceDate", 10.0, -4.0, "INVOICE")
c.attr("InvoiceStatus", 14.0, -4.0, "INVOICE")
c.rel("BILLED_BY", 19.0, -3.6, w=2.6)
c.link("INVOICE", "BILLED_BY", "0..N", None, side=-1)
c.path([(20.3, -3.6), (38.6, -3.6), (38.6, 22.4), (37.6, 22.4), (37.6, 24.6)], card_end="1..1", side=-1, d=0.6)

c.save("m2_eer.png")
print("eer done")
