---
name: chatgpt-deep-research
description: >-
  Run a ChatGPT Deep Research report for codekiln in their signed-in Chrome,
  wait for it, export its PDF and Markdown, and file it as a Logseq page with
  every citation kept as a URL footnote. Use when codekiln writes "ChatGPT Deep
  Research:" and a question, links [[ChatGPT/Deep-Research]] beside a question,
  asks for a Deep Research report, or hands over a Deep Research PDF or
  Markdown export to import.
targets: ["*"]
codexcli:
  short-description: Run ChatGPT Deep Research and file the report in Logseq
---

# ChatGPT Deep Research

The process lives in the garden. Read these pages and follow them:

- `pages/ChatGPT___Deep-Research___How-To___Run-a-Report-and-File-It.md`: the steps, from writing the prompt and starting Deep Research in Chrome to filing and checking the page. When codekiln hands over exports, start at the step that restores the citations.
- `pages/Logseq___Entity___ChatGPT___Deep-Research___Report.md`: the report page's name, frontmatter and shape.
- `pages/ChatGPT___Deep-Research___mise___Task___footnotes.md`: `mise run chatgpt:deep-research:footnotes`, which turns the citation markers into footnotes.

- `scripts/check-run.js`: paste it into the Chrome tools' JavaScript tool on chatgpt.com. It prints the run's model, its search count and a verdict.

A run that shows "0 citations · 0 searches" did not research anything. When the account's full Deep Research allowance is used up, ChatGPT runs its lightweight model, `deep-research-mini`, without a warning, and writes a report that reads like research. Run `check-run.js` before starting a run and again before exporting, and file a report only when it says `full`; the footnotes task refuses any other verdict. When it says `lightweight`, start no more runs and tell codekiln the allowance is used up.

This skill is codekiln's ChatGPT Deep Research. It is not the built-in deep-research skill that searches the web from this session.
