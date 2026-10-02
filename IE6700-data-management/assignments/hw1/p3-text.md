# Problem 3. Prescriptions-R-X

## Part 1. ER diagram

[Figure: p3_er.png]

### How I built it

**Entity types.** PATIENT (key SSN, plus name, address, age), DOCTOR (key SSN, plus name, specialty, years of experience), PHARM_COMPANY (key name, plus phone), PHARMACY (name, address, phone) and DRUG (trade name, formula). I used name as the key for PHARMACY since the requirements don't give it any other identifier.

**DRUG is a weak entity type.** The trade name only identifies a drug within one company's products, so it's a partial key (dashed underline), and the full key borrows the company name through the identifying relationship MAKES. DRUG participates 1..1 because every drug is sold by exactly one company, and a company can make 0..N drugs. This also handles the rule that if a company is deleted we don't need its drugs anymore, since a weak entity is existence dependent on its owner.

**PRIMARY_PHYSICIAN.** Every patient has exactly one primary physician, so PATIENT is 1..1. Every doctor has at least one patient, so DOCTOR is 1..N.

**PRESCRIBES is a ternary relationship** between DOCTOR, PATIENT and DRUG, with date and quantity on the relationship. A prescription only makes sense with all three together, and three separate binary relationships would lose which doctor prescribed which drug to which patient. Since a relationship instance is identified by the doctor, patient and drug taking part in it, there can only be one instance per combination, which matches "only the last such prescription needs to be stored." All three sides are 0..N, since a doctor or patient may have no prescriptions yet and a drug may never be prescribed.

**SELLS** is many-to-many between PHARMACY and DRUG, and price sits on the relationship because the price depends on both the pharmacy and the drug. PHARMACY is 1..N because each pharmacy sells several drugs, and DRUG is 0..N since a drug might not be stocked anywhere yet.

**CONTRACT** is many-to-many between PHARM_COMPANY and PHARMACY with start date, end date, text and supervisor on the relationship. I kept supervisor as a single valued attribute of the contract because the requirements only ask for the current supervisor, not a history, and they don't give us anything else to store about supervisors. If the pharmacy later wanted supervisor details (phone, employee ID), I'd make SUPERVISOR its own entity type and use EER aggregation, treating the CONTRACT relationship as one aggregate that relates 1..1 to a SUPERVISOR.

### Constraints the ER diagram doesn't capture

1. **Only the latest prescription is kept.** The diagram allows one prescription per doctor, patient and drug, but the rule that a newer prescription replaces the older one (overwriting the date and quantity) has to be enforced by the application.
2. **A contract must always have a supervisor.** The ER diagram shows the attribute but not that it's required, so "supervisor can never be empty" is a business rule. The diagram also doesn't show that the supervisor can change over the contract's lifetime, only the current value is stored.
3. **The supervisor is appointed by the pharmacy side of the contract**, not the company. Nothing in the diagram says who picks them.
4. **Contract dates.** End date has to be after start date.
5. **Value ranges.** Age, years of experience, price and quantity can't be negative, and quantity should be at least 1. ER cardinalities and attribute types don't express ranges like these.
6. **Age goes stale.** Storing age as the requirements ask means it's wrong a year later. In practice I'd store date of birth and make age a derived attribute.
7. **A company being deleted removes its drugs**, which the weak entity covers, but the cascade to that drug's SELLS rows and prescriptions is something the DBMS has to be told to do. The diagram doesn't say whether old prescriptions should survive.

## Part 2. Fixed price for each drug

[Figure: p3_er_fixed.png]

If every pharmacy has to charge the same price for a drug, the price no longer depends on the pharmacy, only on the drug. So price moves off the SELLS relationship and becomes a single valued attribute of DRUG. SELLS stays as a many-to-many relationship (a pharmacy still sells several drugs and a drug can be at several pharmacies), it just doesn't carry any attribute anymore. Everything else in the model stays the same.
