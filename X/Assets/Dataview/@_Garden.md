🫘Seed | 🌱 Plant | ☘️ Cultivate 	🪴 Repot | 🍄 Question | 💦 Revitalize | 🍁 Revisit
~~~dataviewjs
//-----------------------------------------------------
// CONFIGURATION — GARDEN
//-----------------------------------------------------

const PRIORITY = [
  { maxDays: 0.042,    icon: "⚡", color: "#38bdf8" },  // < 1 hour
  { maxDays: 1,        icon: "🟢", color: "#4ade80" },  // up to 1 day
  { maxDays: 7,        icon: "🟡", color: "#facc15" },  // up to 7 days
  { maxDays: 30,       icon: "🟠", color: "#fb923c" },  // up to 30 days
  { maxDays: 90,       icon: "🔴", color: "#f87171" },  // up to 90 days
  { maxDays: Infinity, icon: "💀", color: "#e879f9" },  // > 90 days
];

const GARDEN_ICONS = {
  "#garden/seed":       "🫘",
  "#garden/plant":      "🌱",
  "#garden/cultivate":  "☘️",
  "#garden/question":   "🍄",
  "#garden/repot":      "🪴",
  "#garden/revitalize": "💦",
  "#garden/revisit":    "🍁",
};

//-----------------------------------------------------
// HELPER FUNCTIONS
//-----------------------------------------------------
function getAgeDays(data) {
  if (!data) return null;
  return (Date.now() - data.toJSDate().getTime()) / 864e5;
}
function getPriority(data) {
  if (!data) return { icon: "❓", color: "#666" };
  const age = getAgeDays(data);
  return PRIORITY.find(p => age <= p.maxDays) || PRIORITY.at(-1);
}
function formatAge(data) {
  if (!data) return "—";
  const min = (Date.now() - data.toJSDate().getTime()) / 6e4;
  if (min < 1)    return "now";
  if (min < 60)   return `${min | 0}min`;
  if (min < 1440) return `${(min / 60) | 0}h`;
  const days = min / 1440;
  if (days < 30)  return `${days | 0}d`;
  const months = days / 30.44;
  if (months < 12) return `${months | 0}m`;
  return `${(months / 12) | 0}a`;
}
function formatExact(data) {
  if (!data) return "";
  const days = getAgeDays(data);
  if (days < 1) {
    const h = (days * 24) | 0;
    const m = ((days * 1440) % 60) | 0;
    return h > 0 ? `${h}h ${m}min ago` : `${m}min ago`;
  }
  if (days < 2)  return `${(days * 24) | 0}h ago`;
  if (days < 30) return `${days | 0} days ago`;
  const months = days / 30.44;
  if (months < 12) return `${months | 0} ${months < 2 ? "month" : "months"} ago`;
  const years = months / 12;
  return `${years | 0} ${years < 2 ? "year" : "years"} ago`;
}
function getGardenIcon(tags) {
  if (!tags) return "";
  const arr = Array.isArray(tags) ? tags : [tags];
  for (const [tag, icon] of Object.entries(GARDEN_ICONS)) {
    const bare = tag.replace("#", "");
    if (arr.some(t => t === tag || t === bare)) return icon + " ";
  }
  return "";
}
function getFolderLabel(p) {
  if (p.file.folder.includes("+")) return p.file.folder;
  const match = p.file.path.match(/.+\/([^/]+)\/[^/]+$/);
  return match ? match[1] : p.file.folder;
}
function getGardenTags(tags) {
  if (!tags) return "";
  const arr = Array.isArray(tags) ? tags : [tags];
  return arr.filter(t => t.startsWith("#garden/") || t.startsWith("garden/")).join(", ");
}

//-----------------------------------------------------
// COLLECTION
//-----------------------------------------------------
const pages = dv.pages("#garden")
  .where(p =>
    !p.file.path.includes("System") &&
    !p.file.name.includes("Master Key (Garden Tags)")
  )
  .sort(p => p.file.mtime, "desc")
  .limit(77);

//-----------------------------------------------------
// RENDER
//-----------------------------------------------------
const root = dv.el("div", "");
root.style.cssText = `
  background: #0d1117;
  border: 1px solid #21262d;
  padding: 12px 16px;
  border-radius: 10px;
  color: #e6edf3;
  font-size: 0.44rem;
  box-shadow: 0 2px 8px #00000040;
`;

const header = document.createElement("div");
header.style.cssText = `
  display: grid;
  grid-template-columns: 1fr 9em 11em 6em;
  gap: 8px;
  padding: 0 4px 8px 4px;
  border-bottom: 1px solid #30363d;
  color: #8b949e;
  font-weight: 700;
  font-size: .72rem;
  letter-spacing: .07em;
  text-transform: uppercase;
`;
header.innerHTML = `<span>🌿</span><span>🏷️</span><span>📁</span><span style="text-align:right">🕐</span>`;
root.appendChild(header);

pages.array().forEach(p => {
  const prio   = getPriority(p.file.mtime);
  const shortAge = formatAge(p.file.mtime);
  const exact  = formatExact(p.file.mtime);
  const prefix = getGardenIcon(p.file.tags);
  const tagStr = getGardenTags(p.file.tags);
  const folder = getFolderLabel(p);

  const row = document.createElement("div");
  row.style.cssText = `
    display: grid;
    grid-template-columns: 1fr 9em 11em 6em;
    gap: 8px;
    align-items: center;
    padding: 6px 4px;
    border-top: 1px solid #21262d;
    transition: background .1s;
  `;
  row.onmouseenter = () => row.style.background = "#0f1a12";
  row.onmouseleave = () => row.style.background = "";

  const colNote = document.createElement("span");
  colNote.style.cssText = "overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-size:1rem";
  if (prefix) {
    const em = document.createElement("span");
    em.textContent = prefix;
    colNote.appendChild(em);
  }
  colNote.appendChild(dv.el("span", p.file.link));

  const colTags = document.createElement("span");
  colTags.style.cssText = "font-size:.8rem;color:#8b949e;white-space:nowrap;overflow:hidden;text-overflow:ellipsis";
  colTags.textContent = tagStr;

  const colFolder = document.createElement("span");
  colFolder.style.cssText = `
    font-size: .8rem;
    color: #8b949e;
    background: #21262d;
    border-radius: 4px;
    padding: 2px 6px;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  `;
  colFolder.textContent = folder;

  const colTime = document.createElement("span");
  colTime.title = exact;
  colTime.style.cssText = `
    text-align: right;
    white-space: nowrap;
    font-size: .85rem;
    color: ${prio.color};
    font-weight: 600;
    font-variant-numeric: tabular-nums;
  `;
  colTime.textContent = `${prio.icon} ${shortAge}`;

  row.append(colNote, colTags, colFolder, colTime);
  root.appendChild(row);
});

const footer = document.createElement("div");
footer.style.cssText = "margin-top:8px;text-align:right;color:#484f58;font-size:.75rem";
footer.textContent = `${pages.length} note${pages.length !== 1 ? "s" : ""}`;
root.appendChild(footer);
~~~
