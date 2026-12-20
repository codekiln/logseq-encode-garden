logseq-entity:: [[Logseq/Entity/Software/Project]]
date-created:: [[2017]]

- # [Cloudflare Workers](https://developers.cloudflare.com/workers/)
	- Serverless platform that runs JavaScript, TypeScript, Python and [[WebAssembly]] in V8 isolates on Cloudflare's edge network, close to the user.
	- The runtime is `workerd`, and projects are developed and deployed with the `wrangler` CLI.
	- A Worker reaches other Cloudflare services through bindings, among them [[Cloudflare/D1]] for SQL, [[Cloudflare/R2]] for object storage, KV, Durable Objects and Workers AI.
	- [[ChatGPT/Sites]] hosts each site as a Worker that OpenAI manages.
	- Questions
		- [[Cloudflare/Workers/Q/How-is-OpenAI-known-to-use-Cloudflare-Workers]]
