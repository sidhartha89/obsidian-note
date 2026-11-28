```dataviewjs
const SEARCH_TERM  = "<% tp.system.prompt("Search term")%>";  // ← change here
const FOLDER       = "";                // ← folder, or empty for the whole vault
const CONTEXT_LINES = 9;                // ← lines before/after each occurrence

const esc = s => s.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");
const re  = new RegExp(SEARCH_TERM.replace(/[.*+?^${}()|[\]\\]/g,"\\$&"), "gi");

// ── collection ────────────────────────────────────────────────────────────────
const results = [];
for (const p of dv.pages(FOLDER ? `"${FOLDER}"` : "")) {
  const raw = await dv.io.load(p.file.path);
  if (!raw) continue;
  const lines = raw.replace(/^---[\s\S]*?---\n?/,"").split("\n");
  let section = "", occurrences = [];

  for (let i = 0; i < lines.length; i++) {
    const line = lines[i];
    const heading = line.match(/^#{1,6}\s+(.+)/);
    if (heading) { section = heading[1]; continue; }
    if (!re.test(line)) { re.lastIndex = 0; continue; }
    re.lastIndex = 0;

    // line window: [before] [hit] [after]
    const start = Math.max(0, i - CONTEXT_LINES);
    const end = Math.min(lines.length - 1, i + CONTEXT_LINES);
    const context = [];
    for (let j = start; j <= end; j++) {
      const text   = lines[j].replace(/\*\*|__|~~|`/g,"");
      const isHit = j === i;
      if (!isHit) { context.push({ number: j+1, text, isHit: false }); continue; }

      // highlight the term in the hit line
      const idx = text.search(new RegExp(SEARCH_TERM.replace(/[.*+?^${}()|[\]\\]/g,"\\$&"),"i"));
      if (idx < 0) { context.push({ number: j+1, text, isHit: true }); continue; }
      context.push({
        number: j+1, isHit: true,
        pre: text.slice(0, idx),
        mid: text.slice(idx, idx + SEARCH_TERM.length),
        pos: text.slice(idx + SEARCH_TERM.length)
      });
    }
    occurrences.push({ section: section || "—", context });
  }
  if (occurrences.length) results.push({ p, occurrences });
}

// ── render ────────────────────────────────────────────────────────────────────
const total = results.reduce((a,r) => a + r.occurrences.length, 0);
const wrap  = dv.el("div","");
wrap.style.cssText = "background:rgba(10,12,20,0.97);border-radius:8px;padding:12px 14px;color:#fff;width:100%;box-sizing:border-box;font-family:inherit";

// global header
wrap.innerHTML = `
  <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px">
    <span style="font-size:.85em;font-weight:700;color:#38bdf8">🔍 "<span style="color:#facc15">${esc(SEARCH_TERM)}</span>"</span>
    <span style="font-size:.65em;opacity:.35">${results.length} note${results.length!==1?"s":""} · ${total} occurrence${total!==1?"s":""}${FOLDER?" · 📁 "+FOLDER:""}</span>
  </div>`;

if (!results.length) {
  wrap.innerHTML += `<div style="font-size:.8em;opacity:.3;text-align:center;padding:10px 0">No occurrences found.</div>`;
  dv.container.appendChild(wrap); return;
}

// one collapsible section per note
for (const { p, occurrences } of results) {
  const url    = `obsidian://open?vault=${encodeURIComponent(app.vault.getName())}&file=${encodeURIComponent(p.file.path)}`;
  const block  = document.createElement("div");
  block.style.cssText = "border-top:1px solid rgba(255,255,255,.06);margin-top:6px;padding-top:6px";

  // ── clickable header ───────────────────────────────────────────────────────
  const header = document.createElement("div");
  header.style.cssText = "display:flex;align-items:center;justify-content:space-between;cursor:pointer;padding:4px 0;user-select:none";
  header.innerHTML = `
    <div style="display:flex;align-items:center;gap:8px">
      <span class="chevron" style="font-size:.7em;opacity:.5;transition:transform .2s">▶</span>
      <a href="${url}" onclick="event.stopPropagation()"
         style="color:#38bdf8;font-size:.85em;font-weight:700;text-decoration:none"
         onmouseover="this.style.textDecoration='underline'" onmouseout="this.style.textDecoration='none'">
        📄 ${esc(p.file.name)}</a>
    </div>
    <span style="font-size:.62em;opacity:.28">${occurrences.length} occurrence${occurrences.length>1?"s":""}</span>`;

  // ── body (occurrences) ─────────────────────────────────────────────────────
  const body = document.createElement("div");
  body.style.cssText = "display:none;padding-top:6px";

  let previousSection = null;
  for (const occurrence of occurrences) {
    // section label when it changes
    if (occurrence.section !== previousSection) {
      previousSection = occurrence.section;
      const sectionEl = document.createElement("div");
      sectionEl.style.cssText = "font-size:.62em;color:#818cf8;margin:8px 0 3px;opacity:.8";
      sectionEl.textContent   = `§ ${occurrence.section}`;
      body.appendChild(sectionEl);
    }

    // context lines block
    const contextBlock = document.createElement("div");
    contextBlock.style.cssText = "border-left:2px solid rgba(129,140,248,.18);padding:4px 0 4px 10px;margin-bottom:6px";

    for (const entry of occurrence.context) {
      const row = document.createElement("div");
      row.style.cssText = `display:flex;gap:8px;align-items:baseline;padding:1px 0;${entry.isHit?"background:rgba(250,204,21,.04);border-radius:3px":"opacity:.45"}`;

      const lineNumber = document.createElement("span");
      lineNumber.style.cssText = "font-size:.58em;opacity:.4;flex-shrink:0;min-width:28px;text-align:right;font-variant-numeric:tabular-nums";
      lineNumber.textContent = `${entry.number}`;

      const text = document.createElement("span");
      text.style.cssText = `font-size:.78em;line-height:1.6;white-space:pre-wrap;word-break:break-word`;
      if (entry.isHit && entry.mid) {
        text.innerHTML = esc(entry.pre) +
          `<mark style="background:#facc1522;color:#facc15;border-radius:2px;padding:0 2px;font-weight:700">${esc(entry.mid)}</mark>` +
          esc(entry.pos);
      } else {
        text.textContent = entry.text;
      }

      row.appendChild(lineNumber); row.appendChild(text);
      contextBlock.appendChild(row);
    }
    body.appendChild(contextBlock);
  }

  // ── toggle collapse ────────────────────────────────────────────────────────
  let isOpen = false;
  header.addEventListener("click", () => {
    isOpen = !isOpen;
    body.style.display        = isOpen ? "block" : "none";
    header.querySelector(".chevron").style.transform = isOpen ? "rotate(90deg)" : "rotate(0deg)";
  });

  block.appendChild(header);
  block.appendChild(body);
  wrap.appendChild(block);
}

dv.container.appendChild(wrap);
```
