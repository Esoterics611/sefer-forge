/* The story pages: the wheel of the 231 gates (Sefer Yetzirah 2.4-2.5), drawn from its rule,
   and the panel that opens the marked words of a passage. */
(function () {
  'use strict';
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var NS = 'http://www.w3.org/2000/svg';
  function el(tag, attrs, text) {
    var e = document.createElementNS(NS, tag);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (text != null) e.textContent = text;
    return e;
  }

  /* The wheel. 22 letters on a circle, א at the top, the alphabet running right to left.
     The wheel turns through 22 axes; at axis s the letters i and j whose places add up to s
     (mod 22) face each other across it and pair. Each pair meets on exactly one axis, so the
     22 turns give every pair once: 11 axes of 11 pairs and 11 of 10, 231 in all. */
  var svg = document.getElementById('wheel');
  if (svg) {
    var L = 'אבגדהוזחטיכלמנסעפצקרשת'.split('');
    var N = 22, C = 250, R = 196, RL = 224;
    var pt = function (k, r) {
      var a = (-90 - k * 360 / N) * Math.PI / 180;
      return [C + r * Math.cos(a), C + r * Math.sin(a)];
    };
    svg.appendChild(el('circle', { cx: C, cy: C, r: R, 'class': 'rim' }));
    var gLines = el('g', {}), gAxis = el('g', {}), gLet = el('g', {});
    svg.appendChild(gLines); svg.appendChild(gAxis); svg.appendChild(gLet);
    var lets = L.map(function (ch, k) {
      var p = pt(k, RL);
      var t = el('text', { x: p[0].toFixed(1), y: p[1].toFixed(1), 'class': 'lt' }, ch);
      gLet.appendChild(t);
      return t;
    });
    var count = el('text', { x: C, y: C - 6, 'class': 'count' }, '0');
    var countL = el('text', { x: C, y: C + 28, 'class': 'count-l' }, svg.getAttribute('data-label') || 'gates');
    svg.appendChild(count); svg.appendChild(countL);

    var timer = null;
    function pairs(s) {
      var out = [];
      for (var i = 0; i < N; i++) {
        var j = ((s - i) % N + N) % N;
        if (i < j) out.push([i, j]);
      }
      return out;
    }
    function axisLine(s) {
      // The axis runs through the points at angle s/2 (in letter places) and opposite it.
      var a = pt(s / 2, R + 14), b = pt(s / 2 + N / 2, R + 14);
      return el('line', { x1: a[0], y1: a[1], x2: b[0], y2: b[1], 'class': 'axis' });
    }
    function draw(s, n) {
      var now = gLines.querySelectorAll('.now');
      for (var q = 0; q < now.length; q++) now[q].setAttribute('class', '');
      lets.forEach(function (t) { t.setAttribute('class', 'lt'); });
      pairs(s).forEach(function (p) {
        var a = pt(p[0], R), b = pt(p[1], R);
        gLines.appendChild(el('line', { x1: a[0].toFixed(1), y1: a[1].toFixed(1), x2: b[0].toFixed(1), y2: b[1].toFixed(1), 'class': 'now' }));
        lets[p[0]].setAttribute('class', 'lt on'); lets[p[1]].setAttribute('class', 'lt on');
        n++;
      });
      while (gAxis.firstChild) gAxis.removeChild(gAxis.firstChild);
      gAxis.appendChild(axisLine(s));
      count.textContent = String(n);
      return n;
    }
    function run() {
      clearInterval(timer);
      while (gLines.firstChild) gLines.removeChild(gLines.firstChild);
      var s = 0, n = 0;
      if (reduce) {
        for (; s < N; s++) n = draw(s, n);
        while (gAxis.firstChild) gAxis.removeChild(gAxis.firstChild);
        lets.forEach(function (t) { t.setAttribute('class', 'lt'); });
        var now = gLines.querySelectorAll('.now');
        for (var q = 0; q < now.length; q++) now[q].setAttribute('class', '');
        return;
      }
      n = draw(s++, n);
      timer = setInterval(function () {
        if (s >= N) {
          clearInterval(timer);
          var now = gLines.querySelectorAll('.now');
          for (var q = 0; q < now.length; q++) now[q].setAttribute('class', '');
          while (gAxis.firstChild) gAxis.removeChild(gAxis.firstChild);
          lets.forEach(function (t) { t.setAttribute('class', 'lt'); });
          return;
        }
        n = draw(s++, n);
      }, 520);
    }
    // Start when the wheel is in view, once; the reader can turn it again.
    var started = false;
    function start() { if (!started) { started = true; run(); } }
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (es, o) {
        if (es[0].isIntersecting) { start(); o.disconnect(); }
      }, { threshold: 0.3 }).observe(svg);
    } else start();
    var again = document.getElementById('wheel-again');
    if (again) again.addEventListener('click', function () { started = true; run(); });
  }

  /* The panel: each marked word of a passage opens its explanation (a <template> by id). */
  document.querySelectorAll('[data-panel]').forEach(function (box) {
    var panel = document.getElementById(box.getAttribute('data-panel'));
    var buttons = box.querySelectorAll('button.t');
    function open(b) {
      buttons.forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      var tpl = document.getElementById('term-' + b.getAttribute('data-term'));
      if (tpl && panel) {
        panel.innerHTML = '';
        panel.appendChild(tpl.content.cloneNode(true));
        if (window.innerWidth < 900) panel.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'nearest' });
      }
    }
    buttons.forEach(function (b) {
      b.setAttribute('aria-pressed', 'false');
      b.setAttribute('aria-controls', panel ? panel.id : '');
      b.addEventListener('click', function () { open(b); });
    });
  });

  /* The clip plays only while it is on screen, and not at all under reduced motion. */
  document.querySelectorAll('video[data-inview]').forEach(function (v) {
    if (reduce) { v.removeAttribute('autoplay'); v.pause(); return; }
    if (!('IntersectionObserver' in window)) return;
    new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) v.play().catch(function () {}); else v.pause(); });
    }, { threshold: 0.4 }).observe(v);
  });
})();
