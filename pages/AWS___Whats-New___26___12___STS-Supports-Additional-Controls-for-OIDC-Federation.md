logseq-entity:: [[Logseq/Entity/Article]]
created-by:: [[AWS]]
date-created:: [[2026/12/08]]
via:: [[2026-12-10 Thu]]
see-also:: [[AWS/STS/Explanation/Why-Care-About-the-New-OIDC-Federation-Controls]], [[AWS/STS/API/AssumeRoleWithWebIdentity]]

- # [AWS Security Token Service (AWS STS) now supports additional controls for OpenID Connect (OIDC) federation via the AssumeRoleWithWebIdentity API](https://aws.amazon.com/about-aws/whats-new/2026/12/sts-oidc-federation-controls/)
	- ## Summary
		- A login service that AWS already trusts, such as a company's own identity system, can now write three extra lines into the signed sign-in token it hands out. One line lists the AWS roles the holder may use, one names the sign-in, and one caps how long the sign-in lasts. AWS checks those lines when someone trades the token for temporary AWS keys.
		- The lines are optional. Setups that don't use them keep working unchanged.
		- Available in all commercial AWS Regions, GovCloud (US), the China Regions and the European Sovereign Cloud (Germany).
	- ## Notes
		- The three token lines are named `https://aws.amazon.com/roles`, `https://aws.amazon.com/role_session_name` and `https://aws.amazon.com/session_duration`. The details of each are on [[AWS/STS/API/AssumeRoleWithWebIdentity]].
		- A role can insist that the login service named it, through the new condition key `sts:RoleAuthorizedByIdp`. The IAM guide's example trust policy allows `sts:AssumeRoleWithWebIdentity` for one OIDC provider, matches the token's audience, and requires `sts:RoleAuthorizedByIdp` to be `true`.
		- The announcement names no particular login service. The API reference mentions Google and Amazon Cognito as examples of OIDC login services. Neither page says whether GitHub Actions puts these lines in its tokens.
		- Carl Cyr shared the announcement in #tech-aws on 2026-12-09.
		- Plain explanation: [[AWS/STS/Explanation/Why-Care-About-the-New-OIDC-Federation-Controls]].
	- ## Links
		- [AssumeRoleWithWebIdentity - AWS Security Token Service API reference](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoleWithWebIdentity.html), imported as [[AWS/STS/API/AssumeRoleWithWebIdentity]].
		- [Available keys for AWS STS - IAM User Guide](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#condition-keys-sts), where `sts:RoleAuthorizedByIdp` is listed.
