---
name: contract-coverage-map
description: Draw a Mermaid flowchart of an endpoint's input contracts and the tests that cover each one, following the real class hierarchy the request passes through (controller → parameters and body → converters, models, nodes → lower-layer limits). Use when the user asks to map an endpoint's constraints to its tests, see input domain restrictions with their tests, find untested contracts, or "show me each restriction and its tests".
---

# Contract coverage map

Produces one Mermaid `flowchart LR` showing, for one endpoint, every input contract (a restriction on
an input's domain) and the tests that prove it, laid out along the classes the request actually flows
through. It's a reading aid: surface only the important contracts, using the real class and test names.

## What counts as a contract

A rule about what an input may be, and what happens otherwise:

- **Domain**: type, required/optional, allowed values (enum membership), ranges (`1..1000`), format.
- **Cross-field**: e.g. `fromRecord + pageSize ≤ window`.
- **Inherited from a lower layer**: a limit of a subsystem limits every caller above it (search
  server limits, JSON parser depth, a cap a node enforces). Draw it where it's owned, hanging off the
  input it constrains.
- **Matching semantics callers rely on**: exact vs. case-insensitive, "unknown value returns empty,
  not an error" (see **Matches nothing** below), "both conditions must hold on the same entry".
- **Error shape**: status code, and whether the message names the field, value, and allowed values.

Leave out implementation details (helper methods, internal fields) and data-integrity issues that
aren't contracts, e.g. "needs a reindex for this mapping".

## Four kinds of test

| Kind | Question it answers | Example |
|---|---|---|
| **Accepts** | Is a value inside the domain let through? | `pageSize` 1000 → not a 400 |
| **Rejects** | Is a value outside the domain refused, with the right error? | `pageSize` 1001 → 400 naming `pageSize` |
| **Matches nothing** | Is a value let through that can only ever return no results? | role `R999` (no such role) → 200, no concepts |
| **Behavior** | Given valid input, are the results right? | role R101 → target FK21 returns exactly those concepts |

Accepts, rejects, and matches-nothing together pin down a domain, so they share the contract map.
Behavior isn't about the input domain; it's about what the code does, so it gets its own map.

**Matches nothing is not the same as accepts.** An empty result can mean two very different things:

- **Doesn't match**: the value is valid and could match, but no data matches it right now, e.g. a
  real role that no concept has. That's ordinary behavior; it belongs in the behavior map.
- **Doesn't match and shouldn't match**: the value can never match, because it isn't in the domain at
  all: an unknown role code, a name in the wrong case when names are case-sensitive, an association
  code given as a role, a target from another terminology. The endpoint let bad input through and
  answered with an empty result instead of an error.

Only the second kind goes in the contract map, as its own node, so a silent empty never reads as
coverage. Label each one with one of these verdicts:

- **∅ empty by design**: there's a documented reason not to reject: the spec, the API docs, a
  Javadoc, or the test's own comment says it's "not an error", or checking would cost a lookup the
  endpoint deliberately avoids. Name the source in the label (`∅ by design (spec)`).
- **∅ candidate 400**: nothing documents why, and the value could be checked against something the
  service already knows (the terminology's roles, associations, or loaded terminologies). That's an
  open question for the user, so it has to show on the map. Never resolve it by guessing: if you
  can't find a documented reason, it's a candidate.

**Acceptance tests are explicit, even when behavior tests already send valid input.** Every behavior
test passes some valid value, so "valid input is accepted" is technically covered already. But that
coverage is invisible: a reader can't see it, and deleting a behavior test silently leaves the domain
without its test. A domain edge isn't tested until both sides are: a check written as `≥` instead of
`>` passes every rejection test. Acceptance tests are cheap (status checks only) and cover each
range in two ways:

- **At the edges**: the smallest and largest valid value, and each form a value can take.
- **In between**: one ordinary value well inside the range, e.g. `testPageSizeBetweenMinimumAndMaximumReturnsOk`
  with a page size of 50. Edges alone can pass while the middle is broken (an `==` check where a
  range was meant), and a typical value is what clients actually send.

When writing tests for a range, add the in-between test alongside the edge tests. In the map, a side covered only
by behavior tests is drawn `✓ implicit` so it reads as a gap to close, not as coverage.

In test classes, keep each contract's accepts and rejects tests side by side under one section
heading per contract, mirroring the map; behavior tests go under their own heading.

## Steps

1. **Find the endpoint's signature** in its controller: path variables, request parameters, headers,
   body type. Note declared constraints (`@NotNull`, `@Min`, `@Max`, `@Valid`, `defaultValue`).
2. **Follow each input down the call stack** and collect where it's constrained: converters, model
   `validate()` methods, enum types, node classes, services, and the server/library limits they
   depend on. Read the code; don't infer contracts from names.
3. **Find the tests for each contract.** Search test classes for the input name, the constant, and
   the error text. Read test names and their assertions to confirm what each actually checks. Count
   parameterized tests per case (`×19` for an `@EnumSource` over 19 values).
4. **Mark gaps per concrete case**: use a `no test` leaf when no test exists, or a `✓ implicit`
   leaf naming indirect evidence. Coverage labels are independent of green/red outcome colors.
5. **Find the matches-nothing cases**: for each input whose value is compared against data (codes,
   names, types), check what an out-of-domain value does. If it's a 200 with no results, find the
   test that pins it (often named `...ReturnsNoConcepts`/`...ReturnsEmpty`), look for a documented
   reason, and give it an `∅` node with its verdict. An out-of-domain value with neither an error nor
   a test pinning the empty result is a `no test` gap on the rejects side.
6. **Write the diagram** in the layout below, then one or two sentences after it naming the gaps,
   where their tests would go, and each `∅ candidate 400` as a question to decide. Don't restate the
   diagram in prose.
7. **Open it rendered on kroki.io** in the built-in browser pane: save the source to a scratchpad
   `.mmd` file, encode it as `https://kroki.io/mermaid/svg/` + base64url(zlib deflate, level 9), check
   the URL returns 200 (400 means a Mermaid syntax error), then navigate to it. Keep the fenced
   source in the reply too.

## Layout

Use this chain for each input:

`entry point → parameter : Type + domain predicate → domain branch → concrete case → test`

- Root: `Controller.method` with HTTP method and path.
- Connect the root to a neutral input node with `name : Type` on its first line and its valid-domain
  predicate on the next line, including the variable name. For example:
  `fromRecord : int<br/>fromRecord ≥ MIN_FROM_RECORD` or
  `terminology : String<br/>terminology ∈ {term1, term2, …, term3}`.
  Include known defaults and conditions. Use a combined-input node for cross-field rules.
- Connect the input directly to separate domain-branch nodes with mathematical predicates, real
  constant names and resolved values: `≥ MIN_FROM_RECORD (0)` and `&lt; MIN_FROM_RECORD (0)`.
  For a closed range, use the valid interval and separate below-minimum and above-maximum branches.
  For sets, use membership and nonmembership: `∈ {…}` and `∉ {…}`. For requiredness and formats,
  use precise conditions when mathematical notation would obscure the rule. Never invent a domain.
- Under each domain branch, add separate concrete-case nodes. Substitute the chosen input and
  resolved bound: `0 ≥ 0<br/>At minimum`, `1 ≥ 0<br/>Above minimum`,
  `-1 &lt; 0<br/>Below minimum`. Set cases show the actual member or nonmember and the set.
  Keep each enum value separate, even when covered by the same parameterized test.
- For a closed range, order cases below minimum, at minimum, strictly inside, at maximum, above
  maximum. For one-sided bounds omit inapplicable positions and use increasing-value order.
  Include missing, null, defaults and conditional cases as applicable.
- Connect each concrete case to separate test leaves: `TestClassOrFile:<br/>testMethod`.
  Use real names and identify the layer, keeping owner-level and endpoint tests distinct.
  Shorten shared test-class prefixes only when unambiguous.
- Preserve coverage in labels independently of color: `✓ explicit`, `✓ implicit`, `no test`,
  `planned`, `? unknown`, or `N/A: reason`. Label proposed names as planned. For indirect evidence,
  name the covering test and explain what it proves. Explain unreachable or unobservable cases;
  lower-layer coverage does not automatically prove endpoint wiring.
- Retain owning classes, inherited limits, conditions, and scope in labels or supporting notes
  without inserting class nodes into the required chain.
- Keep `∅ by design` and `∅ candidate 400` explicit where applicable, with their evidence or question.
  Unexpected acceptance must not be presented as proven rejection.
- Behavior tests belong in a separate behavior map. Group sections with `%%` comments when useful.
- Do not combine domain branches, concrete cases and tests into one node. Do not connect a domain
  branch directly to a test: always include the concrete-case node between them.

## Colors

Leave entry-point and parameter nodes neutral. Color domain branches, concrete-case nodes and test
leaves green for the happy path (expected acceptance) and red for the unhappy path (expected
rejection). Colors describe validation outcomes, not coverage or whether tests passed. Retain explicit
coverage labels even for planned or missing tests. Leave unresolved outcomes neutral; split mixed
outcomes before applying colors. Edge coloring is optional.

Put these definitions and assignments for the actual node IDs at the end of the diagram:

```
classDef happy fill:#E1F5EE,stroke:#0F6E56,color:#085041;
classDef unhappy fill:#FAECE7,stroke:#993C1D,color:#712B13;
class D,MIN,ABOVE,T1,T2 happy;
class I,BELOW,T3 unhappy;
```

## Mermaid pitfalls

- Quote every label: `ID["label"]`.
- Escape `<` and `>` in labels as `&lt;` and `&gt;` (e.g. `Set&lt;Include&gt;`); `<br/>` is the only
  raw tag.
- `{`, `}`, `(`, `)` and `≤` are fine inside quoted labels.
- Keep node IDs short and unique (`HR1`, `HR1T`).

## Example (illustrative test names)

```mermaid
flowchart LR
  E["SearchController.search<br/>POST /concept/{terminology}/search"]
  E --> P["fromRecord : int<br/>fromRecord ≥ MIN_FROM_RECORD"]
  P --> D["≥ MIN_FROM_RECORD (0)"]
  D --> MIN["0 ≥ 0<br/>At minimum"]
  MIN --> T1["✓ explicit · endpoint<br/>PagingTests:<br/>testFromRecordAtMinimumReturnsOkay"]
  D --> ABOVE["1 ≥ 0<br/>Above minimum"]
  ABOVE --> T2["✓ explicit · endpoint<br/>PagingTests:<br/>testFromRecordAboveMinimumReturnsOkay"]
  P --> I["&lt; MIN_FROM_RECORD (0)"]
  I --> BELOW["-1 &lt; 0<br/>Below minimum"]
  BELOW --> T3["✓ explicit · endpoint · 400<br/>PagingTests:<br/>testNegativeFromRecordReturnsBadRequest"]

  E --> TERM["terminology : String<br/>terminology ∈ {term1, term2}"]
  TERM --> MEMBERS["∈ {term1, term2}"]
  MEMBERS --> TERM1["term1 ∈ {term1, term2}<br/>Known terminology"]
  TERM1 --> TT1["✓ explicit · endpoint<br/>TerminologyTests:<br/>testTerm1ReturnsOkay"]
  MEMBERS --> TERM2["term2 ∈ {term1, term2}<br/>Known terminology"]
  TERM2 --> TT2["✓ explicit · endpoint<br/>TerminologyTests:<br/>testTerm2ReturnsOkay"]
  TERM --> OTHERS["∉ {term1, term2}"]
  OTHERS --> UNKNOWN["unknown ∉ {term1, term2}<br/>Unknown terminology"]
  UNKNOWN --> TT3["planned · endpoint · 404<br/>TerminologyTests:<br/>testUnknownTerminologyReturnsNotFound"]

  classDef happy fill:#E1F5EE,stroke:#0F6E56,color:#085041;
  classDef unhappy fill:#FAECE7,stroke:#993C1D,color:#712B13;
  class D,MIN,ABOVE,T1,T2,MEMBERS,TERM1,TERM2,TT1,TT2 happy;
  class I,BELOW,T3,OTHERS,UNKNOWN,TT3 unhappy;
```
