tags:: [[AWS]], [[GitHub/Action]], [[Diataxis/Explanation]]
logseq-entity:: [[Logseq/Entity/Concept]]
see-also:: [[AWS/STS/Explanation/Why-Care-About-the-New-OIDC-Federation-Controls]], [[AWS/IAM/How To/Use Temporary Access Keys]], [[GitHub/Codespace/Q/Can OIDC Grant Access to AWS Bedrock as in GitHub Actions for Claude Code]]

- # How a GitHub Action signs in to AWS without a stored key
	- Part of [[AWS/STS/Explanation/Why-Care-About-the-New-OIDC-Federation-Controls]].
	- ## A job that is a stranger to AWS
		- When the release workflow of codekiln's team's AI service builds a Docker image, it has to push that image into an AWS account. The job runs on a computer GitHub lends out for a few minutes. AWS has never heard of that computer.
		- That workflow signs in to AWS in two different ways, one after the other, so it shows both approaches side by side.
	- ## The old way: carry a key
		- The workflow's first sign-in uses an AWS access key and secret stored in the repository's GitHub secrets. That key pair never expires. If it leaks, through a log, a laptop, or a copy in 1Password that gets shared too widely, whoever has it can keep using it until someone notices and deletes it. Keys that live forever are why people rotate them, and why security teams would rather not have them at all.
	- ## The new way: show a signed note from GitHub
		- The workflow's second sign-in, the push to the newer image registry on a release tag, stores no key. Here is the story in order.
		- The job asks GitHub for a signed note about itself. The note says, in effect, "this is a job from repository `example-org/ai-service`, running for tag `v1.2.3`." GitHub signs it, so nobody can edit it without the signature breaking. Each line in the note is called a **claim**, because it is something GitHub claims about the job.
		- The job hands the note to **STS**, AWS's Security Token Service. STS is the AWS counter that hands out temporary keys.
		- STS checks that the note really came from GitHub, which works because someone set up the AWS account ahead of time to trust GitHub's signature. Trusting another company's word about who someone is gets called **federation**. The standard that GitHub, Google, Okta and others use to write and sign these notes is **OIDC**, OpenID Connect.
		- STS then reads the **trust policy** on the AWS role the job asked for. A role is a set of AWS permissions that someone can borrow for a while, and its trust policy is the list of who may borrow it. For the newer registry's push role, the trust policy accepts notes from this repository's `main` branch and its tags. A pull request's note gets turned away.
		- If everything matches, STS hands back keys that work for one **session**, a stretch of time that is one hour unless someone asks for a different length. When the hour is up the keys are useless, so a leaked copy does little harm.
		- ```mermaid
		  sequenceDiagram
		      participant Job as GitHub Actions job
		      participant GH as GitHub
		      participant STS as AWS STS
		      participant Role as AWS role and its trust policy
		      Job->>GH: Ask for a signed note about me
		      GH-->>Job: Note: repo example-org/ai-service, tag v1.2.3
		      Job->>STS: Here is my note, I want to use this role
		      STS->>STS: Is the note signed by GitHub?
		      STS->>Role: Does the trust policy accept this repo and tag?
		      Role-->>STS: Yes
		      STS-->>Job: Keys that stop working in one hour
		      Job->>Job: Push the image to the registry
		  ```
	- ## Where the decision lives
		- In that story, AWS makes every decision about which roles the job may use, through each role's trust policy. GitHub only says who the job is. The new controls let the note's author say more, and [[AWS/STS/Explanation/What-the-New-OIDC-Federation-Controls-Add]] explains what.
