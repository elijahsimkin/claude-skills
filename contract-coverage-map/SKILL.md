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
  value strictly between the bounds. For an exclusive bound, test the bound itself as invalid and the nearest
  representable valid value inside it; also consider the nearest value outside it.
- For one-sided bounds, use the relevant edge and outside case plus an ordinary valid value where one
  exists. For floats, dates, lengths, or other ordered domains, state the representable values chosen.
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
  endpoint. Use one input node per input and show the relevant classes or layers from the inventory.
- Under each owning layer or input, show each restriction, its conditions, and its effective domain or
  bottleneck when relevant. Use real constant names and values; include cross-field rules under the
  inputs they constrain.
- Give each applicable case a separate child labeled with the exact value and expected validation
  outcome. Show existing evidence as `TestClass: testMethod` with its layer. Show a feasible gap as
  `planned: TestClass.testMethod` with the proposed layer. Mark unavailable information as
  `unknown: investigate`, an impossible case as `N/A: reason`, and unrestricted inputs or unexpected
  acceptance as confirmation questions.
- Color coverage and finding nodes, not inputs, layers, or restrictions. Teal means covered acceptance,
  coral covered rejection, red a planned test, gray N/A, and purple an unresolved question.
- After the diagram, briefly name questions for the user and meaningful gaps not obvious from it.
  Include the entry point and revision being mapped. Supply the fenced Mermaid source. Render it if a
  suitable local or approved viewer is available; don't make network access a prerequisite.

Example (an excerpt; test names are illustrative):

```mermaid
flowchart LR
  ENTRY["PagingOptions.validate(pageSize : int)"]
  ENTRY --> SIZE["pageSize : int"]
  SIZE --> OWNER["PagingOptions"]
  OWNER --> RANGE["1 ≤ pageSize ≤ 500"]
  RANGE --> MIN["✓ 1 accepted<br/>PagingTests: testMinimumPageSizeAccepted"]
  RANGE --> MAX["✓ 500 accepted<br/>planned: PagingTests.testMaximumPageSizeAccepted"]
  RANGE --> BELOW["✗ 0 rejected<br/>planned: PagingTests.testPageSizeBelowMinimumRejected"]
  RANGE --> ABOVE["✗ 501 rejected<br/>PagingTests: testPageSizeAboveMaximumRejected"]
  RANGE --> INSIDE["✓ 50 accepted<br/>planned: PagingTests.testPageSizeInsideRangeAccepted"]

  classDef accepts fill:#E1F5EE,stroke:#0F6E56,color:#085041;
  classDef rejects fill:#FAECE7,stroke:#993C1D,color:#712B13;
  classDef planned fill:#FCEBEB,stroke:#A32D2D,color:#791F1F;
  classDef notApplicable fill:#F1F1F1,stroke:#666666,color:#333333;
  classDef confirm fill:#EEEDFE,stroke:#534AB7,color:#3C3489;
  class MIN accepts;
  class ABOVE rejects;
  class MAX,BELOW,INSIDE planned;
```

Quote every Mermaid label, escape `<` and `>` as `&lt;` and `&gt;`, and keep node IDs short and
unique. `<br/>` may be used for line breaks in labels.
