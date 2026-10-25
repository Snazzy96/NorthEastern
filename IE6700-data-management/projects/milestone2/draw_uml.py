"""Milestone 2 UML class diagram for HomeRelay. Multiplicities sit at the far end, which matches the look-across EER numbers."""
from diagram_lib import Canvas, CARD

u = Canvas(38, 30, None, fs=12.5)
u.ax.set_xlim(-1.0, 39.5)
u.ax.set_ylim(-7.0, 30.0)
ax = u.ax


def box(name):
    k, x, y, w, h = u.shapes[name]
    return dict(l=x - w / 2, r=x + w / 2, t=y + h / 2, b=y - h / 2, x=x, y=y)


def mult(x, y, text):
    ax.text(x, y, text, ha="center", va="center", fontsize=u.fs - 1, color=CARD, weight="bold", zorder=6,
            bbox=dict(fc="white", ec="none", pad=0.3))


def label(x, y, text):
    ax.text(x, y, text, ha="center", va="center", fontsize=u.fs - 2, style="italic", zorder=6, bbox=dict(fc="white", ec="none", pad=0.3))


def poly(pts, dashed=False):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color="black", lw=1.2, ls="--" if dashed else "-", zorder=1)


# ---------- classes ----------
u.uml_class("AppUser", 17, 27.4, ["- userID: Integer", "- name: String", "- phone: String", "- email: String"])
u.uml_class("Tenant", 4, 21, ["- isActive: Boolean"])
u.uml_class("Landlord", 16, 21, ["- subscriptionStatus: String", "- spendingLimit: Decimal [0..1]", "- approvalRequired: Boolean"])
u.uml_class("Vendor", 31.9, 21, ["- trade: String", "- afterHours: Boolean"], min_w=4.6)
u.generalization("AppUser", ["Tenant", "Landlord", "Vendor"], "{total; overlap}", bus_y=24.0)

u.uml_class("WorksWith", 24.3, 18.6, ["- callOrder: Integer"])
u.uml_class("Property", 16, 13.4, ["- propertyID: Integer", "- propertyName: String [0..1]", "- street: String", "- city: String",
                                   "- state: String", "- zip: String"])
u.uml_class("PreferredAt", 26.0, 13.4, ["- priority: Integer"])
u.uml_class("Unit", 4, 13.4, ["- unitNumber: String", "- qrCode: String", "- occupied: Boolean"])
u.uml_class("Ticket", 6, 2.4, ["- ticketID: Integer", "- description: String", "- photos: String [0..*]", "- trade: String",
                               "- urgency: String", "- status: String", "- estLow: Decimal [0..1]", "- estHigh: Decimal [0..1]",
                               "- /finalCost: Decimal [0..1]", "- reportedAt: DateTime", "- resolvedAt: DateTime [0..1]", "- rating: Integer [0..1]"])
u.uml_class("DispatchAttempt", 18, 5.0, ["- attemptNo: Integer", "- offeredAt: DateTime", "- response: String [0..1]",
                                         "- respondedAt: DateTime [0..1]", "- showedUp: Boolean [0..1]"])
u.uml_class("Quote", 18, -0.2, ["- quoteID: Integer", "- quoteAmount: Decimal", "- quoteStatus: String",
                                "- expiresOn: Date [0..1]", "- lineItems: LineItem [0..*]"])
u.uml_class("Invoice", 18, -5.0, ["- invoiceID: Integer", "- invoiceAmount: Decimal", "- invoiceDate: Date", "- invoiceStatus: String"])

T, L, V, P, U = box("Tenant"), box("Landlord"), box("Vendor"), box("Property"), box("Unit")
K, D, Q, I = box("Ticket"), box("DispatchAttempt"), box("Quote"), box("Invoice")
WW, PA = box("WorksWith"), box("PreferredAt")

# landlord -- vendor (worksWith, association class)
poly([(L["r"], 21.0), (V["l"], 21.0)])
mult(L["r"] + 0.5, 21.35, "1..*"); mult(V["l"] - 0.35, 21.35, "*"); label(24.3, 21.35, "worksWith")
poly([(24.3, 21.0), (24.3, WW["t"])], dashed=True)

# landlord owns property
poly([(16, L["b"]), (16, P["t"])])
mult(16.35, L["b"] - 0.35, "1"); mult(16.5, P["t"] + 0.35, "1..*"); label(16.8, (L["b"] + P["t"]) / 2, "owns")

# property -- vendor (preferredAt, association class)
poly([(P["r"], 14.6), (30.0, 14.6), (30.0, V["b"])])
mult(P["r"] + 0.35, 14.95, "*"); mult(30.3, V["b"] - 0.35, "*"); label(23.0, 14.95, "preferredAt")
poly([(26.0, 14.6), (26.0, PA["t"])], dashed=True)

# property <>-- unit, qualified by unitNumber
u.assoc("Property", "Unit", "1", "0..1", compose_at="Property", qualifier=("Property", "unitNumber"),
        start=(P["l"], 13.4), end=(U["r"], 13.4), side=-1)

# tenant lives in unit
poly([(4, T["b"]), (4, U["t"])])
mult(4.35, T["b"] - 0.35, "0..*"); mult(4.3, U["t"] + 0.35, "1"); label(4.9, (T["b"] + U["t"]) / 2, "livesIn")

# unit concerns ticket
poly([(5.0, U["b"]), (5.0, K["t"])])
mult(5.35, U["b"] - 0.35, "1"); mult(5.3, K["t"] + 0.35, "*"); label(5.9, (U["b"] + K["t"]) / 2, "concerns")

# tenant reports ticket (routed around Unit on the left)
poly([(T["l"], 20.6), (0.2, 20.6), (0.2, 3.6), (K["l"], 3.6)])
mult(T["l"] - 0.45, 20.95, "0..1"); mult(K["l"] - 0.35, 3.95, "*"); label(0.2, 9.0, "reports")

# ticket <>-- dispatch attempt, qualified by attemptNo
u.assoc("Ticket", "DispatchAttempt", "1", "0..1", compose_at="Ticket", qualifier=("Ticket", "attemptNo"),
        start=(K["r"], 4.6), end=(D["l"], 4.6))

# ticket -- quote, ticket -- invoice
poly([(K["r"], 0.2), (Q["l"], 0.2)])
mult(K["r"] + 0.35, 0.55, "1"); mult(Q["l"] - 0.35, 0.55, "*"); label(12.0, 0.55, "quotedOn")
poly([(6.0, K["b"]), (6.0, -5.0), (I["l"], -5.0)])
mult(6.35, K["b"] - 0.35, "1"); mult(I["l"] - 0.35, -4.65, "*"); label(10.5, -4.65, "billedOn")

# vendor fans down the right side
poly([(30.9, V["b"]), (30.9, 8.6), (7.2, 8.6), (7.2, K["t"])])
mult(31.35, V["b"] - 0.35, "0..1"); mult(7.55, K["t"] + 0.35, "*"); label(19.0, 8.95, "assignedTo")
poly([(31.9, V["b"]), (31.9, 5.6), (D["r"], 5.6)])
mult(32.2, V["b"] - 0.35, "1"); mult(D["r"] + 0.35, 5.95, "*"); label(25.0, 5.95, "offeredTo")
poly([(32.9, V["b"]), (32.9, 0.4), (Q["r"], 0.4)])
mult(33.2, V["b"] - 0.35, "1"); mult(Q["r"] + 0.35, 0.75, "*"); label(25.0, 0.75, "quotedBy")
poly([(33.9, V["b"]), (33.9, -4.6), (I["r"], -4.6)])
mult(34.2, V["b"] - 0.35, "1"); mult(I["r"] + 0.35, -4.25, "*"); label(25.0, -4.25, "billedBy")

u.note(23.2, 29.7, "OCL constraints\n"
                   "context Ticket inv tenantLivesThere:\n  self.tenant->notEmpty() implies self.tenant.unit = self.unit\n"
                   "context Ticket inv assignedAccepted: self.vendor->notEmpty() implies\n"
                   "  self.dispatchAttempt->exists(a | a.vendor = self.vendor and a.response = 'accept')\n"
                   "context DispatchAttempt inv onLandlordList:\n  self.ticket.unit.property.landlord.vendor->includes(self.vendor)\n"
                   "context Invoice inv billedByAssigned: self.vendor = self.ticket.vendor\n"
                   "context Ticket inv estRange: self.estLow <= self.estHigh\n"
                   "context Unit inv uniqueQR: Unit.allInstances()->isUnique(qrCode)", w=15.6)
u.save("m2_uml.png")
print("uml done")
