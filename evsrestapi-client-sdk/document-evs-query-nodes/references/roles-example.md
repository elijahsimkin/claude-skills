# Role example and scope

The reviewed scenario uses `Gene_Associated_With_Disease` (`R38`) targeting
Melanoma (`C3224`). These JSON bodies illustrate a sequence for `roles.md`.
Use complete runnable calls in the generated documentation, with shared URL
parameters fixed. Verify identifiers and results against the available NCIt data.

## Role by name

Minimum query; no target is required.

```json
{"type": "HasRole", "role": "Gene_Associated_With_Disease"}
```

## Role by code

Relative to **Role by name**, change only `role`. The role identity is unchanged.

```json
{"type": "HasRole", "role": "R38"}
```

## Target by name (role by name)

Relative to **Role by name**, add only `target`.

```json
{"type": "HasRole", "role": "Gene_Associated_With_Disease", "target": "melanoma"}
```

## Target by code (role by name)

Relative to **Target by name (role by name)**, change only `target`.
A target name can match words in longer names and return additional concepts.

```json
{"type": "HasRole", "role": "Gene_Associated_With_Disease", "target": "C3224"}
```

## Role by code, target by code

Relative to **Target by code (role by name)**, change only `role`.
Verify equality of the resulting concept page and total.

```json
{"type": "HasRole", "role": "R38", "target": "C3224"}
```

Subsequent examples use **Role by code, target by code** as their baseline:

- Change only `target` to Breast Carcinoma (`C4872`) for another useful disease.
- Change only `target` to Skin (`C12470`) for a candidate unrelated target; verify
  that no matches exist in the current data before describing it as empty.
- Change only `role` to `R999` for an unknown-role error that lists possible roles.
- Change only `role` to `gene_associated_with_disease` for wrong-case validation.
- Change only `role` to `A13` (`Related_To_Genetic_Biomarker`) for an association
  supplied as a role. Subsets are treated separately; do not use `A8` as this example.
- Remove only `role`, or change only `role` to `null`, as separate failure cases.
- Change only `target` to `{"type": "Exact", "term": "C3224"}` to show that
  `HasRole` accepts a target string rather than a query object.
- Add only `source` to show a field unsupported by this node.

Do not add `And` wrappers, missing-node-type examples, paging/projection examples,
or a shared search page. Existing shared documentation can remain linked.
