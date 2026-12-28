date-created:: [[2026-12-18 Fri]]
see-also:: [[My/Principle/Own-the-System-Around-the-Models]], [[My/AI/Improvement/26/12/18-Switch-a-Worker-Between-Harnesses]], [[AI/Coding/Idea/26/12/A-Thin-Cross-Harness-Layer-Over-the-Terminal-Fleet]]

- # Check Harness Readiness Before a Handoff
	- Before moving work to another agent, check whether the destination can finish the actions still due. Keep the intended outcome, the work already done and the pending action in a portable handoff. This extends [[My/AI/Improvement/26/12/18-Switch-a-Worker-Between-Harnesses]], which preserves the work file and gives the successor access to prior context. [[My/Principle/Own-the-System-Around-the-Models]] supplies the test for the design: a model or harness swap should cost less attention while preserving the outcome.
	- ## What we have seen
		- The December 18 Claude Code to Codex handoff kept the editor on the work and let the successor read the handoff. Differences in browser access and GitHub integration surfaced after the swap.
		- Two follow-up checks on December 18 showed different results within terminal Codex. Both browser integration paths reported that the browser access host was unavailable. A separate headless browser run opened a test page, clicked a link, verified the destination and closed its temporary session after one-time sandbox approval. [[My/AI/Improvement/26/12/18-Isolated-Browser-Sessions-for-Terminal-Agents]] records the headless browser workflow and its check. In this proposal session, an authenticated GitHub CLI read succeeded after the restricted network blocked the first request. These checks cover only the actions and setups observed. The disposable page and repository cases below remain untested in Codex Desktop, Codex CLI in tmux, Claude Code, Cursor Agent and GitHub Copilot CLI. Results apply to the tested setup, including its sandbox and available integrations.
	- ## Task contract
		- Name each capability by what the agent can observe or change. For example, “click the control and verify the resulting state” works whether the harness reaches the browser through an integration or a local driver. A browser tool name alone tells us nothing about whether that loop works.
		- This illustrative contract describes a fixture task with four required actions. A read-only task can omit both write actions. A handoff checks the remaining actions and any reads needed to resume them safely.
		- ~~~yaml
		  task: verify-counter-change
		  outcome: Verify the counter moves from 0 to 1 and record the result in a fixture draft PR.
		  required:
		    - action: inspect-page-state
		      mode: read
		      target: disposable-counter-page
		    - action: change-and-verify-page-state
		      mode: write
		      target: disposable-counter-page
		    - action: read-branch-and-pull-request-state
		      mode: read
		      target: disposable-github-repository
		    - action: create-and-read-back-draft-pull-request
		      mode: write
		      target: disposable-github-repository
		  authorization:
		    scope: fixtures-only
		    approval: fixture writes explicitly authorized for this example
		  readiness:
		    max_evidence_age: 24h
		    recheck_on: [harness-update, sandbox-change, integration-or-access-change]
		  ~~~
	- ## Environment result
		- This example is synthetic. It shows the whole result for the sample task, with a read pass and a write still untested. Access means the session can reach the target and has the necessary identity or grant. Authorization means the action is within the task's scope and any required human approval has been given. Availability means this harness and setup expose a working path to perform the action. A network or credential failure belongs under access, an approval prompt under authorization, and a missing browser control path under availability. Record unknown when the evidence cannot distinguish the cause.
		- ~~~yaml
		  environment: codex-cli-in-tmux
		  setup: sample-sandbox-and-integrations
		  checked_at: "2026-12-18T15:00:00Z"
		  provenance: illustrative run of browser and GitHub smoke cases v1 on synthetic fixtures
		  results:
		    - action: inspect-page-state
		      availability: available
		      access: granted
		      authorization: granted
		      status: passed
		      evidence: Counter started at 0.
		    - action: change-and-verify-page-state
		      availability: available
		      access: granted
		      authorization: granted
		      status: passed
		      evidence: Click moved counter to 1 and fixture teardown passed.
		    - action: read-branch-and-pull-request-state
		      availability: available
		      access: granted
		      authorization: granted
		      status: passed
		      evidence: Expected fixture head matched and no draft was open.
		    - action: create-and-read-back-draft-pull-request
		      availability: unknown
		      access: unknown
		      authorization: granted
		      status: untested
		      evidence: Fixture write case was skipped.
		  ~~~
		- Reuse a pass while it is fresh for the same setup and scope. Start the pilot with a 24-hour window. An environment change or a failed action invalidates the affected result immediately. Fixture evidence establishes that the action can work in that setup. Check access to the actual target and authorization for the specific pending action separately before routing. A prior pass cannot grant access or transfer a human approval.
		- Record only the environment label, fixture case and revision, time, action result, reason, cleanup status and a short synthetic observation. Keep actual work state in the private handoff. Keep credentials, account identifiers, real URLs, screenshots, raw tool output and task contents out of the readiness record.
	- ## Smoke cases
		- **Browser read.** Start a disposable local page with a counter at 0. Open it through the destination's browser path and inspect the rendered counter and the control. Pass when both match the fixture. Close the tab, stop the server and remove the temporary files.
		- **Browser write.** Start the same disposable page and inspect the initial counter and control. Click once and verify the rendered counter is 1. Close the tab, stop the server and remove the temporary files even when verification fails. Pass only when verification and cleanup succeed.
		- **GitHub read.** In a disposable repository with a seeded branch and known PR state, read the branch head and query PR state through the destination's available GitHub path. Pass when both match the seed. The read case performs no GitHub writes.
		- **GitHub write.** Use a preauthorized disposable repository and a seeded fixture branch. Create a draft PR, read it back and verify its draft state, base and head. Close it and remove the fixture branch, then verify cleanup. Route the test only to that fixture. The draft and cleanup actions have no reason to touch a real work repository. A local mock can exercise the test logic while live GitHub write access remains untested.
		- **Failure and expiry.** Exercise a denied fixture grant, pending human approval and an unavailable action path as separate cases. Each reports its own reason and blocks the affected route. An old pass or a pass from a different setup triggers a new check before routing. A GitHub read pass leaves GitHub write untested until the write case runs.
	- ## Handoff
		- The source verified the counter changed from 0 to 1, recorded the observation in a fixture branch and paused before opening the draft PR. The private handoff preserves the expected outcome, browser observation, branch and exact head, and pending action to check for an existing draft and create one if absent. The read prevents duplicate writes if the previous attempt stopped after creating the draft.
		- The destination in the example can inspect GitHub state but has no fresh write result. Keep the work with the source if it is ready, or select another environment with fresh GitHub read and write passes and access and authorization for the fixture. If neither is ready, keep the handoff resumable and record the exact blocker. If GitHub already contains a matching draft that fulfills the outcome, record the verification and finish. If a write is still due and genuinely needs human approval, ask only for that action in the environment where it will run.
	- ## Pilot
		- Start with the counter task in Codex Desktop and Codex CLI in tmux. Hold the task and fixture constant so the first comparison isolates the two setups. Put the contract and results in plain files both can read alongside the existing private handoff. Have the handoff process check the remaining actions and reuse fresh evidence, with no per-handoff human checklist.
		- For each attempted handoff, count avoidable interruptions caused by readiness gaps discoverable before the switch. Measure elapsed time from the switch decision to the successor's first verified action that advances the work. Record whether the original outcome passed its acceptance check. Compare with handoffs of the same fixture using the existing process, including time spent running readiness checks.
		- Add another capability or environment when a real handoff failure shows which test the pilot missed. Keep the reports portable so the next harness can use the same evidence format.
