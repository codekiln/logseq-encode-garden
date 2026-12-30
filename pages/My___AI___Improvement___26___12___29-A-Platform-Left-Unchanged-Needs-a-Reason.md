logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-29 Tue]]
week:: 2026-W53

- ## Situation
	- My dotfiles make Caps Lock send Escape on Omarchy. Each behavior in my dotfiles has an [[OpenSpec]] spec, and its `Requirement: Platforms` says how the behavior works on each platform I use, or why it doesn't apply, per [[My/AI/Rule/Build-Dotfiles-Behaviors-for-Every-Platform]]. A script in my dotfiles, `openspec-platforms-check`, runs before each commit and fails a spec whose Platforms requirement leaves out a platform.
- ## Complication
	- On 2026-12-20 an agent made Caps Lock send Escape on Omarchy and, without being asked, made pressing both Shift keys turn Caps Lock on. On 2026-12-29 I got stuck in Caps Lock: with Caps Lock sending Escape, no key turned it back off, and no other platform has that shortcut.
	- The same spec said "macOS and Windows/WSL are unchanged". I said that day: "I want the same behavior everywhere, so if the problem exists only on Omarchy, that's a bug."
	- `openspec-platforms-check` reads only the Platforms requirement, so "unchanged" in the spec's opening paragraph passed. A Platforms scenario that says only "it is not applied" passed too.
- ## Question
	- How does an agent find out, before it commits, that a spec leaves one of my platforms as it is without saying why?
- ## Answer
	- On Omarchy, no key turns Caps Lock on, the same as on my other platforms once [codekiln/escaps](https://github.com/codekiln/escaps) is installed there.
	- `openspec-platforms-check` now fails a Platforms scenario that says only that nothing happens on a platform, unless it says why or names the issue that tracks it. It also fails a sentence anywhere else in a spec that calls one of my platforms unchanged without a reason.
	- The class of mistake: a spec answers for a platform with "unchanged" or "not applied" and no reason, so an agent's shortcut looks like a decision. The check reads every spec, not only the Caps Lock one.
- ## Where it lives
	- [codekiln/dotfiles#1213 · pressing both Shift keys no longer turns Caps Lock on](https://github.com/codekiln/dotfiles/pull/1213): drops the shortcut on Omarchy and adds both rules to the check.
	- [codekiln/dotfiles#1212 · three specs leave a platform unchanged with no reason](https://github.com/codekiln/dotfiles/issues/1212): the specs that already broke the rule, on a list in my dotfiles that only shrinks.
	- [[My/AI/Rule/Build-Dotfiles-Behaviors-for-Every-Platform]]: its "How it is checked" names the new rules.
- ## How it is checked
	- `test/openspec-platforms-check.sh` in my dotfiles builds small specs that say "unchanged" or "not applied" with and without a reason, and checks which ones the script fails. `test/caps-lock-escape.sh` fails when any key on Omarchy produces Caps Lock.
