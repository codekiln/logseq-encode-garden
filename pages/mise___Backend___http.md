tags:: [[mise/Backend]]

- # [http](https://mise.jdx.dev/dev-tools/backends/http.html) backend for mise
	- Installs a [[mise/Tool]] from a plain URL template, such as `"http:fake" = { version = "1.0.0", url = "https://example.com/fake-{{ version }}.tar.gz" }`, with no registry or plugin in between.
	- Its checksum comes from the tool's `checksum` option or from [[mise/Lockfile]], so the lockfile is the only check on a download for a tool that sets neither.
