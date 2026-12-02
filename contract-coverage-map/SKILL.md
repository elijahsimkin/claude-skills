---
name: contract-coverage-map
description: Map an entry point's discovered input restrictions to existing and planned validation tests in a Mermaid flowchart. Use when asked to show contract or boundary-value coverage, identify validation test gaps, or plan tests for an endpoint, method, constructor, class, or other interface.
---

# Contract coverage map

Produce one Mermaid `flowchart LR` mapping the requested entry point's input restrictions to the
validation tests that establish them. For every feasible missing case, propose a test name and test
class or layer. The entry point may be an endpoint, method, constructor, class, or other interface.
This skill plans and maps tests; write or change tests only when the user also requests that work.

## Start with restriction discovery

Use the `domain-restriction-discovery` skill for the requested entry point and code revision before
planning coverage. Read its instructions at the sibling path `../domain-restriction-discovery/SKILL.md`
and use its result, even if it is not yet listed in the skill catalog. A suitable existing inventory
may be reused when it covers the same entry point, revision, inputs, and relevant paths. Do not
substitute this skill's test search for discovery. If the discovery skill or required information is
unavailable, say what is unavailable rather than presenting an incomplete inventory as complete.

The handoff should identify the entry point and revision; each input's type and default; the paths and
layers it passes through; individually identified restrictions and their owners, source evidence,
conditions, bounds and units; effective domains and bottlenecks; observed rejection outcomes and their
evidence; boundary reachability and indirect observation; each group's rejection-outcome review and
its evidence, conditions, conflicts or missing review; and unresolved questions. Cross-field and
conditional restrictions may belong to more than one input. Retain discovered unconstrained values and
questions for user confirmation.

Use this inventory as the source of domain facts. If it is missing information needed for a case, is
stale, or conflicts with evidence found while inspecting tests, return the question and evidence to
restriction discovery and revise the inventory. Carry unresolved questions into a partial map and
continue mapping independent, sufficiently established restrictions; don't halt all coverage work
because one input is uncertain. Don't invent restrictions, rejection outcomes, or expected messages
to fill gaps. Separate actual behavior and evidence from suggested requirements.

## Validation, not behavior

A contract test explicitly checks whether a relevant input or condition passes or fails validation,
and, for rejection, the relevant error. Passing validation may be shown by no validation exception,
an appropriate status, or evidence that a later validation was reached. It need not inspect application
results. Do not produce, recommend, or map tests of returned data, matching, composition, or other
behavior for valid inputs, and do not count behavior tests as contract coverage solely because they
send an input.

When discovery establishes that an input outside an evidenced domain passes validation, report
that acceptance and its evidence as an unresolved validation question: should this input be rejected?
Do not count it as rejection coverage or assert anything about the returned result. If the domain
itself is unknown, ask for confirmation without labeling the input invalid.

## Generate validation cases

Use the discovered effective domain and each relevant layer's restrictions and conditions to choose
cases. Do not assume a lower layer's weaker rule expands the effective domain of an entry point whose
upstream guard always runs. Keep values in the units and representation of the owning rule, including
any transformation from the original input.

- For a closed range, track independently the minimum and maximum valid values, the nearest
  representable value immediately below the minimum and above the maximum, and an ordinary valid
  value strictly between the bounds. Display range cases in this order: below the lower boundary,
  at the lower boundary, inside the range, at the upper boundary, and above the upper boundary.
  For an exclusive bound, test the bound itself as invalid and the nearest representable valid value
  inside it; also consider the nearest value outside it and keep them in numerical order.
- For one-sided bounds, use the relevant edge and outside case plus an ordinary valid value where one
  exists, in increasing-value order. For floats, dates, lengths, or other ordered domains, state the representable values chosen.
- For other restrictions, consider missing and null values, defaults, allowed and unknown enum values,
  formats, cross-field combinations and conditional rules as applicable. Test each enum value or
  equivalent case independently; a parameterized test can cover multiple explicit cases.
- Treat an unrestricted or unresolved value as a confirmation question, not a license to invent an
  invalid value or expected rejection. Preserve discovered questions about unexpected acceptance as
  validation questions without asserting returned results.

## Check existing tests and plan gaps

Search existing tests for each restriction and exact case, then read their inputs and assertions.
Record `TestClass: testMethod`, the case, and the layer at which it is checked. Verify parameterized
inputs and assertions individually. A shared converter or model test proves that layer's contract; it
does not by itself prove that each entry point calls the layer correctly. Credit owner and entry-point
tests at their actual layers without requiring duplicate tests where no separate check is needed.

A test covers only the quantity and value it demonstrates. For example, 1,025 query children can
create more than 1,025 downstream clauses; an over-limit rejection does not establish the first
invalid clause boundary. If the exact case cannot be constructed or its value is unknown, say so;
don't mark it covered or automatically assume it is impossible.

Use the discovery inventory's reachability evidence to place tests. If an upstream guard masks a
lower-layer boundary, consider a direct test at the owning layer. A later error can sometimes prove
that an earlier parser or validator accepted the input: credit that earlier acceptance only when the
assertions establish it. Mark a case `N/A: reason` only when it cannot exist or cannot be meaningfully
observed at the stated layer; distinguish that from `unknown: investigate` and a feasible `planned`
test. Don't report an unobserved case as covered.

For each rejection, assess the established status or exception and whether the message identifies the
problematic input and its rule or limit. Include the supplied value or allowed values when useful and
appropriate, avoiding sensitive values. If such detail is not an established contract, label its
absence as a proposed improvement or question rather than a proven failure. Distinguish missing status
coverage from missing message coverage where the checks differ.

Use discovery's separate rejection review to identify guards, prerequisites and conditional failures
while constructing or handling the error. Map an intended outcome separately from a source-supported
alternate exception or an unverified runtime response. Preserve the review's conditions and evidence;
do not turn its search prompt or a speculative candidate into a fact. When a review is missing or the
outcome is unresolved, mark it as such and continue mapping independent known cases. Plan a validation
test only for an evidenced case, at a layer that can observe it; if the expected outcome or HTTP status
is not established, ask for a decision rather than inventing one.

For each feasible missing case, propose a descriptive test name that states the input, condition, and
expected validation outcome, and identify the likely test class or owning layer. Follow the project's
language, testing framework, and naming conventions. Names are plans, not evidence of existing tests.
When the expected outcome is unresolved, ask for a decision instead of proposing a test that assumes it.

## Diagram and output

- Root the diagram at the actual entry point and signature; show HTTP method and path only for an
  endpoint. For each input, draw one input node and one directly connected case node containing its
  applicable cases as separate, concise rows. Include the input type, default, restriction and effective
  domain or bottleneck when known, using real constant names and values. Use a combined-input node
  for cross-field rules. For an endpoint and a specific body type, retain shared endpoint rules
  requested by the user, even if reaching them requires a different or nested body. Identify their
  scope and evidence without claiming they apply to an unreachable direct-body case. Do not add
  intermediate restriction nodes or one branch per value.
- In the case node, give each range case its value, expected outcome, and boundary position in this
  order: below lower, at lower, inside, at upper, above upper. For one-sided bounds omit inapplicable
  positions and use increasing-value order. Identify any conditions, such as a licensed domain,
  on the rows to which they apply. Include defaults, null, other restrictions, and uncertainty where
  applicable. Group related enum cases in a row when useful; keep each value's status in supporting
  evidence and do not hide different conditions, evidence, outcomes, or unknowns.
- Mark every row, not the whole node, with its coverage status. Use `✓` for explicitly covered at
  the stated layer, `◐` for indirect or shared-layer evidence, `○` for a feasible planned test, `?`
  for unknown or confirmation needed, and `N/A` for impossible cases with a reason. Include a legend.
  These marks describe coverage, not whether tests passed. A node may contain mixed statuses; do not
  assign a single coverage color or outline to the entire node. Preserve the actual status and layer:
  an indirect assertion or a shared-layer test does not automatically establish endpoint wiring.
- Keep full test names and supporting details alongside the diagram when they would crowd it. For
  every applicable case, including each enum value, record its exact input and expected outcome,
  evidence status, layer, and, where established, existing `TestClass: testMethod` or proposed
  `planned: TestClass.testMethod`. For unsearched or unresolved cases, say what remains unknown.
  Distinguish a case that has not been searched from a case searched with no matching test. Mark
  incompletely searched cases `?`, even if a useful test could be proposed; do not mark them `○`
  as coverage gaps until the search is complete. Name the test and layer for indirect evidence and
  explain its limits. Unknown outcomes need investigation or
  confirmation rather than a test with an invented result. The compact diagram summarizes this
  case-by-case inventory; it must not claim coverage that the inventory does not establish.
- After the diagram, briefly name questions for the user and meaningful gaps not obvious from it.
  Include the entry point and revision being mapped. Supply the fenced Mermaid source. Render it if a
  suitable local or approved viewer is available; don't make network access a prerequisite.

Example (an excerpt; test names are illustrative):

```mermaid
flowchart LR
  ENTRY["PagingOptions.validate"]
  ENTRY --> SIZE["pageSize: 1–500"]
  SIZE --> CASES["○ &lt; lower: 0 → reject<br/>✓ = lower: 1 → accept<br/>◐ inside: 50 → accept<br/>○ = upper: 500 → accept<br/>✓ &gt; upper: 501 → reject"]
  LEGEND["✓ explicit · ◐ indirect/shared · ○ planned · ? unknown · N/A not applicable"]
```

Accompany this example with the individual test names and layers, including that the interior
case's indirect evidence is at the model layer, so endpoint wiring remains unverified.

Quote every Mermaid label, escape `<` and `>` as `&lt;` and `&gt;`, and keep node IDs short and
unique. `<br/>` may be used for line breaks in labels.
