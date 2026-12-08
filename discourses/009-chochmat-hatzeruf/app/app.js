{
const D = window.CH;
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const esc = s => String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const FIN = { "כ": "ך", "מ": "ם", "נ": "ן", "פ": "ף", "צ": "ץ" };
const UNFIN = { "ך": "כ", "ם": "מ", "ן": "נ", "ף": "פ", "ץ": "צ" };
const fin = w => w ? w.slice(0, -1) + (FIN[w.slice(-1)] || w.slice(-1)) : w;
const finAll = s => s.split(" ").map(fin).join(" ");
const base = s => [...s].map(c => UNFIN[c] || c).join("");
const val = c => D.value[base(c)] || 0;
const gem = w => [...w].reduce((a, c) => a + val(c), 0);
const still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
const ease = t => t < .5 ? 2 * t * t : 1 - (-2 * t + 2) ** 2 / 2;
const HN = n => { const o = ["", "א", "ב", "ג", "ד", "ה", "ו", "ז", "ח", "ט"], t = ["", "י", "כ", "ל", "מ", "נ", "ס", "ע", "פ", "צ"];
  if (n === 15) return "טו"; if (n === 16) return "טז"; return t[Math.floor(n / 10) % 10] + o[n % 10]; };
const paraNo = a => a.split(".")[1];
const ORD = ["הראשון", "השני", "השלישי", "הרביעי", "החמישי", "השישי", "השביעי", "השמיני", "התשיעי", "העשירי"];
const verseLetters = D.verses.map(v => base(v.words.join("")));
const [VA, VB, VC] = verseLetters;
const wordOf = D.verses.map(v => { const m = []; v.words.forEach((w, wi) => [...w].forEach(() => m.push(wi))); return m; });
function animate(ms, step, done) {
  if (still) { step(1); done && done(); return () => {}; }
  let t0 = null, id = 0, stop = false;
  const f = t => { if (stop) return; if (t0 === null) t0 = t; const p = Math.min(1, (t - t0) / ms); step(ease(p)); if (p < 1) id = requestAnimationFrame(f); else done && done(); };
  id = requestAnimationFrame(f);
  return () => { stop = true; cancelAnimationFrame(id); };
}
function onSize(el, draw) { let w = 0; const ro = new ResizeObserver(() => { if (el.clientWidth && el.clientWidth !== w) { w = el.clientWidth; draw(w); } }); ro.observe(el); return ro; }
function seg(id, fn) { const g = $(id); g.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; $$("button", g).forEach(x => x.classList.toggle("on", x === b)); fn(b.dataset.v); }); }

// quotations, every one found in its paragraph by build-course-app.py
for (const box of $$(".quotes")) {
  box.innerHTML = (D.quotes[box.dataset.q] || []).map(q => {
    const where = q.w === "sefer-yetzirah" ? `ספר יצירה ${HN(+q.a.split(".")[0])}:${HN(+q.a.split(".")[1])}` : `חיי העולם הבא, פסקה ${paraNo(q.a)}`;
    return `<p class="q">“${esc(q.t)}”<cite>${where}</cite></p>`;
  }).join("");
}

// the 72 grid, shared by several stations: cells in reading order, bands after rows 3 and 6
function grid72(el, words, opt = {}) {
  el.innerHTML = words.map((w, i) => `<div class="c${(i >= 24 && i < 32) || (i >= 48 && i < 56) ? " band" : ""}" data-i="${i}">${opt.letters ? [...fin(w)].map((ch, k) => `<i data-k="${k}">${esc(ch)}</i>`).join("") : esc(fin(w))}</div>`).join("");
  return $$(".c", el);
}

// ---- 1. the twelve orders -------------------------------------------------------------------
function initTwelve() {
  const box = $("#f-twelve");
  let name = "yhvh", shown = 12, sel = -1, stop = () => {};
  const words = () => name === "yhvh" ? D.twelve : D.ehyeh;
  const parents = w => { const p = [...w].map((c, i) => c === "ה" ? i : -1).filter(i => i >= 0);
    return [[p[0], p[1]], [p[1], p[0]]].map(([a, b]) => [...w].map((c, i) => i === a ? "1" : i === b ? "2" : c)); };
  const sub = arr => arr.map(c => c === "1" ? `<tspan class="red">ה</tspan>` : c === "2" ? `<tspan class="blue">ה</tspan>` : esc(c)).join("");
  const subH = arr => arr.map(c => c === "1" ? `<b class="red">ה</b>` : c === "2" ? `<b class="blue">ה</b>` : esc(c)).join("");
  let W = 600;
  function draw() {
    const H = Math.min(W, 620), cx = W / 2, cy = H / 2, R = Math.max(60, Math.min(W, H) / 2 - 24), r = R * .58;
    const fs = Math.max(13, Math.min(16, W / 40)), fi = Math.max(16, Math.min(22, W / 26));
    const ws = words(); let s = `<svg width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">`;
    ws.forEach((w, i) => {
      if (i >= shown) return;
      const a = (-90 + i * 30) * Math.PI / 180, xi = cx + r * Math.cos(a), yi = cy + r * Math.sin(a);
      parents(w).forEach((p, k) => {
        const b = (-90 + i * 30 + (k ? 6.5 : -6.5)) * Math.PI / 180, xo = cx + R * Math.cos(b), yo = cy + R * Math.sin(b);
        s += `<line x1="${xi + (xo - xi) * .25}" y1="${yi + (yo - yi) * .25}" x2="${xo - (xo - xi) * .22}" y2="${yo - (yo - yi) * .22}" class="ln" style="${i === sel ? "stroke:var(--red);stroke-width:2" : ""}"/>`;
        s += `<text x="${xo}" y="${yo + fs * .35}" font-size="${fs}" text-anchor="middle" class="halo" style="${i === sel ? "font-weight:700" : ""}">${sub(p)}</text>`;
      });
      s += `<text x="${xi}" y="${yi + fi * .35}" font-size="${fi}" font-weight="700" text-anchor="middle" data-i="${i}" style="cursor:pointer${i === sel ? ";fill:var(--red)" : ""}">${esc(w)}</text>`;
    });
    const L = name === "yhvh" ? ["י", "1", "ו", "2"] : ["א", "1", "י", "2"];
    s += `<text x="${cx}" y="${cy + 14}" font-size="${Math.min(46, W / 12)}" font-weight="900" text-anchor="middle">${sub(L)}</text>`;
    s += `<text x="${cx}" y="${cy + 40}" font-size="13" text-anchor="middle" class="lbl">${shown} מתוך 12</text></svg>`;
    box.innerHTML = s;
  }
  box.addEventListener("click", e => { const t = e.target.closest("text[data-i]"); if (!t) return; sel = +t.dataset.i; draw();
    const w = words()[sel], [p1, p2] = parents(w);
    $("#twelve-read").innerHTML = `<span class="w L">${esc(w)}</span>, התיבה ה־${sel + 1} בעמוד: מן <span class="L">${subH(p1)}</span> ומן <span class="L">${subH(p2)}</span>. ערכה ${gem(w)}.`; });
  const build = () => { stop(); shown = 0; sel = -1; draw(); let i = 0; const t = setInterval(() => { shown = ++i; draw(); if (i >= 12) clearInterval(t); }, still ? 0 : 260); stop = () => clearInterval(t); };
  seg("#twelve-name", v => { name = v; build(); $("#twelve-read").textContent = v === "yhvh" ? "בחר תיבה כדי לראות את שני הסדרים שהיא באה מהם." : "גם באהי״ה ה׳ כפולה: אותה צורה, אות, ה׳, אות, ה׳, וי״ב סדרים."; });
  $("#twelve-play").onclick = build;
  onSize(box, w => { W = w - 2; draw(); });
  build();
}

// ---- 2. the weave ---------------------------------------------------------------------------
function initWeave() {
  const vEl = $("#verses");
  vEl.innerHTML = D.verses.map((v, vi) => {
    let n = 0;
    const words = v.words.map(w => `<span class="wd">${[...w].map(ch => `<span class="lt" data-v="${vi}" data-i="${n++}">${esc(ch)}</span>`).join("")}</span>`).join(" ");
    const how = vi === 1 ? "מן הסוף אל ההתחלה" : "מן ההתחלה";
    return `<div class="verse"><h4>${esc(v.n)}: ${how}</h4>${words}</div>`;
  }).join("");
  const lts = [0, 1, 2].map(vi => $$(`.lt[data-v="${vi}"]`, vEl));
  const cells = grid72($("#weave-grid"), D.n72);
  let k = 3, dir = "weave", timer = 0;
  const kIn = $("#weave-k"), kOut = $("#weave-ko");
  function render() {
    kIn.value = k; kOut.textContent = k;
    const ia = k - 1, ib = 72 - k;
    lts[0].forEach((s, i) => { s.className = "lt" + (i === ia ? " on" : i < ia ? " done" : ""); s.style.opacity = dir === "unweave" && i > ia ? .18 : 1; });
    lts[1].forEach((s, i) => { s.className = "lt" + (i === ib ? " on" : i > ib ? " done" : ""); s.style.opacity = dir === "unweave" && i < ib ? .18 : 1; });
    lts[2].forEach((s, i) => { s.className = "lt" + (i === ia ? " on" : i < ia ? " done" : ""); s.style.opacity = dir === "unweave" && i > ia ? .18 : 1; });
    cells.forEach((c, i) => { c.classList.toggle("cur", i === ia); c.classList.toggle("empty", dir === "weave" && i > ia); });
    const nm = D.n72[ia], tile = (ch, l) => `<div class="tile"><b>${esc(ch)}</b><small>${l}</small></div>`;
    $("#compose").innerHTML = tile(VA[ia], `ויסע, אות ${k}`) + tile(VB[ib], `ויבא, ${k} מן הסוף`) + tile(VC[ia], `ויט, אות ${k}`) +
      `<span class="eq">=</span><div class="tile res"><b>${esc(fin(nm))}</b><small>השם ה־${k}</small></div>`;
    const w = i => D.verses[i].words;
    $("#weave-read").innerHTML = `<span class="w L">${esc(fin(nm))}</span> = ${gem(nm)}. ${esc(nm[0])} מן ״${esc(w(0)[wordOf[0][ia]])}״, ${esc(nm[1])} מן ״${esc(w(1)[wordOf[1][ib]])}״, ${esc(nm[2])} מן ״${esc(w(2)[wordOf[2][ia]])}״.`;
  }
  const stopPlay = () => { clearInterval(timer); timer = 0; $("#weave-play").textContent = "נגן"; };
  $("#weave-play").onclick = () => { if (timer) return stopPlay(); if (k >= 72) k = 0; $("#weave-play").textContent = "עצור";
    timer = setInterval(() => { k++; render(); if (k >= 72) stopPlay(); }, still ? 30 : 420); };
  kIn.oninput = () => { stopPlay(); k = +kIn.value; render(); };
  seg("#weave-dir", v => { dir = v; render(); });
  cells.forEach((c, i) => c.onclick = () => { stopPlay(); k = i + 1; render(); });
  render();
}

// ---- 3. the 54 ------------------------------------------------------------------------------
function initF54() {
  const rows = []; for (let r = 0; r < 9; r++) rows.push(base(D.n72.slice(8 * r, 8 * r + 8).join("")));
  const lg = $("#lg54");
  lg.innerHTML = rows.map((row, r) => [...row].map((ch, j) => `<span data-r="${r}" data-j="${j}" class="${j % 3 === 0 ? "g" : ""}${r === 2 || r === 5 ? " rowband" : ""}">${esc(ch)}</span>`).join("")).join("");
  const cell = (r, j) => lg.children[24 * r + j];
  const list = $("#f54-list"), over = $("#over54"), fig = $("#f-f54");
  list.innerHTML = D.f54.map((e, i) => `<button data-i="${i}" class="${e.orbit ? "" : "off"}" title="פסקה ${paraNo(e.p)}">${esc(fin(e.w))}</button>`).join("");
  const chips = $$("button", list);
  let sel = 0, timer = 0, used = new Set();
  function overlay() {
    const fb = fig.getBoundingClientRect(); over.setAttribute("viewBox", `0 0 ${fb.width} ${fb.height}`);
    const ctr = (r, j) => { const b = cell(r, j).getBoundingClientRect(); return [b.left - fb.left + b.width / 2, b.top - fb.top + b.height / 2]; };
    let s = "";
    if ($("#f54-mirror").checked) {
      const a = cell(0, 11).getBoundingClientRect(), b = cell(8, 12).getBoundingClientRect(), m = cell(4, 0).getBoundingClientRect(), z = cell(4, 23).getBoundingClientRect();
      const x = (a.left - fb.left), y = m.top - fb.top + m.height / 2;
      s += `<line x1="${x}" y1="${a.top - fb.top - 4}" x2="${x}" y2="${b.bottom - fb.top + 4}" stroke="var(--blue)" stroke-dasharray="5 5" stroke-width="1.5"/>`;
      s += `<line x1="${z.left - fb.left - 4}" y1="${y}" x2="${m.right - fb.left + 4}" y2="${y}" stroke="var(--blue)" stroke-dasharray="5 5" stroke-width="1.5"/>`;
    }
    if (sel >= 0) {
      const pts = D.f54[sel].cells.map(([r, j]) => ctr(r, j));
      const c0 = pts.reduce((a, p) => [a[0] + p[0] / 4, a[1] + p[1] / 4], [0, 0]);
      pts.sort((p, q) => Math.atan2(p[1] - c0[1], p[0] - c0[0]) - Math.atan2(q[1] - c0[1], q[0] - c0[0]));
      s += `<polygon points="${pts.map(p => p.join(",")).join(" ")}" fill="none" stroke="var(--red)" stroke-width="2"/>`;
    }
    over.innerHTML = s;
  }
  function show(i) {
    sel = i; const e = D.f54[i];
    $$("span", lg).forEach(s => { s.classList.remove("on", "src"); s.classList.toggle("used", used.has(s.dataset.r + "," + s.dataset.j)); });
    e.cells.forEach(([r, j]) => { cell(r, j).classList.add("on"); const c0 = j - j % 3; for (let k = 0; k < 3; k++) cell(r, c0 + k).classList.add("src"); });
    chips.forEach((b, k) => { b.classList.toggle("on", k === i); b.classList.toggle("done", used.size > 0 && k < i); });
    $("#f54-read").innerHTML = `<span class="w L">${esc(fin(e.w))}</span> (פסקה ${paraNo(e.p)}): ` + e.parts.map(([l, n]) => `${esc(l)}׳ של ${esc(fin(n))}`).join(", ") + ". " +
      (e.orbit ? "ארבע משבצות שעומדות זו כנגד זו בשתי המראות." : "לא ממסלול של המראות: אחת מעשר המלים שעוד לא נמצא להן כלל.") + (used.size ? ` נלקחו ${used.size} מתוך 216.` : "");
    overlay();
  }
  const stop = () => { clearInterval(timer); timer = 0; $("#f54-play").textContent = "כל הנ״ד"; };
  $("#f54-play").onclick = () => { if (timer) return stop(); used = new Set(); let i = 0; $("#f54-play").textContent = "עצור";
    const step = () => { D.f54[i].cells.forEach(([r, j]) => used.add(r + "," + j)); show(i); if (++i >= 54) stop(); };
    step(); timer = setInterval(step, still ? 20 : 380); };
  $("#f54-clear").onclick = () => { stop(); used = new Set(); show(sel); };
  $("#f54-mirror").onchange = overlay;
  list.onclick = e => { const b = e.target.closest("button"); if (b) { stop(); show(+b.dataset.i); } };
  lg.onclick = e => { const s = e.target.closest("span"); if (!s) return; const key = [+s.dataset.r, +s.dataset.j];
    const i = D.f54.findIndex(x => x.cells.some(c => c[0] === key[0] && c[1] === key[1])); if (i >= 0) { stop(); show(i); } };
  onSize(fig, overlay);
  show(0);
}

// ---- 4. the grid and the houses ----------------------------------------------------------------
function initGrid() {
  const cells = grid72($("#grid72"), D.n72);
  const houseOf = i => { const r = Math.floor(i / 8), c = i % 8, b = Math.floor(r / 3); return { b, c, h: 8 * b + c, cells: [0, 1, 2].map(k => 8 * (3 * b + k) + c) }; };
  function shade() { const on = $("#grid-houses").checked; cells.forEach((el, i) => { const { b, c } = houseOf(i); el.style.background = on && (b + c) % 2 ? "var(--band)" : ""; }); }
  function show(i) {
    const H = houseOf(i), nm = D.n72[i], ib = 71 - i, w = v => D.verses[v].words;
    cells.forEach((el, k) => { el.classList.toggle("sel", k === i); el.classList.toggle("house", H.cells.includes(k)); });
    const hn = H.cells.map(k => fin(D.n72[k]));
    $("#grid-read").innerHTML = `<p><span class="w L">${esc(fin(nm))}</span>, השם ה־${i + 1}, ערכו ${gem(nm)}.</p>` +
      `<p>${esc(nm[0])} מויסע, האות ה־${i + 1} (״${esc(w(0)[wordOf[0][i]])}״); ${esc(nm[1])} מויבא, האות ה־${i + 1} מן הסוף (״${esc(w(1)[wordOf[1][ib]])}״); ${esc(nm[2])} מויט, האות ה־${i + 1} (״${esc(w(2)[wordOf[2][i]])}״).</p>` +
      `<p>הבית ה־${H.h + 1}, ברצועה ה־${H.b + 1}: <span class="L">${hn.map(esc).join(" · ")}</span>, תשע אותיות, ${hn.reduce((a, x) => a + gem(x), 0)} במספרן.</p>`;
  }
  cells.forEach((el, i) => el.onclick = () => show(i));
  $("#grid-houses").onchange = shade; shade(); show(0);
}

// ---- 5. the ten names ---------------------------------------------------------------------------
function initTen() {
  const UND = new Set([2, 4, 6, 8]);
  const disp = k => { const T = D.ten[k]; if (!UND.has(k)) return T.slice(); const out = [];
    for (let b = 0; b < 3; b++) for (let r = 0; r < 3; r++) for (let c = 0; c < 8; c++) out.push(T[3 * (8 * b + c) + r]); return out; };
  // reading index of a word → display index
  const toDisp = (k, wi) => { if (!UND.has(k)) return wi; const h = Math.floor(wi / 3), r = wi % 3, b = Math.floor(h / 8), c = h % 8; return 8 * (3 * b + r) + c; };
  const fromDisp = (k, di) => { if (!UND.has(k)) return di; const row = Math.floor(di / 8), c = di % 8, b = Math.floor(row / 3), r = row % 3; return 3 * (8 * b + c) + r; };
  const stepEl = $("#ten-step");
  stepEl.innerHTML = [1, 2, 3, 4, 5, 6, 7, 8, 9].map(s => `<button data-v="${s}" class="${s === 1 ? "on" : ""}">מ־${s} ל־${s + 1}</button>`).join("");
  let s = 1, A = [], B = [];
  const head = k => `השם ${ORD[k - 1]} · ${D.tenKind[k]} · גרוס עמ׳ ${D.tenPage[k]}`;
  function clear() { [...A, ...B].forEach(c => { c.classList.remove("hl", "hr", "sel"); $$("i", c).forEach(x => x.classList.remove("hl")); }); }
  function render() {
    $("#ten-a-h").textContent = head(s); $("#ten-b-h").textContent = head(s + 1);
    A = grid72($("#ten-a"), disp(s), { letters: true }); B = grid72($("#ten-b"), disp(s + 1), { letters: true });
    A.forEach((c, i) => c.onclick = () => pick("a", i)); B.forEach((c, i) => c.onclick = () => pick("b", i));
    pick("b", 0);
  }
  function pick(side, di) {
    clear(); const b = s + 1, read = $("#ten-read");
    if (UND.has(b)) {                                   // the understood step: a house becomes three words in its place
      const row = Math.floor(di / 8), c = di % 8, band = Math.floor(row / 3), idx = [0, 1, 2].map(r => 8 * (3 * band + r) + c);
      idx.forEach(i => { A[i].classList.add("hl"); B[i].classList.add("hr"); });
      const src = idx.map(i => fin(disp(s)[i])), dst = idx.map(i => fin(disp(b)[i]));
      read.innerHTML = `הבית ה־${8 * band + c + 1}: <span class="L">${src.map(esc).join(" ")}</span> נעשה <span class="w L">${dst.map(esc).join(" ")}</span>. אותן תשע אותיות, ועכשיו הן מלים.`;
    } else if (b === 9) {                               // the ninth: the verses straight
      const i = side === "b" ? di : di; B[i].classList.add("hr");
      const nm = D.ten[9][i];
      read.innerHTML = `התשיעי אינו יוצא מן השמיני: הוא שלשת הפסוקים ישרים. <span class="w L">${esc(fin(nm))}</span> = האות ה־${i + 1} של ויסע, של ויבא ושל ויט (${esc(nm[0])}, ${esc(nm[1])}, ${esc(nm[2])}).`;
    } else if (b === 10) {                              // the tenth: the ninth from the end
      const i = side === "b" ? di : di;
      if (i < 24) { const r = Math.floor(i / 8); for (let c = 0; c < 8; c++) { B[8 * r + c].classList.add("hr"); A[8 * (8 - r) + c].classList.add("hl"); }
        read.innerHTML = `הרצועה הראשונה של העשירי היא האחרונה של התשיעי מן הסוף: שורה ${r + 1} כאן היא שורה ${9 - r} שם, אותיותיה נעשות מלים.`; }
      else if (i >= 48) { const g = Math.floor((71 - i) / 3); for (let k = 0; k < 3; k++) { B[71 - 3 * g - k].classList.add("hr"); A[3 * g + k].classList.add("hl"); }
        read.innerHTML = `הרצועה האחרונה של העשירי היא הראשונה של התשיעי, שלשה שמות בכל פעם מן הסוף: השמות ${3 * g + 1}-${3 * g + 3} נעשים ${70 - 3 * g}-${72 - 3 * g}.`; }
      else { for (let k = 24; k < 48; k++) { B[k].classList.add("hr"); A[k].classList.add("hl"); }
        read.innerHTML = "ברצועה האמצעית אותן אותיות. סדרן לא נמצא; גרוס: ״והמעיין ינסה לסדרו לפי בינתו״."; }
    } else {                                            // the drawn step: the understood name woven as three verses
      const L = D.ten[s].join("");
      let wi = side === "b" ? di : null;
      if (side === "a") { const x = 3 * fromDisp(s, di); const band = Math.floor(x / 72), off = x % 72; wi = band === 1 ? 71 - off : off; }
      const xs = [wi, 72 + (71 - wi), 144 + wi];
      xs.forEach(x => { const d = toDisp(s, Math.floor(x / 3)); A[d].classList.add("hl"); $$("i", A[d])[x % 3].classList.add("hl"); });
      B[wi].classList.add("hr");
      read.innerHTML = `<span class="w L">${esc(fin(D.ten[b][wi]))}</span>, השם ה־${wi + 1} של ${ORD[b - 1]}: ${esc(L[xs[0]])} מן הרצועה הראשונה של ${ORD[s - 1]}, ${esc(L[xs[1]])} מן השנייה מן הסוף, ${esc(L[xs[2]])} מן השלישית. כאריגת ויסע, ויבא, ויט.`;
    }
  }
  stepEl.onclick = e => { const bt = e.target.closest("button"); if (!bt) return; $$("button", stepEl).forEach(x => x.classList.toggle("on", x === bt)); s = +bt.dataset.v; render(); };
  render();
}

// ---- 6. saying the Name ----------------------------------------------------------------------------
function initSay() {
  const P = D.points, VN = { "חולם": "חולם", "קמץ": "קמץ", "צירי": "צירי", "חיריק": "חיריק", "קבוץ": "שורק (נֻ)" };
  const MOVE = Object.fromEntries(D.head.map(h => [h.v, h]));
  const MOVE_HE = { up: "למעלה", ltr: "משמאל לימין", rtl: "מימין לשמאל", down: "למטה, כמשתחוה", fwd: "קדימה, ישר" };
  const pt = ch => ch + (ch === "ש" ? "ׁ" : "") + P[D.vowelOf[ch]];
  const lettersOf = {}; for (const [ch, v] of Object.entries(D.vowelOf)) (lettersOf[v] = lettersOf[v] || []).push(ch);
  $("#say-vowels").innerHTML = `<tr><th>הנקודה</th><th>האותיות</th><th>הראש</th></tr>` + D.head.map(h =>
    `<tr><td class="L">${esc(VN[h.v])}</td><td class="L">${lettersOf[h.v].map(c => esc(pt(c))).join(" ")}</td><td>${MOVE_HE[h.m]}<br><small class="L">״${esc(h.q.t)}״ (פסקה ${paraNo(h.q.a)})</small></td></tr>`).join("");
  const svg = $("#say-head");
  svg.innerHTML = `<g class="lbl" font-size="13" text-anchor="middle"><text x="0" y="-104" class="lbl">מעלה</text><text x="0" y="116" class="lbl">מטה</text><text x="-102" y="4" class="lbl">שמאל</text><text x="102" y="4" class="lbl">ימין</text></g>
    <path id="say-arrow" class="ink" stroke-width="2" d="" marker-end="url(#ah)"/>
    <defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="var(--red)"/></marker></defs>
    <g class="head" id="say-hg"><ellipse cx="-50" cy="6" rx="9" ry="16" class="face"/><ellipse cx="50" cy="6" rx="9" ry="16" class="face"/><circle r="50" class="face"/><path d="M-30 -30 Q0 -48 30 -30" class="ink" stroke-width="1.2"/><path d="M-18 48 L-20 80 M18 48 L20 80" class="ink" stroke-width="2"/></g>`;
  const hg = $("#say-hg"), arrow = $("#say-arrow");
  const START = { up: "translate(0px,0px)", down: "translate(0px,0px)", ltr: "translate(-34px,0px)", rtl: "translate(34px,0px)", fwd: "scale(1)" };
  const END = { up: "translate(0px,-34px)", down: "translate(0px,30px) scale(.97)", ltr: "translate(34px,0px)", rtl: "translate(-34px,0px)", fwd: "scale(.8)" };
  const ARROW = { up: "M70 40 L70 -60", down: "M70 -40 L70 60", ltr: "M-60 -78 L60 -78", rtl: "M60 -78 L-60 -78", fwd: "M80 60 L80 60" };
  let verse = 0, pos = 0, timer = 0, pace = 4;
  const names = () => D.n72.slice(24 * verse, 24 * verse + 24);
  function render(move) {
    const ns = names(), ni = Math.floor(pos / 3), li = pos % 3, g = Math.floor(ni / 6), six = ns.slice(6 * g, 6 * g + 6);
    $("#say-row").innerHTML = six.map((n, k) => `<span class="nm">${[...n].map((ch, j) => { const at = 18 * g + 3 * k + j; return `<i class="${at === pos ? "on" : at < pos ? "past" : ""}">${esc(pt(ch))}</i>`; }).join("")}</span>`).join("");
    const ch = ns[ni][li], v = D.vowelOf[ch], m = MOVE[v].m;
    $("#say-letter").innerHTML = `${esc(pt(ch))}<small>${esc(VN[v])} · ${MOVE_HE[m]}</small>`;
    $("#say-count").textContent = `נשימה ${pos % 18 + 1} מתוך 18 · השם ${ni + 1} מתוך 24 · פסוק ${["א", "ב", "ג"][verse]}`;
    arrow.setAttribute("d", ARROW[m]);
    hg.style.transition = "none"; hg.style.transform = START[m];
    const bar = $("#say-bar"); bar.style.transition = "none"; bar.style.width = "0";
    if (move) requestAnimationFrame(() => requestAnimationFrame(() => {
      hg.style.transition = `transform ${pace * .7}s ease-in-out`; hg.style.transform = END[m];
      bar.style.transition = `width ${pace}s linear`; bar.style.width = "100%"; }));
  }
  const stop = () => { clearTimeout(timer); timer = 0; $("#say-play").textContent = "התחל"; };
  const tick = () => { render(true); timer = setTimeout(() => { pos = (pos + 1) % 72; tick(); }, pace * 1000); };
  $("#say-play").onclick = () => { if (timer) return stop(); $("#say-play").textContent = "עצור"; tick(); };
  const pIn = $("#say-pace"); pIn.oninput = () => { pace = +pIn.value; $("#say-paceo").textContent = `${pace} שניות`; };
  seg("#say-verse", v => { stop(); verse = +v; pos = 0; render(false); });
  render(false);
}

// ---- 7. the body -------------------------------------------------------------------------------------
function initBody() {
  const opts = [2, 4, 6, 8, 10].map(k => ({ k, w: D.ten[k].slice(0, 3) }));
  $("#body-house").innerHTML = opts.map((o, i) => `<button data-v="${i}" class="${i ? "" : "on"}"><span class="L">${o.w.map(fin).map(esc).join(" ")}</span></button>`).join("");
  const PART = ["ראש", "גויה", "בטן"], TP = ["הראש", "התוך", "הסוף"], COL = ["פנים", "אמצע", "אחור"], TC = ["ראש", "תוך", "סוף"];
  let cur = 0, shown = 9, timer = 0, W = 600;
  const box = $("#f-body");
  function draw() {
    const H = Math.min(560, W * 1.02), sx = W / 600, sy = H / 560, X = x => x * sx, Y = y => y * sy;
    const letters = opts[cur].w.join(""), fs = Math.max(20, 30 * Math.min(sx, sy));
    let s = `<svg width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">`;
    s += `<ellipse cx="${X(330)}" cy="${Y(110)}" rx="${X(78)}" ry="${Y(82)}" class="ink" stroke-width="2"/>`;
    s += `<path d="M${X(300)} ${Y(190)} L${X(300)} ${Y(212)} M${X(360)} ${Y(190)} L${X(360)} ${Y(212)}" class="ink" stroke-width="2"/>`;
    s += `<rect x="${X(232)}" y="${Y(212)}" width="${X(196)}" height="${Y(136)}" rx="${X(40)}" class="ink" stroke-width="2"/>`;
    s += `<path d="M${X(236)} ${Y(352)} Q${X(220)} ${Y(500)} ${X(330)} ${Y(500)} Q${X(450)} ${Y(500)} ${X(424)} ${Y(352)}" class="ink" stroke-width="2"/>`;
    s += `<path d="M${X(408)} ${Y(104)} q${X(14)} ${Y(4)} ${X(4)} ${Y(14)}" class="ink" stroke-width="2"/>`;
    const PY = [110, 280, 425], PX = [410, 330, 250];
    COL.forEach((c, ci) => s += `<text x="${X(PX[ci])}" y="${Y(22)}" font-size="${Math.max(13, 15 * sx)}" text-anchor="middle" class="lbl">${c}</text>`);
    PART.forEach((p, pi) => s += `<text x="${X(560)}" y="${Y(PY[pi]) + 6}" font-size="${Math.max(14, 18 * sx)}" font-weight="700" text-anchor="middle">${p}</text>`);
    s += `<text x="${X(470)}" y="${Y(60)}" font-size="${Math.max(12, 13 * sx)}" class="lbl" text-anchor="middle">פונה למזרח</text>`;
    D.body.forEach((b, i) => {
      const x = X(PX[b.c]), y = Y(PY[b.r]), on = i < shown, now = i === shown - 1;
      s += `<circle cx="${x}" cy="${y}" r="${Math.max(17, 24 * sx)}" class="dot${now ? " on" : ""}"/>`;
      if (on) { s += `<text x="${x}" y="${y + fs * .36}" font-size="${fs}" font-weight="700" text-anchor="middle"${now ? ' class="red"' : ""}>${esc(letters[i])}</text>`;
        s += `<text x="${x + Math.max(19, 26 * sx)}" y="${y - Math.max(14, 20 * sx)}" font-size="13" class="lbl" text-anchor="middle">${i + 1}</text>`; }
    });
    box.innerHTML = s + "</svg>";
    const letters2 = opts[cur].w.join("");
    const lines = D.body.slice(0, shown).map((b, i) => `${i + 1}. <b class="L">${esc(letters2[i])}</b> ב${TC[b.c]} ${TP[b.r]} (${COL[b.c]} ה${PART[b.r]}), פסקה ${paraNo(b.a)}`);
    $("#body-read").innerHTML = lines.slice(-3).join("<br>") + (cur === 0 && shown >= 6 ? "<br><small>בנקודה 6 ההעתקה כותבת ו׳; הבית דורש ז׳.</small>" : "");
  }
  const play = () => { clearInterval(timer); shown = 0; draw(); timer = setInterval(() => { shown++; draw(); if (shown >= 9) clearInterval(timer); }, still ? 0 : 750); };
  seg("#body-house", v => { cur = +v; play(); });
  $("#body-play").onclick = play;
  onSize(box, w => { W = w - 2; draw(); });
}

// ---- 8. the seals --------------------------------------------------------------------------------------
function initSeals() {
  const ENDS = ["up", "down", "front", "back", "right", "left"];
  const NAME = { up: "מעלה · רום", down: "מטה · תחת", front: "פנים · מזרח", back: "אחור · מערב", right: "ימין · דרום", left: "שמאל · צפון" };
  const VEC = { up: [0, -1], down: [0, 1], right: [1, 0], left: [-1, 0], front: [.62, -.5], back: [-.62, .5] };
  const AX = [["up", "down"], ["front", "back"], ["right", "left"]];
  const READ = {
    straight: "הצורה הישרה כפי שגרוס מדפיס (עמ׳ פז), כספר יצירה שאבולעפיה מעתיק: בכל ציר שני הקצוות פותחים באותה אות.",
    inverted: "הצורה ההפוכה (פסקאות 204-209): כל חותם עובר אל הקצה שכנגדו, ושוב בכל ציר אות אחת פותחת.",
    full: "עם ה׳ אחרי כל חותם: ששה מתוך י״ב צירופי יהו״ה, אלה שמסתיימים בה׳.",
    gra: "ספר יצירה שבספרייה, נוסח הגר״א (א:יג): פנים ואחור מתחלפים לעומת אבולעפיה. זה הבדל של נוסחאות.",
    typed: "הצורה הישרה שבהעתקה (פסקאות 199-201): שני קצות הציר אינם פותחים באותה אות. אבל ההפוכה שבהעתקה היא ההפוכה של גרוס, ולכן הישרה שבה היא שיבוש של המעתיק." };
  let mode = "straight", pos = {}, W = 600, stop = () => {};
  const box = $("#f-seals");
  const geo = () => { const H = Math.min(520, W * .9), cx = W / 2, cy = H / 2 + 6, L = Math.min(W * .36, H * .4); return { H, cx, cy, L }; };
  const at = (end, g) => [g.cx + VEC[end][0] * g.L, g.cy + VEC[end][1] * g.L];
  const word = (m, end) => m === "full" ? D.seals.full[end] : D.seals[m][end];
  function draw(t = 1, from = null) {
    const g = geo(); let s = `<svg width="${W}" height="${g.H}" viewBox="0 0 ${W} ${g.H}">`;
    AX.forEach(([a, b]) => { const p = at(a, g), q = at(b, g); s += `<line x1="${p[0]}" y1="${p[1]}" x2="${q[0]}" y2="${q[1]}" class="ln" stroke-width="2"/>`; });
    const fs = Math.max(22, Math.min(34, W / 17));
    ENDS.forEach(e => { const p = at(e, g), lx = p[0] + VEC[e][0] * 8, ly = p[1] + VEC[e][1] * 8 + (VEC[e][1] >= 0 ? fs * .9 : -fs * 1.05);
      s += `<text x="${lx}" y="${ly}" font-size="13" text-anchor="middle" class="lbl halo">${NAME[e]}</text>`; });
    const m = mode, same = {}; AX.forEach(([a, b]) => same[a] = same[b] = word(m, a)[0] === word(m, b)[0]);
    ENDS.forEach(e => {
      const w = word(m, e), key = w.slice(0, 3), to = at(e, g), fr = from && from[key] ? from[key] : to;
      const x = fr[0] + (to[0] - fr[0]) * t, y = fr[1] + (to[1] - fr[1]) * t; pos[key] = to;
      const first = `<tspan class="${same[e] ? "red" : "blue"}">${esc(w[0])}</tspan>${esc(w.slice(1))}`;
      s += `<text x="${x}" y="${y + fs * .36}" font-size="${fs}" font-weight="700" text-anchor="middle" class="halo">${first}</text>`;
    });
    s += `<circle cx="${g.cx}" cy="${g.cy}" r="4" fill="var(--ink)"/></svg>`;
    box.innerHTML = s;
  }
  seg("#seal-mode", v => { const from = { ...pos }; mode = v; stop(); $("#seal-read").textContent = READ[v]; stop = animate(900, t => draw(t, from)); });
  $("#seal-read").textContent = READ.straight;
  onSize(box, w => { W = w - 2; draw(); });
}

// ---- 9. the twelve circles ------------------------------------------------------------------------------
function initCircles() {
  const LET = ["א", "ב", "ג", "ד", "ה", "ו", "ז", "ח", "ט", "י", "יא", "יב"];
  let name = "yhvh", ci = 0, phase = 0, selw = 0, W = 600, stop = () => {};
  const words = () => name === "yhvh" ? D.twelve : D.ehyeh, offs = () => D.circles[name];
  const box = $("#f-circles");
  function draw() {
    const H = Math.min(W, 560), cx = W / 2, cy = H / 2, R = Math.max(60, Math.min(W, H) / 2 - 36), fs = Math.max(15, Math.min(24, W / 24));
    const ws = words(); let s = `<svg width="${W}" height="${H}" viewBox="0 0 ${W} ${H}"><circle cx="${cx}" cy="${cy}" r="${R}" class="ln" stroke-width="1.5"/>`;
    for (let k = 0; k < 12; k++) { const a = (-90 + k * 30) * Math.PI / 180;
      s += `<text x="${cx + (R + 22) * Math.cos(a)}" y="${cy + (R + 22) * Math.sin(a) + 5}" font-size="13" text-anchor="middle" class="lbl">${k + 1}</text>`; }
    ws.forEach((w, j) => { const a = (-90 + (j - phase) * 30) * Math.PI / 180, x = cx + (R - fs * 1.4) * Math.cos(a), y = cy + (R - fs * 1.4) * Math.sin(a);
      s += `<text x="${x}" y="${y + fs * .36}" font-size="${fs}" font-weight="700" text-anchor="middle" data-j="${j}" style="cursor:pointer" class="${j === selw ? "red" : ""}">${esc(w)}</text>`; });
    s += `<text x="${cx}" y="${cy - 4}" font-size="${Math.min(40, W / 14)}" font-weight="900" text-anchor="middle">עיגול ${LET[ci]}</text>`;
    s += `<text x="${cx}" y="${cy + 24}" font-size="14" text-anchor="middle" class="lbl">מתחיל ב${esc(ws[offs()[ci]])} · 12 × 26 = 312</text></svg>`;
    box.innerHTML = s;
  }
  function table() {
    const ws = words();
    $("#circ-table").innerHTML = `<tr><th></th>${LET.map((_, k) => `<th>${k + 1}</th>`).join("")}</tr>` + LET.map((l, r) =>
      `<tr class="${r === ci ? "on" : ""}"><th>${l}</th>${ws.map((_, k) => { const j = (k + offs()[r]) % 12; return `<td class="${j === selw ? "w" : ""}" data-j="${j}">${esc(ws[j])}</td>`; }).join("")}</tr>`).join("");
    const extra = name === "ehyeh" ? " בעמודי גרוס העיגולים ה׳ ו־ו׳ הם הסיבובים התשיעי והעשירי, וז׳ עד י׳ החמישי עד השמיני." : "";
    $("#circ-read").textContent = `עיגול ${LET[ci]} מתחיל בתיבה ה־${offs()[ci] + 1}. התיבה ${words()[selw]} עומדת בכל עיגול במקום אחר.${extra}`;
  }
  const go = i => { const from = phase, to = offs()[i]; ci = i; stop(); let d = to - from; if (d < 0) d += 12;
    stop = animate(500 + 120 * d, t => { phase = (from + d * t) % 12; draw(); }, () => { phase = to; draw(); }); table(); };
  $("#circ-next").onclick = () => go((ci + 1) % 12);
  seg("#circ-name", v => { name = v; ci = 0; phase = 0; draw(); table(); });
  box.addEventListener("click", e => { const t = e.target.closest("text[data-j]"); if (t) { selw = +t.dataset.j; draw(); table(); } });
  $("#circ-table").onclick = e => { const td = e.target.closest("td[data-j]"); if (td) { selw = +td.dataset.j; draw(); table(); } else { const tr = e.target.closest("tr"); const r = [...$("#circ-table").rows].indexOf(tr) - 1; if (r >= 0) go(r); } };
  onSize(box, w => { W = w - 2; draw(); });
  table();
}

// ---- 10. the reckonings ------------------------------------------------------------------------------------
function initReckon() {
  const bar = (sd, max) => {
    const w = 100 * sd.v / max;
    if (sd.how === "n") return `<div class="bar" style="width:${w}%"><span class="n" style="width:100%">${esc(sd.l)}</span></div>`;
    const parts = sd.how === "sum" ? sd.parts.flat() : sd.parts;
    return `<div class="bar" style="width:${w}%">${parts.map(([l, v]) => `<span style="width:${100 * v / sd.v}%" title="${esc(l)} = ${v}">${v / sd.v > .06 ? esc(l) : ""}</span>`).join("")}</div>`;
  };
  $("#reck-list").innerHTML = D.reck.map(r => { const max = Math.max(...r.s.map(x => x.v));
    return `<div class="rcard"><h4>פסקה ${paraNo(r.a)} · <span class="L">״${esc(r.t)}״</span></h4>${r.s.map(sd =>
      `<div class="rside"><span class="lab">${esc(sd.how === "n" ? "" : finAll(sd.l))}${sd.how === "a1000" ? " <small class=\"lbl\">(א׳ אלף)</small>" : sd.how === "sq" ? " <small>מרובע</small>" : ""}</span>${bar(sd, max)}<span class="num">${sd.v}</span></div>`).join("")}${r.note ? `<p class="rnote">${esc(r.note)}</p>` : ""}</div>`; }).join("");
  // the calculator
  const known = new Map();
  const add = (w, where) => { const v = gem(w); if (!known.has(v)) known.set(v, new Set()); known.get(v).add(finAll(w)); };
  D.reck.forEach(r => r.s.forEach(sd => { if (sd.how === "w") add(sd.l); }));
  D.n72.forEach(n => add(n));
  const sys = w => { const L = [...w].filter(c => val(c));
    return [["רגיל", L.reduce((a, c) => a + val(c), 0)], ["סופיות כמאות", L.reduce((a, c) => a + (D.bigValue[c] || val(c)), 0)],
      ["מרובע", L.reduce((a, c) => a + val(c) ** 2, 0)], ["משולש", L.reduce((a, c, i) => a + L.slice(0, i + 1).reduce((x, y) => x + val(y), 0), 0)]]; };
  const inp = $("#calc-in");
  const calc = () => { const w = inp.value.trim(), S = sys(w);
    $("#calc-out").innerHTML = S.map(([n, v]) => `<div><small>${n}</small><b>${v}</b></div>`).join("");
    const same = [...(known.get(S[0][1]) || [])].filter(x => base(x.replace(/ /g, "")) !== base(w.replace(/ /g, "")));
    $("#calc-match").innerHTML = w ? (same.length ? `שוה במספר ל: ${same.map(x => `<span class="L">${esc(x)}</span>`).join(" · ")}` : "אין בחשבונות שבספר ובשמות ע״ב מלה אחרת במספר הזה.") : ""; };
  inp.oninput = calc; calc();
  // combinations: the same letters in another order
  const list = $("#ana-list");
  list.innerHTML = D.ana.map((a, i) => `<div class="ana" data-i="${i}"><h4>פסקה ${paraNo(a.a)}${a.note ? " · " + esc(a.note) : ""}</h4><div class="tiles"></div><div class="ctl"><button>צרף</button><span class="form"></span></div></div>`).join("");
  $$(".ana", list).forEach(card => {
    const a = D.ana[+card.dataset.i], tl = $(".tiles", card), forms = a.f.map(f => base(f));
    const letters = [...forms[0].replace(/ /g, "")];
    tl.innerHTML = letters.map(() => `<span></span>`).join("");
    const tiles = $$("span", tl); let fi = 0;
    const place = () => {
      const f = forms[fi], used = new Set(); let x = 0;
      [...f].forEach((ch, k) => {
        if (ch === " ") { x += 12; return; }
        const t = letters.findIndex((c, ti) => c === ch && !used.has(ti)); used.add(t);
        const last = k === f.length - 1 || f[k + 1] === " ";
        tiles[t].textContent = last ? fin(ch) : ch; tiles[t].style.right = "0"; tiles[t].style.transform = `translateX(${-x}px)`; x += 31;
      });
      $(".form", card).innerHTML = a.f.map((f, k) => k === fi ? `<b>${esc(finAll(f))}</b>` : esc(finAll(f))).join(" · ");
    };
    $("button", card).onclick = () => { fi = (fi + 1) % forms.length; place(); };
    place();
  });
}

// ---- stations and the router ------------------------------------------------------------------------------
const INIT = { twelve: initTwelve, weave: initWeave, f54: initF54, grid: initGrid, ten: initTen, say: initSay, body: initBody, seals: initSeals, circles: initCircles, reckon: initReckon };
const secs = $$(".station"), done = new Set();
$("#tabs").innerHTML = secs.map(s => `<a href="#${s.id.slice(2)}">${esc(s.dataset.title)}</a>`).join("");
function route() {
  const id = (location.hash || "#twelve").slice(1), name = INIT[id] ? id : "twelve";
  secs.forEach(s => s.hidden = s.id !== "s-" + name);
  $$("#tabs a").forEach(a => a.toggleAttribute("aria-current", a.getAttribute("href") === "#" + name));
  if (!done.has(name)) { done.add(name); try { INIT[name](); } catch (e) { console.error(e); } }
}
window.addEventListener("hashchange", route);
route();
}
