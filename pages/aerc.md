logseq-entity:: [[Logseq/Entity/Software/Project]]
created-by:: [[Person/Drew DeVault]]
- # [aerc](https://aerc-mail.org)
	- [~rjarry/aerc](https://git.sr.ht/~rjarry/aerc) on [[SourceHut]], maintained by Robin Jarry.
	- Terminal email client that reads IMAP, JMAP, Maildir and notmuch, and opens an external editor such as [[nvim]] to write.
	- Written in [[Go]].
	- Its multipart converters build an HTML part from a Markdown body: set `text/html=pandoc -f markdown -t html --standalone` in `[multipart-converters]`, then run `:multipart text/html` before sending. See [[Pandoc]].
	- Reviewed in [[ChatGPT/Deep-Research/Report/26/12/Choosing-a-Terminal-Email-Setup-for-LazyVim-and-Neovim]]
