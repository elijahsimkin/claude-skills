# Interaction-analysis recipe

Use this recipe to decide whether selected behavior inputs can be tested in separate groups. Its examples are illustrative, not evidence about the system under analysis. Use the actual execution path, contracts and documented restrictions to establish domains and behavior. Apply the scope, choice selection, evidence requirements and confirmation rules in the parent skill.

Before starting, create a temporary Markdown working file outside the project working tree. Update it at the end of each step and retain earlier results. It is a working aid, not a permanent deliverable unless the user requests one. Reuse the recorded choices and evidence in the eventual proposal.

## 1. List inputs and their selected choices

Discover each input's valid domain and select values using the parent skill. Keep omission and explicit null as distinct choices when both are valid. Record relevant data states separately, distinguishing absent keys, present null, empty and non-empty values. Do not infer a domain from states present or absent in a fixture.

**Working-file deliverable:** an input inventory table with discovered domain, selected choices, defaults, null, omission, evidence and unknowns. For example:

| Input | Selected choices | Default |
|---|---|---|
| category | all, active, omitted | all |
| page_size | 1, 2, 3, omitted | 2 |
| include | minimal, detail, omitted | minimal |

This establishes what can vary. It does not decide which inputs belong together. The complete inventory must also record the discovered domains and evidence, even though this abbreviated example does not.

## 2. Trace each input to observable effects

For each input, follow the actual execution path through called functions until it reaches observable behavior. Record where the input is read, what it changes, and what later steps consume that change. Include matching, ordering, paging, fields, metadata, displayed content, state changes, emitted events or device actions as applicable.

**Working-file deliverable:** an input-to-effect table with processing and precise source references. For example:

| Input | Processing | Observable effects |
|---|---|---|
| category | Filters records | Which records can appear |
| page_size | Slices ordered records | How many records appear |
| include | Formats each selected record | Which fields appear on each returned record |

This table is not proof of independence. Inputs with different apparent purposes can meet later in the execution path.

## 3. Identify where paths meet

Compare the traces. Look for one input affecting:

- Data consumed by another input's processing.
- A branch that changes how another input is interpreted.
- A shared limit, default, constraint, ordering rule or output calculation.
- Whether another input's effect can be observed.

**Working-file deliverable:** an interaction-candidate table. For example:

| Inputs | Where their paths meet | Question to investigate |
|---|---|---|
| category × page_size | Both affect the selected page | Does filtering change which records a page size returns? |
| include × selection | Formatting receives the selected page | Does include change selection, or apply the same formatting rule to every selected record? |

Shared data flow is a reason to investigate, not by itself proof that the rules interact.

## 4. State a testable independence claim

For each candidate separation, write a precise claim about the rule, its scope and its conditions. Cite source evidence. Do not require the complete outputs to be identical: distinguish the data selected from the rule applied to that data.

For an illustrative implementation where formatting occurs after selection:

> For every selected record, minimal returns its ID and detail returns its ID and profile. This formatting rule is the same regardless of category and page size. The inclusion choice is used only after filtering, sorting and slicing, and cannot change page membership.

**Working-file deliverable:** a claim for each proposed separation, with the affected inputs, source evidence, scope and conditions beside it.

For comparison, an implementation that removes records without profiles when `detail` is selected *before* slicing cannot support that claim: the inclusion choice changes page membership. An absent profile key and a present key with a null value are distinct states and must be traced separately.

## 5. Try to disprove each claim

Work through selected choices and relevant branches looking for a counterexample. For example:

- Does a particular include choice filter records?
- Does an absent profile key behave differently from a present null profile?
- Does a page boundary cause the formatter to behave differently?
- Is a preset or special value handled on a different path?

Use source evidence to reason about the entire selected scope. Concrete examples can expose an interaction, but a few examples alone do not prove it is absent.

**Working-file deliverable:** an evidence and counterexample table with the challenges examined and a supported, disproved or unresolved classification. For example:

| Claim | Source evidence or counterexample | Decision |
|---|---|---|
| include does not change page membership | Used only after selection in the illustrative independent implementation | Supported for the selected choices |
| category and page_size can be separated | Changing category changes which record occupies the third position | Keep the affected choices together |
| include does not change page membership | detail removes records before slicing in the illustrative interacting implementation | Keep the affected interaction together |

If a path is uninspected or behavior depends on unknown configuration, mark the claim unresolved. Retain the affected combinations in the product unless the user explicitly approves a narrower scope after seeing the uncertainty and limitation.

## 6. Check that representative data can expose each rule

A separated case helps only if its data can reveal the behavior. For example, a selected page with both a present null profile and a present non-null profile can expose more formatting behavior than an empty page or one containing only identical profiles. Determine separately whether absent keys and empty values are valid and reachable; do not infer that from fixture contents.

**Working-file deliverable:** a fixture-requirements table with availability and unknowns. For example:

| Behavior to observe | Required data |
|---|---|
| Category filtering | At least one active and one inactive record |
| Paging | Enough matching records to distinguish selected page sizes |
| Inclusion formatting | Selected records with both null and non-null profiles |

The example states fixture needs, not universal domain restrictions. Record unavailable or unobservable cases explicitly.

## 7. Build proposed groups and account for what separation removes

Start with the full feasible product. For each proposed separation, state the evidence-supported independence claim, the cross-group combinations no longer exercised, the cases covering every selected choice, the cases retained for known interactions, fixed inputs, representative data, and any uncertainty or coverage limitation. Different selected values alone are not evidence of an interaction between rules. A uniform rule still needs cases that make relevant data states observable.

**Working-file deliverable:** a grouping proposal with counts. For the illustrative independent implementation:

| Group | Inputs | Cases |
|---|---|---:|
| Selection | category × page_size | 3 × 4 = 12 |
| Formatting | include, with a representative selected page | 3 |
| Interaction cases | None identified for inclusion under the traced implementation | 0 |

This proposal removes the cross-product of include with category and page-size choices. Its justification is the source-backed per-record formatting rule, not merely the existence of a separate function. Count overlaps between groups when reporting distinct invocations. For the interacting implementation, keep the affected combinations together or propose explicit cases that cover the established interaction, following the parent skill's evidence and approval rules.

## 8. Ask for confirmation, then generate complete confirmed groups

Present the domains, groups, evidence, omitted cross-group combinations, fixture requirements, counts and uncertainties. Wait for confirmation unless the user already explicitly confirmed the same proposal. After confirmation, generate every feasible row within each confirmed matrix and every agreed focused or interaction case. Preserve omission and null as distinct selected choices where valid. Do not silently sample or replace a complete matrix with an excerpt.

**Working-file deliverable:** the complete proposal and its confirmation status; do not write matrix rows before confirmation.

The decision rule is: separate inputs when the same behavior rule applies across the other inputs' selected choices and the execution path supports that claim. Keep combinations together when another input changes that rule, introduces a shared constraint or leaves an unresolved interaction.
