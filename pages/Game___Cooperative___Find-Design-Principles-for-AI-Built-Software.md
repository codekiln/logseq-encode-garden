logseq-entity:: [[Logseq/Entity/Game]]
see-also:: [[Design/Q/How-can-a-team-find-its-own-design-principles-for-AI-built-software]]

- # Find Design Principles for AI-Built Software
	- A chain of cooperative games a team plays to write its own design plugin for the AI engines that build its software. Each game produces something the next game needs, and the last one produces the plugin.
	- [[Person/Alistair-Cockburn]], in [[Person/Alistair-Cockburn/Book/06/Agile-Software-Development]], describes software development as a cooperative game of invention and communication. He gives every project two goals: ship software that works, and leave the next project ready to start. These games keep both. Each game hands the team something it uses now, such as a list of qualities, a set of rules or a plugin, and leaves the next round what it needs: the examples, the votes and the reasons behind them. The team wins together or not at all, and the last game ends by putting the next round on the calendar.
	- ## What the team is solving for
		- **X** is the set of instructions an AI engine needs to make software that has the qualities in Y and few of the qualities in Z. The plugin is X written down.
		- **Y** is the set of qualities the team wants its software and websites to maximize.
		- **Z** is the set of qualities the team wants its software and websites to minimize.
	- ## The chain
		- 1. [[Game/Cooperative/Find-Design-Principles-for-AI-Built-Software/Bring-Examples]] puts real screens in front of the team before anyone states a principle. It produces a wall of captioned examples in clusters.
		- 2. [[Game/Cooperative/Find-Design-Principles-for-AI-Built-Software/Name-the-Qualities]] turns the clusters into candidate Y and Z cards, each one citing the examples that prove it.
		- 3. [[Game/Cooperative/Find-Design-Principles-for-AI-Built-Software/Whose-Game-Is-It]] traces where each card came from and asks what it leaves out. It produces a list of cards the team has chosen on purpose.
		- 4. [[Game/Cooperative/Find-Design-Principles-for-AI-Built-Software/Pick-a-Side]] ranks Y and writes down which quality wins when two conflict.
		- 5. [[Game/Cooperative/Find-Design-Principles-for-AI-Built-Software/Write-the-Rules]] turns the ranked cards into instructions an AI engine can follow. It produces the draft plugin.
		- 6. [[Game/Cooperative/Find-Design-Principles-for-AI-Built-Software/Blind-Test]] checks whether the plugin changes what the AI engine builds. It produces the plugin the team ships, a set of test briefs, and the date of the next round.
	- ## Rules for every game
		- Everyone writes alone before anyone speaks. The first idea spoken aloud, or the most senior voice, then has less pull on the team's taste.
		- Every claim points at an example the whole team can see.
		- Cards use the team's own plain words. A phrase taken from a published list of design principles goes on the wall with its source written beside it.
		- AI engines fetch, sort, render and build. They propose principles only after the team has written its own.
		- Any player can propose a change to a game's rules, and the team decides by vote.
	- ## Players
		- Four to eight people who will use the plugin or judge what it produces: designers, engineers, product owners, writers, and someone who talks to users often. One of them facilitates and also plays.
	- ## Materials for the whole chain
		- A shared board, sticky notes in two colours, dot stickers, a timer, a repository for the plugin, and access to the AI engines the team uses.
