// Check whether a ChatGPT Deep Research run searched the web with the full model.
//
// Run it with the Chrome tools' javascript_tool, in a chatgpt.com tab:
// - On a conversation page (https://chatgpt.com/c/<id>), it checks that conversation's run.
// - On any other chatgpt.com page, it checks the account's most recent Deep Research run,
//   so a fallback is caught before a new run is started.
//
// It prints one JSON line. "verdict" is one of:
// - "full": the full model ran and searched; the report may be filed.
// - "lightweight": ChatGPT ran the lightweight model, usually because the
//   full Deep Research allowance is used up. Never file its report as research.
// - "no-search": the run ended with no search results. Never file it.
// - "running": the run has not finished.
// - "none": no Deep Research run was found.
//
// It only reads: it fetches the signed-in session token and the conversation JSON.
// Paste the whole file into javascript_tool; it relies on the tool's top-level await.
await (async () => {
  const LIGHTWEIGHT = /mini/i;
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
          verdict,
        };
      });
  };

  const here = location.pathname.match(/^\/c\/([0-9a-f-]{36})/);
  if (here) {
    const runs = await runsIn(here[1]);
    return JSON.stringify(runs.length ? runs[runs.length - 1] : { verdict: "none" });
  }
  const list = await get("/backend-api/conversations?offset=0&limit=20&order=updated");
  for (const item of list.items || []) {
    const runs = (await runsIn(item.id)).filter((r) => r.status === "completed");
    if (runs.length) return JSON.stringify(runs[runs.length - 1]);
  }
  return JSON.stringify({ verdict: "none" });
})();
