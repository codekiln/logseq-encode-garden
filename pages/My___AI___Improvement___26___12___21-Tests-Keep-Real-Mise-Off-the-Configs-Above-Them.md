logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-21 Mon]]
week:: 2026-W52

- ## Situation
	- codekiln's dotfiles hold about 170 shell tests under `test/`, and agents write most of them. A pre-commit hook runs each test when a file it covers changes, so a broken setup is caught before it reaches codekiln's Mac or their Omarchy desktop, which runs Linux.
	- Many tests fake a fresh user by setting `HOME` or an `XDG_*_HOME` variable, such as `XDG_CONFIG_HOME`, to a throwaway sandbox folder, then run the real tools against it.
- ## Complication
	- On 2026-12-21, [codekiln/dotfiles#905 every test under test/ runs from the pre-commit hook or waits on a tracked list](https://github.com/codekiln/dotfiles/pull/905) showed that 22 tests ran in no hook and failed on `main` with nobody noticing. While fixing them, eight more that the hook did run turned out to fail on the Mac.
	- Eight of the 22 failed for one reason. With `HOME` pointed at the sandbox, mise, the tool runner, still searched the folders above the test for config files. It found codekiln's real `~/.config/mise/config.toml` and the checkout's `mise.toml`, and refused both as untrusted, because its record of trusted files lives in the state folder the test had moved.
	- The Mac failures came from code written on Linux. Each dotfiles mise task is a bash script that starts with `#!/usr/bin/env bash`, and on a Mac that line can find Apple's bash 3.2 from 2007. That bash has no `mapfile` or `readarray`, and the Mac's `date`, `sed` and `wc` lack GNU-only flags. The `agents:wake` task itself, not only its test, used `mapfile`, so it could not run on the Mac.
	- Fixing each failing test would not stop the next one: every new test or task an agent writes can repeat either mistake.
- ## Question
	- How do the dotfiles stop new tests and tasks from failing this way, without counting on each agent to remember?
- ## Answer
	- Two rules, each enforced by a check that fails the commit:
		- A test that sets `HOME` or an `XDG_*_HOME` variable to a sandbox folder sources `test/lib/pin-mise-dirs.sh`. The helper keeps mise on its real install and cache folders, so the test downloads nothing. It also stops mise's config search at the real home, so mise reads no `~/.config/mise/config.toml` or other config above the sandbox, and it trusts the checkout's own `mise.toml`. `test/check-tests-pin-mise-dirs.sh` refuses a test that sets those variables without it.
		- A mise task uses no `mapfile` or `readarray`, unless it says `# Linux only: <why>`. `test/check-mise-tasks-bash32-builtins.sh` refuses one that does.
	- The class of mistake: code that passes on the platform where it was written and fails unseen on the other, per [[My/AI/Rule/Fix-the-Class-Not-the-Instance]]. Each check costs about a second per commit, against 30 tests that had failed with nobody noticing.
- ## Where it lives
	- [codekiln/dotfiles#907 run every test at commit and fix its macOS failures](https://github.com/codekiln/dotfiles/pull/907) extends the helper and its check, adds the bash 3.2 check, moves the one test that needs a person's password to `test/by-hand/`, and gives every other test a hook command. It resolved [codekiln/dotfiles#902 22 tests under test/ fail on main and run in no hook](https://github.com/codekiln/dotfiles/issues/902), which dot-manager's brief asked to fix one cause at a time.
- ## How it is checked
	- Both checks run from the dotfiles pre-commit hook on every commit, as do the 30 tests this change made pass.
