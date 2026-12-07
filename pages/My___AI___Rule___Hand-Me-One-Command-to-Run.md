see-also:: [[Claude/Code/Settings]], [[jq]]

- When a change to a file is mine to make, hand me one command that makes it. A permission or auto mode rule in `~/.claude/settings.json` is the common case, because an agent may not loosen its own settings.
- The command:
	- edits the file in place
	- leaves the file as it is when the change is already there, so running it twice adds no duplicate
	- prints a check that shows the result
- Opening a file, finding the right key, pasting a snippet and checking that the JSON still parses is four steps I can get wrong. A command is one step, and its check tells me it worked.
- [[Example]]
	- Adding an `autoMode.allow` rule:
	  ~~~sh
	  f=~/.claude/settings.json; r='<rule text>'; jq --arg r "$r" 'if (.autoMode.allow | index($r)) then . else .autoMode.allow += [$r] end' "$f" > "$f.tmp" && mv "$f.tmp" "$f" && jq '.autoMode.allow | length' "$f"
	  ~~~
