# Cheat sheet change ledger (apply all in one final draft Sun night, then print)

Source: `14-cheat-sheet.md` → rebuild with `build_cheat_sheet.py` → check it's still 4 pages (`cheatprobe.ps1`) → print double-sided at actual size.

| # | Added | Section | Change | Status |
|---|---|---|---|---|
| 1 | Sat Oct 31, K1 | F1 Keys | Add the 5-part answer skeleton with the Car worked example right under F1 (arrows with rule in brackets → CKs + "because" → PK + alternative key → prime/non-prime → superkeys "any set containing a CK" + 2 examples). Text below. | pending |
| 2 | Sat Oct 31, K1 | F1 Keys | Terminology traps line: "other CKs = **alternative** key (NOT 'secondary key')". Curly brackets only around keys (sets), not single attributes in prime/non-prime lists. | pending |
| 3 | Sat Oct 31, K2 | F1 Keys | Top of F1: "**The written assumptions decide the keys, NEVER the sample rows.** Small data can fool you." Plus: "superkey + can't remove anything = candidate key; say candidate key when it's minimal." | pending |
| 4 | Sat Oct 31, arrows drill | F1 step 1 | Replace the FDs line with the 4-row translation table: "each X has **one** Y" → X -> Y · "each X has a **unique** Y" → X -> Y AND Y -> X · "many X… many Y" → no arrow (write "no FD, M:N") · "Z is **per** X **per** Y" → X, Y -> Z. Note: type arrows as `->` in the exam box. | pending |
| 5 | Sat Oct 31, normalization | F2 top | One-line plain-English test per level: 1NF one value per cell (no lists = multi-valued, no bundles = composite) · 2NF detail column hangs off HALF a 2-part key · 3NF detail column hangs off ANOTHER detail column · BCNF every arrow's left side is a key · 4NF two independent lists about one key. Plus: "is in 3NF" = passes; "not in 3NF" = fails → split. | pending |
| 6 | Sat Oct 31, N3 | F1/F2 | "Rule missing? State it: 'Assume each account has one balance.'" | pending |
| 7 | Sat Oct 31, N4 | F2 step 0 | "Write key + prime/non-prime at the top AND again for every new table after a split (each table has its own key). 2NF/3NF check non-prime only; BCNF checks every arrow." | pending |
| 8 | Sat Oct 31, K3/N3 miss ×2 | F1 step 1 (bold, top) | "**ONE ≠ UNIQUE.** 'one name/description' = one-way arrow only. Only 'unique' gives the arrow back." (missed on Description AND OwnerName) | pending |
| 9 | Sat Oct 31, K4 miss | F1 step 1 | "'A is per B per C' → B, C -> A. The described thing goes on the RIGHT." | pending |
| 10 | Sat Oct 31, N4 miss | F2 1NF | "Flatten a list: the NEW (inner) table carries the outer key (ClassCode). Never put a list FK in the outer table. Name the new table for what one row is (Enrollment = one student in one class)." | pending |
| 11 | Sat Oct 31, N4 miss | F2 2NF/3NF | "Half the key → 2NF. Non-key → non-key → 3NF. 2NF trick: scan arrows whose LEFT side is only part of the key. (Not the same as the keys trick 'never on the right'.)" | pending |
| 12 | Sat Oct 31, N4 miss | F2 BCNF | "After a split, only test arrows whose columns ALL live in that table." | pending |
| 13 | Sat Oct 31, N4 | F2 Final | "Self-check: tick every original column once. Link table key = 2 FKs (normal)." | pending |

## Miss log (what Alex got wrong, to re-drill Sun + Mon warm-up)
- one vs unique (×2: Description, OwnerName) → re-test Sun
- "per" arrow direction (K4 rule 3)
- picked a non-minimal key {EmployeeNo, EmpName} (N1) → fixed with the "never on the right" trick
- 1NF flatten: put the list FK in the outer table (N4)
- labeled a partial dependency as 3NF (N4); used MajorCode → ClassCode instead of StudentID
- BCNF: tested an arrow that had moved to another table (N4)

## Text for #1 (paste into F1)
Car(RegNo, EngineNo, Model, Color); unique reg no + unique engine no.
FDs: RegNo → EngineNo, Model, Color (unique reg no) | EngineNo → RegNo, Model, Color (unique engine no)
CKs: {RegNo}, {EngineNo}: each alone determines all, can't be smaller | PK: {RegNo} | Alt key: {EngineNo}
Prime: RegNo, EngineNo | Non-prime: Model, Color | Superkeys: any set containing RegNo or EngineNo, e.g. {RegNo, Color}
