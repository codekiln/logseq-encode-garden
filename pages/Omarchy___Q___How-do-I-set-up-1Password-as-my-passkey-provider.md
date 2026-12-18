logseq-entity:: [[Logseq/Entity/Question]]

- # How do I set up [[1Password]] as my [[Passkey]] provider in [[Omarchy]]?
	- ## [[AI Answer]]
		- **Short answer:** on Linux, passkeys go through your browser, and the 1Password browser extension is what saves them and signs you in with them. Your machine already has the pieces: Google Chrome is your Omarchy browser, the 1Password extension is installed in it, and the 1Password desktop app is connected to Chrome. What's left is to check two switches in the extension: open the 1Password pop-up in Chrome, pick the account menu at the top left, then **Settings** → **Autofill & save**, and turn on **Offer to save passkeys** and **Offer to sign in with passkeys**.
		- Checked on this machine on [[2026-12-18 Fri]]: the installed packages `1password` 8.12.48 and `google-chrome` 159, the extension (`aeblfdkhhhdcdjpifhhbdiojplfjncoa`) in Chrome's Default profile, and `~/.config/google-chrome/NativeMessagingHosts/com.1password.1password.json`, which lets the extension talk to the desktop app.
		- ### Why the browser and not Omarchy
			- Linux has no system-wide passkey provider setting like the ones macOS and Windows have, so Omarchy has nothing to configure. A website asks the browser for a passkey through [[WebAuthn]], and the 1Password extension answers in place of Chrome's own passkey manager.
			- So 1Password passkeys work in Chrome, not in apps outside the browser.
		- ### Saving a passkey
			- When a site offers to create a passkey, 1Password shows a prompt to save it in your vault.
		- ### Signing in with one
			- On the site's sign-in page, pick **Use passkey** in the 1Password prompt at the top of the page, or press `Enter`. **Other options**, or the down arrow, picks a different saved passkey.
			- To use a security key or Chrome's own passkey manager for that sign-in, pick the security key button in the same prompt.
		- ### Caveats from 1Password's page
			- It names the two switches as the way to turn passkeys off, which suggests they're on by default, but it doesn't say so.
			- Passkeys saved in 1Password can be exported only on iOS and Android. Deleting one in 1Password doesn't remove it from the website.
		- **Sources:** [Save and sign in with passkeys](https://support.1password.com/save-use-passkeys/) and [Get to know 1Password in your browser](https://support.1password.com/getting-started-browser/) from 1Password Support; the local checks above.
