"use strict";
/* Can AI Follow the Ownership Chain? · white web app.
   Every number shown comes from the server's solver or scorer. Model replies are inserted as text only. */

const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
const SVGNS = "http://www.w3.org/2000/svg";
const VARIANT_LABEL = { base: "Original", rewire: "Changed", redraw: "Redrawn", hidden_on: "Stake hidden on the chain", hidden_off: "Stake hidden elsewhere" };
/* level-3 photos: map page coordinates onto the photographed page with the known perspective transform */
function warp(p) {
  const h = state.kase && state.kase.variants[state.variant].homography;
  if (!h) return p;
  const [x, y] = p, w = h[6] * x + h[7] * y + 1;
  return [(h[0] * x + h[1] * y + h[2]) / w, (h[3] * x + h[4] * y + h[5]) / w];
}
const ptsAttr = pts => pts.map(warp).map(p => p.map(v => v.toFixed(1)).join(",")).join(" ");

const state = {
  meta: null, kase: null, variant: "base", seen: new Set(["base"]),
  revealed: {}, reqToken: 0, lastGood: null, results: null, selectedRow: null, view: "explore",
};

function el(tag, attrs = {}, ...kids) {
  const n = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (k === "class") n.className = v;
    else if (k === "text") n.textContent = v;
    else if (k.startsWith("on")) n.addEventListener(k.slice(2), v);
    else if (v !== null && v !== undefined && v !== false) n.setAttribute(k, v === true ? "" : v);
  }
  for (const c of kids.flat()) if (c !== null && c !== undefined) n.append(c.nodeType ? c : document.createTextNode(String(c)));
  return n;
}
function announce(msg) { const a = $("#announcer"); a.textContent = ""; setTimeout(() => { a.textContent = msg; }, 30); }
async function api(path, opts) {
  const r = await fetch(path, opts);
  let body = null;
  try { body = await r.json(); } catch (_) { /* non-JSON */ }
  if (!r.ok) throw new Error((body && body.error) || `Request failed (${r.status})`);
  return body;
}

/* ---------------- views ---------------- */
function showView(v) {
  state.view = v;
  $("#view-explore").hidden = v !== "explore";
  $("#view-results").hidden = v !== "results";
  $("#nav-explore").toggleAttribute("aria-current", v === "explore");
  $("#nav-results").toggleAttribute("aria-current", v === "results");
  if (v === "explore") $("#nav-explore").setAttribute("aria-current", "page");
  if (v === "results") { $("#nav-results").setAttribute("aria-current", "page"); loadResults(); }
  (v === "explore" ? $("#question") : $("#results-h")).focus();
  history.replaceState(null, "", v === "results" ? "#results" : "#explore");
}

/* ---------------- sidebar: collapse to an icon rail (wide screens), remembered on this device ---------------- */
function setRail(collapsed, save = true) {
  document.documentElement.classList.toggle("rail-collapsed", collapsed);
  const t = $("#rail-toggle");
  t.setAttribute("aria-expanded", String(!collapsed));
  const label = collapsed ? "Expand sidebar" : "Collapse sidebar";
  t.setAttribute("aria-label", label);
  t.title = `${label}  [`;
  if (save) { try { localStorage.setItem("of-rail", collapsed ? "collapsed" : "open"); } catch (e) { /* storage off: still works */ } }
}
function initRail() {
  let saved = null;
  try { saved = localStorage.getItem("of-rail"); } catch (e) { /* storage off */ }
  setRail(saved === "collapsed", false);
  $("#rail-toggle").addEventListener("click", () => setRail(!document.documentElement.classList.contains("rail-collapsed")));
  document.addEventListener("keydown", ev => {
    if (ev.key !== "[" || ev.repeat || ev.metaKey || ev.ctrlKey || ev.altKey) return;
    const tag = (ev.target.tagName || "").toLowerCase();
    if (["input", "textarea", "select"].includes(tag) || ev.target.isContentEditable || $("#enlarge").open) return;
    if (!matchMedia("(min-width: 1181px)").matches) return;
    ev.preventDefault();
    setRail(!document.documentElement.classList.contains("rail-collapsed"));
  });
}

/* ---------------- explore: loading cases ---------------- */
async function loadCase(params, { focus = false } = {}) {
  const token = ++state.reqToken;
  // what the form held when this request was made: a late reply must never overwrite newer edits
  state.submitted = { family: $("#family").value, level: $("#level").value, seed: $("#seed").value };
  $("#busy").hidden = false;
  $("#busy span").textContent = params.level && params.level !== "0" ? "Drawing a dense chart and checking every arrow from its pixels (can take up to a minute on the hosted demo)…" : "Drawing and checking a new chart…";
  setSeedMsg("");
  try {
    const qs = new URLSearchParams(params).toString();
    const data = await api(`/api/case?${qs}`);
    if (token !== state.reqToken) return; // a later request owns the screen
    state.kase = data; state.lastGood = data;
    state.variant = "base"; state.seen = new Set(["base"]); state.revealed = {};
    renderCase();
    resetTry();
    announce(`New chart ready. ${data.variants.base.question}`);
    if (focus) $("#question").focus();
  } catch (e) {
    if (token !== state.reqToken) return;
    const keep = state.lastGood ? ` Still showing ${state.lastGood.title}.` : "";
    e.message = e.message.replace(/\.?\s*$/, ".");
    setSeedMsg(`${e.message}${keep}`, true, true);
    announce(`Could not generate the chart. ${e.message}`);
  } finally {
    if (token === state.reqToken) { $("#busy").hidden = true; }
  }
}
function syncLevel() {  /* compliance and probe tasks are always scanned pages (level 2) */
  const f = state.meta.families.find(x => x.id === $("#family").value) || {};
  const fixed = !!(f.pack || f.probe), lv = $("#level");
  [...lv.options].forEach(o => { o.disabled = fixed && o.value !== "2"; });
  if (fixed) lv.value = "2";
  lv.title = fixed ? "This task always uses a scanned group-structure page (level 2)." : "";
}
function setSeedMsg(msg, isError = false, retry = false) {
  const m = $("#seed-msg");
  m.textContent = msg;
  m.classList.toggle("error", isError);
  $("#seed").setAttribute("aria-invalid", isError && $("#seed").value.trim() && /seed/i.test(msg) ? "true" : "false");
  if (retry) m.append(" ", el("button", { type: "button", class: "btn ghost small", text: "Retry", onclick: () => $("#gen-form").requestSubmit() }));
}

function renderCase() {
  const c = state.kase;
  $("#case-badge").textContent = c.worked ? "Guided" : "Generated";
  $("#case-title").textContent = c.worked ? c.title : (c.pack ? `${c.family_label} · Indian group-structure page · seed ${c.seed}` : `${c.family_label} · ${c.level_label} · seed ${c.seed}`);
  const sub = state.submitted;
  const untouched = !sub || (["family", "level", "seed"].every(k => $("#" + k).value === sub[k]));
  if (untouched) {
    $("#family").value = c.family;
    if (!c.worked) $("#level").value = String(c.level);
    if (!c.worked) $("#seed").value = c.seed;
  }
  $("#worked").value = c.worked ? c.case_id : "";
  $(".workspace").classList.toggle("wide", (c.level || 0) > 0);
  const v = c.versions || state.meta.versions;
  $("#versions").textContent = `Benchmark ${v.benchmark} · generator ${v.generator} · renderer ${v.renderer} · parser ${v.parser}` +
    (v.photo ? ` · simulated photo ${v.photo}` : "");
  $("#btn-move").textContent = c.probe ? "Hide a stake on the chain" : "Move one arrow";
  $("#btn-redraw").textContent = c.probe ? "Hide a stake elsewhere" : "Redraw layout";
  $("#btn-move").disabled = !(c.has_rewire || c.probe);
  $("#btn-move").title = (c.has_rewire || c.probe) ? "" : "This worked example only demonstrates a redraw.";
  showVariant("base");
}

function showVariant(v) {
  const c = state.kase;
  if (!c.variants[v]) return;
  state.variant = v;
  state.seen.add(v);
  const pv = c.variants[v];
  $("#question").textContent = pv.question;
  const img = $("#chart-img");
  $("#chart-frame").style.setProperty("--ar", `${pv.canvas[0]} / ${pv.canvas[1]}`);
  img.src = pv.image_url;
  img.alt = `Ownership chart (${VARIANT_LABEL[v].toLowerCase()} version) with ${pv.names.length} companies: ${pv.names.join(", ")}. ` +
            "The relationships are listed in text below the chart.";
  // variant selector
  const tabs = $("#variant-tabs");
  tabs.hidden = state.seen.size < 2;
  $$(".seg", tabs).forEach(b => {
    const vv = b.dataset.variant;
    b.hidden = !state.seen.has(vv);
    b.setAttribute("aria-pressed", String(vv === v));
  });
  $("#variant-note").textContent = v === "rewire" ? "One arrow moved. Same names, same percentages, same question."
    : v === "redraw" ? "Same relationships, new positions."
    : v === "hidden_on" ? "A stain hides one stake on the asked chain. Same question."
    : v === "hidden_off" ? "A stain hides one stake that is not on the asked chain. Same question." : "";
  // text alternative from the validated rendering
  const ul = $("#edge-list"); ul.replaceChildren();
  pv.edges_text.forEach(e => ul.append(el("li", { text: `${e.owner} owns ${e.label} of ${e.owned}` })));
  // proof state: hidden unless revealed for THIS variant
  renderProof();
  renderRecorded();
}

/* ---------------- reveal / proof ---------------- */
async function reveal() {
  const c = state.kase, v = state.variant, key = c.case_key, token = state.reqToken;
  try {
    const data = await api(`/api/reveal?${new URLSearchParams({ case_key: key, variant: v })}`);
    if (token !== state.reqToken || state.kase.case_key !== key) return;
    state.revealed[v] = data;
    if (state.variant === v) { renderProof(); announce(`Answer: ${data.proof.answer}.`); }
  } catch (e) { $("#proof").replaceChildren(el("p", { class: "err", text: e.message })); }
}

function pathLine(names) {
  const p = el("span", { class: "pathline" });
  names.forEach((n, i) => { if (i) p.append(el("span", { class: "arrow", "aria-hidden": "true", text: "→" })); p.append(n); });
  p.setAttribute("aria-label", names.join(" to "));
  return p;
}
function calcBlock(proof) {
  const box = el("div", { class: "calc" });
  proof.contributions.forEach((c, i) => {
    const factors = c.steps.map(s => s.label).join(" × ");
    box.append(el("div", {}, `Path ${i + 1}: ${factors} = ${c.display}`));
  });
  const total = proof.total_display || proof.answer;
  if (proof.contributions.length > 1) box.append(el("div", { class: "sum", text: `Total = ${proof.contributions.map(c => c.display).join(" + ")} = ${total}` }));
  return box;
}
function proofBody(proof, heading) {
  const d = el("div");
  if (heading) d.append(el("h3", { text: heading }));
  const kindLabel = { name: proof.family === "largest_owner" ? "Largest indirect owner" : "Intermediary",
    yesno: "Decision", percent: "Computed stake" }[proof.answer_kind] || "Answer";
  d.append(el("p", { class: "kv", text: kindLabel }));
  d.append(el("div", { class: "answer-big", text: proof.answer }));
  if (!proof.paths.length) {
    d.append(el("p", { text: "No ownership path is shown in this chart (0%). Both companies appear, but no chain of arrows connects them. Any chain a model reports here is invented." }));
    return d;
  }
  d.append(el("p", { class: "kv", text: proof.paths.length > 1 ? "Contributing paths (owner first)" : "Supporting path (owner first)" }));
  proof.paths.forEach(p => d.append(el("div", {}, pathLine(p))));
  d.append(calcBlock(proof));
  return d;
}
function renderProof() {
  const v = state.variant, data = state.revealed[v], box = $("#proof");
  box.replaceChildren();
  $("#overlay-toggle-wrap").hidden = !data;
  $("#btn-reveal").hidden = !!data;
  drawOverlay();
  if (!data) return;
  box.append(proofBody(data.proof, null));
  if (data.threshold) box.append(el("p", { class: "calc", text: `Total ${data.threshold.total} against the ${data.threshold.threshold} threshold → ${data.proof.answer}` }));
  if (data.ranking) box.append(el("div", { class: "calc" }, ...data.ranking.map((r, i) => el("div", { text: `${i + 1}. ${r.name}: ${r.total}` }))));
  if (data.change) {
    const ch = data.change;
    box.append(el("div", { class: "change" },
      el("strong", { text: "What changed: " }), ch.sentence,
      el("div", { class: "compare" },
        el("div", {}, el("div", { class: "kv", text: "Original" }), el("strong", { text: ch.original_answer }),
          ...data.original_proof.paths.map(p => el("div", {}, pathLine(p)))),
        el("div", {}, el("div", { class: "kv", text: "Changed" }), el("strong", { text: ch.changed_answer }),
          ...data.proof.paths.map(p => el("div", {}, pathLine(p)))))));
  }
  if (data.hidden) {
    box.append(el("div", { class: data.hidden.on_chain ? "change" : "invariant" },
      el("strong", { text: data.hidden.on_chain ? "Why Cannot determine: " : "Why the answer is unchanged: " }), data.hidden.sentence,
      el("div", { class: "kv", text: `Answer with every stake readable: ${data.hidden.original_answer} · this page: ${data.proof.answer}` })));
  }
  if (data.invariant) {
    box.append(el("div", { class: "invariant" }, data.invariant,
      el("div", { class: "kv", text: `Original answer ${data.original_proof.answer} · redrawn answer ${data.proof.answer}` })));
  }
}
function nearStart(pts, along, side) {  /* a point `along` px from pts[0] on the first segment, shifted `side` px to its left */
  const a = pts[0], b = pts[1] || pts[0];
  const dx = b[0] - a[0], dy = b[1] - a[1], len = Math.hypot(dx, dy) || 1;
  const t = Math.min(along, len * 0.35) / len;
  return [a[0] + dx * t + (-dy / len) * side, a[1] + dy * t + (dx / len) * side];
}
function drawOverlay() {
  for (const svg of [$("#overlay"), $("#enlarge-overlay")]) {
    svg.replaceChildren();
    const data = state.revealed[state.variant];
    if (!data || !$("#overlay-toggle").checked) continue;
    const [W, H] = state.kase.variants[state.variant].canvas;
    svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    data.proof.contributions.forEach((c, i) => {
      c.steps.forEach(s => {
        const g = s.geom;
        const line = document.createElementNS(SVGNS, "polyline");
        line.setAttribute("points", ptsAttr(g.points || [g.tail, g.line_end]));
        line.setAttribute("class", "ov-path"); svg.append(line);
        const head = document.createElementNS(SVGNS, "polygon");
        head.setAttribute("points", ptsAttr(g.head)); head.setAttribute("class", "ov-head"); svg.append(head);
      });
      const s0 = c.steps[0].geom;
      const badge = document.createElementNS(SVGNS, "g"); badge.setAttribute("class", "ov-badge");
      /* badge near the start of the first arrow, beside it: the % label sits at the arrow's middle */
      const [mx, my] = nearStart((s0.points || [s0.tail, s0.line_end]).map(warp), 34, 22);
      const circ = document.createElementNS(SVGNS, "circle"); circ.setAttribute("cx", mx); circ.setAttribute("cy", my); circ.setAttribute("r", 14);
      const t = document.createElementNS(SVGNS, "text"); t.setAttribute("x", mx); t.setAttribute("y", my + 6); t.setAttribute("text-anchor", "middle"); t.textContent = String(i + 1);
      badge.append(circ, t); svg.append(badge);
    });
    if (data.change) {
      const g = state.variant === "rewire" ? data.change.rewire_geom : data.change.base_geom;
      if (g) {
        const l = document.createElementNS(SVGNS, "polyline");
        const cpts = (g.points || [g.tail, g.line_end]).concat([g.tip]).map(warp);
        l.setAttribute("points", cpts.map(p => p.join(",")).join(" "));
        l.setAttribute("class", "ov-change"); svg.append(l);
        const lab = document.createElementNS(SVGNS, "g"); lab.setAttribute("class", "ov-change-label");
        const [W2, H2] = state.kase.variants[state.variant].canvas;
        let [x, y] = nearStart(cpts.slice().reverse(), 46, 34);  /* beside the arrow head, away from its % label */
        x = Math.max(8, Math.min(x - 56, W2 - 130)); y = Math.max(26, Math.min(y + 6, H2 - 10));
        const r = document.createElementNS(SVGNS, "rect"); r.setAttribute("x", x - 6); r.setAttribute("y", y - 20); r.setAttribute("width", 118); r.setAttribute("height", 28); r.setAttribute("rx", 6);
        const tx = document.createElementNS(SVGNS, "text"); tx.setAttribute("x", x); tx.setAttribute("y", y); tx.textContent = "moved arrow";
        lab.append(r, tx); svg.append(lab);
      }
    }
  }
}

/* ---------------- variants ---------------- */
function moveArrow() {
  if (state.kase.probe) { showVariant("hidden_on"); announce("Showing the page with a stake hidden on the asked chain. Answer hidden."); return; }
  if (!state.kase.has_rewire) return;
  showVariant("rewire");
  announce("Showing the changed chart: one arrow now starts at a different company. Answer hidden.");
}
function redraw() {
  if (state.kase.probe) { showVariant("hidden_off"); announce("Showing the page with an irrelevant stake hidden. Answer hidden."); return; }
  showVariant("redraw"); announce("Showing the redrawn chart: same relationships, new positions. Answer hidden."); }

/* ---------------- recorded runs for this chart ---------------- */
function renderRecorded() {
  const box = $("#recorded"), pv = state.kase.variants[state.variant];
  box.replaceChildren();
  if (pv.recorded && pv.recorded.length) {
    box.append(el("p", { text: `${pv.recorded.length} recorded model response(s) exist for this exact image.` }),
      el("button", { type: "button", class: "btn", text: "Open a recorded case", onclick: () => openRecordedFor(pv.image_hash) }));
  } else {
    box.append(el("p", { text: "No recorded model response for this chart. The answer above is verified live by two independent calculations." }));
  }
}

/* ---------------- try an answer (buttons, almost no typing) ---------------- */
const ANSWER_KIND = { single_path: "percent", two_path_total: "percent", no_path: "percent", hidden_stake: "percent",
  intermediary: "name", largest_owner: "name", threshold_screen: "yesno" };
function tryNames() { const c = state.kase; return c ? [...c.variants[state.variant].names].sort() : []; }
function choiceButton(label, value, group) {
  return el("button", { type: "button", class: "chip", "aria-pressed": "false", "data-value": value, text: label,
    onclick: ev => {
      $$(".chip", group).forEach(x => x.setAttribute("aria-pressed", "false"));
      ev.currentTarget.setAttribute("aria-pressed", "true");
      $("#try-answer").value = value;
    } });
}
function buildTry() {
  const c = state.kase; if (!c) return;
  const kind = ANSWER_KIND[c.family] || "percent";
  const choices = $("#answer-choices"); choices.replaceChildren();
  $("#answer-number").hidden = kind !== "percent";
  if (kind === "yesno") choices.append(choiceButton("Yes", "Yes", choices), choiceButton("No", "No", choices));
  if (kind === "name") tryNames().forEach(n => choices.append(choiceButton(n, n, choices)));
  if (c.family === "hidden_stake") choices.append(choiceButton("Cannot determine", "Cannot determine", choices));
  if (c.family === "no_path") choices.append(choiceButton("No path (0%)", "0%", choices));
  choices.hidden = !choices.children.length;
  const chips = $("#name-chips"); chips.replaceChildren();
  tryNames().forEach(n => chips.append(el("button", { type: "button", class: "chip name", "data-name": n, text: n,
    onclick: () => { const cur = state.tryPaths[state.tryPaths.length - 1]; if (cur[cur.length - 1] !== n && cur.length < 12) { cur.push(n); renderPaths(); } } })));
  renderPaths();
}
function renderPaths() {
  const box = $("#path-rows"); box.replaceChildren();
  state.tryPaths.forEach((p, k) => {
    const current = k === state.tryPaths.length - 1;
    const line = p.length ? p.flatMap((n, i) => i ? [el("span", { class: "arrow", "aria-hidden": "true", text: "→" }), el("span", { text: n })] : [el("span", { text: n })])
      : [el("span", { class: "placeholder", text: "Tap the owner first" })];
    const row = el("div", { class: `path-row${current ? " current" : ""}`, "aria-label": `Path ${k + 1}: ${p.join(" to ") || "empty"}`, role: "group" },
      el("span", { class: "path-no", text: String(k + 1) }), el("span", { class: "path-text" }, ...line));
    if (p.length || state.tryPaths.length > 1)
      row.append(el("button", { type: "button", class: "icon-btn", "aria-label": `Remove path ${k + 1}`, text: "×",
        onclick: () => { state.tryPaths.splice(k, 1); if (!state.tryPaths.length) state.tryPaths.push([]); renderPaths(); } }));
    box.append(row);
  });
  const cur = state.tryPaths[state.tryPaths.length - 1];
  $("#btn-path-undo").disabled = !cur.length;
  $("#btn-add-path").disabled = !cur.length || state.tryPaths.length >= 4;
  $("#btn-add-path").textContent = state.tryPaths.length >= 2 ? "Add another path" : "Add a second path";
}
function resetTry() {
  $("#try-answer").value = ""; state.tryPaths = [[]]; $("#try-result").replaceChildren(); buildTry();
}

async function checkAnswer(ev) {
  ev.preventDefault();
  const c = state.kase, v = state.variant, key = c.case_key;
  let answer = $("#try-answer").value.trim();
  // percentage questions: the % is shown next to the box, so a bare number means a percentage
  if ((ANSWER_KIND[c.family] || "percent") === "percent" && /^\d+(\.\d+)?$/.test(answer)) answer += "%";
  const paths = state.tryPaths.filter(p => p.length);
  const out = $("#try-result"); out.replaceChildren();
  try {
    const r = await api("/api/check", { method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ case_key: key, variant: v, answer, paths }) });
    if (state.kase.case_key !== key || state.variant !== v) return;
    const g = r.grade;
    const reason = {
      missing_path: "A contributing path is missing.", extra_path: "An extra path was included.",
      reversed_path: "A path runs in the wrong direction (owner must come first).", duplicate_path: "The same path appears twice.",
      unknown_node: "A name is not on this chart.", wrong_path: "The path does not match the arrows.", no_paths: "No path was given.",
      wrong_company: "That company is not the intermediary.", missing_percent_sign: "Add the % sign (12.5% not 0.125).",
      wrong_decision: "The Yes/No decision is not right for this threshold.", not_yes_or_no: "Answer Yes or No.",
      abstained_when_answerable: "This chart can be answered, so Cannot determine is not right here.",
      not_a_percentage: "Enter a percentage such as 12.50%.", unknown_name: "That name is not on this chart.",
      number_for_name_question: "This question asks for a company name.",
    };
    const vd = g.value_detail || "", shown = !!state.revealed[state.variant];
    const vwhy = reason[vd] || (/^value /.test(vd) ? (shown ? vd.replace(/^value /, "You gave ").replace(" != ", "; the verified answer is ") + "." : "That is not the verified value. Reveal the answer to see it.") : "");
    const vtxt = g.value_ok ? "Answer correct" : `Answer incorrect. ${vwhy}`;
    const etxt = g.evidence_ok ? "Path evidence correct" : `Path evidence incorrect. ${reason[g.evidence_detail] || ""}`;
    out.append(el("div", { class: "verdicts" },
      el("div", { class: `verdict ${g.value_ok ? "ok" : "bad"}` }, el("span", { class: "icon", "aria-hidden": "true", text: g.value_ok ? "✓" : "✗" }), vtxt),
      el("div", { class: `verdict ${g.evidence_ok ? "ok" : "bad"}` }, el("span", { class: "icon", "aria-hidden": "true", text: g.evidence_ok ? "✓" : "✗" }), etxt)),
      el("p", { class: "fine", text: "Graded by the same scorer used for the models. Your attempts never count in model totals." }));
    announce(`${vtxt}. ${etxt}.`);
  } catch (e) {
    out.append(el("p", { class: "err", role: "alert", text: e.message }));
    announce(e.message);
  }
}

/* ---------------- enlarge dialog ---------------- */
function openEnlarge() {
  const d = $("#enlarge");
  $("#enlarge-img").src = $("#chart-img").src; $("#enlarge-img").alt = $("#chart-img").alt;
  const [cw, chh] = state.kase.variants[state.variant].canvas;
  const fr = $("#enlarge .chart-frame.big");
  /* fit the whole chart on screen; on phones keep it large and let the box scroll (that is the point of enlarging) */
  const fit = Math.min(cw, window.innerWidth * 0.94 - 34, (window.innerHeight * 0.94 - 66 - 34) * cw / chh);
  const w = window.innerWidth < 700 ? Math.min(cw, 900) : Math.max(320, fit);
  fr.style.width = `${Math.round(w)}px`; fr.style.aspectRatio = `${cw} / ${chh}`;
  $("#enlarge-overlay").setAttribute("viewBox", `0 0 ${cw} ${chh}`);
  drawOverlay();
  d.showModal();
  $("#btn-close-enlarge").focus();
}

/* ---------------- model results ---------------- */
const PAGE = 100;  /* replies table renders in pages: 2,000+ rows made every relayout (e.g. the sidebar toggle) take ~250 ms */
const SET_NAMES = { kb1: ["Set A", "clean charts"], kb2: ["Set B", "dense and scanned"], kb3: ["Set C", "compliance pack"],
  kb4: ["Set D", "hidden stake"], kb5: ["Set E", "phone photos"], kc1: ["Controls A", "redraw and text for Set A"],
  kc2: ["Controls B", "redraw and text for Set B"], kc3: ["Controls C", "redraw and text for Set C"], kx1: ["Set X", "graph extraction"] };
const pct = f => (!f || !f.d) ? "pending" : `${f.n}/${f.d} (${f.pct}%)`;
function flag(v, label) {
  if (v === true) return el("span", { class: "flag ok" }, el("span", { "aria-hidden": "true", text: "✓" }), el("span", { class: "sr-only", text: `${label} correct` }));
  if (v === false) return el("span", { class: "flag bad" }, el("span", { "aria-hidden": "true", text: "✗" }), el("span", { class: "sr-only", text: `${label} incorrect` }));
  return el("span", { class: "flag na", text: "—" });
}
async function loadResults(force = false) {
  if (!state.results || force) {
    $("#results-summary").replaceChildren(el("p", { class: "muted", text: "Loading the recorded results…" }));
    try { state.results = await api("/api/results"); } catch (e) { $("#results-summary").replaceChildren(el("p", { class: "err", text: e.message })); return; }
    const models = [...new Set(state.results.items.map(i => i.model_label))];
    const fm = $("#f-model"); fm.replaceChildren(el("option", { value: "", text: "All models" }), ...models.map(m => el("option", { value: m, text: m })));
  }
  renderResults();
}
function renderResults() {
  const R = state.results, sum = $("#results-summary"), cond = $("#f-condition").value, fam = $("#f-family").value, mod = $("#f-model").value, lvl = $("#f-level").value;
  sum.replaceChildren();
  const runs = R.summary ? Object.entries(R.summary.heldout_runs) : [];
  if (!runs.length) {
    sum.append(el("div", { class: "empty" }, el("strong", { text: "No runs yet. " }), "Model replies have not been imported for the frozen held-out set. Explore still verifies every chart live."));
  } else {
    const hp = R.summary.headline_pairs || {};
    const ranked = Object.entries(hp).sort((a, b) => b[1].pairs_fully_correct - a[1].pairs_fully_correct || a[0].localeCompare(b[0]));
    if (ranked.length) {
      const sealed = Object.values(R.summary.proof || {}).reduce((t, p) => t + (p.returned || 0), 0);
      const top = ranked[0][1].pairs_fully_correct;
      const stats = el("div", { class: "stats" },
        stat(String(ranked.filter(r => r[1].pairs_completed === 24).length), "vision models, every pair completed"),
        stat("24", "one-arrow chart pairs each"),
        stat(`${top} / 24`, "best pair score (" + ranked.filter(r => r[1].pairs_fully_correct === top).length + " models)"),
        stat(sealed.toLocaleString("en-US"), "raw replies kept and sealed"));
      const t = el("table", { class: "items headline-table" },
        el("caption", { class: "sr-only", text: "Headline: the 24 one-arrow pairs" }),
        el("thead", {}, el("tr", {}, ...["#", "Model", "Pairs fully correct", "Level 0", "Levels 1–2", "Compliance"]
          .map(h => el("th", { scope: "col", text: h })))),
        el("tbody", {}, ...ranked.map(([m, h], k) => el("tr", {},
          el("td", { class: "rank", text: String(1 + ranked.findIndex(x => x[1].pairs_fully_correct === h.pairs_fully_correct)) }),
          el("td", {}, ...rankModelCell(m)),
          el("td", {}, el("div", { class: "score" }, el("strong", { text: `${h.pairs_fully_correct} / 24` }),
            meter(h.pairs_fully_correct / 24))),
          ...["kb1", "kb2", "kb3"].map(b => el("td", { class: "num", text: h.by_bundle[b].completed ? `${h.by_bundle[b].correct} / ${h.by_bundle[b].completed}` : "–" }))))));
      sum.append(stats,
        el("h2", { text: "Ranking · 24 one-arrow pairs" }),
        el("p", { class: "lede short", text: "A pair counts only if the answer and the ownership path are right on both the original chart and its one-arrow twin, in the exact JSON format asked for (strict scoring)." }),
        el("div", { class: "table-wrap flat", role: "region", "aria-label": "Headline table", tabindex: "0" }, t),
        el("p", { class: "kv", text: `Rebuilt from the raw reply logs · ${R.summary.generated_utc}` }));
      const L = R.label_free;
      if (L && L.caught_without_key && L.caught_without_key.n) {
        const pc = x => `${Math.round(100 * x.rate)}%`, ci = x => `95% CI ${Math.round(100 * x.low)}–${Math.round(100 * x.high)}%`;
        const c = L.caught_without_key, f = L.false_alarms_on_fully_right_cases;
        sum.append(el("h2", { id: "label-free", text: "Caught without an answer key" }),
          el("p", { class: "lede short", text: "A redrawn chart must keep its answer; a moved arrow must change it. When a model breaks either rule, one of its answers is provably wrong, with no key needed. This is how the factory can audit models on charts nobody has labelled." }),
          el("div", { class: "stats" },
            stat(pc(c), `of cases with a wrong answer caught (${c.k} / ${c.n}, ${ci(c)})`),
            stat(`${f.k} / ${f.n}`, "false alarms on fully right cases"),
            stat(pc(L.redraw_kept_the_same_answer), "kept the same answer when only the drawing changed"),
            stat(pc(L.answer_moved_with_the_arrow), "changed the answer when one arrow moved")),
          el("p", { class: "kv", text: `Pooled over ${L.models} models · Wilson 95% intervals · recompute: ${L.recompute_command}` }));
      }
    }
    if (!mod) {
      sum.append(el("h2", { text: "Per-run details" }),
        el("p", { class: "empty slim", text: "Pick a model in the Model filter above to see each of its runs: scores by condition, model version, settings and the SHA-256 of its raw reply log." }));
    } else {
      const cards = el("div", { class: "cards" });
      const famLabel = fam ? ((state.meta.families.find(f => f.id === fam) || {}).label || fam) : "";
      const has = f => f && f.d;
      for (const [rid, r] of runs.sort((a, b) => a[1].bundle_id.localeCompare(b[1].bundle_id))) {
        if (r.model_label !== mod) continue;
        const [setName, setWhat] = SET_NAMES[r.bundle_id] || [r.bundle_id.toUpperCase(), ""];
        const metrics = [];
        let scope = "all items in this set";
        if (cond === "labels_only_image") {
          const lo = r.labels_only_control;
          if (!lo || !lo.scheduled) continue;
          metrics.push(metric("Answered", `${lo.answered} / ${lo.scheduled}`), metric("Matched original's answer", String(lo.matched_base_gold)),
            metric("Matched changed twin's answer", String(lo.matched_rewire_gold)));
        } else if (cond === "redraw_image") {
          const rc = r.redraw_control;
          if (!rc || !has(rc.answer_stable)) continue;
          metrics.push(metric("Answer stable across redraw", pct(rc.answer_stable)), metric("Correct and stable", pct(rc.correct_and_stable)));
        } else if (cond === "edge_list_text") {
          const t = r.edge_list_text_control;
          if (!t || !has(t.answer_correct)) continue;
          metrics.push(metric("Answer correct", pct(t.answer_correct)), metric("Path correct", pct(t.evidence_correct)), metric("Both correct", pct(t.joint_correct)));
        } else {
          let pick = r.full_image;
          if (fam) { pick = (r.full_image_by_family || {})[fam]; scope = `${famLabel}${lvl ? ", every level in this set" : ""}`; }
          else if (lvl) { pick = (r.full_image_by_level || {})[lvl]; scope = `level ${lvl} only`; }
          if (!pick || !has(pick.answer_correct)) continue;
          if (!fam) {
            const cp = lvl && r.changed_pairs_by_level ? r.changed_pairs_by_level[lvl] : r.changed_pairs;
            if (cp && has(cp.both_jointly_correct)) metrics.push(el("div", { class: "metric headline" }, el("span", { text: "Pairs right on both images" }),
              el("span", { text: pct(cp.both_jointly_correct) })));
          }
          metrics.push(metric("Answer correct", pct(pick.answer_correct)), metric("Path correct", pct(pick.evidence_correct)), metric("Both correct", pct(pick.joint_correct)));
        }
        const card = el("div", { class: "card" }, el("div", { class: "model", text: `${setName} · ${setWhat}` }),
          el("div", { class: "meta", text: `${r.bundle_id} · ${scope}` }), ...metrics);
        const pf = (R.summary.proof || {})[`runs/${rid}`];
        if (pf) card.append(el("p", { class: "meta", text: `Log SHA-256 ${pf.attempts_sha256.slice(0, 16)}… · ${pf.returned} replies` }));
        cards.append(card);
      }
      if (!cards.children.length) cards.append(el("p", { class: "empty slim", text: "This model has no recorded replies that match these filters." }));
      sum.append(el("h2", { text: `Per-run details · ${mod}` }), cards);
    }
  }
  // scale runs: one compact table, a row per model and a column per level
  const sc = $("#scale-summary"); sc.replaceChildren();
  const sruns = R.summary ? Object.entries(R.summary.scale_runs) : [];
  if (sruns.length) {
    const LV = [["scale-v1", "Level 0"], ["scale-v2-L1", "Level 1 · dense"], ["scale-v2-L2", "Level 2 · scanned"], ["scale-v3-L3", "Level 3 · photo"]];
    const byModel = {};
    for (const [, r] of sruns) {
      if (mod && r.model_label !== mod) continue;
      const f = fam ? r.full_image_by_family[fam] : r.full_image;
      (byModel[r.model_label] = byModel[r.model_label] || {})[r.scale_run] = f && f.joint_correct;
    }
    const avg = v => { const xs = Object.values(v).filter(x => x && x.d).map(x => x.pct); return xs.reduce((a, b) => a + b, 0); };  /* missing levels count as 0, so partial runs sort below complete ones */
    const rows = Object.entries(byModel).sort((a, b) => avg(b[1]) - avg(a[1]));
    const t = el("table", { class: "items headline-table scale-table" },
      el("caption", { class: "sr-only", text: "Scale sets: answer and path both right, per level" }),
      el("thead", {}, el("tr", {}, el("th", { scope: "col", text: "Model" }), ...LV.map(([, h]) => el("th", { scope: "col", text: h })))),
      el("tbody", {}, ...rows.map(([m, v]) => el("tr", {}, el("td", {}, ...modelCell(m)),
        ...LV.map(([k]) => el("td", {}, v[k] && v[k].d ? el("div", { class: "score" }, el("strong", { text: `${v[k].pct}%` }), meter(v[k].pct / 100)) : el("span", { class: "muted", text: "–" })))))));
    sc.append(el("h2", { text: "Harder pictures · scale sets" }),
      el("p", { class: "lede short", text: "Answer and path both right, per item, as the same charts get denser, scanned and photographed." }),
      el("div", { class: "table-wrap flat", role: "region", "aria-label": "Scale table", tabindex: "0" }, t));
  }
  // items table
  const tb = $("#items-table tbody"); tb.replaceChildren();
  const rows = R.items.filter(i => i.condition === cond && (!fam || i.family === fam) && (!mod || i.model_label === mod)
    && (!lvl || String(i.level || 0) === lvl));
  if (!rows.length) tb.append(el("tr", {}, el("td", { colspan: "7", class: "muted", text: "No recorded replies match these filters. Try another condition, difficulty or family." })));
  const shown = rows.slice(0, state.itemsLimit || PAGE);
  const more = $("#items-more"); more.replaceChildren();
  if (rows.length > shown.length) {
    const next = Math.min(PAGE, rows.length - shown.length);
    more.append(el("span", { class: "muted", text: `Showing ${shown.length.toLocaleString("en-US")} of ${rows.length.toLocaleString("en-US")} replies` }),
      el("button", { type: "button", class: "btn ghost", text: `Show ${next} more`, onclick: () => { state.itemsLimit = shown.length + PAGE; renderResults(); } }));
  } else if (rows.length > PAGE) more.append(el("span", { class: "muted", text: `All ${rows.length.toLocaleString("en-US")} replies shown` }));
  shown.forEach((it, k) => {
    const lbl = it.condition === "full_image" ? (VARIANT_LABEL[it.variant] || "Original") : ({ redraw_image: "Redrawn", labels_only_image: "Labels only", edge_list_text: "Text list" })[it.condition];
    const open = el("button", { type: "button", class: "btn ghost", text: "Inspect", "aria-label": `Inspect ${it.model_label} ${it.family} ${lbl}`, onclick: () => selectRow(it, tr) });
    const tr = el("tr", {},
      el("td", { text: it.model_label, title: it.model_label }), el("td", { text: (state.meta.families.find(f => f.id === it.family) || {}).label || it.family }),
      el("td", { text: lbl }),
      el("td", {}, it.coverage !== "answered" ? el("span", { class: "muted", text: it.coverage }) : flag(it.value_ok, "Answer")),
      el("td", {}, it.coverage !== "answered" ? "" : flag(it.evidence_ok, "Path")),
      el("td", {}, it.coverage !== "answered" ? "" : flag(it.joint_ok, "Both")), el("td", {}, open));
    tb.append(tr);
    if (state.selectedRow && state.selectedRow.blind_id === it.blind_id && state.selectedRow.run_id === it.run_id) selectRow(it, tr, false);
  });
}
function meter(frac) {  /* width set through CSSOM: the CSP forbids inline style attributes */
  const fill = el("span"); fill.style.width = `${(100 * Math.max(0, Math.min(1, frac))).toFixed(1)}%`;
  return el("span", { class: "meter", "aria-hidden": "true" }, fill);
}
function modelCell(m) {
  const i = m.indexOf("/");
  return i < 0 ? [el("span", { class: "model-name", text: m })]
    : [el("span", { class: "model-name", text: m.slice(i + 1) }), el("span", { class: "model-maker", text: m.slice(0, i) })];
}
function rankModelCell(m) {
  const k = m.indexOf("/"), name = k < 0 ? m : m.slice(k + 1), maker = k < 0 || m.startsWith("ollama/") ? "" : m.slice(0, k);
  const i = (state.results && state.results.model_info || {})[m];
  const parts = [maker, i && i.source, i && `US$${Number(i.cost_usd).toFixed(2)}`].filter(Boolean);
  return [el("span", { class: "model-name", text: name }), el("span", { class: "model-source", text: parts.join(" · ") })];
}
function stat(v, k) { return el("div", { class: "stat" }, el("strong", { text: v }), el("span", { text: k })); }
function metric(k, v) { return el("div", { class: "metric" }, el("span", { text: k }), el("span", { text: v })); }
function selectRow(it, tr, focus = true) {
  state.selectedRow = it;
  $$("#items-table tr.selected").forEach(r => r.classList.remove("selected"));
  if (tr) tr.classList.add("selected");
  const d = $("#item-detail"); d.replaceChildren();
  d.append(el("h2", { text: `${it.model_label} · ${it.condition.replace(/_/g, " ")}` }));
  if (it.stem && it.input_type === "image") d.append(el("img", { src: `/evidence-img/${it.bundle_id}/${it.stem}.png`, alt: "The exact image this model received." }));
  if (it.question) d.append(el("h3", { text: "Question" }), el("p", { text: it.question }));
  d.append(el("h3", { text: "Model's original reply (verbatim)" }));
  if (it.raw_reply) {
    d.append(el("pre", { text: it.raw_reply.text }));
    if (it.raw_reply.truncated_for_display) d.append(el("p", { class: "kv", text: `Display shortened; stored reply has ${it.raw_reply.chars} characters.` }));
  } else d.append(el("p", { class: "muted", text: it.coverage === "unrun" ? "No recorded response yet." : `Status: ${it.coverage}` }));
  const dl = el("dl");
  const add = (k, v) => dl.append(el("dt", { text: k }), el("dd", { text: v === null || v === undefined || v === "" ? "—" : v }));
  add("Parse status", it.parse_status); add("Parsed answer", it.parsed_answer);
  add("Parsed paths", it.parsed_paths ? it.parsed_paths.map(p => p.join(" → ")).join("; ") : "");
  if (it.condition === "labels_only_image") { add("Matched original's answer", String(it.matches_base_gold)); add("Matched changed twin's answer", String(it.matches_rewire_gold)); }
  else {
    add("Reference answer", it.reference_answer); add("Reference paths", (it.reference_paths || []).map(p => p.join(" → ")).join("; "));
    add("Answer", it.value_ok ? "correct" : `incorrect (${it.value_detail || it.parse_status})`);
    add("Path evidence", it.evidence_ok ? "correct" : `incorrect (${it.evidence_detail || it.parse_status})`);
    add("Both", it.joint_ok ? "correct" : "incorrect");
    if (it.mistake_attribution) add("Wrong number matches", it.mistake_attribution.map(m => m.replace(/_/g, " ")).join(", "));
  }
  add("Run ID", it.run_id); add("Blind item", it.blind_id); add("Image SHA-256", it.image_hash); add("Prompt hash", it.prompt_hash);
  d.append(el("h3", { text: "Grades and identity" }), dl);
  const vbox = el("div", { class: "verify", "aria-live": "polite" });
  d.append(el("button", { type: "button", class: "btn", text: "Re-check this score now", onclick: () => verifyRow(it, vbox) }), vbox);
  if (focus) d.focus();
}
async function verifyRow(it, box) {
  box.replaceChildren(el("p", { class: "muted", text: "Re-reading the raw reply log and re-grading…" }));
  try {
    const v = await api(`/api/verify?${new URLSearchParams({ run_id: it.run_id, blind_id: it.blind_id })}`);
    if (!v.ok) { box.replaceChildren(el("p", { class: "err", text: v.error })); return; }
    const same = v.regrade && typeof v.regrade === "object" && v.regrade.joint_ok === it.joint_ok && v.regrade.value_ok === it.value_ok && v.regrade.evidence_ok === it.evidence_ok;
    const line = (ok, text) => el("div", { class: `verdict ${ok ? "ok" : "bad"}` }, el("span", { class: "icon", "aria-hidden": "true", text: ok ? "✓" : "✗" }), text);
    box.replaceChildren(
      line(v.ledger_matches_report, `Raw reply log fingerprint now ${v.ledger_sha256_now.slice(0, 16)}… ${v.ledger_matches_report ? "matches" : "differs from"} the report`),
      line(v.seal_check === "passed", `Append-only seal: ${v.seal_check}`),
      v.image_matches_frozen !== undefined ? line(v.image_matches_frozen, `Image the model received: SHA-256 ${v.image_sha256_now.slice(0, 16)}… ${v.image_matches_frozen ? "matches" : "differs from"} the frozen bundle`) : "",
      v.regrade && typeof v.regrade === "object" ? line(same, `Re-graded just now with parser ${v.regrade.parser_version}: answer ${v.regrade.value_ok ? "right" : "wrong"}, path ${v.regrade.evidence_ok ? "right" : "wrong"}: ${same ? "same as the stored grade" : "DIFFERENT from the stored grade"}`) : el("p", { class: "muted", text: v.regrade === "not applicable" ? "This image has no single correct answer (labels only, arrows removed), so there is no grade to recompute; the log and image checks above still apply." : "No reply was recorded for this item, so there is nothing to re-grade." }),
      el("p", { class: "kv", text: `Model ${v.model} · version ${String(v.model_version)} · reply received ${v.regrade && v.regrade.reply_timestamp_utc ? v.regrade.reply_timestamp_utc : "—"}` }));
  } catch (e) { box.replaceChildren(el("p", { class: "err", text: e.message })); }
}
function openRecordedFor(hash) {
  showView("results");
  loadResults().then(() => {
    const it = state.results.items.find(i => i.image_hash === hash);
    if (!it) return;
    $("#f-condition").value = it.condition; $("#f-family").value = ""; $("#f-model").value = "";
    renderResults();
    const idx = state.results.items.filter(i => i.condition === it.condition).indexOf(it);
    if (idx >= (state.itemsLimit || PAGE)) { state.itemsLimit = idx + 1; renderResults(); }
    const tr = $$("#items-table tbody tr")[idx];
    selectRow(it, tr);
  });
}

/* ---------------- boot ---------------- */
async function boot() {
  initRail();
  state.meta = await api("/api/meta");
  $("#versions").textContent = `Benchmark ${state.meta.versions.benchmark} · generator ${state.meta.versions.generator} · renderer ${state.meta.versions.renderer} · parser ${state.meta.versions.parser}`;
  const lv = $("#level");
  state.meta.levels.forEach(l => lv.append(el("option", { value: String(l.id), text: l.label })));
  const fam = $("#family"), ff = $("#f-family");
  state.meta.families.forEach(f => { fam.append(el("option", { value: f.id, text: f.label })); ff.append(el("option", { value: f.id, text: f.label })); });
  const w = $("#worked");
  w.append(el("option", { value: "", text: "Choose…" }));
  state.meta.worked.forEach(x => w.append(el("option", { value: x.id, text: x.title.replace("Worked example ", "") })));

  $("#nav-explore").addEventListener("click", () => showView("explore"));
  $("#nav-results").addEventListener("click", () => showView("results"));
  $("#gen-form").addEventListener("submit", ev => {
    ev.preventDefault();
    const s = $("#seed").value.trim();
    if (s && !/^\d{1,10}$/.test(s)) { setSeedMsg("Seed must be a whole number from 0 to 2147483647, or blank for a new chart.", true); $("#seed").focus(); return; }
    const params = { family: $("#family").value, level: $("#level").value };
    if (s) params.seed = s;
    loadCase(params, { focus: true });
  });
  $("#family").addEventListener("change", () => { $("#seed").value = ""; syncLevel(); });
  $("#level").addEventListener("change", () => { $("#seed").value = ""; });
  $("#worked").addEventListener("change", ev => { if (ev.target.value) loadCase({ case: ev.target.value }, { focus: true }); });
  $("#btn-reveal").addEventListener("click", reveal);
  $("#overlay-toggle").addEventListener("change", drawOverlay);
  $("#btn-move").addEventListener("click", moveArrow);
  $("#btn-redraw").addEventListener("click", redraw);
  $$(".seg").forEach(b => b.addEventListener("click", () => showVariant(b.dataset.variant)));
  $("#btn-add-path").addEventListener("click", () => { state.tryPaths.push([]); renderPaths(); $("#name-chips .chip")?.focus(); });
  $("#btn-path-undo").addEventListener("click", () => { state.tryPaths[state.tryPaths.length - 1].pop(); renderPaths(); });
  $("#try-form").addEventListener("submit", checkAnswer);
  $("#btn-enlarge").addEventListener("click", openEnlarge);
  $("#btn-close-enlarge").addEventListener("click", () => { $("#enlarge").close(); });
  $("#enlarge").addEventListener("close", () => $("#btn-enlarge").focus());
  $("#enlarge").addEventListener("click", ev => { if (ev.target === $("#enlarge")) $("#enlarge").close(); });  /* backdrop click */
  ["#f-condition", "#f-family", "#f-model", "#f-level"].forEach(s => $(s).addEventListener("change", () => { state.selectedRow = null; state.itemsLimit = PAGE; renderResults(); }));
  resetTry();
  await loadCase({ case: "worked-A" });
  if (location.hash === "#results") showView("results");
}
document.addEventListener("DOMContentLoaded", () => boot().catch(e => { $("#question").textContent = `Could not start: ${e.message}`; }));
