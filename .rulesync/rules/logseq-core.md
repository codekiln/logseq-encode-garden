---
root: false
targets:
  - '*'
description: 'Always-on Logseq guardrails for every page/journal edit (protected tags, LFM basics, naming, no-agent-taint, journal updates, block-ref safety)'
globs: ['{journals,pages}/**/*.md']
---

# Logseq core guardrails

These apply to every edit of a page or journal. The `logseq-lfm` skill has the details.

## Never touch `tags::`

Never add, change or remove a page's `tags::` property, even when a tag looks missing or wrong: codekiln's own tagging system depends on it. Inline `#tags` and other properties may change when asked.

## LFM

Every line is a `-` bullet, headings too (`- # Heading`). TAB indentation nests blocks, and headings nest by level. No blank lines, except the one Logseq writes after the page properties. No ordered lists: write `- 1. First`. Code fences sit inside a bullet; use `~~~` for a fence nested in another. Page properties (`key:: value`, kebab-case keys) come first; `[[Logseq/Frontmatter]]` defines them.

## Names and links

- `[[A/B]]` is the file `pages/A___B.md`. Never make namespace folders or put `___` in a link.
- A page that is linked anywhere exists without a file. Grep `pages/` and `journals/` before calling a page missing, and create a file only when you have content for it.
- Name a new page in the singular, per `[[My/Principle/Referential-Transparency]]`. Existing page names stay.
- Aliases are codekiln's to curate: suggest an `alias::` in chat, never write one unasked.
- Link only to pages that exist (the `logseq-link-hygiene` skill), and never a page to itself.
- `[[My/Pref]]` holds codekiln's preferences; instructions for agents go under `[[My/AI/Rule]]`.

## No agent taint

Keep the request, the task's reasons and process notes ("I preserved tags", "I used an iframe", "because the user asked") out of pages, unless codekiln asks to record them; they go in chat. Write only what a person would still write on the page without the task in mind. Before finishing, check added lines for *intentionally*, *because the user asked*, *I*, *we*, *this edit*, *snapshot*, *agent*, *instruction* and *request*: each is worth a second look.

## Record edits in today's journal

Record each page created or changed in `journals/YYYY_MM_DD.md`, as `[[Logseq/Journal]]` says.

## Block references

Never put a `((uuid))` ref or a `[[link]]` in backticks; it renders as plain text. Keep an `id::` line with its block, and before removing one, grep the graph for `((that-uuid))` (the `logseq-block-ids` skill).
