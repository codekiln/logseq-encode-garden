logseq-entity:: [[Logseq/Entity/Decision/Human]]
status:: open
datetime-last-updated-by-ai:: 2026-12-30 20:10 EST
asked-by:: `ghi-1246-trust-decision`, for `dotfiles-manager`
requesting-agent-signature:: `AI(harness="Claude Code", model="claude-opus-5-5", search="Which-Repositories-Agents-Trust-Without-Asking")`
date:: [[2026-12-30 Wed]]
see-also:: [[agent-trust]], [[ghq/root]]

- # Which repositories may agents start in without asking you, and should Claude Code and Codex follow the same list?
	- ## Situation
		- On 2026-12-30 every repository in your `~/ghq` is either yours or Albion House's:
			- `github.com/codekiln` holds your own, plus `render-markdown.nvim`, your fork of someone else's Neovim plugin.
			- `github.com/albion-house` holds the two repositories of the organization you administer. A collaborator also commits there, and your agents make new worktrees of `matadorian-codekiln-messenger` often.
			- None comes from a stranger. A `ghq get` of someone else's library would be the first.
		- On 2026-12-27 a [[CursorAI/CLI]] worker stopped in every new worktree at "Do you trust the contents of this directory?". You asked for one list of folders that you approve once, which every AI engine follows. Your dotfiles now have it: `mise run agent-trust:approve -- <folder>` adds a folder to the list, and only you can run it, because it waits for you to type `yes`. Both tasks live in [chezmoi/dot_config/mise/tasks/agent-trust](https://github.com/codekiln/dotfiles/tree/main/chezmoi/dot_config/mise/tasks/agent-trust), and [[agent-trust]] describes them.
		- Today [codekiln/dotfiles#1251 · pick a worker's folder before its window opens](https://github.com/codekiln/dotfiles/pull/1251) merged. A manager that starts a worker with `tmux:ai-lazyvim --unattended` now gets a refusal unless the worker's repository is on that list.
	- ## Complication
		- The list doesn't exist yet. So every unattended start is refused, in every AI engine, and a Cursor worker started in your dotfiles stopped at its trust question again today.
		- Meanwhile [[Claude/Code]] and [[Codex/CLI]] don't read the list. Before either one starts, a task in your dotfiles marks the repository trusted if it sits anywhere under `~/ghq`, whoever wrote it: `claude-code:trust-ghq` for Claude Code, and `codex:ready` for Codex. Claude Code already trusts every repository and worktree you have.
		- The list decides which repositories an agent may read, edit and run code in with nobody looking first, so what goes on it is codekiln's call, and `agent-trust:approve` takes it only from codekiln's own keyboard. Making Claude Code and Codex follow the list narrows what they do today, which is why [codekiln/dotfiles#1246 · move claude-code:trust-ghq and codex:ready onto the approved agent-trust roots](https://github.com/codekiln/dotfiles/issues/1246) left it to codekiln.
	- ## Question
		- Which folders do you approve, and once they're approved, should Claude Code and Codex trust only those folders too?
	- ## Recommendation
		- `follow`: approve `~/ghq/github.com/codekiln` and `~/ghq/github.com/albion-house`, then have Claude Code and Codex trust only what the list holds.
		- Those two folders hold every repository your agents work in today, so no worker you run today would see a new question. The only change you'd notice is a stranger's repository: when you or an agent first starts Claude Code or Codex in one, it asks you once whether you trust it, as Cursor already does. Every AI engine then follows one list that you wrote.
	- ## How to reply
		- Write the word after **Choice:** under `## My Decision`, or say it in chat.
		- To approve a different set, write the folders after **Choice:** instead. Owner folders and single repositories mix, such as `~/ghq/github.com/codekiln` plus `~/ghq/github.com/albion-house/playing-valheim`.
	- ## Options
		- ### Approve both owner folders, and Claude Code and Codex follow the list (recommended)
			- Approve `~/ghq/github.com/codekiln` and `~/ghq/github.com/albion-house`. That covers every repository you have and its worktrees, and any repository you later clone under either folder.
			- Then a worker changes `claude-code:trust-ghq` and `codex:ready` to mark a repository trusted only when it is on the list.
			- What changes for you: the first time you or an attended worker start Claude Code in a stranger's clone, such as `~/ghq/github.com/someone/lib`, Claude Code asks "Quick safety check: Is this a project you created or one you trust?" and waits for your answer. Codex asks its own trust question the same way. Today both start there without asking. An unattended worker in a stranger's clone is refused before its window opens.
			- What it costs: a collaborator's commit to an Albion House repository reaches an unattended agent with no question asked, as it already does today through `claude-code:trust-ghq`. Upstream commits you pull into `render-markdown.nvim` reach agents the same way, since the fork sits in your own folder.
			- Folders Claude Code or Codex already trust stay trusted.
			- Reply `follow`.
		- ### Approve only your own folder, and Claude Code and Codex follow the list
			- Approve `~/ghq/github.com/codekiln` alone.
			- What changes for you: a stranger's clone asks once, as in `follow`. Each new Albion House worktree also asks once when you or an attended worker start Claude Code or Codex in it, and an unattended worker there is refused.
			- What it gains: an agent in a new Albion House worktree waits for you to look first. The checkouts and worktrees Claude Code already trusts there stay trusted, because the change removes no trust it finds.
			- Reply `own`.
		- ### Approve both owner folders, and Claude Code and Codex keep trusting all of `~/ghq`
			- Approve the same two folders as `follow`, and leave `claude-code:trust-ghq` and `codex:ready` as they are.
			- What changes for you: unattended workers and Cursor start again in your repositories. Nothing else changes.
			- What it costs: Claude Code and Codex start without asking in any clone under `~/ghq`, a stranger's included, while Cursor and unattended starts follow the list. Agents carry two rules for one question, and the `--dry-run` preview, which says "Agents in every harness will trust…", stays wrong for Claude Code and Codex.
			- Reply `keep`.
		- ### Approve named repositories only, and Claude Code and Codex follow the list
			- Approve a short list of repositories, such as your dotfiles and your Logseq gardens, instead of an owner folder. Write the repositories after **Choice:**.
			- What it costs: each repository you create or clone later asks the trust question in every AI engine, and refuses unattended workers, until you approve it too with another `agent-trust:approve` at your keyboard.
			- Reply `list`.
	- ## What happens after you reply
		- I open a pane beside this one with `mise run agent-trust:approve -- <folders>` typed in and not run. You press Enter and type `yes`. The list stays empty until you do.
		- For `follow`, `own` or `list`, a dotfiles worker changes `claude-code:trust-ghq` and `codex:ready` through [codekiln/dotfiles#1246](https://github.com/codekiln/dotfiles/issues/1246). That change also closes [codekiln/dotfiles#1117 · Claude Code and Codex adapters trust only owner-approved roots](https://github.com/codekiln/dotfiles/issues/1117), an earlier copy of the same request.
		- For `keep`, the dotfiles stay as they are, and I close both issues as not planned, linking this page.
	- ## Evidence
		- What `mise run agent-trust:approve -- --dry-run` printed for `follow`, with nothing written:
			- ~~~text
			  Agents in every harness will trust Git repositories and their worktrees inside:
			    /home/codekiln/ghq/github.com/codekiln
			    /home/codekiln/ghq/github.com/albion-house
			  Policy file: /home/codekiln/.config/agent-trust/approved-roots
			  ~~~
		- `agent-trust:approve` refuses `~/ghq` and `~/ghq/github.com`: "it is the ghq root or a host folder; approve <host>/<owner> or deeper". The list can't hold all of `~/ghq` at once.
		- `claude-code:trust-ghq` describes itself as: "Mark each git repository and worktree under the ghq root trusted for Claude Code, so a new clone or worktree never stops at the trust dialog". The zsh `claude` function runs it before every `claude` you type: [chezmoi/dot_config/zsh/claude-trust.zsh](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_config/zsh/claude-trust.zsh). `tmux:ai-lazyvim` runs it before every Claude Code worker.
		- `codex:ready` marks "a directory in a Git repository under the ghq root, or in a linked worktree of one" trusted in Codex's `config.toml`: [chezmoi/dot_config/mise/tasks/codex/executable_ready](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_config/mise/tasks/codex/executable_ready).
		- The trust question quoted above is the one Claude Code showed in the before-and-after run of [codekiln/dotfiles#1251](https://github.com/codekiln/dotfiles/pull/1251).
		- How the list came about: [Cursor workers trust only approved roots, 2026-12-27](https://codekiln.github.io/logseq-encode-garden/#/page/My%2FAI%2FImprovement%2F26%2F12%2F27-Cursor-Workers-Trust-Only-Approved-Roots) and [agents start only in a folder that fits the work, 2026-12-30](https://codekiln.github.io/logseq-encode-garden/#/page/My%2FAI%2FImprovement%2F26%2F12%2F30-Agents-Start-Only-in-a-Folder-That-Fits-the-Work).
	- ## My Decision
		- **Choice:**
		- **Reason:**
	- ## Outcome
		-
