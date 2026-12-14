tags:: [[Diataxis/Concept]]
logseq-entity:: [[Logseq/Entity/Concept]]
see-also:: [[fnox/Daemon]], [[FormalCo/Blog/26/01/Using Proxies to Hide Secrets from Claude Code]]

- # [[fnox]] credential proxy
	- ## Overview
		- `fnox proxy run -- <command>` starts a command with **placeholder** credentials and a local HTTPS proxy. When the command sends a request that matches a rule, fnox swaps the placeholder for the real value on the way out, so the command, such as [[Claude Code]], never holds the key.
		- Upstream describes it in [Credential proxy](https://fnox.jdx.dev/guide/proxy). The guide and source were read from a local clone of [jdx/fnox](https://github.com/jdx/fnox) at commit `e9a5d40` (2026-12-14, after v1.52.0). The proxy first shipped on 2026-07-29 in jdx/fnox#667.
		- It is the same idea as [[FormalCo/Blog/26/01/Using Proxies to Hide Secrets from Claude Code]], built into the tool that already resolves the secrets.
	- ## Context
		- `fnox exec` and the [[fnox/Daemon]] put the real value in the child's environment. An agent with a shell can print it with `env`, or run `fnox get`.
		- `fnox mcp` with `tools = ["exec"]` keeps values out of the model's transcript and redacts output, but the agent's shell can still reach them the same ways.
		- The proxy is the first fnox mode where the agent's process holds only a placeholder. With `--sandbox` it also can't read fnox's config, age keys or `~/.config/op`, or open a connection that skips the proxy.
	- ## Key Principles
		- One rule names one secret (or one [lease](https://fnox.jdx.dev/guide/leases)), one domain, and one header or query parameter, optionally narrowed to methods and path globs. Request bodies and paths are never rewritten.
		- `egress = "strict"` is the default and refuses hosts without a rule; `allow_domains` lets named hosts through without credentials. Private addresses, including cloud metadata endpoints, are refused unless `allow_private` lists them.
		- Responses that echo a real value come back with the placeholder instead.
		- Without `--sandbox`, any process running as you can ignore the proxy variables, read the fnox config or run `fnox get`. The upstream guide says so plainly.
	- ## Mechanism
		- At startup fnox resolves the secrets the rules name, starts a proxy on `127.0.0.1` with a temporary CA and a per-session password, and starts the command with placeholders, `HTTPS_PROXY` and the CA file in `SSL_CERT_FILE`, `NODE_EXTRA_CA_CERTS`, `REQUESTS_CA_BUNDLE` and `CURL_CA_BUNDLE`.
		- Resolution goes through the same secret session as `fnox exec`, so by this reading of the source a `sync` entry in `fnox.local.toml` serves the proxy too. A stale cache feeds a stale key to the proxy; see [[fnox/How-To/Refresh-the-Sync-Cache-After-a-Rotation]].
		- A rule may name a lease instead of a secret. fnox mints the short-lived token on first use, renews it before expiry and revokes it when the command exits, and neither the token nor its parent credential reaches the command.
		- The macOS sandbox uses `sandbox-exec`: network only to the proxy port, the fnox config and common credential directories hidden, writes allowed only in the working directory and temp. The Keychain stays reachable through its system service.
		- Every proxied or refused request goes to the audit log (`fnox audit --command proxy`) with method, domain, path and which secret was injected, never values.
		- ~~~toml
		  [secrets]
		  LANGSMITH_API_KEY = { provider = "langsmith", value = "…", env = false }
		  [proxy]
		  egress = "strict"
		  [[proxy.rules]]
		  secret = "LANGSMITH_API_KEY"
		  domain = "api.smith.langchain.com"
		  header = "x-api-key"
		  ~~~
	- ## Examples
		- `fnox proxy rules` prints the effective rules without resolving any secret.
		- `fnox proxy run --sandbox -- uv run pytest tests/integration` would give one test run a LangSmith key it can use only against LangSmith.
	- ## Misconceptions
		- It doesn't fit every credential. It substitutes into one header or query parameter, so AWS SigV4 request signing can't go through it, and `aws-sts` leases are refused in rules. Matched hosts must be HTTPS on port 443.
		- Not every client sees it. A client that ignores the proxy variables connects directly and sends the placeholder. A client with bundled trust roots fails the TLS handshake: a Rust program on reqwest's `rustls-tls` feature uses the bundled webpki roots and ignores `SSL_CERT_FILE`. Upstream tested curl, wget, Python, Node, Go and git on Linux, and lists macOS as untested.
		- It doesn't refresh a rotated secret. It resolves values when it starts, from the sync cache when one exists.
		- Wrapping a whole [[Claude Code]] session is not a small change under `--sandbox`: `api.anthropic.com` and every other host the session uses must be in a rule or `allow_domains`, `~/.claude` must be in `sandbox_allow_write`, and `gh` loses `~/.config/gh` unless GitHub gets a rule.
