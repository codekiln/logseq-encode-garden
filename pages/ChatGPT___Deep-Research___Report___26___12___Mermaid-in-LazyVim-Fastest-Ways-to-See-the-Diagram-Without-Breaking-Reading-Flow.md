logseq-entity:: [[Logseq/Entity/ChatGPT/Deep-Research/Report]]
cgpt-link:: https://chatgpt.com/c/6b259301-73ec-83e9-9d2c-dc676a9ff6b0
date-created:: [[2026-12-18 Fri]]
see-also:: [[LazyVim/Q/Does-LazyVim-Have-Any-Option-for-Displaying-Mermaid-Diagrams]], [[Mermaid/mmdc]]
- # Mermaid in LazyVim: Fastest Ways to See the Diagram Without Breaking Reading Flow
	- ## Bottom line
		- For your priorities, I would use **two layers, in this order**:
		- 1. **`ascii-mermaid.nvim` as the default opt-in reader path**. It is the best match for “cursor in Markdown → see the diagram immediately, stay in Neovim, work in tmux, work over SSH, avoid Chromium.” It renders Mermaid as terminal-native virtual lines directly below the fenced block, has a content cache, installs a small `mermaid-ascii` binary automatically for macOS/Linux on both x86-64 and ARM64, and as of November 17, 2026 its backend was actively maintained at release 1.6.2. Its main limitation is fidelity: flowcharts are increasingly capable, but sequence-diagram support still omits important Mermaid constructs such as notes, activation boxes, `alt`/`else`, loops, `par`, and related control structures.  [^1]
		- 2. **Keep LazyVim's existing `markdown-preview.nvim` on `<leader>cp` as the fidelity fallback**, rather than adding Peek or another browser preview immediately. You already pay effectively zero additional installation/configuration cost for it, LazyVim's Markdown extra explicitly wires `<leader>cp` to its preview toggle, and it gives you real Mermaid SVG in a browser with synchronized scrolling. Its weakness is age: upstream Mermaid upgrades have remained unmerged for years, with open work to move beyond the older bundled Mermaid generation.  [^2]
		- If graphical rendering **inside Neovim** matters enough to accept Puppeteer/Chromium and ImageMagick, then **Snacks.image is the image solution I would choose**, not `image.nvim` plus `diagram.nvim`. Snacks is already part of LazyVim, Ghostty 1.4 has a complete Kitty graphics implementation with optimized Unicode-placeholder rendering, and Snacks explicitly supports Ghostty, tmux passthrough, Mermaid via `mmdc`, SSH transmission, document-inline images, and cursor hover. The price is substantial: `mmdc` currently depends on Puppeteer, and Snacks' Mermaid path shells out to it. That makes the cold path materially heavier than ASCII and the browser-side pure-JavaScript solutions.  [^3]
		- My ranking for **your** priorities is therefore:
		- **1** `ascii-mermaid.nvim` + `mermaid-ascii`
			- Reading-flow fit: Excellent
			- Dependencies: Very light
			- tmux/Ghostty: Excellent
			- SSH: Excellent
			- Fidelity: Medium
		- **2** Existing `markdown-preview.nvim`
			- Reading-flow fit: Good
			- Dependencies: Already installed
			- tmux/Ghostty: N/A: browser
			- SSH: Fair
			- Fidelity: High, but old Mermaid
		- **3** `mdkite.nvim`
			- Reading-flow fit: Good
			- Dependencies: Light, browser only
			- tmux/Ghostty: N/A: browser
			- SSH: Good with tunnel
			- Fidelity: Very high/current
		- **4** Snacks.image + `mmdc`
			- Reading-flow fit: Excellent when warm
			- Dependencies: Heavy
			- tmux/Ghostty: Good, with caveats
			- SSH: Good, with caveats
			- Fidelity: High
		- **5** `diagram.nvim` + `image.nvim` + `mmdc`
			- Reading-flow fit: Excellent
			- Dependencies: Heavy + more plugins
			- tmux/Ghostty: Good but less directly documented for Ghostty
			- SSH: Fair/good
			- Fidelity: High
		- **6** `live-preview.nvim`
			- Reading-flow fit: Good
			- Dependencies: Light, browser only
			- tmux/Ghostty: N/A: browser
			- SSH: Fair
			- Fidelity: High
		- **7** `peek.nvim`
			- Reading-flow fit: Good
			- Dependencies: Deno + browser/webview
			- tmux/Ghostty: N/A: browser
			- SSH: Poor/fair
			- Fidelity: High but version unclear
		- **8** `mermaider.nvim`
			- Reading-flow fit: Good
			- Dependencies: Heavy
			- tmux/Ghostty: Undocumented Ghostty
			- SSH: Fair
			- Fidelity: High
		- **9** Markview / render-markdown alone
			- Reading-flow fit: Excellent
			- Dependencies: None extra
			- tmux/Ghostty: Excellent
			- SSH: Excellent
			- Fidelity: **Does not solve Mermaid rendering**
		- The ranking reflects your ordering of defaults, dependency count, SSH portability, and opt-in behavior rather than raw visual fidelity. The major trade-off is that the option with the best terminal ergonomics is not the option with the most complete Mermaid grammar.
	- ## Terminal-native rendering
		- ### `ascii-mermaid.nvim`: best match for the actual reading task
			- This is unusually well aligned with your use case. The plugin uses the Markdown Tree-sitter parser to find fenced `mermaid` blocks, sends their bodies to `mermaid-ascii`, and places the result below the fence using Neovim `virt_lines`. Your Markdown source stays untouched. The README explicitly positions this as working in any terminal, including tmux and SSH, because there is no graphics protocol involved. It hashes each block and does not respawn the backend when an unchanged diagram is already cached.  [^1]
			- A LazyVim spec optimized for **opt-in rather than always-on** would be:
			- ~~~lua
			  return {
			    {
			      "toboriak/ascii-mermaid.nvim",
			      ft = "markdown",
			      build = "./scripts/install_backend.sh",
			      opts = {
			        auto_attach = false,
			      },
			      keys = {
			        {
			          "<leader>cm",
			          "<cmd>AsciiMermaidAttach<cr>",
			          ft = "markdown",
			          desc = "Attach ASCII Mermaid",
			        },
			        {
			          "<leader>cM",
			          "<cmd>AsciiMermaidToggle<cr>",
			          ft = "markdown",
			          desc = "Toggle ASCII Mermaid",
			        },
			      },
			    },
			  }
			  ~~~
			- The documented default is `enabled = true`, `auto_attach = true`, a 400 ms edit debounce, and a backend invocation of `mermaid-ascii --ascii -f -`; `:AsciiMermaidToggle`, `:AsciiMermaidRender`, `:AsciiMermaidEnable`, `:AsciiMermaidDisable`, and `:AsciiMermaidAttach` are supplied by the plugin. Setting `auto_attach = false` keeps it out of ordinary Markdown reading until you explicitly attach it.  [^1]
			- There are **no additional system package-manager steps** required on either of your machines if you use the documented Lazy build hook. If Go is present, the installer builds `github.com/AlexanderGrooff/mermaid-ascii@latest`; otherwise it downloads a prebuilt binary for Linux or macOS, including `arm64`, into the plugin's private `bin/` directory. That is especially clean for chezmoi because the same Lazy spec works on Apple silicon and Arch.  [^1]
			- From a reading position, the minimum practical interaction is one mapping such as `<leader>cm` the first time you want rendering in the buffer. Once attached, diagrams appear directly underneath their source; unchanged blocks are cache hits. There is no pane switch, browser focus, tmux popup, image transfer, or cursor-position protocol round trip. The plugin's architecture therefore strongly favors both cold and warm latency, although I found **no primary-source benchmark of actual render latency on macOS ARM or Arch**, so I would not put a fabricated millisecond number on it.  [^1]
			- The backend is not abandoned. `mermaid-ascii` 1.6.2 was released November 17, 2026, with recent flowchart parser fixes.  [^5]
			- The fidelity caveat matters. The Neovim wrapper says it supports the diagram classes the backend supports, currently flowcharts and sequence diagrams. Its own README explicitly warns that layout quality and syntax coverage are bounded by `mermaid-ascii`.  [^1] For simple architecture `flowchart TD` diagrams this is a strong fit. For sequence diagrams, the backend's current feature documentation still leaves several commonly used Mermaid constructs unimplemented, so this should be viewed as a **fast reader**, not a complete Mermaid reference renderer.
		- ### Snacks.image: best true-graphics path, but dependency-heavy
			- Snacks' image module is not merely an image opener. Its current documentation includes document rendering for Markdown, inline placement, floating placement, cursor hover, remote transmission, terminal capability detection, conversion caching, and Mermaid conversion through `mmdc`. The module uses the Kitty Graphics Protocol; Ghostty is explicitly listed as supported. tmux is also explicitly handled: Snacks attempts to enable `allow-passthrough`, while noting that it can require manual configuration.  [^3]
			- The smallest LazyVim-native configuration is exactly the kind of declarative change you prefer:
			- ~~~lua
			  return {
			    {
			      "folke/snacks.nvim",
			      opts = {
			        image = {},
			      },
			    },
			  }
			  ~~~
			- That enables the image module while retaining Snacks' defaults. In document rendering, inline placement is the default when Unicode placeholders are available; floating placement is the fallback when inline is disabled or unsupported. `Snacks.image.hover()` is the documented cursor-oriented API for showing the image under the cursor in a float.  [^3]
			- If you want it opt-in rather than having Markdown diagrams constantly occupy screen real estate, I would favor hover/manual viewing over always-on inline rendering:
			- ~~~lua
			  return {
			    {
			      "folke/snacks.nvim",
			      opts = {
			        image = {
			          doc = {
			            inline = false,
			            float = false,
			          },
			        },
			      },
			      keys = {
			        {
			          "<leader>ci",
			          function()
			            Snacks.image.hover()
			          end,
			          ft = "markdown",
			          desc = "Diagram/Image under cursor",
			        },
			      },
			    },
			  }
			  ~~~
			- The renderer for Mermaid is `mmdc`; Snacks' conversion configuration passes the source to Mermaid CLI and asks it for a transparent rendered file with theme and scale arguments. Snacks also uses ImageMagick for image conversion outside already-usable PNG cases.  [^3]
			- On both machines, that means:
			- ~~~sh
			  npm install -g @mermaid-js/mermaid-cli
			  ~~~
			- and on macOS:
			- ~~~sh
			  brew install imagemagick
			  ~~~
			- while on Arch:
			- ~~~sh
			  sudo pacman -S imagemagick
			  ~~~
			- Mermaid CLI documents the npm installation and currently depends on Puppeteer; its package metadata lists Puppeteer 25.x. Homebrew's current ImageMagick formula supports Apple silicon, and Arch's current `imagemagick` package is in Extra.  [^8]
			- This is the central cost of Snacks for Mermaid: **the renderer itself brings browser automation into what is otherwise a terminal-native workflow**. Mermaid CLI documents Puppeteer and has specific guidance for reusing an already installed Chromium by suppressing Puppeteer's Chromium download and supplying a Puppeteer config.  [^9] That is precisely the dependency class you said you would rather avoid.
			- #### Does it really work through tmux in Ghostty?
				- **Documented compatibility: yes. Exact-combination proof: strong, but not absolute.** Snacks documents Ghostty and tmux; Ghostty 1.4.0's October 27, 2026 release notes say its Kitty graphics implementation is now complete and specifically discuss faster graphics transfers and Unicode-placeholder rendering.  [^3]
				- There is also more useful empirical evidence than a simple support matrix. A Snacks image issue investigating tmux rendering reported a clean Ghostty 1.3 development build rendering Unicode-placeholder images correctly inside tmux, while the problematic case was WezTerm's fallback behavior.  [^11] Ghostty itself had a Kitty Unicode-placeholder width bug with tmux in the 1.3 era, but the issue was fixed on development builds before the 1.4 line.  [^12]
				- That is enough for me to call **Ghostty 1.4 + tmux + Snacks a reasonable supported configuration**, but not enough to claim I reproduced your exact Ghostty 1.4.0 / tmux 3.8a / Snacks `c3c86b1` tuple. I did not find a primary-source test matrix for those exact pins.
				- There are historical rough edges. A Snacks issue from a macOS Ghostty + tmux setup documented terminal-response escape sequences leaking into the buffer when image handling and tmux passthrough interacted badly.  [^13] Another SSH/tmux report documented incorrect remote tmux/passthrough detection and terminal artifacts.  [^14] These do not prove the bugs persist in your December 2026 versions, but they are reasons I would keep image rendering opt-in.
				- Scrolling/redraw behavior is materially better with Ghostty's Unicode-placeholder support than with older cursor-position fallback schemes. A Snacks issue about persistent overlapping images under tmux specifically contrasted problematic WezTerm behavior with Ghostty, where images were cleared/replaced correctly.  [^15] Still, Snacks has had open reports involving images failing to redraw after buffer re-entry, so “no redraw bugs” would be too strong a claim.  [^16]
				- For SSH, Snacks explicitly says remote operation is supported by sending image data rather than assuming the image file exists on the local terminal host.  [^3] That is conceptually much better than browser preview over SSH. The caution is that SSH **plus tmux on one or both ends** has produced environment-detection bugs in practice.  [^14]
				- Cold rendering is the other weakness. An uncached Mermaid block requires starting `mmdc`, starting or connecting Puppeteer/Chromium, producing output, possibly converting it, and transferring it through the terminal protocol. Snacks caches converted images under its Neovim cache directory, so repeated views can avoid much of that work.  [^3] The Snacks project itself has received requests for a non-Chromium Mermaid renderer specifically because `mmdc` is slow/heavy; that request was not adopted as the default path.  [^18] I found no controlled primary-source benchmark for your exact hardware, so latency comparisons here are architectural rather than measured.
	- ## Browser and webview previews
		- ### Existing `markdown-preview.nvim`: lowest-friction high-fidelity fallback
			- LazyVim's current Markdown extra installs `iamcco/markdown-preview.nvim`, arranges its build/install step, and binds `<leader>cp` to the preview toggle.  [^2] That matters: most alternatives lose points before rendering anything because you have to install, configure, and remember another command.
			- The plugin renders Markdown in a normal browser, supports Mermaid, updates asynchronously, and synchronizes browser scrolling with Neovim. Its frontend loads a bundled `mermaid.min.js` rather than using whatever Mermaid version your system happens to have.  [^20]
			- For your pinned install, you reported that bundled Mermaid is 10.2.3. Upstream evidence is consistent with the important conclusion: **the Mermaid dependency is stale**. A March 2024 PR to move to Mermaid 10.9 remained unmerged, later PRs attempted newer 11.x versions, and a 2025 issue explicitly asked for Mermaid 11+ because upstream had effectively stopped updating the embedded version.  [^21]
			- Setup: **none beyond what you already have**.
			- Keystrokes: **`<leader>cp`** to start/toggle. That is hard to beat for a real Mermaid render.
			- What appears: the whole Markdown document in a browser, with Mermaid rendered inline. Scroll synchronization reduces the manual searching you would otherwise need.  [^20] I did not find a documented command that means “open preview and jump specifically to the Mermaid fence currently under the cursor”; the mechanism is document scroll synchronization, not a block-specific Mermaid jump.
			- tmux and Ghostty are irrelevant to the graphics path because rendering occurs in the browser. That is both a strength and a workflow cost: it avoids terminal graphics bugs but necessarily changes focus/window context unless your window manager layout makes the browser permanently visible.
			- SSH is less elegant. A browser preview server created on a remote host is not intrinsically visible on your local machine without forwarding or remote browser plumbing. I did not find current first-party SSH-specific ergonomics in this plugin comparable to mdkite's documented tunneling path.
			- Cold start involves the preview server plus browser launch; warm behavior is better once the browser is already running and static assets are cached. I found no maintained benchmark.
			- **Verdict:** keep it. Its age is a reason not to make it your only renderer, but not a reason to replace a zero-cost `<leader>cp` fallback.
		- ### `mdkite.nvim`: the browser preview I would install if replacing the old one
			- `mdkite.nvim` is the strongest current browser alternative I found. It is pure Lua on the Neovim/server side, depends on `kitehost.nvim`, needs no Node or npm, renders full Markdown, and renders Mermaid inline as interactive SVG with fullscreen expansion, zoom, pan, fit controls, and SVG export. Updates use Server-Sent Events, browser state is updated with DOM diffing, and cursor-to-browser line-level scroll synchronization is documented.  [^23]
			- Its default Lazy spec is:
			- ~~~lua
			  return {
			    {
			      "selimacerbas/mdkite.nvim",
			      dependencies = { "selimacerbas/kitehost.nvim" },
			      config = function()
			        require("mdkite").setup({
			          instance_mode = "takeover",
			          port = 0,
			          open_browser = true,
			          default_theme = "dark",
			          debounce_ms = 300,
			        })
			      end,
			      keys = {
			        {
			          "<leader>cp",
			          "<cmd>MdKite toggle<cr>",
			          ft = "markdown",
			          desc = "Markdown Preview",
			        },
			      },
			    },
			  }
			  ~~~
			- There are no extra OS packages on macOS or Arch beyond a browser. The documented commands are `:MdKite`, `:MdKite start`, `stop`, `refresh`, and `toggle`; the plugin intentionally defines no keymaps itself.  [^23]
			- The current browser asset loads **Mermaid 12.4.1**, making this dramatically more current than your existing preview's bundled Mermaid.  [^24] It was also active through 2026; the project has undergone a 2.x rename/rewrite rather than merely sitting on an old embedded frontend.  [^23]
			- The dependency story is unusually good but has one subtle qualification: its browser-side Markdown/Mermaid/KaTeX/highlight libraries are loaded from CDNs and then cached by the browser. The README therefore describes the plugin as having zero external executable dependencies, not as being fully offline/self-contained.  [^23] If you need a fresh machine to preview in an isolated network, that distinction matters.
			- SSH is better documented than with most peers. It can remain bound to loopback and be reached with:
			- ~~~sh
			  ssh -L 8421:localhost:8421 host
			  ~~~
			- or can bind externally with a tokenized URL, though the project warns that the latter uses plain HTTP and has corresponding security implications.  [^26]
			- The first invocation opens the browser; later updates reuse the same tab.  [^23] That gives it a good warm interaction path, though again I found no reliable cross-platform cold-start benchmark.
			- A particularly interesting optional path is its Rust `mermaid-rs-renderer`, which the project describes as roughly 400× faster than browser Mermaid rendering.  [^23] I would **not** choose that initially for you: it adds another renderer and build tool, and the browser's own Mermaid render is already fast enough for a fallback layer. The claimed multiplier is also the project's benchmark/claim, not a benchmark I independently reproduced.
			- **Verdict:** if the old `markdown-preview.nvim` starts rejecting newer Mermaid syntax from Quartz/Obsidian documents, this is the browser replacement I would choose.
		- ### `live-preview.nvim`: credible, lighter than Peek
			- `live-preview.nvim` uses a Neovim-side server rather than Node/Python, previews Markdown/HTML/AsciiDoc/SVG in a normal browser, and supports Mermaid plus live synchronization. Its project remained active enough to have open feature work in December 2026.  [^27]
			- A representative Lazy spec is:
			- ~~~lua
			  return {
			    {
			      "brianhuster/live-preview.nvim",
			      dependencies = {
			        "folke/snacks.nvim",
			      },
			      keys = {
			        {
			          "<leader>cp",
			          "<cmd>LivePreview start<cr>",
			          ft = "markdown",
			          desc = "Markdown Preview",
			        },
			      },
			    },
			  }
			  ~~~
			- `:LivePreview start` is the documented start command.  [^28] You need a modern browser but not `mmdc`, Puppeteer, or ImageMagick.
			- There have been Mermaid regressions in the project's history, including a 2025 report where Mermaid stopped rendering after another frontend change; the issue trail indicates this class of problem has occurred even though the plugin is substantially more current than iamcco's preview.  [^28] I could not verify the exact Mermaid library version in the current plugin from a primary source, which prevents me from preferring it over mdkite for a Mermaid-centric replacement.
			- **Verdict:** solid option, but mdkite is better documented for your exact concerns—Mermaid currency, SSH, interactive diagrams, and line-level cursor sync.
		- ### `peek.nvim`: appealing UI, wrong dependency/maintenance trade-off
			- Peek provides live Markdown updates, synchronized scrolling, GitHub-style presentation, math, and Mermaid. It requires Deno and defaults toward a webview/browser style workflow. Its installation builds frontend assets with a Deno task.  [^29]
			- ~~~lua
			  return {
			    {
			      "toppair/peek.nvim",
			      event = "VeryLazy",
			      build = "deno task --quiet build:fast",
			      config = function()
			        require("peek").setup()
			        vim.api.nvim_create_user_command("PeekOpen", require("peek").open, {})
			        vim.api.nvim_create_user_command("PeekClose", require("peek").close, {})
			      end,
			      keys = {
			        {
			          "<leader>cp",
			          "<cmd>PeekOpen<cr>",
			          ft = "markdown",
			          desc = "Markdown Preview",
			        },
			      },
			    },
			  }
			  ~~~
			- On macOS, Deno is available as:
			- ~~~sh
			  brew install deno
			  ~~~
			- Homebrew currently packages Deno directly.  [^30] On Arch, install the distribution's `deno` package.
			- The maintenance signals are not attractive relative to alternatives. The repository had only 39 commits at the time of the current crawl, a September 28, 2026 open issue reported preview opening trouble under another installation method, and an earlier issue explicitly pointed users toward a maintained alternative. Mermaid-specific open issues include Windows rendering failures and inability to render newer constructs such as `block-beta`; users were asking how to update the embedded Mermaid version.  [^31]
			- I could not verify an exact current Mermaid version from a primary source. Given that uncertainty, the extra Deno runtime, and the availability of pure-Lua current alternatives, Peek does not improve your setup enough to justify itself.
		- ### Markview and render-markdown: useful previews, not Mermaid renderers
			- `markview.nvim` is actively maintained—its changelog includes 29.0.0 dated October 8, 2026—and provides rich in-Neovim Markdown/HTML/LaTeX/Typst/AsciiDoc rendering, hybrid editing, split views, and Unicode-based presentation.  [^32]
			- However, I found **no current documented Mermaid diagram renderer** in its README or integration documentation. Its Markdown code-block rendering is presentation of the block, not execution of Mermaid into a graph.  [^33] That makes it analogous to your existing `render-markdown.nvim` for this question: useful for making prose/code attractive, but not the missing diagram renderer.
			- Adding Markview would therefore add overlap without solving the requirement that prompted the research.
	- ## Image plugins and custom graphical paths
		- ### `diagram.nvim` + `image.nvim`: excellent manual-hover UX, but redundant in your stack
			- `diagram.nvim` is perhaps the closest direct competitor to Snacks for your intended interaction. It extracts Mermaid from Markdown, invokes `mmdc`, uses `image.nvim` to display the result, caches render results, and exposes `show_diagram_hover()`. Its README specifically documents a manual-only configuration where automatic rendering is disabled and a single key while the cursor is anywhere inside a Mermaid block opens the rendered diagram in a dedicated Neovim tab; `q` or Escape closes it.  [^34]
			- A literal Lazy spec is:
			- ~~~lua
			  return {
			    {
			      "3rd/diagram.nvim",
			      dependencies = {
			        { "3rd/image.nvim", opts = {} },
			      },
			      opts = {
			        events = {
			          render_buffer = {},
			          clear_buffer = { "BufLeave" },
			        },
			        renderer_options = {
			          mermaid = {
			            theme = "dark",
			            scale = 2,
			          },
			        },
			      },
			      keys = {
			        {
			          "<leader>cd",
			          function()
			            require("diagram").show_diagram_hover()
			          end,
			          mode = "n",
			          ft = { "markdown" },
			          desc = "Show Mermaid diagram",
			        },
			      },
			    },
			  }
			  ~~~
			- Mermaid requires `mmdc`, so the same npm/Puppeteer installation applies; `image.nvim`'s normal Kitty path also expects ImageMagick.  [^34] Thus the OS setup is again:
			- ~~~sh
			  npm install -g @mermaid-js/mermaid-cli
			  
			  # macOS
			  brew install imagemagick
			  
			  # Arch
			  sudo pacman -S imagemagick
			  ~~~
			- `image.nvim` has done substantial tmux work. Its README says Kitty Graphics through tmux now works well, and its 2025–2026 changelog includes image clipping while scrolling, render-at-cursor/popup support, clearing/rerendering on suspend/resume, a fix for images appearing across tmux session switches, an SSH pixel-dimension fallback, and a fix for consecutive images drawing on top of each other.  [^36] Those fixes are useful evidence both of capability and of the failure modes image-in-terminal plugins have to manage.
			- The weakness for your exact setup is that `image.nvim` primarily documents **Kitty + tmux**, not Ghostty + tmux. Ghostty implements the same graphics protocol, so compatibility is a reasonable inference, but I found less direct primary evidence for this exact combination than I found for Snacks. Ghostty 1.4's complete Kitty protocol implementation strengthens the inference.  [^37]
			- Because Snacks is already in your LazyVim stack and already has a Mermaid converter plus Ghostty-specific detection, I would not add two plugins to obtain an interaction Snacks can nearly provide by itself.
		- ### `mermaider.nvim`: specialized, but strictly more moving parts than Snacks
			- `mermaider.nvim` renders `.mmd` files and Markdown Mermaid fences using Mermaid CLI, caches output by content hash, and displays PNGs with `image.nvim`. It provides `:MermaidToggle`, a default `<leader>mt`, block-specific render commands, inline mode, and split mode.  [^38]
			- ~~~lua
			  return {
			    {
			      "lancekrogers/mermaider.nvim",
			      dependencies = { "3rd/image.nvim" },
			      ft = { "mmd", "mermaid", "markdown" },
			      opts = {},
			    },
			  }
			  ~~~
			- Its documented prerequisites are Node/npx, Mermaid CLI, ImageMagick, and a functional `image.nvim` graphics backend. The README explicitly names Kitty and WezTerm, not Ghostty.  [^38]
			- That means it has no meaningful dependency advantage over Snacks, adds another image stack, and has weaker direct evidence for your terminal. I would not select it.
		- ### Plain `image.nvim` Markdown integration
			- `image.nvim` itself can integrate with Markdown images and has added cursor-only popup rendering, but it does not turn Mermaid source into an image by itself; something still has to run a Mermaid renderer.  [^40] Once `diagram.nvim`, `mermaider.nvim`, or your own glue is added to supply that renderer, you are back to the dependency comparisons above.
		- ### Render current block to PNG and show in a tmux popup
			- This is technically straightforward but loses badly on your “defaults before customization” criterion. You would need custom code to:
			- 1. find the enclosing Mermaid fence,
			- 2. write it to a temporary `.mmd`,
			- 3. call `mmdc`,
			- 4. choose an image viewer,
			- 5. open a tmux popup or Ghostty surface,
			- 6. clean the temporary files and deal with focus/resizing.
			- It still pays the same Puppeteer/Chromium cost as Snacks and `diagram.nvim`, while duplicating extraction, caching, error handling, and terminal-image logic those plugins already implement. Mermaid CLI itself supports direct PNG/SVG/PDF generation and basic fenced-Markdown conversion, so the renderer piece is easy; the Neovim/tmux UX is the custom work.  [^8]
			- I therefore rank this below the packaged image solutions.
		- ### Ghostty split
			- A Ghostty split is similarly unattractive for this particular goal. It would move you out of the Neovim/tmux pane abstraction you deliberately use, requires terminal-specific orchestration, and still needs either a browser or image viewer in the new surface. It trades one keystroke path for a custom Ghostty IPC workflow and becomes harder to share with a generic remote SSH host.
		- ### Obsidian URI
			- Opening the Markdown in Obsidian gives you a mature Mermaid renderer and exact document context, but it is a local-GUI escape hatch rather than a LazyVim reading enhancement. On your local Macs/Linux desktops it can be useful as a “full-document rendered truth” fallback; over ordinary SSH there is no comparable local-file assumption unless the same vault is independently synchronized to the client.
			- It also gives you no dependency win versus your already-installed browser preview: both are external-GUI context switches, and `<leader>cp` already gives you a one-command path from LazyVim. I would not add an Obsidian URI keymap solely for diagrams.
	- ## Mermaid-to-text alternatives
		- ### `mermaid-ascii`: mature enough to be useful, not a full Mermaid implementation
			- `mermaid-ascii` is the standout here because there is now a Neovim wrapper designed for fenced blocks. The backend is a Go program, publishes binaries for the platforms you care about, and its November 2026 release activity shows it is not merely an old experiment.  [^1]
			- Its advantages over image rendering are fundamental:
			- no terminal graphics protocol;
			- no ImageMagick;
			- no Puppeteer/Chromium;
			- no browser;
			- no tmux passthrough;
			- no SSH graphics forwarding;
			- text naturally scrolls and redraws with the Neovim window;
			- unchanged blocks can be served from the plugin cache.  [^1]
			- This is why it wins your ranking despite lower fidelity.
		- ### `beautiful-mermaid`: attractive engine, no equally clean LazyVim path
			- `beautiful-mermaid` is another interesting renderer because it is DOM-free TypeScript and can produce SVG as well as ASCII/Unicode output. The project supports several diagram families, including flowcharts and sequence diagrams, and advertises fast synchronous rendering. It remained under development in 2026.  [^42]
			- The problem is integration. I did not find a comparably mature LazyVim plugin that gives you the specific “fence under cursor → terminal text in float/virt-lines” path with no Node/Bun glue. Using it directly would mean adding a JS runtime and writing extraction/display code. That is the opposite of your preference for plugin defaults and declarative configuration.
			- It may become the more capable terminal-text engine eventually, but today `ascii-mermaid.nvim` is the better product-level choice.
		- ### Why a float is not necessarily better than virtual lines
			- For your reading workflow, an ASCII float sounds appealing because it hides the graph after dismissal, but it introduces custom integration unless the plugin already owns that UX. `ascii-mermaid.nvim`'s virtual lines are native Neovim text and therefore inherit scrolling, clipping, pane switching, tmux, and SSH behavior without special graphics handling.  [^1]
			- I would start with its built-in overlay semantics rather than writing a float wrapper. If you find the overlay too noisy, keeping `auto_attach = false` gets most of the “hover only when wanted” property without adding imperative code.
	- ## Recommended configuration
		- I would deploy this as a **two-tier reader** and change nothing else initially.
		- First, add terminal-native ASCII as an explicit opt-in:
		- ~~~lua
		  -- lua/plugins/mermaid.lua
		  return {
		    {
		      "toboriak/ascii-mermaid.nvim",
		      ft = "markdown",
		      build = "./scripts/install_backend.sh",
		      opts = {
		        auto_attach = false,
		      },
		      keys = {
		        {
		          "<leader>cm",
		          "<cmd>AsciiMermaidAttach<cr>",
		          ft = "markdown",
		          desc = "Mermaid: terminal preview",
		        },
		        {
		          "<leader>cM",
		          "<cmd>AsciiMermaidToggle<cr>",
		          ft = "markdown",
		          desc = "Mermaid: toggle terminal preview",
		        },
		      },
		    },
		  }
		  ~~~
		- That configuration has no platform conditional and lets the plugin install the correct backend binary for macOS ARM64 or Linux automatically.  [^1]
		- Then retain LazyVim's existing:
		- ~~~text
		  <leader>cp
		  ~~~
		- for the browser-fidelity path. LazyVim already defines that toggle through its Markdown extra.  [^2]
		- The resulting reading workflow is:
		- **Simple flowchart or sequence diagram:** cursor anywhere in the Markdown file → `<leader>cm` once for that buffer → read the terminal rendering inline. No external focus change, and subsequent unchanged diagrams are cached.  [^1]
		- **ASCII renderer rejects syntax or layout is ambiguous:** `<leader>cp` → browser preview with the real Mermaid engine.  [^2]
		- If your documents begin using Mermaid syntax newer than the bundled version in `markdown-preview.nvim`, replace only that second layer with `mdkite.nvim`, mapped to the same `<leader>cp`. Its current frontend uses Mermaid 12.4.1 and retains a browser-only, no-Node server architecture.  [^24]
		- I would **not install `mmdc` or ImageMagick yet**. The terminal-text + existing-browser combination covers both the “fastest glance” and “full-fidelity truth” cases while adding only one small backend executable. `mmdc`'s Puppeteer dependency is a disproportionate cost if graphical inline rendering is merely a third way of seeing a diagram you can already see through the browser.  [^8]
		- If, after using that setup, you decide that a real graphical diagram **inside the current Neovim/tmux reading surface** is materially better than ASCII, then enable Snacks.image as the third layer rather than installing `diagram.nvim`/`image.nvim`. It is already part of your ecosystem, documents Ghostty directly, handles Unicode placeholders and SSH, and already has the Mermaid conversion hook.  [^3]
	- ## What I could and could not verify
		- I could verify from primary sources that Ghostty 1.4.0 implements the Kitty graphics protocol comprehensively, that Snacks explicitly supports Ghostty and tmux passthrough, that its Mermaid renderer shells out to `mmdc`, and that Mermaid CLI currently depends on Puppeteer. I also found real issue evidence of Ghostty+tmux Unicode-placeholder rendering working in a Snacks investigation, plus historical Ghostty/tmux and SSH/tmux failure reports.  [^37]
		- I **did not find an upstream automated test or maintainer statement covering your exact pinned quartet** of Ghostty 1.4.0, tmux 3.8a, Neovim 0.13.0, and Snacks commit `c3c86b1`. Accordingly, “supported and strongly evidenced” is justified; “personally tested and artifact-free on exactly those versions” is not.
		- I could verify that `image.nvim` has specific fixes for scroll clipping, tmux-session image leakage, overlapping consecutive images, terminal-size-query failure, and SSH pixel-dimension fallback.  [^47] I could **not** find equivalent explicit Ghostty-specific support language in `image.nvim`; its README's strongest direct terminal claim is Kitty + tmux.  [^36]
		- I could verify that LazyVim currently supplies the existing `<leader>cp` `markdown-preview.nvim` integration and that upstream Mermaid-version upgrade work has been stale/unmerged.  [^2] I did **not independently extract a version string of 10.2.3 from the minified frontend bundle**; that exact version is part of your pinned-install description. The repository evidence supports the broader conclusion that the embedded Mermaid is several generations behind current Mermaid.
		- I could verify `mdkite.nvim`'s current source reference to Mermaid 12.4.1, its SSH-tunnel instructions, and its zero-Node server architecture.  [^24] I could not verify how reliably its CDN-loaded frontend works on a machine that has never cached the assets and is subsequently fully offline.
		- I could verify current `mermaid-ascii` release activity and the Neovim wrapper's cache/install/SSH design.  [^1] I could **not establish a universal percentage of Mermaid files that it will render correctly today**; older corpus experiments are already stale because the backend gained significant syntax support afterward. Its documented unsupported sequence constructs remain the more useful limitation.
		- Finally, I found no trustworthy primary-source benchmark comparing **cold and cached end-to-end latency** across `mermaid-ascii`, `mmdc`, Snacks, browser Mermaid, Peek, and mdkite on Apple silicon or Arch. Any exact timing numbers would therefore be invented. The defensible ordering is architectural: a cached in-process/virtual-text result has the fewest moving parts; a small native CLI spawn is next; an already-open browser running Mermaid is generally a warmer path; and a fresh `mmdc` invocation that launches Puppeteer/Chromium has the heaviest cold path. The cache behavior of `ascii-mermaid.nvim`, Snacks, `diagram.nvim`, and `mermaider.nvim` is documented, but the elapsed-time consequences are machine-dependent.  [^1]
	- ## Footnotes
	- ## Footnotes
		- [^1]: https://github.com/toboriak/ascii-mermaid.nvim
		- [^2]: https://github.com/LazyVim/LazyVim/blob/main/lua/lazyvim/plugins/extras/lang/markdown.lua
		- [^3]: https://github.com/folke/snacks.nvim/blob/main/docs/image.md
		- [^5]: https://github.com/AlexanderGrooff/mermaid-ascii/releases
		- [^8]: https://github.com/mermaid-js/mermaid-cli/blob/master/README.md?plain=1
		- [^9]: https://github.com/mermaid-js/mermaid-cli/blob/master/docs/already-installed-chromium.md
		- [^11]: https://github.com/folke/snacks.nvim/issues/2165
		- [^12]: https://github.com/ghostty-org/ghostty/issues/13056
		- [^13]: https://github.com/folke/snacks.nvim/issues/2766
		- [^14]: https://github.com/folke/snacks.nvim/issues/1156
		- [^15]: https://github.com/folke/snacks.nvim/issues/2196
		- [^16]: https://github.com/folke/snacks.nvim/issues/2634
		- [^18]: https://github.com/folke/snacks.nvim/issues/2816
		- [^20]: https://github.com/iamcco/markdown-preview.nvim/blob/master/README.md?plain=1
		- [^21]: https://github.com/iamcco/markdown-preview.nvim/pull/655
		- [^23]: https://github.com/selimacerbas/mdkite.nvim/blob/main/README.md
		- [^24]: https://github.com/selimacerbas/mdkite.nvim/blob/main/assets/index.html
		- [^26]: https://github.com/selimacerbas/mdkite.nvim
		- [^27]: https://github.com/brianhuster/live-preview.nvim
		- [^28]: https://github.com/brianhuster/live-preview.nvim/issues/312
		- [^29]: https://github.com/toppair/peek.nvim
		- [^30]: https://formulae.brew.sh/formula/deno
		- [^31]: https://github.com/toppair/peek.nvim/issues
		- [^32]: https://github.com/OXY2DEV/markview.nvim/blob/main/CHANGELOG.md
		- [^33]: https://github.com/OXY2DEV/markview.nvim
		- [^34]: https://github.com/3rd/diagram.nvim
		- [^36]: https://github.com/3rd/image.nvim
		- [^37]: https://ghostty.org/docs/install/release-notes/1-4-0?pubDate=20261102
		- [^38]: https://github.com/lancekrogers/mermaider.nvim/blob/main/README.md
		- [^40]: https://github.com/3rd/image.nvim/blob/master/CHANGELOG.md
		- [^42]: https://github.com/lukilabs/beautiful-mermaid/blob/main/README.md
		- [^47]: https://github.com/3rd/image.nvim/releases
