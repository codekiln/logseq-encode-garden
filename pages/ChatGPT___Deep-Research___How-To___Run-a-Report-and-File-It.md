tags:: [[Diataxis/How To]]
see-also:: [[Logseq/Entity/ChatGPT/Deep-Research/Report]], [[ChatGPT/Deep-Research/mise/Task/footnotes]]

- # How To Run a ChatGPT Deep Research Report and File It
	- ## Overview
		- Takes a research question from [[Person/codekiln]] to a filed [[Logseq/Entity/ChatGPT/Deep-Research/Report]] page: run Deep Research in their signed-in ChatGPT, wait for it, export it, and import it with every citation kept.
		- An agent starts this when codekiln writes "ChatGPT Deep Research:" followed by a question, in chat or in a journal block, or links [[ChatGPT/Deep-Research]] beside a question.
	- ## Prerequisites
		- The Claude in Chrome tools, connected to codekiln's regular Chrome, where they are signed in to ChatGPT.
		- `pdftohtml` from Poppler, which the footnotes task calls.
		- A worktree of the garden the report goes in, per [[My/AI/Rule/Dev/Workflow/Knowledge-Garden-Change-End-to-End]].
	- ## Steps
		- ### 1. Write the prompt
			- Write the question, what codekiln already knows or has ruled out, their setup where it matters, and the date the report should be current to.
			- Read the garden pages on the topic first, so the prompt names what the report should add.
		- ### 2. Start Deep Research in Chrome
			- Read [[ChatGPT/Deep-Research/Allowance]] first. While its `next-step` is `wait` and its `wait-until` is still ahead, the full allowance is used up: start no run, don't open ChatGPT, and tell codekiln the `wait-until` date.
			- List the tabs the Chrome tools can use and open a new tab. When several browsers are connected, use the one on the machine you run on. Ask codekiln only when none of them is.
			- Go to `https://chatgpt.com/`. Use codekiln's personal account for this garden; a work garden names its own account.
			- Before starting, run the skill's `scripts/check-run.js` (in `.rulesync/skills/chatgpt-deep-research/`) with the Chrome tools' JavaScript tool on that page. Off a conversation page it reads the account's Deep Research runs of the last 60 days and prints a `next_step`:
				- `run`: the latest run used the full model, or there is none. Start the run.
				- `wait`: the latest run was lightweight and the allowance's reset is still ahead. Start no run; tell codekiln the `wait_until` date.
				- `probe`: the expected reset has passed and no run has tested it. Start one run for the report as usual. Its own check in step 3a says whether the allowance is back; a lightweight probe is not filed, and the check waits seven days before allowing the next one.
			- When the dates it prints differ from [[ChatGPT/Deep-Research/Allowance]], copy them there in your pull request, and add a probe's conversation link and verdict under its Probes.
			- Open the composer's **+** menu, choose **Deep research**, and check in a screenshot that the composer shows it.
			- Type the prompt and press Enter.
			- Deep Research may answer first with clarifying questions. Answer them from the request and the garden pages, and note each assumption for your report to codekiln. Ask codekiln only a question no page answers.
			- Record the conversation URL, `https://chatgpt.com/c/<id>`, for the page's `cgpt-link::`.
		- ### 3. Wait
			- A run takes about 5 to 30 minutes. Check the tab about every ten minutes with a screenshot, and do other work between checks, such as reading the sources the question names.
			- Wait with a background timer, such as a background `sleep 600`, so the session stays free to answer messages.
			- The run is done when the conversation shows the finished report with its title and a download button.
		- ### 3a. Check that the run searched the web
			- Above the report, ChatGPT shows a line such as "Research completed in 6m · 25 citations · 220 searches". A line with "0 searches" means the run did not research anything.
			- On the conversation page, run `scripts/check-run.js` with the Chrome tools' JavaScript tool and save the JSON line it prints to `run-check.json` in your scratch folder.
			- File the report only when `verdict` is `full`. The footnotes task in step 5 refuses any other verdict.
			- Any other verdict ends the import: keep the conversation link, file no report page, and tell codekiln the verdict and the model the check printed.
		- ### 4. Export the PDF and the Markdown
			- Open the report's download menu and choose **Export to PDF**, then open it again and choose **Export to Markdown**. When the report opens in a side viewer, close the viewer and use the download button in the conversation.
			- Chrome saves them to `~/Downloads`: the PDF under the report's title and the Markdown as `deep-research-report.md`, with a number added when an older export has that name. Move both into your scratch folder at once, so a later run can't be confused with this one.
		- ### 5. Restore the citations
			- Run, with absolute paths:
				- ~~~sh
				  mise run chatgpt:deep-research:footnotes --run-check /path/to/run-check.json --pdf /path/to/report.pdf --markdown /path/to/deep-research-report.md --output /path/to/report-footnoted.md
				  ~~~
			- It prints how many citation groups became how many unique URL footnotes. A failure stops the import; [[ChatGPT/Deep-Research/mise/Task/footnotes]] lists the causes.
		- ### 6. Write the report page
			- Name the page and set its frontmatter per [[Logseq/Entity/ChatGPT/Deep-Research/Report]]. Check that no page by that name exists.
			- Convert the footnoted Markdown to Logseq-Flavored Markdown with the `logseq-convert-md-to-lfm` skill: headings as bullets, code fences nested in bullets, wide tables as label-value bullets.
			- Rewrite the whole report to codekiln's writing rules, [[My/AI/Rule/State the Positive]] and [[My/AI/Rule/How to Communicate Effectively With Me]], keeping every fact, code block and footnote. Open with a `## Summary` in plain words, and rewrite every "X, not Y" sentence and every coined term there and throughout.
			- Give every tool, library and protocol the report names an entity page. Search for an existing page first; create each missing one with the `logseq-entity` skill, per its type page, in a line or two with its repo link. Neovim plugins go under `nvim/Plugin/`, and browsers under the existing `Chrome/` namespace.
			- Link each tool's first mention in every section, and other existing pages where a link helps a reader, with the `logseq-link-hygiene` skill.
			- Leave the PDF and Markdown exports out of the garden.
		- ### 7. Answer the question and record it
			- When a question page asked for the report, answer there in a few sentences and link the report.
			- Add the report under `[[Filed]]` in today's journal, with one sentence on what it found, and list the new entity pages with it.
		- ### 8. Check the page
			- No ChatGPT citation markers remain:
				- ~~~sh
				  rg -n '|filecite|turn[0-9]+(search|view|file)' pages/<report>.md
				  ~~~
			- Every `[^n]` in the text has one definition, and every definition is a single URL.
			- No blank lines, and no table or code fence at the top level:
				- ~~~sh
				  awk 'length($0)==0 { print FILENAME ":" NR }' pages/<report>.md
				  rg -n '^```|^\|' pages/<report>.md
				  ~~~
			- The links resolve:
				- ~~~sh
				  nbb-logseq .rulesync/skills/logseq-link-hygiene/scripts/resolve-wikilinks.cljs --changed pages/<report>.md journals/YYYY_MM_DD.md
				  ~~~
		- ### 9. Close the tab and finish the change
			- Close the ChatGPT tab you opened, then commit, open the pull request and merge it per [[My/AI/Rule/Dev/Workflow/Knowledge-Garden-Change-End-to-End]].
			- Tell codekiln the report's page, the number of footnotes, and any assumption you made answering Deep Research's questions.
	- ## Troubleshooting
		- **Deep research is missing from the + menu:** the account's Deep Research quota may be used up for the month. Tell codekiln, and file the question page without the report.
		- **"0 citations · 0 searches", or `check-run.js` says `lightweight`:** ChatGPT ran its lightweight model, `deep-research-mini`, in place of the full one. It does this without a warning when the account's full Deep Research allowance is used up. The run takes the usual 5 to 10 minutes and writes a report that reads like research, but it searched nothing, and its claims can contradict the vendors' own pages. Neither a retry nor a prompt that asks for web search changes the model. File no report, start no run until `check-run.js` says `probe`, and tell codekiln the date it gives. A fixed monthly allowance resets every 30 days from first use, per OpenAI's [Deep research in ChatGPT](https://help.openai.com/en/articles/10500283-deep-research-faq) help page. ChatGPT doesn't say when the period began, so the check dates it from the earliest full run in the 30 days before the first lightweight one. That is the earliest the reset can come; one probe run then tests it. On 2026-12-30 Settings > Usage on a Plus account showed no Deep Research counter; when one appears, its reset time replaces the estimate.
			- Found on 2026-12-29: every run on codekiln's personal account from 2026-12-23 13:30 UTC on ran `deep-research-mini` with 0 searches, after 14 full runs from 2026-12-05.
		- **`check-run.js` keeps saying `lightweight` after the allowance should be back:** the old check judged only the latest run, so once a run fell back, every later check said `lightweight` and no session ever tested the reset. The check now prints `next_step` and allows one probe run after the expected reset; [[ChatGPT/Deep-Research/Allowance]] keeps the dates.
		- **The check takes long or `next_step` is missing a date:** it reads every conversation updated in the last 60 days, ten at a time. Runs kept inside a ChatGPT project are not in that list, so start Deep Research runs outside projects.
		- **The footnotes task finds fewer PDF links than citation groups, or none:** export the PDF again from the report's download menu. If it still fails, stop and tell codekiln; a report without its footnotes isn't filed.
