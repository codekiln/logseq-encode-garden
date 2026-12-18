logseq-entity:: [[Logseq/Entity/Software/Project]]
see-also:: [[Playwright/CLI]], [[Playwright/MCP]], [[Chrome/Extension]], [[My/AI/Agent/Fleet/Browser]]

- # [Playwright Extension](https://chromewebstore.google.com/detail/playwright-extension/mmlmfjhmonkocbjadbfplnigmagldckm)
	- Repository: [microsoft/playwright `packages/extension`](https://github.com/microsoft/playwright/tree/main/packages/extension), in a repo with 102,838 [[GitHub/Star]]s on [[2026-12-18 Fri]].
	- A Chrome extension from Microsoft's Playwright Team that lets [[Playwright/MCP]] and [[Playwright/CLI]] drive tabs in a browser profile you already use, with its cookies and sign-ins, instead of a fresh browser that has none.
	- Earlier releases and older docs call it the **Playwright MCP Bridge**. The Chrome Web Store lists it as "Playwright Extension", version 0.7.0, updated December 8, 2026, about 200K users, checked [[2026-12-18 Fri]].
	- ## What it can do
		- Its [manifest](https://raw.githubusercontent.com/microsoft/playwright/main/packages/extension/manifest.json) asks for `"permissions": ["debugger", "activeTab", "tabs", "tabGroups", "storage"]` and `"host_permissions": ["<all_urls>"]`. Together, `debugger` and `<all_urls>` let it run any page in a tab it controls: click, type, read the page and run scripts, on any site.
		- Its [README](https://github.com/microsoft/playwright/tree/main/packages/extension) limits each client to the tabs it owns: "the tabs you selected, the tabs it opened, and the tabs you dragged into its tab group". A client can read browser-wide data such as cookies, but "adding or clearing cookies and granting permissions are refused."
	- ## How a client connects
		- `playwright-cli attach --extension=chrome` opens the extension's connect page, `chrome-extension://mmlmfjhmonkocbjadbfplnigmagldckm/connect.html`, in Chrome's `Default` profile, per `openConnectPageInBrowser` in `playwright-core` 1.66.0-alpha-2026-12-10 `lib/coreBundle.js`. `--profile-dir-name` picks another profile.
		- On that page you approve the connection and choose what the client can control: one tab group, or some tabs. If you choose nothing, it gets a new blank tab.
		- The extension shows a `PLAYWRIGHT_MCP_EXTENSION_TOKEN`. A client given that token connects without the approval page and starts with a new blank tab, which it can then point at any site.
	- ## How to turn it off
		- Click the extension's icon to open its Manage clients page. It lists each connected client with its tabs, and lets you disconnect a client or rotate the token.
		- `playwright-cli detach` ends a session and leaves its tabs open; `detach --close-tabs` closes them.
		- Turning it off or removing it in `chrome://extensions` ends every route through it. The README gives no step of its own for this.
