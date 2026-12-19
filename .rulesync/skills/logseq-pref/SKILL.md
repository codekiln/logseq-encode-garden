---
name: logseq-pref
description: >-
  Load [[Logseq/Pref]] and linked pages for encode-wide garden preferences
  (page naming, namespaces, editorial defaults) before creating pages or entity
  types. Use when aligning new titles with [[Logseq/Pref/Page/Name]], refreshing
  prefs in-graph, or routing alongside logseq-entity for naming—not for per-entity
  definitions (those stay on [[Logseq/Entity/<Type>]]).
targets: ["*"]
codexcli:
  short-description: Load Logseq/Pref hub for encode naming prefs before graph edits
---

# Logseq Pref

Use this skill when work touches **how** this encode garden titles pages and namespaces, independent of a single entity type.

## Default path

1. Open **`[[Logseq/Pref]]`** when the page exists.
2. Follow links to concrete preference pages—typically **`[[Logseq/Pref/Page/Name]]`** for singular names, nested paths, and **`[[My/Principle/Referential-Transparency]]`** (hyphens in place of spaces, Title Case kept).
3. Do **not** invent prefs that are not on those pages; defer gaps to the human or to **`[[Logseq/Entity]]`** for entity-specific rules.

## My/Pref versus My/AI/Rule

- **`[[My/Pref]]`** holds codekiln's preferences about things in the world: tools, writing, dev setups, products.
- Instructions for AI agents go under **`[[My/AI/Rule]]`**, never under My/Pref. A page that mixes the two splits: the preference stays under My/Pref, the instruction moves to My/AI/Rule, and each links the other.
- The `logseq-my-pref-audience` pre-commit hook fails on a new My/Pref page whose text addresses agents ("an agent must", "agents should").

## Relationship to other skills

- **logseq-entity** covers registry, dedupe, instances, and **`[[Logseq/Entity/<Type>]]`** entity definitions. Load **logseq-pref** first when naming **new** entity definition pages or choosing their namespace so prefs and registry stay aligned.

## References

- Encode registry (which entity paths exist): **`[[Logseq/Entity]]`**
- Alias strategy: **`[[Logseq/Frontmatter/alias]]`**
