---
root: true
targets:
  - '*'
description: 'Logseq Encode Garden - Instructions for AI'
globs:
  - '**/*'
---
# Logseq Encode Garden - Instructions for AI

This repository is a personal Logseq knowledge graph (not a software project): personal notes, research, and thoughts in Logseq's hierarchical, block-centric structure. Logseq is a privacy-first, open-source platform; each block inherits its parents' tags, and pages use a special flavor of Markdown (LFM). It is not a software project — no `progress.md` files; don't treat it like an app codebase.

First-time setup: `mise run setup` (tools, Git hooks, `rulesync generate`; safe to rerun). Run it once per clone, before other work in a fresh clone; a new worktree of a set-up clone needs nothing.

## Key directories
- `pages/*.md` — all non-journal pages. Namespaced pages use triple underscores on disk: `[[Project/Tasks]]` ↔ `pages/Project___Tasks.md`. Page file names must be unique across the whole graph. Do not create real subfolders for namespaces.
- `journals/YYYY_MM_DD.md` — daily journal entries.
- `assets/` — images, PDFs, and attachments referenced via relative links.
- `logseq/` — graph configuration (usually don't edit).
- `tools/` — utility scripts (gitignored; separate repos).
- `.rulesync/**/*.md` — AI instruction sources, compiled by [rulesync](https://github.com/dyoshikawa/rulesync) into per-tool configs.

## Canonical sources (hard rule for agents)
- Edit **only** files under `.rulesync/` (rules, skills, commands, subagents, config, and `rulesync.jsonc`). Never hand-edit the generated outputs under `.claude/`, `.cursor/`, `.github/`, `.codex/` — treat them as read-only compiled output.
- If a tool's copy looks wrong, fix the matching `.rulesync/` source and run `rulesync generate` from the repo root, using the `rulesync` that mise provides. Commit both the source change and the tracked generated files.
  - `npx rulesync` resolves to a separately cached copy several major versions behind the mise-provided one (8.15.0 against 16.17.0, measured 2026-08-26), so the two generate different output.

## Editing the graph
- Every page/journal edit follows the always-on `logseq-core` rule (protected `tags::`, LFM basics, naming, no-agent-taint, journal updates, block-ref safety).
- Absence of a `.md` file ≠ absence of a page: a `[[Namespace/Page]]` referenced anywhere exists logically. `grep` before concluding a page is missing; linking is complete without creating a file.

## Git workflow in this repo
- Every agent change, a one-line journal entry included, follows `pages/My___AI___Rule___Dev___Workflow___Knowledge-Garden-Change-End-to-End.md`: a worktree under `.worktrees/`, a pull request the agent merges, worktree cleanup and a fast-forwarded `main`. A change to this garden alone needs no `tend-dotfiles` finish. Edits codekiln makes themselves go straight to `main`.

## Writing and corrections
- Before drafting or sending as codekiln, open `pages/My___Pref___Writing.md` and `pages/My___AI___Rule___End-what-you-draft-for-me-with-my-AI-disclosure.md`. The attribution should give codekiln something to search for: the actual safe thread title, or a labeled search phrase posted in the visible conversation when the title is unavailable or unhelpful.
- When codekiln corrects a standing preference, use `pages/My___AI___Rule___Suggest-Fixes-That-Reach-Every-Agent.md` to record the lesson in the shared source and check it on a safe example. Don't treat a generated file or one harness's memory as the shared source.

## Skills index (task → skill; bodies load on demand)
- LFM details (footnotes, naming rationale, file↔link table, logical-vs-disk) → **logseq-lfm**
- Convert pasted/standard Markdown to LFM → **logseq-convert-md-to-lfm**
- Tables in LFM → **logseq-table-formatter**
- Diataxis how-to / tutorial / reference / explanation pages → load **[[Logseq/Entity/Diataxis]]** and the matching child entity page (via **logseq-entity**)
- AI model mentions and model pages → load **[[Logseq/Entity/AI/Model]]** (graph page)
- Asset / image / PDF links → **logseq-asset-linker**
- Proxy pages / `logseq://` URLs → load **[[Logseq/Entity/Proxy/Page]]** (graph page)
- ChatGPT Deep Research, from running it in Chrome to filing the report → **chatgpt-deep-research**, which points at **[[ChatGPT/Deep-Research/How-To/Run-a-Report-and-File-It]]** (graph page)
- YouTube transcript notes → **logseq-youtube-notes**
- Slide decks → **logseq-slides**
- Forum hubs and forum posts → load **[[Logseq/Entity/Forum]]** and **[[Logseq/Entity/Forum/Post]]** (via **logseq-entity**)
- Block IDs / `((uuid))` refs → **logseq-block-ids**
- Entities (dedup, create/update, type pages, journal record) → **logseq-entity**; person hubs → **logseq-person** command; garden naming prefs → **logseq-pref**
- Wikilink resolution / stub prevention → **logseq-link-hygiene**
- Flashcards / Keyshort cards → **logseq-flashcard**
- Favorite-driven flashcard decks (generated from :favorites, kept in sync) → **logseq-flashcard-favorite**
- Questions (`/Q/` pages) → **logseq-question**
- Weekly page setup (week, todos and day pages) → **logseq-update-week**
- Today I Learned items on the day page → **logseq-til**
- GitHub / GitLab repo links off the `Person/<Name>/<SCM>/<Project>` form → **logseq-normalize-scm-project-links**
- Journal formatting (change log + editorial titles) → load **[[Logseq/Journal]]** (graph page)
- Week reviews (the week of codekiln's public technical life) → load **[[Logseq/Entity/Week/Review]]** (graph page)
- Working today's journal requests under a Ghost Gardener heading → **ghost-gardener**
- Git staging/commits → **git-conventions**; end-of-session checkout → **landing-the-plane**
- Rulesync usage / authoring skills → **rulesync**, **rulesync-create-skill**
- Visitor onboarding / act as codekiln's agent and answer a visitor's questions about codekiln from the garden → **ask-my-agent-anything-about-me**
