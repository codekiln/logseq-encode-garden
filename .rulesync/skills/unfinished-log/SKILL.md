---
name: unfinished-log
description: >-
  Build or refresh one day's Unfinished Log page, [[Unfinished/Log/YY/MM/DD-Ddd]],
  in logseq-encode-garden: a short list of what codekiln started that day and
  left unfinished (sentences that trail off, empty bullets and TODOs, DOING with
  no follow-up, headings with no body, terms with no page), most recently touched
  first, each with a link, a quote, what they were doing and how to pick it up.
  Use when asked for "unfinished log", "what did I leave unfinished", "refresh
  today's unfinished items", or when run headless at the end of the day.
targets: ["*"]
codexcli:
  short-description: Build or refresh a day's Unfinished Log page
---

# Unfinished Log

[[Logseq/Entity/Unfinished/Log]] is the type page. Read it first: it says what counts as an entry, the page name, the page shape and when an entry drops off. This skill is the procedure.

## Steps

1. **Pick the day.** Today unless a date is named. Page name `Unfinished/Log/<YY>/<MM>/<DD>-<Ddd>`, file `pages/Unfinished___Log___<YY>___<MM>___<DD>-<Ddd>.md` (`date +%y/%m/%d-%a`).
2. **List candidates.** From the worktree or the checkout, run:
   - `python3 .rulesync/skills/unfinished-log/scripts/candidates.py --date YYYY-MM-DD`
   - It reads codekiln's registered checkout, where their uncommitted writing lives, and prints `time, source, file, line, signal, text`, newest first. Its docstring has the full contract.
3. **Judge each row.** Open the file around the line.
   - `direct` and `uncommitted` rows are codekiln's writing. A `merge` row is an agent's pull request: keep it only when the line is codekiln's words committed as written, such as their lowercase journal prose on a `*/Log/*` page, never an agent's answer page.
   - Group rows that are one thought: a term page with an empty bullet and the journal line that names it are one entry.
   - Drop `term-without-page` when the link already appeared before that day (`git log -S'[[Name]]' --until=YYYY-MM-DD --oneline`), or when the page exists only as a namespace parent.
   - Drop anything addressed to `@AI` or `[[Ghost Gardener]]`, and an empty bullet that only ends an agent's `[[Filed]]` list.
4. **Write the page** in the shape the type page gives: one block per entry, `HH:MM · [[Page]], under "<heading or parent block>"`, then a block quote, `Doing:` and `Pick up:` children. Link the page; use `((uuid))` only when the block already has an `id::`. Quote empty spots as the parent line they sit under. A day with nothing left says so in one block.
5. **Refresh = rebuild.** On an existing page, rebuild from step 2. Entries whose spot is finished or gone drop out.
6. **Journal line, once.** The first time the page is made, add `- [[Unfinished/Log/...]]` under `[[Filed]]` in the worktree's copy of that day's journal, so it ships in the pull request. Today's journal in codekiln's checkout is their live file: when the fast-forward reaches it, run `mise run nvim:idle --wait 300 -- journals/YYYY_MM_DD.md` first, merge the line into their uncommitted text with `git merge-file` per [[My/AI/Rule/Merge-Into-My-Uncommitted-Work-Never-Set-It-Aside]], then `mise run nvim:reload -- journals/YYYY_MM_DD.md`.
7. **Ship** through the garden's worktree and pull request flow (the `knowledge-garden-change-end-to-end` skill).

## Guardrails

- Privacy: quote only writing in this garden, a sentence or less. Never copy anything from codekiln's private garden here.
- Never add `id::` properties or edit codekiln's pages to make an entry. The log only points.
- No agent text on the page: no "I found", no process notes.
