---
name: document-evs-query-nodes
description: Document and scaffold node-specific examples for new or changed evsrestapi semantic-search nodes and filters in the client SDK. Use real NCIt queries and one-field variations. Excludes shared search behavior and general endpoint documentation.
---

# Document EVS query nodes

Create or update client SDK examples for the requested node or filter. Document
what that node does and its own input rules, using calls someone would actually
make against NCIt.

## Scope boundary

- Document only behavior owned by the requested node or filter. Discover its
  inherited behavior too, but include it only when it determines that node's
  matching or node-specific fields.
- Do not generate, extend, or duplicate shared search documentation. Do not add
  paging examples, page-size variations, include/projection examples, response
  metadata tutorials, shared defaults, generic parser errors, missing node-type
  errors, query-depth limits, JSON-nesting limits, or result-window limits.
- Hold shared request parameters fixed in all examples. A concise expected result
  such as HTTP 200, HTTP 400, or zero matches belongs with its node-specific case;
  it is not a reason to add a shared response tutorial.
- Do not wrap the node in `And`, `Or`, or `Not` to demonstrate composition or
  nested validation. If a logical node is itself the requested subject, document
  that logical node's own behavior.
- Leave an existing shared search page unchanged. A brief link to an existing
  shared page is sufficient; do not create one through this skill. A separate,
  explicit user request for shared documentation is outside this skill's work.

## Find the actual behavior

Read applicable repository instructions. Locate the client SDK documentation and
the evsrestapi implementation, which may be in a sibling checkout. Trace the
requested node's fields, inherited matching, serialization, validation, and
relevant tests before describing its behavior. Distinguish test assertions from
results of tests actually run.

Build a short inventory of node-specific behaviors. Include supported ways to
identify a relationship or target, optional fields, matching semantics, and
node-specific errors. Check the inventory against existing tests to avoid missing
an important behavior. Tests are evidence, not a mandate to publish every test:
exclude shared endpoint checks and composition tests even when their fixture uses
the requested node. Do not change production code or add implementation tests
merely to write documentation.

Choose one useful NCIt scenario and keep its relationship fixed while comparing
names and codes. Prefer Melanoma (`C3224`) as the main target when it fits the node
and produces meaningful matches; otherwise find a better supported scenario.
Verify the relationship actually points to the target in the correct direction.
Use a deployed/local API when available; existing samples and direct index queries
can establish data evidence but are not captured API responses.

For roles, distinguish `R` role codes from `A` association codes. An association
used as a role is a useful error example. Use a non-subset association such as
`A13` (`Related_To_Genetic_Biomarker`) after checking it in the current data;
do not use subset membership as the representative association.

## Select and order examples

Order examples from minimum possible, to additive, to modifying, to implicit
matching behavior and incorrect requests.

- Start with required fields only, explicitly showing that an optional target is
  unnecessary.
- Give every variation a named baseline. Change exactly one body field, including
  adding or removing a field; keep the other body fields and URL parameters fixed.
  Compare each variation with its stated baseline, not necessarily the preceding
  example.
- Make headings explicit about names versus codes and which fields remain fixed.
  For a relationship with an optional target, use this opening sequence when
  supported: relationship by name without target; relationship by code without
  target; target by name with relationship name; target by code with relationship
  name; relationship by code with target by code.
- Use the name and code of the same relationship and the same target. Show equal
  totals and concept results when verified. Compare content, not incidental
  request timing. Do not assume target-name matching is equivalent to target-code
  matching: analyzed word matching can broaden results. Explain observed
  differences and case sensitivity from the implementation.
- Add meaningful changes to optional fields and node-specific failures. For
  `HasRole`, these can include an unmatched target, unknown role with the available
  role list, wrong-case role name, association supplied as a role, missing/null
  role, target supplied as an unsupported query object, and a field that this node
  does not support. Apply only the cases actually supported by the node's code.
- Keep syntactically valid but unrelated targets distinct from nonexistent target
  identifiers. Verify zero-match examples against the selected relationship; a
  target that is empty for one role may match another.

See [the role example](references/roles-example.md) when a concrete name/code
sequence or role failure example would help. Its identifiers are examples to
verify, not a requirement for every node.

## Scaffold and write

Follow the established SDK location and language conventions. For semantic-search
pages, preserve this organization:

```text
semantic-search/
  semantic_search.md
  roles.md
  associations.md
  hierarchies.md
  samples/
    curl/
      roles-role-name.txt
```

Create only the requested node pages, required index entries, and the samples
needed for their examples. Do not create unrelated topic placeholders. Remove
`Has` from a node's public topic name and use the conventional plural, such as
`HasRole` to `roles.md`, `HasAssociation` to `associations.md`, and `HasProperty`
to `properties.md`. Reuse an established grouping such as `hierarchies.md`.

Each example must have this shape, using a real language identifier in the fence:

````markdown
## Name of the behavior

Describe the practical question, the one changed field and its named baseline,
and the expected behavior.

```bash
A complete runnable call in the selected language
```

See sample payload in `samples/curl/descriptive-example-name.txt`.
````

Use `samples/<language>/<name>.txt` relative to the topic page, descriptive stable
filenames, and a separately captured payload for each call. Follow requested
languages or existing nearby examples; do not expand to every SDK language by
default. Keep commands self-contained apart from explicitly described setup such
as `API_URL`. Error commands must leave the error status and body visible.

Capture actual API outputs when an appropriate endpoint is available. Never
invent JSON, role lists, counts, or sample files. When execution is unavailable,
mark paths as capture pending and clearly distinguish code-verified expectations,
direct data checks, and executed API calls. Scope fixed counts to the NCIt release
checked; avoid implying they are permanent guarantees.

## Review

Check command syntax, request bodies, relative links, and one-field differences
against named baselines. Confirm each sample is real or explicitly pending.
Recheck that every section answers a question about this node, and that shared
search documentation and composition examples were not added. Report the pages
changed and material verification limits.
