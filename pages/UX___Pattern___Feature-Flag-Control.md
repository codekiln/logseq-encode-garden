logseq-entity:: [[Logseq/Entity/UX/Pattern]]
see-also:: [[UX/Pattern/Feature Version Support]]

- # Feature Flag Control
	- A feature is useful to try with some people before it becomes a default.
	- ## Interaction
		- Use a named opt-in switch to show or hide the experience in navigation. Describe what changes and store the choice at the appropriate account or workspace scope.
	- ## When to use it
		- A display switch is not authorization: endpoints must enforce permissions independently. Keep a route to the old experience while evaluating the change.
