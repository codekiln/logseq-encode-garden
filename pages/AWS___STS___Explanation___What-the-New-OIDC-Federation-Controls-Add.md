tags:: [[AWS]], [[Diataxis/Explanation]]
logseq-entity:: [[Logseq/Entity/Concept]]
see-also:: [[AWS/STS/Explanation/Why-Care-About-the-New-OIDC-Federation-Controls]], [[AWS/STS/API/AssumeRoleWithWebIdentity]]

- # What the new OIDC federation controls add
	- Part of [[AWS/STS/Explanation/Why-Care-About-the-New-OIDC-Federation-Controls]]. The words STS, OIDC, claim, trust policy and session are explained on [[AWS/STS/Explanation/How-a-GitHub-Action-Signs-In-to-AWS-Without-a-Stored-Key]].
	- ## Three new lines the login service can write
		- AWS now reads three extra claims in the signed note. The login service that writes the note decides whether to include them.
		- **Which roles you may use.** The note can list AWS roles. If the job asks STS for a role that isn't on the list, STS refuses, even when the role's trust policy would have said yes.
		- **What the sign-in is called.** The note can set the session's name, the label that shows up next to everything the job does in AWS's activity logs. When the note sets a name, any name the job sends must match it exactly, so the job cannot label itself as something else.
		- **How long it may last.** The note can set a maximum session length, between 15 minutes and 12 hours. STS uses the shorter of that maximum and what the job asked for, so the note can shorten a session and can never stretch one.
	- ## Both sides now have to say yes
		- Before, the role's trust policy alone decided. Now a role list in the note is a second check. A role can also demand the second check: its trust policy can require `sts:RoleAuthorizedByIdp`, which AWS sets to true only when the note's role list named that role. A role set up that way refuses any note that doesn't name it.
		- ```mermaid
		  flowchart TD
		      A[Job hands STS a signed note and asks for a role] --> B{Is the note signed by a login service this AWS account trusts?}
		      B -- no --> X[Refused]
		      B -- yes --> C{Does the note list roles?}
		      C -- yes --> D{Is the requested role on the list?}
		      D -- no --> X
		      D -- yes --> E[AWS marks the role as named by the login service]
		      C -- no --> F
		      E --> F{Does the role's trust policy accept this note?}
		      F -- no --> X
		      F -- yes --> G[Temporary keys, for the shorter of the note's limit and the time asked for]
		  ```
	- ## Who this helps
		- The controls help a company that runs its own login service, such as one built on Okta or Amazon Cognito, and wants its security team to say in one place who gets which AWS role and for how long. Without them, that team edits trust policies role by role in every account.
		- The controls do nothing until the login service writes the new lines. GitHub writes the notes for GitHub Actions jobs, and neither AWS page names GitHub. Whether GitHub will add these lines is an open question as of 2026-12-10.
		- Everything that worked before keeps working. The lines are optional.
