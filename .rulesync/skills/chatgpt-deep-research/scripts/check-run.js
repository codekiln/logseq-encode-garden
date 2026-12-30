// Check whether a ChatGPT Deep Research run searched the web with the full model,
// and, off a conversation page, whether a new run may start.
//
// Run it with the Chrome tools' javascript_tool, in a chatgpt.com tab:
// - On a conversation page (https://chatgpt.com/c/<id>), it checks that conversation's run.
// - On any other chatgpt.com page, it checks the account's Deep Research runs of the last
//   60 days and says whether to start a run, wait for the allowance to reset, or start
//   one probe run.
//
// It prints one JSON line. "verdict" judges one run and is one of:
// - "full": the full model ran and searched; the report may be filed.
// - "lightweight": ChatGPT ran the lightweight model, usually because the
//   full Deep Research allowance is used up. Never file its report as research.
// - "no-search": the run ended with no search results. Never file it.
// - "running": the run has not finished.
// - "none": no Deep Research run was found.
//
// Off a conversation page it also prints "next_step":
// - "run": the latest run was full, or no run was found; start the run.
// - "wait": the allowance is used up and its reset is still ahead. Start no run.
//   "wait_until" says when a run may be tried.
// - "probe": the expected reset has passed and no run has tested it. Start ONE run,
//   then check that conversation; its verdict says whether the allowance is back.
//   A run still in progress counts as that probe, so a second session waits for it.
// and the dates it worked from: "lightweight_since" (the first lightweight run after
// the last full one), "allowance_first_use" (the earliest full run within 30 days before
// it), "expected_reset_at" (30 days after that first use, per OpenAI's help page for a
// fixed monthly allowance) and "probes" (lightweight runs started after that reset).
// After a probe comes back lightweight, the next one waits PROBE_RETRY_DAYS.
//
// It only reads: it fetches the signed-in session token and the conversation JSON.
// Paste the whole file into javascript_tool; it relies on the tool's top-level await.
await (async () => {
  const LIGHTWEIGHT = /mini/i;
  const DAY = 86400;
  const RESET_DAYS = 30;
  const PROBE_RETRY_DAYS = 7;
  const LOOKBACK_DAYS = 60;
  const iso = (t) => (t ? new Date(t * 1000).toISOString() : null);
  const token = (await fetch("/api/auth/session").then((r) => r.json())).accessToken;
  const get = (path) =>
    fetch(path, { headers: { Authorization: "Bearer " + token } }).then((r) => r.json());

  const runsIn = async (id) => {
    const c = await get("/backend-api/conversation/" + id);
    return Object.values(c.mapping || {})
      .map((n) => n.message)
      .filter(
        (m) =>
          m &&
          m.author.role === "tool" &&
          m.metadata?.chatgpt_sdk?.attribution_id === "connector_openai_deep_research",
      )
      .sort((a, b) => (a.create_time || 0) - (b.create_time || 0))
      .map((m) => {
        let w = {};
        try {
          w = JSON.parse(m.metadata.chatgpt_sdk.widget_state || "{}");
        } catch (e) {}
        const md = w.report_message?.metadata || {};
        const model = md.resolved_model_slug || null;
        const searches = (md.search_result_groups || []).length;
        const references = (md.content_references || []).length;
        let verdict;
        if (w.status !== "completed") verdict = "running";
        else if (model && LIGHTWEIGHT.test(model)) verdict = "lightweight";
        else if (searches === 0 && references === 0) verdict = "no-search";
        else verdict = "full";
        return {
          conversation: "https://chatgpt.com/c/" + id,
          status: w.status || null,
          model,
          search_result_groups: searches,
          content_references: references,
          research_started_at: w.research_started_at || null,
          started: m.create_time || 0,
          verdict,
        };
      });
  };
  const publicRun = ({ started, ...run }) => ({ ...run, started_at: iso(started) });

  const here = location.pathname.match(/^\/c\/([0-9a-f-]{36})/);
  if (here) {
    const runs = await runsIn(here[1]);
    return JSON.stringify(runs.length ? publicRun(runs[runs.length - 1]) : { verdict: "none" });
  }

  // Every completed run of the last LOOKBACK_DAYS, oldest first. Conversations kept in a
  // ChatGPT project are not in this list, so start Deep Research runs outside projects.
  const now = Date.now() / 1000;
  const since = now - LOOKBACK_DAYS * DAY;
  const seconds = (t) => Date.parse(t) / 1000 || Number(t) || now;
  const ids = [];
  for (let offset = 0; offset < 1000; offset += 100) {
    const list = await get(`/backend-api/conversations?offset=${offset}&limit=100&order=updated`);
    const items = list.items || [];
    ids.push(...items.filter((i) => seconds(i.update_time) >= since).map((i) => i.id));
    if (items.length < 100 || seconds(items[items.length - 1].update_time) < since) break;
  }
  const all = [];
  for (let i = 0; i < ids.length; i += 10) {
    all.push(...(await Promise.all(ids.slice(i, i + 10).map(runsIn))).flat());
  }
  const runs = all.filter((r) => r.status === "completed").sort((a, b) => a.started - b.started);
  const running = all.filter((r) => r.verdict === "running");
  if (!runs.length) return JSON.stringify({ verdict: "none", next_step: "run" });

  const latest = runs[runs.length - 1];
  const out = { ...publicRun(latest) };
  if (latest.verdict !== "lightweight") {
    out.next_step = "run";
    return JSON.stringify(out);
  }

  const lastFullIndex = runs.map((r) => r.verdict).lastIndexOf("full");
  const lightweightSince = runs.slice(lastFullIndex + 1).find((r) => r.verdict === "lightweight");
  const firstUse = runs.find(
    (r) =>
      r.verdict === "full" &&
      r.started <= lightweightSince.started &&
      lightweightSince.started - r.started < RESET_DAYS * DAY,
  );
  out.lightweight_since = iso(lightweightSince.started);
  out.allowance_first_use = firstUse ? iso(firstUse.started) : null;
  if (!firstUse) {
    // No full run in the window: the history can't date the reset. The garden's
    // ChatGPT/Deep-Research/Allowance page holds the dates recorded so far.
    out.expected_reset_at = null;
    out.next_step = "wait";
    out.wait_until = null;
    return JSON.stringify(out);
  }
  const reset = firstUse.started + RESET_DAYS * DAY;
  const probes = runs.filter((r) => r.started >= reset);
  out.expected_reset_at = iso(reset);
  out.probes = probes.map((r) => ({ conversation: r.conversation, started_at: iso(r.started), verdict: r.verdict }));
  const tryAt = probes.length ? probes[probes.length - 1].started + PROBE_RETRY_DAYS * DAY : reset;
  if (now < tryAt) {
    out.next_step = "wait";
    out.wait_until = iso(tryAt);
  } else if (running.length) {
    // A run in progress is the probe: wait for its verdict.
    out.next_step = "wait";
    out.wait_until = null;
    out.running = running.map((r) => r.conversation);
  } else {
    out.next_step = "probe";
  }
  return JSON.stringify(out);
})();
