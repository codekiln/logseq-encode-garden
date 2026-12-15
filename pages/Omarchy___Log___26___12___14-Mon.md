- # [[2026-12-14 Mon]] First steps with Omarchy on [[My/Computer/Desktop]]
	- so far, so good. 
	- signed in to [[1Password]], [[Chrome]], [[GitHub]], [[Spotify]]
	- In [[Spotify]], I noticed that I didn't have access to [[Lossless-Audio]]
		- [x] [[Ghost Gardener]] please add a logseq reference for lossless audio in paragraph above
			- [[AI/Response]] from [[Anthropic/Model/Claude/5/5/Opus]]
				- Linked [[Audio/Lossless]] through its alias [[Lossless-Audio]]. It builds on [[Loss/less]], whose opposite is [[Loss/y]].
		- [x] [[Ghost Gardener]] please research https://www.spotify.com/uk/download/linux/ and figure out whether my dotfiles need to be modified to install this on Omarchy. It seems counterintuitive that I'd need to install anything extra for high quality audio, since spotify comes with Omarchy. 
			- [[AI/Response]] from [[Anthropic/Model/Claude/5/5/Opus]]
				- [[Omarchy/Q/Does-Spotify-Lossless-need-anything-beyond-what-Omarchy-ships]]: Omarchy's Spotify is a web app, and Lossless needs the native client, `sudo pacman -S spotify` from Omarchy's own repository, not the spotify.com Linux page. The dotfiles don't need to change.
	I have questions about what it takes to install [[Steam]] on Omarchy and games in my dotfiles
		- [x] [[Ghost Gardener]] please add [[Logseq/Entity/Question]] about this to Omarchy, informed by my actual dotfiles
			- [[AI/Response]] from [[Anthropic/Model/Claude/5/5/Opus]]
				- [[Omarchy/Q/How-should-my-dotfiles-install-Steam-and-games-on-Omarchy]]: let Omarchy install Steam, from its menu or `omarchy-install-gaming-steam`, which picks the 32-bit driver for the GPU first. Games stay out of the dotfiles.
		

