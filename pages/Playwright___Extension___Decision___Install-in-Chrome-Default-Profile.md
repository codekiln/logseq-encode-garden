logseq-entity:: [[Logseq/Entity/Decision/Human]]
status:: open
datetime-last-updated-by-ai:: 2026-12-22 09:10 EST
asked-by:: `ghi-640-browser-sign-in`
requesting-agent-signature:: `AI(harness="Claude Code", model="claude-opus-5-5", search="Install-in-Chrome-Default-Profile")`
date:: [[2026-12-18 Fri]]

- # Should I install the Playwright Extension in Chrome's `Default` profile, so Codex and Copilot workers can reach my signed-in sites?
	- ## Situation
		- A Claude worker reaches a signed-in site through Claude in Chrome, which works in my `Default` profile where 1Password and my sessions are. That's the first route in [[My/AI/Agent/Fleet/Browser]].
		- A Codex worker has no such route today. Codex's own Chrome route answers "The browser access host is unavailable" ([openai/codex#57641](https://github.com/openai/codex/issues/57641)), and a fresh [[Playwright/CLI]] browser lands on the sign-in page, with no 1Password and no cookies.
	- ## Complication
		- The one signed-in route left for Codex or Copilot is `playwright-cli attach --extension=chrome`, which drives my own Chrome through Microsoft's [[Playwright/Extension]]. It isn't installed: `ghi-640-browser-sign-in` checked at 13:57.
		- The extension asks for `debugger` and `<all_urls>`. A connected agent can click, type, read and run scripts in its tabs on any site, signed in as me, and read browser-wide data such as cookies.
		- `ghi-640-browser-sign-in`, a Claude Code worker under `dot-manager`, asked while fixing [codekiln/dotfiles#640 terminal-browser skill: say what to do when a site needs a 1Password sign-in](https://github.com/codekiln/dotfiles/issues/640). It left the question under `## Open Questions` in [the archived `terminal-browser-sign-in` design](https://github.com/codekiln/dotfiles/blob/main/openspec/changes/archive/2026-12-18-terminal-browser-sign-in/design.md).
		- It grants a permission over the browser that holds my sign-ins, and only I can weigh switching agents freely against that exposure. Installing an extension in my Chrome also takes my hands.
	- ## Question
		- Install it, and if so, should agents connect with or without my approval each time?
	- ## Recommendation
		- Install it, and leave the extension token unset. Each `attach` then opens the extension's connect page, where I approve the connection and pick which tabs the agent gets.
		- My prime directive is switching between agents without friction, and today an all-Codex fleet has no signed-in route at all. Approving each connection keeps me the gate on my sign-ins for the cost of one click per session.
	- ## Options
		- Install it and approve each connection. **Recommended.** Reply `install`.
			- Codex and Copilot workers get a signed-in route while [openai/codex#57641](https://github.com/openai/codex/issues/57641) stays open.
			- Each session waits for my click on the connect page, and I see which tabs it gets. A worker started while I'm away waits.
			- One more extension with `debugger` and `<all_urls>` lives in the profile that holds my sign-ins, so its updates from Microsoft are trusted with that access.
		- Install it and give agents the `PLAYWRIGHT_MCP_EXTENSION_TOKEN`, so they connect without asking. Reply `token`.
			- No waiting on me. Each connection starts in a new blank tab, which it can point at any site, signed in as me.
			- Any local program that has the token can drive my browser without my knowing at the time. Rotating the token on the Manage clients page cuts them all off.
		- Don't install it. Reply `skip`.
			- Nothing new can drive my browser.
			- A Codex or Copilot worker that needs a signed-in page hands that step to a Claude session, as [the terminal-browser skill](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_aiglobal/dot_rulesync/skills/terminal-browser/SKILL.md) says today. A fleet running only Codex stops at sign-in pages.
	- ## Evidence
		- The terminal-browser skill, line 33, in [codekiln/dotfiles](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_aiglobal/dot_rulesync/skills/terminal-browser/SKILL.md#L33), merged in [codekiln/dotfiles#648 feat(skills): name the signed-in browser route for each harness](https://github.com/codekiln/dotfiles/pull/648):
			- > `playwright-cli attach --extension=chrome` can drive the user's own Chrome, but only after the user has installed the Playwright MCP Bridge extension. Installing it is the user's decision, not the agent's. Use it only once they have.
		- The extension's [manifest](https://raw.githubusercontent.com/microsoft/playwright/main/packages/extension/manifest.json), version 0.7.0:
			- > `"permissions": ["debugger", "activeTab", "tabs", "tabGroups", "storage"]`, `"host_permissions": ["<all_urls>"]`
		- Its [README](https://github.com/microsoft/playwright/tree/main/packages/extension):
			- > it will load a page where you approve the connection and select what the client can control: one tab group as a whole, or some tabs.
			- > a client can only reach the tabs that it owns: the tabs you selected, the tabs it opened, and the tabs you dragged into its tab group.
			- > Once configured, you won't need to manually approve connections each time. A client that connects with the token starts with a new blank tab.
		- The `playwright-cli` 0.1.26 README:
			- > When attaching via the Playwright Extension, the session controls only the tabs selected by the user and the tabs it opens.
		- [Chrome Web Store listing](https://chromewebstore.google.com/detail/playwright-extension/mmlmfjhmonkocbjadbfplnigmagldckm): offered by the Playwright Team, developer Microsoft, about 200K users, updated December 8, 2026.
		- To undo: the extension's icon opens Manage clients, which disconnects a client or rotates the token; `chrome://extensions` turns it off or removes it.
	- ## My Decision
		-
