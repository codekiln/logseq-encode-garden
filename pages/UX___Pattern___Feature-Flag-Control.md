logseq-entity:: [[Logseq/Entity/UX/Pattern]]
see-also:: [[UX/Pattern/Feature Version Support]], [[OpenFeature]]

- # Feature Flag Control
	- A feature is useful to try with some people before it becomes a default.
	- ## Interaction
		- Use a named opt-in switch to show or hide the experience in navigation. Describe what changes and store the choice at the appropriate account or workspace scope.
	- ## When to use it
		- A display switch is not authorization: endpoints must enforce permissions independently. Keep a route to the old experience while evaluating the change.
	- ## Lifecycle
		- A feature flag, shown to people as the switch above, lives through four stages, from the day the new experience ships to the day the flag is deleted.
			- **Introduce** — the new experience ships behind the flag, off by default. The flag records who owns it and what result will let it reach the next stage.
			- **Roll out** — the flag turns on for more people: first those who opt in, then a growing share or a chosen group. The old experience stays one click away.
			- **Adopt** — the flag turns on by default for everyone. People who switch back are the signal to watch: each one points to a problem to fix.
			- **Remove** — when people stop switching back, the flag, its switch, the old experience and every check of the flag in code are deleted in one change.
		- A flag that reaches Adopt and stays there keeps two experiences alive. Each flag's owner takes it on to Remove, or back to Roll out with a reason.
		- [[OpenFeature]] defines a vendor-neutral way for code to check a flag, so the stages above can run on any flag service.
		- Once this lifecycle has carried flags from Introduce to Remove in live use, it is a candidate for a reusable repository of its own.
