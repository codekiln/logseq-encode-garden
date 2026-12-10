tags:: [[AWS]], [[Diataxis/Explanation]]
logseq-entity:: [[Logseq/Entity/Concept]]
see-also:: [[AWS/Whats-New/26/12/STS-Supports-Additional-Controls-for-OIDC-Federation]]

- # Why care about the new AWS sign-in controls for OIDC
	- Carl Cyr shared [an AWS announcement](https://aws.amazon.com/about-aws/whats-new/2026/12/sts-oidc-federation-controls/) in #tech-aws on 2026-12-09, imported as [[AWS/Whats-New/26/12/STS-Supports-Additional-Controls-for-OIDC-Federation]]. Here is what it means in plain words.
	- ## The problem
		- A GitHub Actions job that deploys to AWS has to prove to AWS who it is. The old way is to store a permanent AWS key in GitHub's secrets, and anyone who copies that key can use it until someone deletes it. The newer way skips the stored key: GitHub hands the job a signed note saying which repository and branch it is running for, and AWS swaps that note for keys that stop working after an hour.
		- Until now, only AWS decided what that note was good for. Each AWS role carried its own list of who may use it, and changing who could get in meant editing roles one at a time, in every account.
	- ## What AWS changed
		- The service that writes the signed note can now also write down which AWS roles the holder may use, what the sign-in is called, and the longest it may last. AWS checks those lines along with its own rules, and both have to agree.
		- That helps most when the note comes from a login service your own company runs, because the security team can then control access in one place. It only does anything if the login service writes those lines.
	- ## Questions, one page each
		- How does a GitHub Action sign in to AWS without a stored key, and what do STS, OIDC, a trust policy and a session mean? [[AWS/STS/Explanation/How-a-GitHub-Action-Signs-In-to-AWS-Without-a-Stored-Key]]
		- What exactly do the new controls add? [[AWS/STS/Explanation/What-the-New-OIDC-Federation-Controls-Add]]
		- Would any of this change things for codekiln's team? [[AWS/STS/Explanation/What-the-New-OIDC-Federation-Controls-Could-Mean-for-My-Team]]
