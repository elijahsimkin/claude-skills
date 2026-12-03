# Synthetic interaction evaluation — 2026-12-03

Two fresh agents used the behavior-matrix skill and its interaction-analysis recipe on separate synthetic Python catalog implementations. Each was instructed to follow the skill, use the bundled fixture, record its analysis in a temporary working file and stop for confirmation before producing matrix rows. No existing tests were inspected. The fixture and working files were temporary and are not included in this repository.

| Case | Implementation | Agent decision | Result |
|---|---|---|---|
| Interacting inputs | The `detail` include choice removes records with null profiles before paging. | Keep category, include and page size in one product: 45 proposed rows, including the runtime-accepted `True` page size. | Expected: include changes page membership. |
| Independent formatting | Selection and paging finish first; include then applies the same formatting rule to each selected record. | Keep category and page size together (12 cases); propose 3 separate include cases with representative null and non-null profiles. | Expected for the fixed fixture: formatting does not change page membership. |

The agents distinguished absent profile keys from present null values, reported fixture limitations without treating them as general domain constraints, and requested confirmation without generating matrix rows. Their working files contained the eight stages and their deliverables. The outputs do not independently establish that an agent opened the reference file; they show that the recorded process followed its staged structure.

These are two observed runs, not proof that the skill will always find interactions or justify separation correctly. The independent case's 15 proposed group entries included one duplicate invocation and omitted 22 of the 36 distinct full-product combinations. Both agents identified input-domain uncertainties for user confirmation.
