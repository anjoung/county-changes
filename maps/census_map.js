(function () {
  "use strict";
  const D = window.CENSUS_MAP, box = document.getElementById("census-map");
  if (!D || !box) return;
  function $(id) { return document.getElementById("cm-" + id); }
  const svg = $("svg"), S = D.strings, ROOT = box.dataset.root || "";
  // The bar's first words. A device that cannot hover gets its own.
  const NO_HOVER = !!(window.matchMedia && window.matchMedia("(hover: none)").matches);
  const HINT = NO_HOVER ? "Tap a county to see its name." : "Move over a county to see its name.";
  // The country's map on a device that cannot hover shows no county's name
  // (the author, 2026-12-28): a tap opens the page of the state at that spot.
  // Its bar is hidden, with no hint. The home page's own CSS hides it from the
  // start. Only the country's data holds the states.
  const TO_STATE = NO_HOVER && !!D.states;
  if (TO_STATE) { $("info").hidden = true; $("info").textContent = ""; }
  const ENTITY = {"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"};
  function esc(s) {
    return String(s).replace(/[&<>"]/g, function (c) { return ENTITY[c]; });
  }

  // The arcs: steps of a tenth of a px, added up.
  const nArcs = D.arcs.length, arcT = new Array(nArcs);
  const isClosed = new Uint8Array(nArcs);
  for (let a = 0; a < nArcs; a++) {
    const steps = D.arcs[a], out = new Int32Array(steps.length);
    let x = 0, y = 0;
    for (let i = 0; i < steps.length; i += 2) {
      x += steps[i]; y += steps[i + 1]; out[i] = x; out[i + 1] = y;
    }
    arcT[a] = out;
  }
  D.closed.forEach(function (a) { isClosed[a] = 1; });
  const arcD = new Array(nArcs);
  function arcPath(a) {
    if (arcD[a] === undefined) {
      const p = arcT[a];
      let s = "M" + p[0] / 10 + "," + p[1] / 10;
      for (let i = 2; i < p.length; i += 2) {
        s += "L" + p[i] / 10 + "," + p[i + 1] / 10;
      }
      arcD[a] = s + (isClosed[a] ? "Z" : "");
    }
    return arcD[a];
  }
  function ringOf(refs) {
    const out = [];
    for (let r = 0; r < refs.length; r++) {
      const ref = refs[r], a = ref < 0 ? ~ref : ref, p = arcT[a];
      const n = p.length / 2, count = isClosed[a] ? n : n - 1;
      if (ref < 0) {
        for (let i = n - 1; i >= n - count; i--) out.push(p[2 * i], p[2 * i + 1]);
      } else {
        for (let i = 0; i < count; i++) out.push(p[2 * i], p[2 * i + 1]);
      }
    }
    return out;
  }
  function make(ringsOfRefs) {
    const rings = ringsOfRefs.map(ringOf);
    let d = "", x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
    for (const ring of rings) {
      if (ring.length < 6) continue;
      for (let i = 0; i < ring.length; i += 2) {
        const x = ring[i], y = ring[i + 1];
        d += (i ? "L" : "M") + x / 10 + "," + y / 10;
        if (x < x0) x0 = x;
        if (x > x1) x1 = x;
        if (y < y0) y0 = y;
        if (y > y1) y1 = y;
      }
      d += "Z";
    }
    return {rings: rings, d: d, box: [x0, y0, x1, y1]};
  }
  const cache = new Array(D.geoms.length);
  function shape(g) { return cache[g] || (cache[g] = make(D.geoms[g])); }
  function inside(s, x, y) {
    const b = s.box, X = x * 10, Y = y * 10;
    if (X < b[0] || X > b[2] || Y < b[1] || Y > b[3]) return false;
    let hit = false;
    for (const ring of s.rings) {
      for (let i = 0, j = ring.length - 2; i < ring.length; j = i, i += 2) {
        const xi = ring[i], yi = ring[i + 1], xj = ring[j], yj = ring[j + 1];
        if ((yi > Y) !== (yj > Y) &&
            X < (xj - xi) * (Y - yi) / (yj - yi) + xi) hit = !hit;
      }
    }
    return hit;
  }
  const today = make(D.today);
  $("clip").setAttribute("d", today.d);
  $("outline").setAttribute("d", today.d);

  // A frame holds seven lists: counties with the same boundary, a changed
  // one and new ones, the same three for counties under another layer, and
  // land in no county.
  const NONE = 6, LAST = D.years.length - 1;
  const frames = D.frames.map(function (f) {
    return f.map(function (list) {
      const out = new Array(list.length);
      let v = 0;
      for (let i = 0; i < list.length; i++) { v += list[i]; out[i] = v; }
      return out;
    });
  });
  const fills = [0, 1, 2, 3, 4, 5, 6].map(function (c) { return $("f" + c); });
  const slider = $("slider"), info = $("info"), playBtn = $("play");
  const hov = $("hov"), ticks = box.querySelectorAll(".ticks span");
  slider.max = LAST;
  const used = new Uint8Array(nArcs), jur = new Int32Array(nArcs);
  const mixed = new Uint8Array(nArcs), seen = new Uint8Array(nArcs);
  const fix = new Uint8Array(nArcs);
  let current = 0, hovered = null, pinned = null, last = null, timer = null;

  function update(k) {
    const began = performance.now();
    current = k;
    slider.value = k;
    slider.setAttribute("aria-valuetext", "Census of " + D.years[k]);
    // The label of the census shown is bold. Its neighbours are marked, so
    // that a short track can leave them out.
    for (let i = 0; i < ticks.length; i++) {
      const far = Math.abs(i - k);
      ticks[i].classList.toggle("on", far === 0);
      ticks[i].classList.toggle("near1", far === 1);
      ticks[i].classList.toggle("near2", far === 2);
    }
    const f = frames[k];
    for (let c = 0; c <= NONE; c++) {
      const list = f[c];
      let d = "";
      for (let i = 0; i < list.length; i++) d += shape(D.vers[list[i]][0]).d;
      fills[c].setAttribute("d", d);
    }
    // The lines: heavy where the counties of one state or territory end,
    // thin between two of its counties. Where shapes overlap the count of
    // users misleads, and the page follows the list that came with the data.
    used.fill(0); mixed.fill(0); seen.fill(0); fix.fill(0);
    const touched = [];
    function mark(list, top) {
      for (let i = 0; i < list.length; i++) {
        const ver = D.vers[list[i]], j = ver[2], rings = D.geoms[ver[0]];
        for (let r = 0; r < rings.length; r++) {
          const refs = rings[r];
          for (let q = 0; q < refs.length; q++) {
            const a = refs[q] < 0 ? ~refs[q] : refs[q];
            if (!seen[a]) { seen[a] = 1; touched.push(a); }
            if (!top) continue;
            if (!used[a]) jur[a] = j; else if (jur[a] !== j) mixed[a] = 1;
            if (used[a] < 200) used[a]++;
          }
        }
      }
    }
    mark(f[0], true); mark(f[1], true); mark(f[2], true);
    mark(f[3], false); mark(f[4], false); mark(f[5], false);
    const fixes = D.fix[k];
    for (let c = 0; c < 3; c++) {
      for (let i = 0; i < fixes[c].length; i++) fix[fixes[c][i]] = c + 1;
    }
    let thin = "", heavy = "";
    for (let i = 0; i < touched.length; i++) {
      const a = touched[i];
      let kind = used[a] ? (mixed[a] || used[a] === 1 ? 2 : 1) : 0;
      if (fix[a]) kind = fix[a] - 1;
      if (kind === 1) thin += arcPath(a); else if (kind === 2) heavy += arcPath(a);
    }
    $("thin").setAttribute("d", thin);
    $("heavy").setAttribute("d", heavy);
    pinned = null;
    hovered = last ? hitAt(last[0], last[1]) : null;
    show();
    box.dataset.stepMs = (performance.now() - began).toFixed(1);
  }

  // The order of a search for the shape under a point: what is painted last
  // comes first.
  const ORDER = [2, 1, 0, 5, 4, 3, 6];
  function hitAt(x, y) {
    if (!inside(today, x, y)) return null;
    const f = frames[current];
    for (let o = 0; o < ORDER.length; o++) {
      const list = f[ORDER[o]];
      for (let i = list.length - 1; i >= 0; i--) {
        if (inside(shape(D.vers[list[i]][0]), x, y)) {
          return {v: list[i], c: ORDER[o]};
        }
      }
    }
    return {v: -1, c: -1};
  }
  function linkOf(h) {
    if (!h || h.v < 0 || h.c === NONE) return "";
    const id = D.vers[h.v][4];
    return id < 0 ? "" : ROOT + "county/" + S[id] + ".html";
  }
  // The page of today's state at a point of the country's map: the state of
  // the shape of the last census that holds the point.
  function stateAt(x, y) {
    const f = frames[LAST];
    for (let c = 0; c <= NONE; c++) {
      const list = f[c];
      for (let i = 0; i < list.length; i++) {
        const ver = D.vers[list[i]];
        if (inside(shape(ver[0]), x, y)) {
          const code = D.states[ver[2]];
          return code ? ROOT + "state/" + code + ".html" : "";
        }
      }
    }
    return "";
  }
  function show() {
    if (TO_STATE) return;
    const h = pinned || hovered;
    svg.style.cursor = linkOf(h) ? "pointer" : "default";
    if (!h) {
      info.className = "info empty";
      info.textContent = HINT;
      hov.setAttribute("d", "");
      return;
    }
    info.className = "info";
    const year = D.years[current];
    if (h.v < 0) {
      info.innerHTML = "<b>Not yet in the United States</b> at the census of " +
        year + ".";
      hov.setAttribute("d", "");
      return;
    }
    const ver = D.vers[h.v], name = S[ver[1]], place = S[ver[2]];
    const before = D.years[current - 1];
    // After a tap the name is itself the link to the county's page. Under a
    // mouse the name is plain text, and a click on the shape opens the page.
    const link = pinned ? linkOf(h) : "";
    let html = "<b>" + esc(name) + "</b>";
    if (link) html = '<a href="' + esc(link) + '">' + html + "</a>";
    if (h.c === NONE) {
      if (name === "Land in no county") {
        html = "<b>U.S. land in no county</b>, " + esc(place) + ".";
      } else {
        html += (name === place ? "" : ", " + esc(place)) +
          ". U.S. land in no county.";
      }
    } else {
      html += (name === place ? "" : ", " + esc(place)) + ".";
      if (ver[3] >= 0) html += " In the book: " + esc(S[ver[3]]) + ".";
      if (h.c % 3 === 2) html += " New since the census of " + before + ".";
      if (h.c % 3 === 1) {
        html += " Boundary changed since the census of " + before + ".";
      }
    }
    info.innerHTML = html;
    hov.setAttribute("d", shape(ver[0]).d);
  }
  function locate(event) {
    const pt = svg.createSVGPoint();
    pt.x = event.clientX;
    pt.y = event.clientY;
    const p = pt.matrixTransform(svg.getScreenCTM().inverse());
    return [p.x, p.y];
  }
  function same(a, b) { return (!a && !b) || (a && b && a.v === b.v); }
  function keep() {
    if (window.history && history.replaceState) {
      history.replaceState(null, "", "#year=" + D.years[current]);
    }
  }

  function stop() {
    if (timer) { clearInterval(timer); timer = null; }
    playBtn.textContent = "Play";
  }
  function play() {
    if (timer) { stop(); return; }
    if (current >= LAST) update(0);
    playBtn.textContent = "Pause";
    timer = setInterval(function () {
      if (current >= LAST) { stop(); keep(); return; }
      update(current + 1);
    }, 1000);
  }
  playBtn.addEventListener("click", play);
  slider.addEventListener("input", function () {
    stop(); update(+slider.value); keep();
  });
  svg.addEventListener("pointermove", function (event) {
    if (event.pointerType && event.pointerType !== "mouse") return;
    last = locate(event);
    if (pinned) return;
    const h = hitAt(last[0], last[1]);
    if (!same(h, hovered)) { hovered = h; show(); }
  });
  svg.addEventListener("pointerleave", function () {
    last = null;
    if (!pinned) { hovered = null; show(); }
  });
  // A click with a mouse opens the county's page. A tap, or a click of a
  // pointer of another or an unknown kind, shows the county's name in the
  // bar. The name is then the link to its page, and only that link opens it.
  // On the country's map of a device that cannot hover, no county answers:
  // a tap on land opens the page of today's state at that spot, whatever
  // census shows. A pointer that moved more than SLOP px between its press
  // and its release was scrolling, and opens nothing.
  const SLOP = 10;
  let pointerKind = "", pressedAt = null;
  svg.addEventListener("pointerdown", function (event) {
    pointerKind = event.pointerType || "";
    pressedAt = [event.clientX, event.clientY];
  });
  svg.addEventListener("click", function (event) {
    if (TO_STATE) {
      const moved = pressedAt ? Math.hypot(
        event.clientX - pressedAt[0], event.clientY - pressedAt[1]) : 0;
      const where = locate(event);
      const page = moved > SLOP ? "" : stateAt(where[0], where[1]);
      if (page) { keep(); window.location.href = page; }
      return;
    }
    const at = locate(event), h = hitAt(at[0], at[1]);
    const mouse = (event.pointerType || pointerKind) === "mouse";
    const link = linkOf(h);
    if (link && mouse) {
      keep();
      window.location.href = link;
      return;
    }
    pinned = !mouse && h && h.v >= 0 ? h : null;
    hovered = h;
    show();
  });

  // The address may name a census to open on: #year=1850.
  const wish = new URLSearchParams(location.hash.replace(/^#/, ""));
  let start = D.years.indexOf(+wish.get("year"));
  if (start < 0) start = LAST;
  update(start);
})();
