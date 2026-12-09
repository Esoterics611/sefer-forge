{
// The whole recitation of חיי העולם הבא (1.167-1.195), as one animation. Every letter, vowel, movement,
// point and quotation comes from data.js, which scripts/build-course-app.py asserts against the sources.
const D = window.CH, H = D.hz, Q = H.q, N = D.n72, RINGS = H.rings, ORDER = H.order, POS = H.pos;
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const esc = s => String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const FIN = { "כ": "ך", "מ": "ם", "נ": "ן", "פ": "ף", "צ": "ץ" };
const fin = w => w ? w.slice(0, -1) + (FIN[w.slice(-1)] || w.slice(-1)) : w;
const ease = t => t < .5 ? 2 * t * t : 1 - (-2 * t + 2) ** 2 / 2;
const c01 = x => Math.max(0, Math.min(1, x));
const lerp = (a, b, u) => a + (b - a) * u;
const still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
const ORD = ["הראשון", "השני", "השלישי", "הרביעי", "החמישי"];
const VN = { "חולם": "חולם", "קמץ": "קמץ", "צירי": "צירי", "חיריק": "חיריק", "קבוץ": "שורוק" };
const MOVE = Object.fromEntries(D.head.map(h => [h.v, h.m]));
const MOVE_HE = { up: "הראש למעלה", ltr: "הראש משמאל לימין", rtl: "הראש מימין לשמאל", down: "הראש למטה", fwd: "הראש קדימה" };
const shin = ch => ch === "ש" ? "ׁ" : "";
const pointed = (shown, ch) => shown + shin(ch) + D.points[D.vowelOf[ch]];
const qh = (q, cls = "") => `<blockquote class="q ${cls}">״${esc(q.t)}״ <cite>פסקה ${esc(q.a.split(".")[1])}</cite></blockquote>`;
const form = (w, ri) => ri === 0 ? `<b>${esc(w[0])}</b>${esc(w.slice(1))}` : `${esc(w.slice(0, -1))}<b>${esc(w.slice(-1))}</b>`;
const pname = (ri, r, c) => `${esc(POS[c])} ${form(RINGS[ri].forms[r], ri)}`;
const opening = ri => RINGS[ri].houses[0].map(fin).join(" ");

// ---- the sequence ------------------------------------------------------------------------------------
const steps = [];
steps.push({ k: "card", id: "introA" });
for (let v = 0; v < 3; v++) {
  steps.push({ k: "card", id: "verse", v });
  for (let n = 24 * v; n < 24 * v + 24; n++) for (let j = 0; j < 3; j++) {
    const ch = N[n][j], vw = D.vowelOf[ch];
    steps.push({ k: "a", v, n, j, ch, vw, m: MOVE[vw] });
  }
}
steps.push({ k: "card", id: "doneA" });
steps.push({ k: "card", id: "introB" });
RINGS.forEach((R, ri) => {
  steps.push({ k: "card", id: "ring", ri });
  R.houses.forEach((ws, h) => { const L = [...ws.join("")];
    ORDER.forEach(([r, c], p) => steps.push({ k: "b", ri, h, p, ch: L[p], vw: D.vowelOf[L[p]], r, c, ws })); });
});
steps.push({ k: "card", id: "end" });
const LETTERS = steps.filter(s => s.k !== "card").length;   // 216 + 1080
const before = []; { let n = 0; steps.forEach((s, i) => { before[i] = n; if (s.k !== "card") n++; }); }
const firstOf = (pred) => steps.findIndex(pred);

// ---- settings, remembered in this browser ------------------------------------------------------------
const S = { B: 5, R: 1 };
let i = 0, t = 0, playing = false, shown = -1, ph = "";
try { const o = JSON.parse(localStorage.getItem("hazkara-v1") || "{}");
  if (o.B >= 1 && o.B <= 10) S.B = o.B; if ([0, 1, 2, 3].includes(o.R)) S.R = o.R; if (o.i >= 0 && o.i < steps.length) i = o.i; } catch (e) { /* none kept */ }
const save = () => { try { localStorage.setItem("hazkara-v1", JSON.stringify({ i, B: S.B, R: S.R })); } catch (e) { /* not kept */ } };
const OPEN = .2, RET = .3, HOLD = .15;
function dur(s) {
  if (s.k === "a") return S.B * (OPEN + 1 + RET + S.R);
  if (s.k === "b") return S.B * 1.15;
  const long = s.id === "introA" || s.id === "introB" || (s.id === "ring" && s.ri === 0);
  return long ? Math.max(14, 2.5 * S.B) : Math.max(8, 1.6 * S.B);
}

// ---- the head, from above and from the side ----------------------------------------------------------
const vt = $("#v-top"), vs = $("#v-side");
vt.innerHTML = `<path d="M0 -94 L0 -114 M-5 -108 L0 -115 L5 -108" class="ink" stroke-width="1.6" style="stroke:var(--blue)"/><text x="-28" y="-101" font-size="13" class="east" text-anchor="middle">מזרח</text>
  <text x="-86" y="26" font-size="13" class="lbl" text-anchor="middle">שמאל</text><text x="86" y="26" font-size="13" class="lbl" text-anchor="middle">ימין</text>
  <path id="t-trace" class="trace"/>
  <ellipse cx="0" cy="66" rx="80" ry="27" class="shade"/>
  <g id="t-head"><line id="t-ray" x1="0" y1="-46" x2="0" y2="-100" class="ray"/>
    <ellipse cx="-34" cy="0" rx="6" ry="11" class="skin"/><ellipse cx="34" cy="0" rx="6" ry="11" class="skin"/>
    <circle r="35" class="skin"/><path id="t-nose" d="M-8 -33 L0 -47 L8 -33" class="skin"/></g>`;
vs.innerHTML = `<path d="M92 -96 L114 -96 M108 -101 L115 -96 L108 -91" class="ink" stroke-width="1.6" style="stroke:var(--blue)"/><text x="66" y="-91" font-size="13" class="east" text-anchor="middle">מזרח</text>
  <text x="-96" y="-88" font-size="13" class="lbl" text-anchor="middle">מעלה</text><text x="-96" y="104" font-size="13" class="lbl" text-anchor="middle">מטה</text>
  <path id="s-trace" class="trace"/>
  <path d="M-64 108 Q-62 58 -24 50 L30 50 Q66 58 70 108 Z" class="shade"/>
  <path d="M-12 12 L-14 52 L22 52 L18 14 Z" class="skin"/>
  <g id="s-head"><line id="s-ray" x1="50" y1="-24" x2="116" y2="-24" class="ray"/>
    <path d="M-40 -4 C-46 -52 6 -80 34 -48 C41 -40 44 -32 44 -26 L56 -12 L45 -8 C47 0 45 6 41 8 C43 12 41 17 35 19 C30 25 20 27 10 25 L8 30 L-16 30 C-30 22 -38 10 -40 -4 Z" class="skin"/>
    <ellipse cx="-4" cy="-12" rx="6.5" ry="10.5" class="skin"/>
    <circle id="s-eye-o" cx="30" cy="-27" r="3.3" style="fill:var(--ink)"/><path id="s-eye-c" d="M25 -26 Q30 -23 35 -26" class="ink" stroke-width="2"/>
    <ellipse id="s-mouth" cx="40" cy="10" rx="3.6" ry=".8" style="fill:var(--ink)"/></g>`;
const tHead = $("#t-head"), tRay = $("#t-ray"), tTrace = $("#t-trace"), tNose = $("#t-nose");
const sHead = $("#s-head"), sRay = $("#s-ray"), sTrace = $("#s-trace"), eyeO = $("#s-eye-o"), eyeC = $("#s-eye-c"), mouthE = $("#s-mouth");
const P0 = { yaw: 0, pitch: 0, fwd: 0 };
const startPose = m => ({ yaw: m === "ltr" ? -42 : m === "rtl" ? 42 : 0, pitch: 0, fwd: 0 });
const endPose = m => ({ yaw: m === "ltr" ? 42 : m === "rtl" ? -42 : 0, pitch: m === "up" ? 32 : m === "down" ? -32 : 0, fwd: m === "fwd" ? 26 : 0 });
const mix = (a, b, u) => ({ yaw: lerp(a.yaw, b.yaw, u), pitch: lerp(a.pitch, b.pitch, u), fwd: lerp(a.fwd, b.fwd, u) });
const rad = d => d * Math.PI / 180;
const topEnd = p => { const L = 100 * (.45 + .55 * Math.cos(rad(p.pitch))); return [L * Math.sin(rad(p.yaw)), 18 - p.fwd - L * Math.cos(rad(p.yaw))]; };
const sideEnd = p => { const L = 66 * (.35 + .65 * Math.cos(rad(p.yaw))), x = 50 + L, y = -24, a = rad(-p.pitch), cx = 0, cy = 18;
  return [cx + (x - cx) * Math.cos(a) - (y - cy) * Math.sin(a) + p.fwd, cy + (x - cx) * Math.sin(a) + (y - cy) * Math.cos(a)]; };
const path = pts => pts.length > 1 ? "M" + pts.map(([x, y]) => `${x.toFixed(1)} ${y.toFixed(1)}`).join(" L") : "";
function drawHead(p, eyes, mouth, m, mv) {
  tHead.setAttribute("transform", `translate(0 ${18 - p.fwd}) rotate(${p.yaw.toFixed(2)})`);
  const k = .45 + .55 * Math.cos(rad(p.pitch));
  tRay.setAttribute("y2", (-46 - 54 * k).toFixed(1)); tNose.setAttribute("transform", `scale(1 ${(.6 + .4 * k).toFixed(3)})`);
  const sq = 1 - .22 * Math.abs(Math.sin(rad(p.yaw)));
  sHead.setAttribute("transform", `translate(${p.fwd.toFixed(1)} 0) rotate(${(-p.pitch).toFixed(2)} 0 18) translate(0 -14) scale(${sq.toFixed(3)} 1) translate(0 14)`);
  sRay.setAttribute("x2", (50 + 66 * (.35 + .65 * Math.cos(rad(p.yaw)))).toFixed(1));
  eyeO.style.display = eyes > .5 ? "none" : ""; eyeC.style.display = eyes > .5 ? "" : "none";
  mouthE.setAttribute("ry", (.8 + 3.6 * mouth).toFixed(2));
  // the shape the movement draws, from where it began to where it is
  const a = startPose(m), b = endPose(m), pts = [];
  for (let k2 = 0; k2 <= 24; k2++) { const u = mv * k2 / 24; pts.push(mix(a, b, u)); }
  tTrace.setAttribute("d", m === "ltr" || m === "rtl" || m === "fwd" ? path(pts.map(topEnd)) : "");
  sTrace.setAttribute("d", m === "up" || m === "down" || m === "fwd" ? path(pts.map(sideEnd)) : "");
}

// ---- the body, nine points ---------------------------------------------------------------------------
const vb = $("#v-body"), PX = [410, 330, 250], PY = [110, 280, 425], PART = ["ראש", "גויה", "בטן"], COL = ["פנים", "אמצע", "אחור"];
const orderAt = {}; ORDER.forEach(([r, c], p) => orderAt[r + "," + c] = p);
vb.innerHTML = `<ellipse cx="330" cy="110" rx="80" ry="84" class="skin"/><path d="M408 100 q17 6 3 19" class="ink" stroke-width="2"/>
  <path d="M300 193 L300 212 M360 193 L360 212" class="ink" stroke-width="2"/>
  <rect x="232" y="212" width="196" height="136" rx="40" class="skin"/>
  <path d="M236 352 Q220 500 330 500 Q450 500 424 352" class="skin"/>
  ${COL.map((c, ci) => `<text x="${PX[ci]}" y="22" font-size="22" text-anchor="middle" class="lbl">${c}</text>`).join("")}
  ${PART.map((p, pi) => `<text x="555" y="${PY[pi] + 9}" font-size="26" text-anchor="middle" class="lblb">${p}</text>`).join("")}
  <path d="M482 52 L522 52 M514 45 L523 52 L514 59" class="ink" stroke-width="1.8" style="stroke:var(--blue)"/><text x="420" y="60" font-size="19" class="east" text-anchor="middle">פונה למזרח</text>
  <circle id="b-pulse" r="30" class="pulse" style="display:none"/>
  ${[0, 1, 2].map(r => [0, 1, 2].map(c => `<g><circle id="b-${r}${c}" cx="${PX[c]}" cy="${PY[r]}" r="31" class="dot"/>
    <text id="b-l${r}${c}" x="${PX[c]}" y="${PY[r] + 14}" font-size="40" text-anchor="middle" class="pl"></text>
    <text x="${PX[c] + 34}" y="${PY[r] - 26}" font-size="18" text-anchor="middle" class="lbl">${orderAt[r + "," + c] + 1}</text></g>`).join("")).join("")}`;
const bPulse = $("#b-pulse");

// ---- the circles -------------------------------------------------------------------------------------
const arc = (cx, cy, r, a0, a1) => { const p = a => [cx - r * Math.sin(rad(a)), cy - r * Math.cos(rad(a))];   // from the top to the left, as every circle (name-figures.py ring())
  const [x0, y0] = p(a0), [x1, y1] = p(a1); return `M${x0.toFixed(2)} ${y0.toFixed(2)} A${r} ${r} 0 ${a1 - a0 > 180 ? 1 : 0} 0 ${x1.toFixed(2)} ${y1.toFixed(2)}`; };
function ringSvg(n, gapAt, center, sub) {
  let s = `<svg viewBox="0 0 120 120" role="img">`;
  for (let k = 0; k < n; k++) { const a0 = 360 * k / n, a1 = 360 * (k + 1) / n, g = gapAt(k);
    s += `<path d="${arc(60, 60, 48, a0 + g, a1 - .7)}" stroke-width="13" fill="none" class="seg-todo" data-k="${k}"><title>${k + 1}</title></path>`; }
  return s + `<text x="60" y="${sub ? 60 : 66}" font-size="${sub ? 15 : 18}" text-anchor="middle" class="pl">${center}</text>${sub ? `<text x="60" y="78" font-size="10" text-anchor="middle" class="lbl">${sub}</text>` : ""}</svg>`;
}
const rings = $("#rings");
rings.innerHTML = `<figure class="rg" data-r="a">${ringSvg(72, k => k % 24 === 0 ? 2.2 : k % 6 === 0 ? 1.4 : .7, "ע״ב", "שמות")}<figcaption>שם ע״ב<br><span>שלשה פסוקים, 72 שמות</span></figcaption></figure>` +
  RINGS.map((R, ri) => `<figure class="rg" data-r="${ri}">${ringSvg(24, () => .9, esc(R.forms[0]), "24 בתים")}<figcaption>העיגול ${ORD[ri]}<br><span>${esc(opening(ri))}</span></figcaption></figure>`).join("");
const segA = $$('.rg[data-r="a"] path', rings), segR = RINGS.map((_, ri) => $$(`.rg[data-r="${ri}"] path`, rings));
segA.forEach((p, n) => p.addEventListener("click", () => jump(firstOf(s => s.k === "a" && s.n === n))));
segR.forEach((ps, ri) => ps.forEach((p, h) => p.addEventListener("click", () => jump(firstOf(s => s.k === "b" && s.ri === ri && s.h === h)))));
function markRings(s) {
  const doneA = s.k === "b" || (s.k === "card" && ["doneA", "introB", "ring", "end"].includes(s.id));
  segA.forEach((p, n) => p.setAttribute("class", doneA || (s.k === "a" && n < s.n) ? "seg-done" : s.k === "a" && n === s.n ? "seg-now" : "seg-todo"));
  const ringNow = s.k === "b" || (s.k === "card" && s.id === "ring") ? s.ri : s.id === "end" ? 5 : -1;
  segR.forEach((ps, ri) => ps.forEach((p, h) => p.setAttribute("class",
    ri < ringNow || (ri === ringNow && s.k === "b" && h < s.h) ? "seg-done" : ri === ringNow && s.k === "b" && h === s.h ? "seg-now" : "seg-todo")));
  $$(".rg", rings).forEach(f => f.classList.toggle("now", f.dataset.r === (s.k === "a" ? "a" : String(ringNow))));
}

// ---- the banners and the five ways, as the book draws them -------------------------------------------
const banners = () => { const c = H.banners.corners, pts = [[90, 60], [330, 60], [90, 230], [330, 230]];
  return `<svg viewBox="0 0 420 290" role="img" aria-label="ארבעה עיגולים של יהו״ה סביב ל״ב ע״ב">
    <path d="M90 60 L330 60 L330 230 L90 230 Z" class="ink" stroke-width="1.6"/>
    ${pts.map(([x, y], k) => `<circle cx="${x}" cy="${y}" r="44" class="skin"/><text x="${x}" y="${y + 9}" font-size="24" text-anchor="middle" class="pl">${esc(c[k])}</text>`).join("")}
    <rect x="160" y="112" width="100" height="66" class="skin"/><text x="210" y="154" font-size="24" text-anchor="middle" class="pl">${esc(H.banners.center)}</text></svg>
    <p class="lead" style="text-align:center;color:var(--mute);font-size:14px;margin:0">הציור שבספר, גרוס עמ׳ עו</p>`; };
const waysTable = ri => `<table>${RINGS.map((R, k) => `<tr class="${k === ri ? "on" : ""}">${R.forms.map(w => `<td>${form(w, k)}</td>`).join("")}</tr>`).join("")}</table>
  <p class="lead" style="text-align:center;color:var(--mute);font-size:14px;margin:0">שמות החלקים בחמש הדרכים, גרוס עמ׳ פה (הציור של פסקה 194)</p>`;

// ---- what each card says -----------------------------------------------------------------------------
function cardHtml(s) {
  const go = `<button class="go" id="go">המשך</button>`;
  if (s.id === "introA") return `<h2>ההזכרה: הדרך הראשונה</h2><p class="lead">שם בן ע״ב בשלשה פסוקים של כ״ד שמות. ששה שמות בשמונה עשרה נשימות: כל אות בנשימה אחת, על הניקוד שלה, והראש נע כצורת הניקוד.</p>${qh(Q.place)}${qh(Q.start)}${qh(Q.east)}${go}`;
  if (s.id === "verse") { const op = [Q.open1, Q.open2, Q.open3][s.v];
    return `<h2>הפסוק ${["הראשון", "השני", "השלישי"][s.v]}: השמות ${24 * s.v + 1} עד ${24 * s.v + 24}</h2><p class="big">${esc(op.t)}</p>${[[Q.six, Q.v1], [Q.v2, Q.breath], [Q.v3]][s.v].map(q => qh(q)).join("")}${go}`; }
  if (s.id === "doneA") return `<h2>השם נשלם</h2><p class="lead">ע״ב שמות, רי״ו אותיות, רי״ו נשימות.</p>${qh(Q.end72)}${qh(Q.done72)}${go}`;
  if (s.id === "introB") return `<h2>ההזכרה האחרונה: חמשת העיגולים</h2>${banners()}${qh(Q.last)}${qh(Q.banners)}${qh(Q.houses)}${go}`;
  if (s.id === "ring") return `<h2>העיגול ${ORD[s.ri]}</h2><p class="big">${esc(opening(s.ri))}</p>${waysTable(s.ri)}${qh(Q.ways, "way")}${s.ri === 4 ? qh(Q.aram, "way") : ""}${s.ri === 0 ? qh(Q.limbs) + qh(Q.nine) : ""}${go}`;
  return `<h2>נשלמו חמשת העיגולים</h2><p class="lead">בכל עיגול רי״ו אותיות, כל אחת על נקודתה; בחמשתם 1080.</p>${qh(Q.n216)}${qh(Q.all)}<button class="go" id="again">מן ההתחלה</button>`;
}

// ---- setting up a step, and drawing it at a moment ---------------------------------------------------
const stage = $(".stage"), card = $("#card"), letterEl = $("#letter"), lPt = $("#l-pt"), lBare = $("#l-bare");
const C = 2 * Math.PI * 100, bArc = $("#breath-arc"), rArc = $("#rest-arc");
bArc.style.strokeDasharray = rArc.style.strokeDasharray = `${C} ${C}`;
function setup(s) {
  const isCard = s.k === "card";
  stage.classList.toggle("carding", isCard); card.hidden = !isCard;
  markRings(s);
  if (isCard) {
    card.innerHTML = cardHtml(s);
    const go = $("#go", card); if (go) go.onclick = () => jump(i + 1);
    const ag = $("#again", card); if (ag) ag.onclick = () => jump(0);
    $("#where").innerHTML = s.id === "introA" || s.id === "verse" || s.id === "doneA" ? "הדרך הראשונה" : "הדרך האחרונה";
    $("#strip").innerHTML = ""; return;
  }
  $("#views").hidden = s.k !== "a"; vb.toggleAttribute("hidden", s.k !== "b");
  if (s.k === "a") {
    const name = N[s.n], shownCh = s.j === 2 ? fin(s.ch) : s.ch;
    lPt.textContent = pointed(shownCh, s.ch); lBare.textContent = shownCh + shin(s.ch);
    $("#pname").innerHTML = [...name].map((c, j) => j === s.j ? `<b>${esc(j === 2 ? fin(c) : c)}</b>` : esc(j === 2 ? fin(c) : c)).join("");
    $("#vname").innerHTML = `<b>${esc(VN[s.vw])}</b> · ${esc(MOVE_HE[s.m])}`;
    const g = Math.floor(s.n / 6), six = N.slice(6 * g, 6 * g + 6);
    $("#strip").innerHTML = six.map((nm, k) => `<span class="nm">${[...nm].map((c, j) => { const at = 6 * g + k, cls = at < s.n || (at === s.n && j < s.j) ? "past" : at === s.n && j === s.j ? "on" : "";
      return `<i class="${cls}">${esc(pointed(j === 2 ? fin(c) : c, c))}</i>`; }).join("")}</span>`).join("") + `<small>נשימה ${(s.n % 6) * 3 + s.j + 1} מתוך 18</small>`;
    $("#where").innerHTML = `הדרך הראשונה · הפסוק ${["הראשון", "השני", "השלישי"][s.v]} · השם <b>${s.n + 1}</b> מתוך 72 · ${esc(fin(name))}`;
  } else {
    const shownCh = s.p % 3 === 2 ? fin(s.ch) : s.ch;
    lPt.textContent = pointed(shownCh, s.ch); lBare.textContent = shownCh + shin(s.ch);
    $("#pname").innerHTML = pname(s.ri, s.r, s.c);
    $("#vname").innerHTML = `<b>${esc(VN[s.vw])}</b> · נקודה ${s.p + 1} מתוך 9`;
    let k = 0;
    $("#strip").innerHTML = s.ws.map(w => `<span class="nm">${[...w].map((c, j) => { const at = k++, cls = at < s.p ? "past" : at === s.p ? "on" : "";
      return `<i class="${cls}">${esc(pointed(j === 2 ? fin(c) : c, c))}</i>`; }).join("")}</span>`).join("") + `<small>בית ${s.h + 1} מתוך 24</small>`;
    $("#where").innerHTML = `הדרך האחרונה · העיגול ${ORD[s.ri]} (${esc(opening(s.ri))}) · בית <b>${s.h + 1}</b> מתוך 24 · ${pname(s.ri, s.r, s.c)}`;
    const L = [...s.ws.join("")];
    for (let r = 0; r < 3; r++) for (let c = 0; c < 3; c++) {
      const p = orderAt[r + "," + c], dot = $(`#b-${r}${c}`), tx = $(`#b-l${r}${c}`);
      dot.setAttribute("class", "dot" + (p < s.p ? " said" : p === s.p ? " now" : ""));
      tx.setAttribute("class", "pl" + (p === s.p ? " now" : "")); tx.textContent = p <= s.p ? (p % 3 === 2 ? fin(L[p]) : L[p]) : "";
    }
    bPulse.setAttribute("cx", PX[s.c]); bPulse.setAttribute("cy", PY[s.r]);
  }
  ph = "";
}
const PHASE = {
  a: { open: s => s.m === "ltr" ? "פתיחה: הראש אל צד שמאל" : s.m === "rtl" ? "פתיחה: הראש אל צד ימין" : "פתיחה: הראש ישר, הפנים אל המזרח",
       say: () => "הזכרת האות: נשימה אחת נמשכת עם הניקוד", hold: s => s.m === "up" ? "השלמת הנשימה, הראש נשאר למעלה" : "השלמת הנשימה",
       ret: s => s.m === "ltr" ? "חזרה אל המזרח, והשתחוויה מעט" : "חזרה אל המזרח",
       rest: () => S.R ? `מנוחה בין אות לאות: ${S.R === 1 ? "נשימה אחת" : S.R === 2 ? "שתי נשימות" : "שלש נשימות"}` : "" },
  b: { place: s => `המקום: ${pname(s.ri, s.r, s.c)}`, letter: s => `האות: ${esc(s.p % 3 === 2 ? fin(s.ch) : s.ch)}`, listen: () => "להאזין, באותה נשימה", gap: () => "" },
};
const MOVEQ = { up: [Q.level, Q.up], ltr: [Q.ltr], rtl: [Q.rtl], down: [Q.down], fwd: [Q.fwd] };
function phaseQuotes(s, p) {
  if (s.k === "a") { const extra = p === "say" ? [Q.breath] : p === "hold" && s.m === "up" ? [Q.hold] : p === "ret" && s.m === "ltr" ? [Q.back, Q.bow] : p === "rest" ? [Q.rest] : [];
    return [...MOVEQ[s.m].filter(q => !(p !== "open" && q === Q.level)), ...extra].slice(0, 3).map(q => qh(q)).join(""); }
  return qh(Q.one, "way") + qh(p === "place" ? Q.ask : p === "letter" ? Q.see : Q.listen);
}
function draw() {
  const s = steps[i];
  if (i !== shown) { setup(s); shown = i; save(); }
  let bp = 0, rp = 0, p = "";
  if (s.k === "a") {
    const B = S.B, o = OPEN * B, br = B, rt = RET * B, rs = S.R * B, a = startPose(s.m), b = endPose(s.m);
    let pose = P0, eyes = 0, mouth = 0, mv = 0;
    if (t < o) { p = "open"; pose = mix(P0, a, still ? 1 : ease(c01(t / o))); }
    else if (t < o + br) { const u = (t - o) / br; p = u < 1 - HOLD ? "say" : "hold"; mv = still ? 1 : ease(c01(u / (1 - HOLD)));
      pose = mix(a, b, mv); bp = u; mouth = c01(Math.min(u / .06, (1 - u) / .06)); eyes = s.m === "up" ? c01(u / .12) : 0; }
    else if (t < o + br + rt) { const u = still ? 1 : ease(c01((t - o - br) / rt)); p = "ret"; mv = 1; bp = 1;
      pose = mix(b, P0, u); if (s.m === "ltr") pose = { ...pose, pitch: -12 * Math.sin(Math.PI * u) }; eyes = s.m === "up" ? 1 - u : 0; }
    else { p = "rest"; mv = 1; bp = 1; rp = rs ? c01((t - o - br - rt) / rs) : 1; }
    drawHead(pose, eyes, mouth, s.m, mv);
    letterEl.style.opacity = p === "rest" ? .55 : 1;
  } else if (s.k === "b") {
    const u = t / S.B; bp = c01(u);
    p = u < .35 ? "place" : u < .7 ? "letter" : u < 1 ? "listen" : "gap";
    const show = p === "place" ? .12 : p === "letter" ? (still ? 1 : c01((u - .35) / .12)) : 1;
    letterEl.style.opacity = show;
    $(`#b-l${s.r}${s.c}`).style.opacity = p === "place" ? 0 : show;
    bPulse.style.display = p === "place" ? "" : "none";
    if (p === "place") bPulse.setAttribute("r", (33 + 11 * Math.sin(Math.PI * c01(u / .35))).toFixed(1));
  }
  bArc.style.strokeDashoffset = C * (1 - bp); rArc.style.strokeDashoffset = C * (1 - rp);
  if (s.k !== "card" && p !== ph) { ph = p; $("#phase").innerHTML = PHASE[s.k][p](s); $("#book").innerHTML = phaseQuotes(s, p); }
  const left = steps.slice(i).reduce((a2, x) => a2 + dur(x), 0) - t;
  $("#prog").style.width = `${(100 * (before[i] + (s.k === "card" ? 0 : c01(t / dur(s))))) / LETTERS}%`;
  const hh = Math.floor(left / 3600), mm = Math.round((left % 3600) / 60);
  $("#left").textContent = `אות ${Math.min(LETTERS, before[i] + (s.k === "card" ? 0 : 1))} מתוך ${LETTERS} · נותרו ${hh ? `${hh} שעות ו־` : ""}${mm} דקות בקצב הזה`;
}

// ---- the clock ---------------------------------------------------------------------------------------
let last = 0, dirty = true;
function frame(now) {
  if (playing) { const dt = Math.min(.25, (now - last) / 1000); t += dt;
    while (t >= dur(steps[i])) { if (i === steps.length - 1) { t = dur(steps[i]); pause(); break; } t -= dur(steps[i]); i++; }
    dirty = true; }
  last = now;
  if (dirty) { draw(); dirty = false; }
  requestAnimationFrame(frame);
}
const playB = $("#play");
const label = () => playB.textContent = playing ? "עצור" : i > 0 || t > 0 ? "המשך" : "התחל";
function play() { playing = true; label(); }
function pause() { playing = false; label(); }
function jump(k) { i = Math.max(0, Math.min(steps.length - 1, k)); t = 0; dirty = true; label(); }
playB.onclick = () => playing ? pause() : play();
$("#next").onclick = () => jump(i + 1);
$("#prev").onclick = () => jump(t > 1.5 ? i : i - 1);
const pace = $("#pace"), paceO = $("#pace-o");
const showPace = () => { pace.value = S.B; paceO.textContent = `${S.B} שניות`; };
pace.oninput = () => { const f = t / dur(steps[i]); S.B = +pace.value; t = f * dur(steps[i]); showPace(); save(); dirty = true; };
const restG = $("#rest");
const showRest = () => $$("button", restG).forEach(b => b.classList.toggle("on", +b.dataset.v === S.R));
restG.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return;
  const f = t / dur(steps[i]); S.R = +b.dataset.v; t = f * dur(steps[i]); showRest(); save(); ph = ""; dirty = true; });
document.addEventListener("keydown", e => {
  if (e.target.closest("input,button,textarea")) return;
  if (e.key === " ") { e.preventDefault(); playing ? pause() : play(); }
  else if (e.key === "ArrowLeft") jump(i + 1);
  else if (e.key === "ArrowRight") jump(t > 1.5 ? i : i - 1);
});
showPace(); showRest(); label();
requestAnimationFrame(frame);
window.HZ = { steps, get i() { return i; }, jump, play, pause, get t() { return t; }, set t(v) { t = v; dirty = true; } };
}
