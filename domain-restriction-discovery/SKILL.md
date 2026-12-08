---
name: domain-restriction-discovery
description: Discover the input domains and restrictions of an endpoint, function, constructor, class, or other entry point by tracing each input through the actual execution path and its lower layers. Use when asked to find valid inputs, constraints, inherited limits, effective boundaries, weaker links, or validation bottlenecks, and before mapping contract test coverage.
---

# Domain restriction discovery

## Use the latest repository version

Before applying this skill on every invocation, retrieve the latest `main` from
`https://github.com/elijahsimkin/claude-skills` and compare its `domain-restriction-discovery/` directory with the
instructions and supporting resources loaded for this invocation. Check the source repository,
not the application repository being analyzed. Record the fetched commit SHA. Use a fast-forward-only
pull in a clean source checkout on `main`; for copied installations, dirty checkouts, or other
branches, fetch into an isolated temporary checkout and read the files there. Preserve local edits
and do not switch or reset the caller's checkout to refresh a skill.

If the contents differ, report the loaded version/path, fetched revision, changed files and relevant
instruction changes to the invoking/main agent (or the user when running directly). Explicitly read
the updated `SKILL.md` and any resources required for the task before continuing under the latest
instructions. A notification, file replacement, or subsequent tool call does not by itself reload
instructions already in an agent's context. Tell a coordinator which revision you actually read;
provide the refreshed path/revision to delegated agents so they can read it too.

Proceed without asking to use the latest only after the executing agent has actually read it. If a
coordinator would still act on stale instructions, pause the dependent work and ask it to reload the
latest version or explicitly confirm using the identified outdated version. If the repository cannot
be reached, report that freshness is unverified and request the same decision before using the local
copy. Never silently fall back to stale instructions. Perform this check once per invocation; reading
the refreshed instructions does not recursively start another freshness check.

Produce an evidence-backed inventory of what inputs an entry point permits or rejects, including
restrictions inherited from layers it calls. The entry point may be a function, constructor, endpoint,
class interface, or another callable interface. Use the requested subject and scope, not an assumed
HTTP endpoint.

This skill discovers input domains and validation outcomes. It does not assess test coverage, plan
or name tests, or describe application results, matching, or other behavior after valid input passes
validation. To flag a potentially missing restriction, identify the accepted input and ask whether
that domain is intended; do not describe what the application returns for it. Existing tests may be
evidence of an outcome, but reading them must not turn the discovery into a coverage analysis.

## Coordinate fresh, narrowly scoped discovery

The agent invoked for this skill is the coordinator. It identifies and accounts for the inputs,
dispatches and tracks focused workers, checks their results for completeness and consistency, and
assembles the handoff. Workers trace and derive domains; the coordinator does not repeat each worker's
full investigation. All delegated work is read-only and restricted to the requested revision.

1. **Make a lightweight input census.** Record the entry point, signature, revision or snapshot,
   requested scope and relevant variants. Inspect the signature, mapping and binding, content-
   negotiation headers where applicable, body discriminators, containers and public nested paths.
   Enumerate each confirmed path once with a stable ID, type and applicability condition when known.
   Represent recursive paths with wildcards. Keep suspected aliases and uninspected variants separate
   from confirmed inputs. This census identifies assignments; it does not trace each input's domain.
2. **Choose small work units.** Assign one confirmed input path per worker, or a small group when
   inputs are genuinely coupled by the same restriction. For example, inputs that participate in one
   sum limit may be investigated together. A related input that merely changes a condition can be
   described as a dependency rather than bringing its entire domain into the group. Do not merge an
   entire dependency graph into one giant group; preserve an individual canonical entry for every
   path. If a shared rule is not yet known, start with the information available and let a worker
   report the dependency.
3. **Dispatch fresh focused workers.** For each unit, create a new subagent with a fresh, narrowly
   scoped context where supported. If a tool offers an empty-history option, use it. Supply the
   relevant instructions, entry point, exact revision or snapshot, assigned IDs and paths, conditions,
   minimal related dependency context, and required return format. Do not copy the coordinator's full
   conversation or unrelated worker results. Do not require a census subagent or a separate verifier
   for each input. One separate rejection-outcome reviewer is used per applicable group, as below.
   The worker must not invoke this skill as a coordinator, delegate recursively,
   assess test coverage, or describe application results for valid inputs.
4. **Run each group sequentially.** Start one group's discovery worker, wait for its actual response,
   and inspect whether it found rejection paths or could not determine whether they exist. For such a
   group, start one separate fresh rejection-outcome reviewer, wait for its report, reconcile it with
   discovery, and only then start the next group. Do not launch one reviewer per error or a separate
   cross-rule reviewer for each condition. A group with source-inspected evidence that it has no
   rejection paths needs no rejection reviewer. If a worker could not inspect enough source to decide,
   use the reviewer to investigate when it can access that source; if the source is inaccessible to
   both, mark the outcome unknown and the handoff partial rather than spawning a redundant task.
   Parallel work is appropriate only when explicitly requested or otherwise appropriate to the user's
   constraints. Fresh context limits per-task context, not cumulative usage or account/session quotas.
   If a limit stops a task, retain completed results, mark unfinished work partial, and do not repeatedly
   retry or describe an absent review as completed.
5. **Independently review rejection outcomes.** Give the reviewer only its instructions, the entry
   point and exact revision or snapshot, assigned paths, conditions, scope and minimal dependencies.
   Start it in a fresh context with empty history where supported. Do not give it the discovery result,
   a specific suspected trigger, the full conversation, or another agent's reasoning before it has
   derived the rejection paths from source. Give it only `references/rejection-reviewer.md` and its
   assigned scope, not this SKILL.md or coordinator-only material. A positive result must identify
   conditions and source evidence; no counterexample found is not evidence that the paths are bug-free.
6. **Account for shared rules, review findings and gaps.** Require discovery workers to identify newly
   found paths, shared constraints and affected IDs, with conditions and evidence. Add confirmed
   omissions to the census and schedule them; keep uncertain paths unresolved. Compare the separate
   review with discovery for each group and reconcile rejection guards, prerequisites, exceptions,
   handlers, conditions and confidence. Reconcile shared rules across affected entries with source
   evidence. If findings conflict or evidence is missing, retain `Unknown` and the question; never
   guess. Dispatch a fresh focused follow-up only when necessary to resolve a genuinely coupled rule,
   conflict, or high-uncertainty finding, or when the user requests it. Additional general-domain
   reviewers per input or per rule are not the default; the group-level rejection reviewer remains
   required where applicable.
7. **Check and assemble.** Account for every census path, completed discovery and applicable
   rejection review. Check the canonical schema, unique IDs and paths, defined symbols, evidence
   pointers, omission/null/default consistency, conditions and shared-rule references. Do not describe
   an outcome as independently reviewed unless a separate reviewer actually performed that review.
   Carry unknowns, failed tasks, missing reviews and inaccessible paths into the partial handoff, and
   state the review method and its limits. Do not claim certainty or guaranteed correctness merely
   because tasks finished.

For each input or coupled group, use a self-contained task payload adapted to the platform's tool:

```text
Role: focused domain-discovery worker (read-only)
Entry point and signature: <subject>
Repository root and exact revision/snapshot: <root, revision>
Assigned input or coupled group: <IDs, exact paths, known types and applicability conditions>
Minimal related dependency context: <paths, conditions, or shared rules needed for this unit>
Instructions: Trace the assigned paths through their actual layers. Apply Evidence principles,
Worker investigation, Domain notation and the relevant Handoff inventory requirements in
<path to this SKILL.md> to this assignment only. Do not invoke the coordinator workflow, spawn
agents, assess test coverage, or report result behavior.
Return: one complete canonical entry for each assigned path; layer restrictions, conditions,
source paths and lines, observed validation outcomes, transformations, effective domains,
reachability and observability, uncertainties, newly found paths and shared rules. Link each
shared rule to the affected input IDs. Do not return hidden reasoning or full transcripts.
```

### Rejection-outcome review

For each group with rejection paths, dispatch exactly one focused, separate reviewer for the group,
not one per input or per error. Start it with empty history where supported and send only this scoped
payload and the referenced reviewer instructions. Do not send this SKILL.md, this section, the full
conversation, discovery findings, or coordinator-only material to the reviewer.

```text
Role: independent rejection-outcome reviewer (read-only)
Entry point and signature: <subject>
Repository root and exact revision/snapshot: <root, revision>
Assigned paths and conditions: <IDs, paths, known conditions and minimal dependencies>
At least one rejection outcome is incorrect. Find it; report your strongest evidence-backed
candidate, or say you could not identify one.
Instructions: Read <skill-directory>/references/rejection-reviewer.md and follow it for this
assignment. Do not read the coordinator SKILL.md, invoke the coordinator workflow, spawn agents,
run application tests, or edit files.
```

The definite assertion in that payload is deliberate search framing, not evidence or an established
fact. Keep this explanation out of the reviewer's context. The coordinator must not repeat the
assertion to the user as factual merely because it appeared in the payload. Independently check every
reviewer lead against its cited source and applicable conditions. Distinguish confirmed conditional
source-level issues from plausible but unverified candidates and from no supporting evidence; correct
or discard unsupported leads and retain `Unknown` where evidence is insufficient. A user assertion
or existing source evidence may be reported only at its actual confidence. A suspected path is not a
runtime-confirmed defect or production incident. A reviewer finding no candidate does not prove the
paths bug-free.

A targeted follow-up receives only the relevant scoped findings, instructions, revision and source
references; it must identify its evidence and unresolved questions. Do not label a review independent
unless it was actually carried out by a separate agent. If subagents are unavailable, explain that
focused separate-agent discovery and rejection review were unavailable and continue serial investigation
only when permitted. Label the result self-reviewed or partial, identify unverified paths, and do not
claim independent verification. Do not request approval for routine read-only investigation.

## Evidence principles

- Trace the actual paths and transformations: parsing, splitting, normalization, conversion,
  aggregation, and expansion. Check relevant edge cases, such as empty strings or segments,
  repeated or trailing delimiters, whitespace, and case. Describe the actual transformation rather
  than an approximate rule. Keep incoming values distinct from derived quantities; do not equate
  query children with generated clauses without evidence.
- Separate established facts from inferences and unknowns for each rule, outcome, and reachability
  claim. A framework annotation or default alone does not prove that a provider is installed, a
  configuration is active, or a validation happens in a particular order. Identify assumptions and
  the evidence needed to confirm them. Tests can evidence an observed outcome in their context but
  do not prove behavior in every deployment.
- Distinguish an application constant, documented default, configured value, and actual runtime
  limit. Libraries and external services can impose deployment-dependent constraints. When the
  effective runtime setting or dependency is unavailable, say so rather than presenting the
  reference value as universal.
- Record each rule's owner, source, conditions, units, and actual outcome separately from desired
  behavior or documentation claims. Distinguish routing outcomes, argument conversion failures,
  validation failures, and later-layer failures. State a status, exception, or message only to the
  extent evidence supports it; leave uncertain outcomes unknown.
- Preserve conditions involving invocation variants, configuration, data, version, or earlier
  validation. Derive an effective domain only where the restrictions and transformation relations
  are established for the same path. A lower layer can narrow the effective domain; a looser lower
  layer may matter to other callers but does not broaden an upstream-guarded entry point.
- Match the strength of every domain claim to evidence for that exact input, path, layer, condition,
  and representation. The absence of a local validator does not establish the end-to-end domain:
  a parser, later validator, library, or external system may narrow it. When a relevant layer is
  uninspected or its setting is unknown, show the effective domain as `Unknown` or a known partial
  domain with an explicit unknown remainder; identify the known local rule and its scope separately.
  Do not derive a numeric input bound from a derived limit unless their relationship is established.
- A known necessary restriction is not proof of the effective domain. If a later layer may reject
  some values that pass `[a, b]` or a finite set, write `[a, b] ∩ Unknown` or `Unknown` with the
  qualified necessary bound, not an exact interval or set. Here `Unknown` denotes an unidentified
  subset of the values representable by the stated type; intersecting it with a necessary rule means
  only that accepted values are subject to both, not that any or every value in that rule is accepted.
  Name the uninspected layer, conditions and evidence, and retain unknown rather than inferring an
  exact bottleneck. Use the same qualifications in headline findings and all later summaries.

## Worker investigation

1. **Fix the assignment.** Identify the entry point, exact revision or snapshot, assigned input
   paths or coupled group, applicability conditions, minimal related dependencies and inaccessible
   parts. Report any newly discovered path or shared restriction to the coordinator; do not expand
   the assignment into an unrelated full-entry-point census.
2. **Trace each input.** Read code, schemas, and applicable documentation through each reachable
   converter, model, validator, service, library, and external dependency. Follow transformations and
   branch conditions to the limits they impose. Include nested inputs individually, not just their
   enclosing objects. Record precise file and line or documentation references for important claims.
3. **Derive domains per path.** Record caller-facing restrictions and layer-owned restrictions before
   combining them. Preserve inclusive or exclusive bounds, actual types, representability, units,
   and conditional variants. Explain bottlenecks and weaker links. If a transformed value's relation
   to the input is unknown, retain the lower-layer rule and mark the effective input boundary unknown.
4. **Assess reachability and observation separately.** For each boundary and owning layer, record
   reachability from the selected entry point as `reachable`, `unreachable`, or `unknown`; record
   observability at the specified layer and test or invocation path separately as `direct`, `indirect`,
   `unobservable`, or `unknown`. Name the conditions and evidence for each. A boundary unreachable
   from this entry point may still be directly observable at its owner through another entry point.
   A later rejection can indirectly establish that an earlier layer accepted an input. Mark a
   boundary unreachable only when representability or an earlier restriction prevents reaching it,
   not merely because a later layer rejects the request.
5. **Surface uncertainty.** If tracing finds no further restriction on a value, report the known
   type, nullability and other limits and ask whether the remaining unrestricted domain is intended.
   An intentionally unrestricted domain can be valid. Distinguish it from uninspected paths or
   unavailable evidence; ask targeted questions and continue independent discovery. Never invent a
   limit, validation outcome, or confidence.

## Domain notation

Return one canonical input inventory immediately after a concise scope. It is the handoff consumed by
coverage mapping, so every entry must use the same structure below rather than a table, a grouped
summary, or prose. Inventory every in-scope top-level input, nested object or collection container,
and leaf input path individually. Include every real discriminator-specific path, with its condition;
use an indexed wildcard such as `body.children[*].role` for a repeated structural path, not one entry
per runtime element. Do not combine separate paths in one entry even when they have the same domain.
Do not invent fields, paths, or optionality. List known finite values explicitly; a count or source
reference alone is not a domain. Distinguish actual input paths from derived quantities.

```text
<input ID> <path> : <type> = <domain>
  presence: required | optional | Unknown | N/A (<reason>)
  null: accepted | rejected | Unknown | N/A (<reason>)
  default when omitted: <value> | none | Unknown | N/A (<reason>)
  evidence: <precise source references or restriction IDs> | Unknown
```

The `= <domain>` is required on the first line for every input, including containers, dynamic sets,
and unknown domains. Express a known conditional domain on this line using a defined `case` or
predicate, with separate explicit `when` lines if helpful. Use `Unknown` on the first line when the
effective domain is not established, or `<necessary restriction> ∩ Unknown` for a known partial
constraint, and record its scope in that entry or the linked restriction section. Do not present an
exact interval or finite set as the effective domain when downstream behavior may narrow it. Do not
present an application-only unrestricted domain
as an established end-to-end `Any<T>` if downstream behavior is uninspected. The `evidence` line
points to actual source or a separately detailed restriction; it cannot stand in for the domain.
Attach relevant configuration, data, provider, and cache conditions and confidence to the canonical
line or immediately adjacent case lines; carry those same conditions into all later summaries. Use
`Unknown` for uninspected branches in a case expression, not an omitted branch or assumed outcome.

Presence, explicit null and default are separate required facts. Trace an omitted input through
binding, constructor or initializer, conversion, and validation under the stated conditions; do not
infer the value from how explicit null is handled. In `default when omitted`, `none` means no default
is supplied when omitted; it is not a synonym for null. If omission demonstrably supplies the null
value (including a language/runtime field default), write `null`, not `none (null)`; if the value or
meaning is uncertain, write `Unknown` and explain why. A binding default of null and a later validation
rejection can both be true; report each stage. Rejection on omission alone does not prove a null default.
Identify the stage and evidence for any known default and distinguish observed implementation behavior
from a promised interface contract. Use `Unknown` for each fact not established. Use `N/A` only when
the notion cannot apply on that path and give the reason; it is not a substitute for an unknown fact.
Add conditions and confidence when a fact differs between variants. If the same real path has
different types or domains by discriminator, retain one canonical entry with clearly labeled
conditional cases; introduce separate entries only for genuinely different paths.

- **Ordered types:** `[a, b]` includes both endpoints, `(a, b)` excludes both, and mixed brackets
  indicate the corresponding included and excluded bound. Use `(-∞, b]` or `[a, ∞)` for a one-sided
  bound; infinity denotes no additional bound on that side, not an input value. Interpret the
  interval as intersected with the type's representable range: `[0, ∞)` for a finite machine integer
  ends at that type's maximum, and does not imply infinitely many representable values. Include the
  actual type, units and precision so `Integer = [1, 100]` denotes representable integers, not all
  real numbers. For decimal or floating
  types record representation and relevant special values such as NaN or infinity only when evidence
  establishes their handling; do not assume a nearest continuous value exists.
- **Finite domains:** `{value1, value2, ...}` explicitly lists allowed values, including both
  booleans if applicable. Quote string values and escape them unambiguously. Use exact case and
  representation. If the set depends on runtime data, state its condition and source; if values
  cannot be enumerated, identify the governing predicate or reference rather than inventing a list.
- **Strings:** use `Any<String>` with `where length(path, <unit>) ∈ [a, b]` or
  `where matches(path, <pattern>)` as applicable; specify the length unit, regex dialect and match
  semantics when relevant. Retain normalization and case rules separately.
- **Dates and times:** use ordered intervals with explicit type, precision and, for timestamps,
  timezone or offset. State any calendar or representation assumptions.
- **Collections:** give the container an explicit domain on its first line, using a defined list,
  set, or predicate notation (or `Unknown`), not merely a type; specify length domain and units,
  element type and domain, whether null elements or duplicates are accepted, and ordering constraints
  if applicable. Give each nested element path its own complete canonical entry as well.
  If facts differ across branches, record each condition. Do not use a finite-value set to imply
  collection order.
- **Structured objects:** give the container an explicit first-line domain, then inventory each
  nested path with its own complete entry. State allowed/required fields, unknown or additional-
  property handling, discriminators, and conditions relating variants. Use an explicit `Object` or
  `Map` type to avoid confusing object properties with a finite set of values.
- **Compound and custom domains:** use readable predicates for unions, intersections, excluded
  values, cross-input, conditional, dynamic or application-specific constraints. Define each symbol
  and its conditions in the inventory. Before first use, provide an explicit glossary defining each
  nonstandard symbol, alias, predicate, function, and derived quantity, mapping it to canonical input
  IDs or fully qualified paths and specifying its meaning, units, conditions, and source; ordinary
  locally bound variables and standard mathematical operators need no glossary. For aliases of
  request inputs distinguish caller-supplied from post-default values; qualify nested names by their
  owning path or locally bind them. If a relationship or symbol cannot be established, write `Unknown`
  and preserve the known layer restriction instead of introducing an undefined name or a guessed
  numerical range.
- **Unknown versus unrestricted:** `Unknown` means the domain or relevant part was not established,
  for example because a path or runtime dependency could not be inspected. `Any<T>` means no further
  restriction within type `T` was found after tracing the relevant path; state the scope and ask the
  user to confirm whether that is intended unless evidence establishes the intent. Known partial
  constraints may be shown alongside an `Unknown` remainder; do not claim `Any<T>` for an incomplete
  investigation. Qualify the exact inspected scope for `Any<T>` and the evidence for every
  conditional variant. Distinguish no explicit validation from proof that every representable value
  works; when downstream behavior or data-dependent filtering is unknown, use `Unknown` for the
  effective domain and report a local unrestricted domain only as a layer-specific finding.

For example, `pageSize` and `fromRecord` below denote the post-default values of inputs I1
(`pageSize`) and I5 (`fromRecord`), respectively; both are measured in records, under the path
conditions and evidence listed for those inputs. `length(xs, elements)` counts list elements. The
`mode` symbol denotes the supplied value of I2 (`mode`). Values and paths are illustrative:

```text
I1 pageSize : Integer = [1, 500] where fromRecord + pageSize ≤ 300000
  presence: optional
  null: rejected
  default when omitted: 10
  evidence: Controller.java:42, SearchService.java:80 (R1, R2; established for the stated path)
I2 mode : String = {"minimal", "full"}
  presence: required
  null: rejected
  default when omitted: none
  evidence: Mode.java:20 (R3)
I3 roles : List<String> = {xs | length(xs, elements) ∈ [1, 10] and ∀x ∈ xs: x ∈ {"admin", "reader"}}
  presence: optional
  null: rejected
  default when omitted: none
  evidence: Roles.java:15 (R4)
  element null: rejected; duplicates: allowed; ordering: preserved
I4 roles[*] : String = {"admin", "reader"}
  presence: required when an element exists
  null: rejected
  default when omitted: N/A (individual list elements cannot be omitted)
  evidence: Roles.java:15 (R4)
I5 fromRecord : Integer = [0, ∞) where fromRecord + pageSize ≤ 300000
  presence: optional
  null: Unknown
  default when omitted: 0
  evidence: Controller.java:40, SearchService.java:80 (R5)
I6 body.note : String = Unknown
  presence: optional
  null: accepted at binding; downstream outcome Unknown
  default when omitted: case mode = "minimal": null at binding; mode = "full": Unknown
  evidence: Note.java:12 (R6; binding established only for minimal mode; downstream uninspected)
  known local domain: Any<String> at binding; effective domain Unknown
I7 query.quantity : Integer = [1, 1000] ∩ Unknown
  presence: optional
  null: Unknown
  default when omitted: Unknown
  evidence: Quantity.java:30 (R7; [1, 1000] necessary at binding; downstream uninspected)
```

Examples are illustrative only; derive real domains, conditions and outcomes from the target code.

## Handoff inventory

Return the inventory in this order so another skill can consume it without repeating discovery:

1. **Scope:** entry point and signature, repository revision or snapshot, variants, relevant
   configurations, uninspected parts, and whether the coordinator's input census is complete.
2. **Canonical inputs:** emit each input and nested path separately in the exact notation above,
   including every required field. Include conditional domains and enumerated values in the entry;
   transformations and layer paths may be linked by the evidence IDs. Do not replace entries with a
   table or prose, or use grouped paths such as `source / type / target` for different inputs.
3. **Restrictions:** each stable restriction ID identifies its input IDs, rule and units, owner,
   conditions and source. Include established rejection or routing outcomes and message details
   with evidence, or label them inferred/unknown. Identify cross-input rules once and link each input.
4. **Effective domains:** per path or conditional variant, show layer-owned rules, the combined
   caller-facing domain, bottleneck, and weaker links. Retain distinct caller and derived units.
5. **Boundary reachability:** for each applicable boundary and owning layer, separately record
   reachability from the selected entry point (`reachable`, `unreachable`, or `unknown`) and
   observability on the stated invocation path (`direct`, `indirect`, `unobservable`, or `unknown`),
   with conditions, confidence and evidence for each. Record an alternative owner-level path when it
   makes a boundary observable even though the selected entry point cannot reach it.
6. **Rejection review:** identify each applicable group, independent review status, prerequisites,
   conditional alternate outcomes and evidence, conflicts or missing review, and verification limits.
7. **Unresolved questions:** distinguish unrestricted domains needing confirmation from uncertain
   rules or outcomes and uninspected paths or dependencies. State what evidence is missing.

The inventory must remain useful even when partial: carry unknowns forward, continue reporting
established domains, and never imply an uncertain rule or undocumented outcome is proven.

The coordinator applies the following completeness and consistency checklist to the census and
returned discovery and rejection-review results. Where source evidence is missing or contradictory,
preserve `Unknown` or schedule a focused follow-up rather than silently resolving the claim. The
separate reviewer verifies only rejection outcomes in its assigned scope, not the whole domain:

1. **Census:** reconcile the enumerated inputs and conditions against canonical paths,
   including framework mapping, applicable content-negotiation headers, discriminator variants,
   recursive fields, and container/element paths. Each confirmed in-scope path must have exactly one
   entry. Track inaccessible or suspected inputs separately; do not count them as confirmed paths.
2. **Required fields and defaults:** each first line has an ID, path, type, `=`, and domain; separate
   presence, null, default, and evidence lines exist. Compare the worker's cited binding, initializer,
   explicit-null and validation facts for consistency. `none` and `null` are distinct; replace
   contradictions or unsupported facts with `Unknown` and state the missing evidence.
3. **Symbols:** trace every nonstandard identifier in each domain, condition, formula, and derived
   relation to a glossary definition that maps to canonical IDs or fully qualified paths, with units,
   conditions, evidence, and whether values are supplied or defaulted. Correct undefined, ambiguous,
   or unqualified nested names, or mark that relation `Unknown`; define locals when using predicates.
4. **Domains and evidence:** check that the worker supplies a source reference and applicable path
   and conditions for each bound, allowed value, `Any<T>`, outcome, confidence and reachability claim.
   Compare its findings across the canonical line, case expression, effective-domain section and
   summary. Carry an uninspected downstream layer as `∩ Unknown` or `Unknown` with its necessary
   constraint; preserve data, configuration, provider and cache conditions. A source pointer and
   consistency check do not prove the worker's interpretation; use a targeted follow-up if evidence
   is missing or in conflict, and label unverified assumptions as inferred or unknown.

The coordinator returns actionable conflicts for a focused follow-up only when needed. Replace
missing facts with `Unknown` or explained `N/A`, not omissions. Report whether the census and each
worker result are complete; list inaccessible paths, suspected inputs, unresolved symbols, conflicts,
and sources of uncertainty. Identify the review method for each path or shared rule and distinguish
worker self-check, coordinator consistency check, and separate rejection-outcome review. If a worker
or applicable reviewer fails, a quota is hit, or evidence is incomplete, explicitly mark affected
outcomes or the inventory partial.
Do not claim independent verification or guarantee correctness solely because tasks completed.
