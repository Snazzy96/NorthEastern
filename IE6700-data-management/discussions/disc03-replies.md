## Reply 1 — Xindi Zhao (entry 12940319)

Hi Xindi, your point about weak versus existence-dependent made me rethink my own post. I called ACCIDENT a weak entity because I pictured accident numbers restarting for each car, the same way classroom numbers restart in each building. But you're right, if Sober gives every accident its own AccidentID, it's still existence-dependent on CAR, it just isn't weak anymore. The textbook puts it the same way, a weak entity type is always existence dependent, but being existence dependent doesn't make an entity type weak (Lemahieu et al., 2018). I think it comes down to how Sober actually numbers them. If they already track something like a claim number per accident, that's a natural key and your version is cleaner. Either way the accident can't exist without a car, which is the part that matters most for the design. Did you think about linking ACCIDENT to the RIDE as well, so Sober knows which trip it happened on?

Reference
Lemahieu, W., vanden Broucke, S., & Baesens, B. (2018). *Principles of database management: The practical guide to storing, managing and analyzing big and small data*. Cambridge University Press.

## Reply 2 — Kana Nakamura (entry 12955553)

Hi Kana, the multi-car accident point is something I missed completely. I put ACCIDENT under a single CAR, but if two Sober cars hit each other, that one accident has two cars and two damage amounts, so damage has to sit on the relationship like you said. That also turns it into many-to-many, which is a good example of one requirement changing the whole shape of the model. On the tree question, I went the business rule route. The requirements never ask Sober to store anything about the tree itself, so I'd keep a derived count of shared rides on CUSTOMER and document the 20-ride rule, since the ER model has no way to show a rule like that in the diagram (Lemahieu et al., 2018). If Sober later wants to report on the trees, like when and where they were planted, that's when I'd add a TREE entity.

Reference
Lemahieu, W., vanden Broucke, S., & Baesens, B. (2018). *Principles of database management: The practical guide to storing, managing and analyzing big and small data*. Cambridge University Press.

---
Final 2026-09-27: added a light Lemahieu (2018) in-text citation + reference to each (Alex asked for readings as citations). Both classmates' posts re-checked unchanged (Xindi last edit 2026-09-22, Kana 2026-09-24) before posting.
