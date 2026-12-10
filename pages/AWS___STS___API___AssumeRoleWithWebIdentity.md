logseq-entity:: [[Logseq/Entity/Article]]
created-by:: [[AWS]]
via:: [[2026-12-10 Thu]]
see-also:: [[AWS/Whats-New/26/12/STS-Supports-Additional-Controls-for-OIDC-Federation]], [[AWS/STS/Explanation/How-a-GitHub-Action-Signs-In-to-AWS-Without-a-Stored-Key]]

- # [AssumeRoleWithWebIdentity - AWS Security Token Service API reference](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoleWithWebIdentity.html)
	- ## Summary
		- `AssumeRoleWithWebIdentity` is the AWS call that trades a signed token from an outside login service for temporary AWS keys tied to one IAM role. GitHub Actions uses this call when a workflow signs in to AWS without a stored key.
		- The request carries `RoleArn` and `WebIdentityToken`, which are required, plus `RoleSessionName` and `DurationSeconds`. `DurationSeconds` runs from 900 to 43200 seconds and defaults to 3600, one hour. This page names no new request parameter.
	- ## Notes
		- ### The three token lines added in December 2026
			- `https://aws.amazon.com/roles` is a list of role ARNs. When the token has it, the requested `RoleArn` must be on the list, or AWS answers `InvalidIdentityToken`. When the token lacks it, only the role's trust policy decides. When the list does include the role, AWS sets `sts:RoleAuthorizedByIdp` to `true`, so a trust policy can require it.
			- `https://aws.amazon.com/role_session_name` names the sign-in. The caller must send this line or the `RoleSessionName` parameter. If both are sent they must match exactly, including case, or AWS answers `ValidationError`.
			- `https://aws.amazon.com/session_duration` is a whole number of seconds from 900 to 43200. AWS uses whichever is lower, this line or the requested duration, so the line can shorten a sign-in and can never lengthen it. Because the request defaults to one hour, a value above 3600 changes nothing unless the caller also asks for a longer `DurationSeconds`.
		- The page gives Google and Amazon Cognito as examples of OIDC login services. It does not mention GitHub.
