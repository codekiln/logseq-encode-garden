date-created:: [[2027-01-01 Fri]]
see-also:: [[AI/Agent]], [[Idea/Preferences-That-Earn-Interest]], [[My/Principle/Compounding-Human-Attention]], [[Tool/Dictation]]

- # Attention Bank
	- Attention Bank is a working name for a tool that captures the preferences I reveal while I react to an agent's work, and organizes them so every agent can act on them. Nothing is built yet; this page records the idea.
	- [[My Note]] [[2027-01-01 Fri]]: a summary of a voice note I recorded, not a transcript.
- ## How it differs from knowledge gardening
	- My knowledge garden organizes what I learn so I can find it again. Attention Bank organizes my preferences for agents to use.
	- The return on the attention I spend is fewer repeated errors and fewer requests for my approval. Attention I spend once saves attention every time after, as [[My/Principle/Compounding-Human-Attention]] describes. It serves the goal of [[Idea/Preferences-That-Earn-Interest]]: everything I tell an agent keeps paying off after the session ends.
- ## Capture in under 20 seconds
	- I highlight a passage, dictate my reaction, preview what will be saved, and save it, all within 20 seconds of noticing something.
	- The web comes first. The capture format has to carry over to other tools, so that Neovim and my phone, which come later, save the same shape. [[W3C/Web-Annotation-Data-Model]] already describes an annotation as a body attached to a quoted passage, and [[Logseq/Entity/Annotation]] is how this garden models comments on one of its pages.
	- Any speech-to-text engine can do the transcription. While I speak it shows interim text, when I stop it shows the final text, and it learns my vocabulary, such as the names of my tools, so it spells them right next time.
- ## What already exists
	- In chat and Neovim I can already mark a passage of writing I dislike and record my comment in the passage's own repository. [codekiln/dotfiles#1307 · writing:mark: codekiln marks writing they dislike from chat or Neovim](https://github.com/codekiln/dotfiles/issues/1307) asked for it, and [codekiln/dotfiles#1310 · mark writing codekiln dislikes from chat or Neovim](https://github.com/codekiln/dotfiles/pull/1310) built it. Attention Bank widens that from writing to any preference, and adds dictation and the web.
