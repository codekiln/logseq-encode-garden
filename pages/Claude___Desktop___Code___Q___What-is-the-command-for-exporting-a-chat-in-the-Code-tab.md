logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[Claude/Code/Ref/Session Storage]]

- # What is the command for exporting a chat in the [[Claude/Desktop/Code]] tab?
	- ## [[AI Answer]]
		- **Short answer:** type `/export` with nothing after it, or open the session menu and pick **Export session** ("Export transcript to Downloads"). Both do the same thing: the app writes a zip of the session to your Downloads folder. Unlike the CLI, the Code tab's `/export` takes no filename and has no copy-to-clipboard option.
		- **What the zip holds:** the conversation transcript, the transcripts of its subagents, and the session's metadata. It leaves out the app's logs, and nothing is uploaded.
		- **All sessions at once:** **Settings › Import & export** has **Export sessions**, which exports every session in a date range you pick, with the artifacts made in them.
		- **When it refuses:** the app shows "Export isn't available for this session." when export is off for that session, for example where an organization's policy disables Export.
		- ### What the documentation says
			- [[Answer/Official]] from [Commands](https://code.claude.com/docs/en/commands) and [Manage sessions](https://code.claude.com/docs/en/sessions): `/export [filename]` exports "the current conversation as plain text. With a filename, writes directly to that file … Without, opens a dialog to copy to clipboard or save to a file". That page describes the CLI.
			- [Desktop application](https://code.claude.com/docs/en/desktop) does not mention exporting a chat. Its section on what is not available in Desktop says commands that open a terminal panel "behave differently in the Code tab", and names `/config` and `/ide` as examples, not `/export`.
		- ### How this was checked
			- The answer about the Code tab comes from the installed app, not the docs: Claude Desktop 19.28495.1 on macOS, read on 2026-12-18 without opening its window.
			- The app's interface code holds a handler for text matching `/export` in the prompt box. With no argument it calls the same export the session menu uses. With an argument it refuses the argument. Its other answers are the "Export isn't available for this session." warning above.
			- The session menu item is a button labeled "Export session", with the subtitle "Export transcript to Downloads" and a Share icon.
			- The app's description of its own export tool says it works "like the session menu's Export: writes a zip (conversation transcript, subagent transcripts, session metadata — not the app's logs) to the user's Downloads folder".
			- The settings page lists an **Import & export** section, whose dialog is titled "Export sessions" and offers "Export sessions from" a date range.
			- Not checked: clicking either control in the running app, since that would take the screen.
