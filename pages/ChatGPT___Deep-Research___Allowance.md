see-also:: [[ChatGPT/Deep-Research/How-To/Run-a-Report-and-File-It]]
account:: personal
lightweight-since:: 2026-12-23T13:30:16Z
allowance-first-use:: 2026-12-05T12:30:23Z
expected-reset:: 2027-01-04T12:30:23Z
next-step:: wait
wait-until:: 2027-01-04T12:30:23Z
checked:: 2026-12-30T16:10Z

- # ChatGPT Deep Research Allowance
	- The state of the full Deep Research allowance on [[Person/codekiln]]'s personal ChatGPT account, as the `chatgpt-deep-research` skill's `scripts/check-run.js` last printed it. An agent reads this page before it opens Chrome for a run.
	- While `next-step` is `wait` and `wait-until` is still ahead, start no run and don't open ChatGPT; tell codekiln the date. Once `wait-until` has passed, run `check-run.js` off a conversation page and follow its `next_step`, per [[ChatGPT/Deep-Research/How-To/Run-a-Report-and-File-It]].
	- ## What the properties mean
		- `lightweight-since`: the first run that came back as the lightweight model, `deep-research-mini`, after the last full run.
		- `allowance-first-use`: the earliest full run in the 30 days before `lightweight-since`. The period that ran out began at or after it.
		- `expected-reset`: 30 days after `allowance-first-use`. OpenAI's [Deep research in ChatGPT](https://help.openai.com/en/articles/10500283-deep-research-faq) help page says a fixed monthly allowance "resets every 30 days from first use". The real reset can be later, never earlier.
		- `next-step` and `wait-until`: the check's decision. `probe` means start one run and judge its verdict; after a probe comes back lightweight, the check waits seven days before the next.
		- `checked`: when the check last ran.
	- ## Updating this page
		- An agent that runs the check off a conversation page and gets different values copies them here in its pull request, with `checked` set to the time it ran. A probe run's conversation link and verdict go under Probes.
		- When a run comes back `full` again, set `next-step:: run`, remove the other dates, and add the date to Probes.
	- ## Probes
		- None yet.
	- ## What ChatGPT shows
		- Checked 2026-12-30 on a Plus account: Settings > Usage shows a 5-hour limit and a weekly limit shared across Codex, Work, Workspace Agents and ChatGPT for Excel, and says chat conversations are not included. It shows no Deep Research counter. The **+** menu shows Deep research with no count, and `/backend-api/wham/usage` has no Deep Research field.
		- The help page says that when a separate Deep Research counter appears, it gives the reports left and the reset time. When one appears, read it in place of these estimates.
