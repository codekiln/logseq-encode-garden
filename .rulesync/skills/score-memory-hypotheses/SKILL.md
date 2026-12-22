---
name: score-memory-hypotheses
description: >-
  Score Omarchy's out-of-memory hypotheses against new evidence: read the
  capture folders and the daily rollup the run names, score each open and
  supported [[Logseq/Entity/Hypothesis]] page under [[Omarchy/Hypothesis]] as
  supported, refuted or not tested on the day's Omarchy log page, and update
  the hypothesis pages whose status changed. Use when run headless by the
  memory:score-hypotheses timer, when an out-of-memory capture lands, or when
  asked to "score the memory hypotheses" or "check the hypotheses against
  today's incident".
targets: ["*"]
---

# Score memory hypotheses

The procedure lives in logseq-encode-garden. Read these first and follow them; this file adds only what a headless run needs.

- `pages/Logseq___Entity___Hypothesis.md`: what a hypothesis page holds, how scoring changes it, and what may be published.
- `pages/Omarchy___Hypothesis.md`: the register, and the steps under "How the hypotheses are scored".
- The day's Omarchy log, `pages/Omarchy___Log___<YY>___<MM>___<DD>-<Ddd>.md`, and the incident pages it links.

## Inputs

The run names the capture folders and the rollup date. A capture folder is complete only when it holds a `complete` file; skip one without it. With no input named, take the captures and the rollup from the day before.

## Scoring

- Score each hypothesis whose `status::` is `open` or `supported`. Compare the evidence with its `## If right` and `## If wrong` blocks only. A hypothesis the evidence doesn't reach is `not tested`; never guess a score.
- One line per hypothesis under `## Hypotheses` on the day's Omarchy log: a link to the hypothesis page, the score, and the evidence in one clause.
- Refute only on evidence that matches `## If wrong`. When evidence fits neither prediction, score `not tested` and write a new hypothesis page for what the evidence does show.
- Change a hypothesis page's `status::` and `since::` only when the score moves it, and add one dated bullet to its `# History`.
- A quiet day, with no capture and no rollup number past a threshold a hypothesis names, writes nothing.

## The garden is public

- Quote numbers, times, scope roles (a worker, a manager, a Neovim, Chrome) and pull requests. Never write a capture's file path, a hostname, a username, a session id, a process command line or environment, file contents, or any memory dump detail beyond a count and a size.
- Raw evidence stays on the machine and in the private garden; never link it.

## Limits

- Write only the day's Omarchy log, the pages under `Omarchy/Hypothesis` and the day's journal. Record new pages under `[[Filed]]` and changed ones under `[[Updated]]`.
- Never touch `tags::`.
