logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[ChatGPT/App/Desktop/Browser]]

- # Why does [[ChatGPT/App/Desktop]]'s built-in browser ask me to sign in to ChatGPT when I open one of my [[ChatGPT/Sites]], even though I'm already signed in to ChatGPT Desktop?
	- ## [[AI Answer]]
		- **Short answer:** The app and its built-in browser hold separate sign-ins. Signing in to the app does not sign the browser in to chatgpt.com. A Site limited to its owner or to invited users checks the visitor with **Continue with ChatGPT**, and that check reads the browser's sign-in, not the app's. Other people report the same prompt, and one of them traced it to the macOS app deleting Sites sign-in cookies every time it starts.
		- Why the browser has its own sign-in
			- [[Answer/Official]] from [Using site tools in the ChatGPT desktop app](https://help.openai.com/en/articles/20001423-using-site-tools-in-the-chatgpt-desktop-app): "The built-in browser has its own browser state. If you are already signed in to the same website in Chrome, you may need to sign in again in the built-in browser."
			- The same applies to chatgpt.com. OpenAI's pages do not say whether the app's own sign-in should carry over to its browser. I found no page that says it does.
			- A public Site needs no sign-in to view, so the prompt points to a Site whose access is limited to its owner or to invited users.
		- Other people reporting it
			- [openai/codex#41503](https://github.com/openai/codex/issues/41503) — open, macOS, filed 2026-08-29, labeled `bug`, `auth`, `app`, `browser`.
				- A private Site in the built-in browser asks for **Continue with ChatGPT** again after every app restart. Other websites in the same browser stay signed in.
				- The reporter read the packaged app code and found that startup runs a cleanup that deletes the Sites sign-in cookies and nothing else. They later said this is an observation, not a proven cause.
				- Follow-up on 2026-09-08: still happens on app version 26.901.51231. Support asked for a screen recording. OpenAI has not confirmed the bug or shipped a fix.
			- [openai/codex#37999](https://github.com/openai/codex/issues/37999) — open, Windows, filed 2026-08-11. An owner-only Site sends the built-in browser to a passkey challenge, but the browser has no passkey support, so the owner cannot get in. A second person reported the same with a YubiKey on 2026-10-02.
			- [openai/codex#33280](https://github.com/openai/codex/issues/33280) — open, Windows, filed 2026-07-15. Opening chatgpt.com/sites in the built-in browser showed a signed-out page.
			- I found no thread about this on the [OpenAI Developer Community Sites tag](https://community.openai.com/tag/sites/1172).
		- What to try
			- Choose **Continue with ChatGPT** and pick your account. In the #41503 follow-up this opened the Site without a password prompt.
			- Ask ChatGPT to open the Site URL for you rather than reusing a restored tab. In the #41503 follow-up a tab opened that way showed the Site without signing in. The reporter calls this a possible workaround, not a fix.
			- If the Site holds nothing private, setting its access to public removes the prompt.
			- Add your report to #41503, with your app version and the Site's access setting.
		- Not verified
			- I don't know your app version or your Site's access setting.
			- All three reports name the app Codex, not ChatGPT. They don't say whether the same code runs in the version you have.
			- OpenAI has not said whether the repeated sign-in is a bug or meant as a security measure.
