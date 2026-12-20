---
root: true
targets:
  - '*'
description: 'Logseq Encode Garden - Instructions for AI'
globs:
  - '**/*'
---
# Logseq Encode Garden - Instructions for AI

A personal Logseq knowledge graph in Logseq-Flavored Markdown (LFM), not a software project. `pages/` holds every page, `journals/` the day pages. Every page and journal edit follows the `logseq-core` rule.

In a fresh clone, run `mise run setup` once before other work; a worktree of a set-up clone needs nothing.

## Generated AI config

Edit only `.rulesync/` and `rulesync.jsonc`. The files under `.claude/`, `.agents/`, `.cursor/`, `.github/` and `.codex/`, and `CLAUDE.md` and `AGENTS.md`, are generated: regenerate them with the `rulesync generate` that mise provides, never `npx rulesync`, which runs an older major version, and commit the tracked output with the source.

## Changes

Every agent change, a one-line journal entry included, follows `pages/My___AI___Rule___Dev___Workflow___Knowledge-Garden-Change-End-to-End.md`. A change to this garden alone needs no `tend-dotfiles` finish.

## Guidance kept on graph pages

Skills load by their descriptions. Some task guidance lives on graph pages instead; read the page when the task comes up:

- Diataxis how-to, tutorial, reference and explanation pages: `[[Logseq/Entity/Diataxis]]` and its child page.
- AI model pages and mentions: `[[Logseq/Entity/AI/Model]]`.
- Proxy pages and `logseq://` URLs: `[[Logseq/Entity/Proxy/Page]]`.
- Forum hubs and posts: `[[Logseq/Entity/Forum]]` and `[[Logseq/Entity/Forum/Post]]`.
- Week reviews of codekiln's public technical life: `[[Logseq/Entity/Week/Review]]`.
- Any other kind of page: its `[[Logseq/Entity/<Type>]]` page, through the `logseq-entity` skill.
