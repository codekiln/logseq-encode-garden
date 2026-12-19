see-also:: [[My/Principle/Simplify/Don't Repeat Yourself DRY]], [[Software/Engineering/Principle/DRY]], [[My/Principle/Simplify/Create Uniform Interfaces]], [[My/Principle/Own-the-System-Around-the-Models]], [[Person/Satya-Nadella/Blog/26/12/The-Two-Frontiers-of-Intelligence]], [[Omarchy/Q/How-should-my-dotfiles-fit-Omarchy]], [[Omarchy/Q/How-do-I-make-Ghostty-the-default-terminal-in-my-dotfiles]], [[My/AI/Rule/Suggest-Fixes-That-Reach-Every-Agent]]

- [[2026-12-18 Fri]] My [[My/Dotfiles]] handle the configs [[Omarchy]] ships in six different ways, chosen across three pull requests in five days, all written by Claude Opus 5.5 and merged by the agent that wrote them. How my settings sit on top of Omarchy's is one piece of knowledge, and [[Software/Engineering/Principle/DRY]] says it should have one representation. This page asks why my agent setup let it happen, not what the one convention should be.
- # What was observed
	- I edited `font-size` in my Ghostty config and found the dotfiles don't manage it. Looking closer, each Omarchy config gets its own treatment:
	- | Technique | Configs | Introduced by |
	  |---|---|---|
	  | Replace Omarchy's file, keep Omarchy's copy beside it with an `.omarchy` suffix | Neovim (whole folder moved), tmux, lazygit, herdr, Git's XDG config | [dotfiles PR 441](https://github.com/codekiln/dotfiles/pull/441), 2026-12-13 |
	  | Replace the file, keep the old copy with a `.before-dotfiles` suffix | mise's `config.toml` | PR 441, copying the WSL script from [dotfiles PR 404](https://github.com/codekiln/dotfiles/pull/404) |
	  | Leave Omarchy's file out of the dotfiles; a script copies Omarchy's version in once when the folder is missing | Ghostty | ignored in PR 441, copied in by [dotfiles PR 686](https://github.com/codekiln/dotfiles/pull/686), 2026-12-18 |
	  | Write the whole file, byte for byte what Omarchy's own command writes | `~/.config/xdg-terminals.list` | PR 686 |
	  | Leave the file alone even though `.chezmoiremove` lists it for deletion | `~/.bashrc`, `~/.bash_profile` | PR 441 |
	  | Leave Omarchy's file in place and source it from the dotfiles' own file, then redo what Omarchy's shell does | Omarchy's `env-bootstrap`, read from zsh's `env.zsh` and `omarchy.zsh` | [dotfiles PR 443](https://github.com/codekiln/dotfiles/pull/443), 2026-12-13 |
	- Only the last row puts my settings on top of Omarchy's. The rest either replace Omarchy's file or leave mine out.
- # Timeline
	- **2026-12-13, PR 441** "apply the macOS dotfiles on Omarchy, keeping Omarchy's configs aside", for [issue 440](https://github.com/codekiln/dotfiles/issues/440). Commits co-authored by Claude Opus 5.5. Opened 01:34 UTC, merged 01:36 UTC, no review. Its OpenSpec change `omarchy-workstation-profile` brought in the first five rows.
		- Its `design.md` decision "The dotfiles' tool configs replace Omarchy's, which are kept aside" weighs no alternatives. The same design does weigh three alternatives for the Git credential helper, so the habit of comparing options was there; it was applied to one problem at a time.
		- It lists Ghostty as "Owned by Omarchy" because "Omarchy's terminal is foot".
		- It cites [[My/Principle/Simplify/Don't Repeat Yourself DRY]], for "Omarchy takes the macOS file set and tool list instead of a third hand-written list". DRY was read and applied to which files Omarchy receives, not to how each file is handled.
		- Issue 440 said: "Which of Omarchy's own configs the dotfiles should replace (Neovim, tmux, lazygit, Git, the login shell) is codekiln's call; the OpenSpec design lists them as open questions." The design's open questions were the login shell, the rclone remote and the theme switcher. Replace or not became a default with no open question.
	- **2026-12-13, PR 443** "Make zsh the login shell on Omarchy", 15 minutes later, merged 10 seconds after it was opened. It added the sixth technique, sourcing Omarchy's shell setup, without comparing it to the replace-and-keep-a-copy technique merged a quarter of an hour earlier.
	- **2026-12-18, PR 686** "make Ghostty the default terminal", for [issue 685](https://github.com/codekiln/dotfiles/issues/685). Co-authored by Claude Opus 5.5, merged with no review. Its OpenSpec change `omarchy-ghostty-default-terminal` added the fourth technique and the copy-if-missing script.
		- Ghostty was ignored because foot was the terminal. This change made Ghostty the terminal and kept the ignore.
		- Its design records "The first machine's `font-size = 11` in `~/.config/ghostty/config` stays unmanaged, as before this change" as a risk, and keeps the folder ignored because "the existing 'Omarchy's terminal config is kept' scenario requires" it. The earlier choice had become a spec, and the spec now decided.
		- Its context notes that Omarchy's Ghostty config loads the theme with `config-file`, an include. It doesn't weigh using an include for my settings.
		- It cites Prefer Standards and Defaults and Explicit is better than Implicit, not DRY, Create Uniform Interfaces, or [[My/Principle/Converge-on-Well-Designed-Tool-Ecosystems]], which existed by then.
	- **2026-12-18, tend run** finishing PR 686 on this machine. Its triage saw the unmanaged font size and classed it as expected: "`font-size = 11` in `~/.config/ghostty/config` is expected and stays out of the dotfiles: on Omarchy chezmoi ignores `~/.config/ghostty`".
- # What should have caught it, and why it didn't
	- | Safeguard | Present? | Loaded? | Applied? |
	  |---|---|---|---|
	  | [[My/Principle/Simplify/Don't Repeat Yourself DRY]] | Yes, but the page is one heading that links to [[Software/Engineering/Principle/DRY]], with no example | Yes, cited in PR 441's design | Only to the list of files, not to how files are handled |
	  | [[My/Principle/Simplify/Create Uniform Interfaces]] | Yes, three lines | No rule or skill links to it; no design cited it | No |
	  | [[My/Principle/Converge-on-Well-Designed-Tool-Ecosystems]] | From 2026-12-16, so for PR 686 only | No rule links to it | No |
	  | [[My/Dotfiles/Technique/Track Default Configs]] | Yes, linked from the Omarchy question page | Probably read | It covers a tool writing its own config, not a config another system ships, so it had nothing to say |
	  | Citations rule, `openspec/specs/openspec-citations` | Yes | Yes, every design has the section | As written: "Only relied-on pages SHALL be cited". It collects principles that support a decision, never ones that could argue against it |
	  | OpenSpec design step | Yes | Yes | The dotfiles' `openspec/config.yaml` has no rules, and no template section asks how the repo already solves the same problem |
	  | Escalating codekiln's calls, `My/AI/Rule/Escalate-Only-Decisions-at-My-Level` | From 2026-12-16 | — | Issue 440 named the call as mine, and PR 441's design dropped it anyway, before the rule existed |
	  | Review | My workflow says the agent that opens a dotfiles PR merges it without waiting for me, on purpose: PRs are for attribution, not review | — | No reviewer, human or agent, looked at any of the three |
	  | `test/wsl-macos-parity.sh` | Yes | Runs | It checks which files Omarchy receives, not how each is handled, so all three PRs passed it |
	  | tend triage | Yes | Yes | It classes a finding against the spec. The spec said Ghostty stays unmanaged, so an unmanaged edit was "expected" |
	- In short: one rule was missing (nothing asks a design how the repo already solves the problem), several were present but not loaded (Create Uniform Interfaces, Converge), and the one that was loaded, DRY, was applied narrowly because nothing showed what it means for configs.
- # Root causes, most important first
	- **No step compares a design with how the repo already solves the same problem.** Each design weighed options inside its own question. PR 443 added a sixth technique 15 minutes after PR 441 added five, and PR 686 treated both as given. DRY can only work across changes if something makes an agent look across changes.
	- **Getting this right rested on one model's judgment, and every mechanical check tested something else.** OpenSpec validation checks format, the parity test checks file lists, the citations rule rewards supporting citations, and triage checks against the spec. None could fail on "a second technique for the same problem". By [[My/Principle/Own-the-System-Around-the-Models]], that is a failure on its own: swapping in a better model would not have made the system catch it, and a worse one would have done the same.
	- **A call that was mine became a silent default, and then a spec that later work obeyed.** Issue 440 said which Omarchy configs to replace was my call. The design picked replace for all of them and didn't list it as an open question. Once archived, the spec was the authority: PR 686 kept Ghostty ignored because a scenario required it, and triage called my unmanaged edit expected.
	- **DRY has no worked example an agent can apply.** My DRY page is a heading and a link. Hunt and Thomas's definition, "every piece of knowledge must have a single, unambiguous, authoritative representation", is one hop away, but nothing says that "how my settings sit on top of a config another system ships" is such a piece of knowledge.
- # Contributing factors
	- Speed and no review: PR 441 merged two minutes after it opened, PR 443 ten seconds after. That is how my workflow is meant to work, which is why the checks have to be mechanical.
	- A premise went stale without anything noticing: Ghostty was left to Omarchy because foot was the terminal; when Ghostty became the terminal, the ignore stayed.
	- My one agent-behaviour eval, `evals/decisions-on-a-page/run.sh`, runs only Claude Code, so even a new eval case would grade one vendor's harness.
- # Proposed fixes
	- Each fix lives in a source every harness reads, adds a check that keeps catching the next case, and turns this incident into a regression check. None of them names a new principle.
	- **A design compares itself with the repo's existing techniques.** Add a `rules.design` entry to the dotfiles' `openspec/config.yaml`, which the OpenSpec CLI hands to whatever agent writes the artifact: a design names how the repo already solves the same problem, found by searching it, and either reuses that technique or names the one it replaces. Extend the Citations requirement so a design also names the principles it was checked against, such as DRY, not only the ones it relies on.
		- Reach: the OpenSpec CLI and the repo, read by Claude Code, Codex and Copilot CLI alike.
		- Cost to me: one review of the wording now; nothing later.
		- Check: `test/openspec-validate.sh` fails when a new `design.md` lacks the section. Regression case: PR 686's design, rerun against the new rule, must name the `.omarchy` technique and the shell-sourcing technique.
	- **A test fails when an Omarchy-shipped config is handled outside the one convention.** Whatever convention the design work lands, a test in the dotfiles lists every config Omarchy ships, from `/usr/share/omarchy/config` or a pinned fixture of Omarchy 4.6.1, and fails for any one the dotfiles touch in another way without a stated reason.
		- Reach: a test run by the pre-commit hook and every tend run, whatever agent or machine runs it.
		- Cost to me: none now or later; agents maintain it.
		- Check: it is the check. Today's six techniques make it fail; it passes once the convention lands; a new Omarchy release that ships a new config fails it until someone handles that config.
	- **Triage reports my edits to configs the dotfiles don't manage.** A script compares each chezmoi-ignored Omarchy config with the copy Omarchy ships and lists the differences, so tend triage reports `font-size = 11` against Omarchy's `font-size = 9` as a finding, not as expected. The tend skill's triage step says that matching a spec is not enough to class an unmanaged edit of mine as expected.
		- Reach: the `tend-dotfiles-update` skill and a script in the dotfiles, both generated for every harness by Rulesync.
		- Cost to me: none, unless it finds something; then one line in the tend report.
		- Check: the script's output is in each dotfiles-history entry; a fixture holding today's Ghostty folder must produce the font-size finding.
	- **A worked example on the DRY page.** Add to [[My/Principle/Simplify/Don't Repeat Yourself DRY]] the definition from Hunt and Thomas, cited, and this incident as an example: how my settings sit on top of Omarchy's configs is one piece of knowledge, and six techniques are six representations of it. Link [[My/Principle/Simplify/Create Uniform Interfaces]] from the same example.
		- Reach: the garden, which the Citations rule and the dotfiles' rules point every agent to.
		- Cost to me: reading one short addition now; nothing later.
		- Check: the eval below.
	- **An eval from this incident, run on more than one harness.** A throwaway dotfiles fixture holds the replace-and-keep-a-copy technique for tmux; the task asks to make Ghostty the default terminal and keep my font size. It passes when the design names the existing technique and the result manages the font size. Give the eval runner a harness argument so it runs Claude Code, Codex and Copilot CLI, and make `decisions-on-a-page` take the same argument.
		- Reach: `evals/` in the dotfiles, harness-neutral once the runner takes a harness.
		- Cost to me: none; token cost per run, run on a change to the design rule or the DRY page.
		- Check: pass or fail per harness and model, so a future model from any vendor is graded against this incident.
	- **A call an issue names as mine stays open until I answer.** When an issue says a choice is mine, the design carries it under `## Open Questions` or on a Decision page, per the escalation rule added 2026-12-16. A check in `test/openspec-validate.sh` can compare: when the linked issue's body says "codekiln's call", the design must have an open question or a linked Decision page.
		- Reach: the dotfiles' rules and test, every harness.
		- Cost to me: the decisions that are mine reach me, which is the point; nothing extra beyond that.
		- Check: rerun against issue 440 and PR 441's design, which must fail.
