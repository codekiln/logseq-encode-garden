tags:: [[AWS]], [[Diataxis/Explanation]]
logseq-entity:: [[Logseq/Entity/Concept]]
see-also:: [[AWS/STS/Explanation/Why-Care-About-the-New-OIDC-Federation-Controls]], [[AWS/Secrets Manager/Secret]]

- # What the new OIDC federation controls could mean for my team
	- Part of [[AWS/STS/Explanation/Why-Care-About-the-New-OIDC-Federation-Controls]]. Nothing read for these pages says codekiln's team uses the new controls. The suggestions below are suggestions.
	- ## The GitHub Actions release workflows
		- The release workflow of the team's AI service signs in to AWS twice. The push to the newer image registry already uses GitHub's signed note. The push to the older registry still uses a permanent key pair kept in the repository's GitHub secrets, and a comment in the workflow says a later phase will move it to the signed note too.
		- The new controls change neither sign-in today, because GitHub writes the note and the AWS pages don't say GitHub writes the new lines. The larger safety gain is still retiring that permanent key pair.
	- ## Keys kept in 1Password and AWS Secrets Manager
		- An AWS key that never expires is a worry wherever it sits, because a copy works as well as the original. Swapping a stored AWS key for a signed note removes the key, and that swap is available today with or without the new controls.
		- Many secrets in 1Password and Secrets Manager are keys for other services, such as a model provider's API key. The new controls don't touch those. They only govern how an outside login service gets into an AWS role.
	- ## The genai-prod role that couldn't read a key
		- On the morning of 2026-12-10, codekiln's role in the genai-prod AWS account couldn't read a key that Carl Cyr's role could. That is a question of what a role may do once someone is in it. The new controls decide who gets into a role and for how long, so they wouldn't have changed that case.
	- ## A question worth asking Carl
		- Suggestion: ask whether any sign-in into the genai-dev or genai-prod accounts comes from a login service the team's own organization runs, through the same note-for-keys trade GitHub Actions uses. If one does, the new lines would let that service limit which genai roles each sign-in may use and cap its length. If none does, there is nothing here to turn on yet.
