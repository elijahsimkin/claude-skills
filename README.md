# Agent skills

Personal reusable skills for coding agents, including Claude Code and Codex. Each skill has a
`SKILL.md` file; follow your agent's instructions to install the desired skill in its skills directory.
This checkout can also be used as the `~/.claude/skills` folder itself.

## Install on another machine

```bash
git clone git@github.com:elijahsimkin/claude-skills.git ~/.claude/skills
```

If `~/.claude/skills` already exists, clone elsewhere and move its contents in. `synced/` is managed
by the Claude app and is ignored.

For Codex, copy an individual skill directory into `~/.codex/skills/` and restart Codex. For
example, from this checkout:

```bash
mkdir -p ~/.codex/skills
cp -R behavior-matrix ~/.codex/skills/
```

## Skills

| Skill | Status | Use it to |
|---|---|---|
| [behavior-matrix](behavior-matrix/SKILL.md) | Draft | Discover input behavior and propose evidence-based behavior matrices |
| [contract-coverage-map](contract-coverage-map/SKILL.md) | Mature: used on real endpoints | Map an endpoint's input contracts to the tests that cover them, as a Mermaid diagram |
| [testing-checklist](testing-checklist/SKILL.md) | Draft: the behavior-test layout is still open | Check what a new feature needs tested for thorough coverage |
| [document-evs-query-nodes](evsrestapi-client-sdk/document-evs-query-nodes/SKILL.md) | Draft: checked with a fresh-context agent | Document EVS query nodes with real NCIt examples and one-field variations, excluding shared search behavior |

The behavior-matrix skill's [synthetic evaluation](behavior-matrix/evaluations/synthetic-interactions-2026-12-03.md) records how it handled independent and interacting inputs.
