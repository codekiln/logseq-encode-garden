- # [[2026-12-14 Mon]] First steps with Omarchy on [[My/Computer/Desktop]]
	- so far, so good. 
	- signed in to [[1Password]], [[Chrome]], [[GitHub]], [[Spotify]]
	- In [[Spotify]], I noticed that I didn't have access to [[Lossless-Audio]]
		- [x] [[Ghost Gardener]] please add a logseq reference for lossless audio in paragraph above
			- [[AI/Response]] from [[Anthropic/Model/Claude/5/5/Opus]]
				- Linked [[Audio/Lossless]] through its alias [[Lossless-Audio]]. It builds on [[Loss/less]], whose opposite is [[Loss/y]].
		- [x] [[Ghost Gardener]] please research https://www.spotify.com/uk/download/linux/ and figure out whether my dotfiles need to be modified to install this on Omarchy. It seems counterintuitive that I'd need to install anything extra for high quality audio, since spotify comes with Omarchy. 
			- [[AI/Response]] from [[Anthropic/Model/Claude/5/5/Opus]]
				- [[Omarchy/Q/Does-Spotify-Lossless-need-anything-beyond-what-Omarchy-ships]]: the Spotify in Omarchy's menu is the Spotify website, open.spotify.com, in a Google Chrome window with no tabs or address bar; the Spotify app isn't installed. Spotify plays Lossless only in its app. The app is the `spotify` package in Omarchy's own [[pacman]] repository ([[Omarchy/Q/How-does-Omarchy-install-software-if-it-is-just-Arch]]). The dotfiles should declare it, so every Omarchy machine gets it; they have no Omarchy package list yet. Then turn on Settings → Media quality → Lossless.
	I have questions about what it takes to install [[Steam]] on Omarchy and games in my dotfiles
		- [x] [[Ghost Gardener]] please add [[Logseq/Entity/Question]] about this to Omarchy, informed by my actual dotfiles
			- [[AI/Response]] from [[Anthropic/Model/Claude/5/5/Opus]]
				- [[Omarchy/Q/How-should-my-dotfiles-install-Steam-and-games-on-Omarchy]]: let Omarchy install Steam, from its menu or `omarchy-install-gaming-steam`, which picks the 32-bit driver for the GPU first. Games stay out of the dotfiles.
	- Is there a screenshot tool for Omarchy? [[Omarchy/Q/Is-there-a-screenshot-tool-for-Omarchy]]
	- Can I read the Omarchy manual offline, and is it published with [[Person/DHH]]'s reading software? [[Omarchy/Q/Can-I-read-the-Omarchy-manual-offline-and-is-it-published-with-Writebook]]
	- Why can't my Brewfile declare packages on Omarchy? [[Omarchy/Q/Why-cant-my-Brewfile-declare-packages-on-Omarchy]]
	- How is snap different from apt? [[snap/Q/How-is-snap-different-from-apt]]
	- Given my principles, how should my dotfiles declare dependencies once, with a translation for each platform? [[My/Dotfiles/Q/How-should-my-dotfiles-declare-dependencies-for-each-platform]]
		

