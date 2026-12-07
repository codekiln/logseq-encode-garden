logseq-entity:: [[Logseq/Entity/Game]]

- # Write the Rules
	- Part of [[Game/Cooperative/Find-Design-Principles-for-AI-Built-Software]]. Takes the ranked cards from [[Game/Cooperative/Find-Design-Principles-for-AI-Built-Software/Pick-a-Side]]. Next: [[Game/Cooperative/Find-Design-Principles-for-AI-Built-Software/Blind-Test]].
	- ## Goal
		- Turn the ranked Y and Z cards into X: instructions an AI engine can follow, saved as the team's draft design plugin.
	- ## Players
		- The team in pairs. In each pair one player is the **Writer**. The other is the **Literal Reader**, who plays the AI engine and does exactly what the instruction says and nothing more.
	- ## Materials
		- The ranked cards, the example wall, paper for sketches, and the repository where the plugin will live.
	- ## Moves
		- **Write.** The Writer turns one card into an instruction with five parts: what to do, why the team wants it, a screen from the wall that follows it, a screen that breaks it, and how a reviewer would check it.
		- **Read literally.** The Literal Reader sketches the screen the instruction alone would produce and says each choice aloud. When the sketch surprises the Writer, the Writer rewrites the instruction and the Literal Reader reads it again.
		- **Swap.** Partners switch roles for the next card.
		- **Assemble.** The team puts the instructions in rank order, adds the conflict conditions from Pick a Side, and saves them as one plugin in the form each AI engine reads, such as a Claude Code skill, an AGENTS.md section for Codex, or a Cursor rule. The screens from the wall go in as reference images.
	- ## Produces
		- The draft plugin in the team's repository. Each instruction names the card it came from.
	- ## Ends when
		- Every kept Y and Z card has at least one instruction, and every instruction has survived a literal reading.
