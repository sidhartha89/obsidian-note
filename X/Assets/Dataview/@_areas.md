
~~~dataviewjs
//-----------------------------------------------------
// UNIQUE ID TO HIDE THE HEADER FOR THIS TABLE ONLY
//-----------------------------------------------------
const uid = "dv-" + Math.random().toString(36).slice(2, 7);
this.container.setAttribute("id", uid);
const style = this.container.createEl("style");
style.textContent = `#${uid} thead { display: none; }`;

//-----------------------------------------------------
// CONFIGURATION
//-----------------------------------------------------
const AREA_ICONS = {
  "Work":      "💼",
  "Learning":  "📚",
  "YouTube":   "📺",
  "Personal":  "🌱",
  "DEFAULT":   "📄"
};

const PRIORITY = {
  FRESH:   { maxDays: 0.042,    icon: "⚡" },
  TODAY:   { maxDays: 1,        icon: "🟢" },
  WEEK:    { maxDays: 7,        icon: "🟡" },
  MONTH:   { maxDays: 30,       icon: "🟠" },
  OLD:     { maxDays: 90,       icon: "🔴" },
  ANCIENT: { maxDays: Infinity, icon: "💀" },
};

//-----------------------------------------------------
// HELPER FUNCTIONS
//-----------------------------------------------------
function getIcon(folder) {
  const upperFolder = folder.toUpperCase();
  const match = Object.keys(AREA_ICONS).find(key =>
    upperFolder.includes(key.toUpperCase())
  );
  return AREA_ICONS[match] || AREA_ICONS.DEFAULT;
}

function getAgeDays(data) {
  return (Date.now() - data.toJSDate().getTime()) / 864e5;
}

function getPriority(data) {
  if (!data) return { icon: "❓" };
  const age = getAgeDays(data);
  for (const level of Object.values(PRIORITY)) {
    if (age <= level.maxDays) return level;
  }
  return PRIORITY.ANCIENT;
}

function formatAge(data) {
  if (!data) return "—";
  const diff = Date.now() - data.toJSDate().getTime();
  const min  = diff / 6e4;

  if (min < 1)    return "now";
  if (min < 60)   return `${min | 0}min`;
  if (min < 1440) return `${(min / 60) | 0}h`;

  const days = min / 1440;
  if (days < 30)  return `${days | 0}d`;

  const months = days / 30.44;
  if (months < 12) return `${months | 0}m`;

  return `${(months / 12) | 0}a`;
}

function countNotesInFolder(folderPath) {
  return dv.pages(`"${folderPath}"`).length;
}

//-----------------------------------------------------
// COLLECTION
//-----------------------------------------------------
const pages = dv.pages()
  .where(p => p.type && p.type == "area_family")
  .sort(p => p.file.mtime, 'desc')
  .limit(20);

//-----------------------------------------------------
// TABLE
//-----------------------------------------------------
dv.table(
  ["", "Area", "Notes", "Updated"],
  pages.map(p => {
    const prio  = getPriority(p.file.mtime);
    const shortAge = formatAge(p.file.mtime);
    const count = countNotesInFolder(p.file.folder);

    return [
      getIcon(p.file.folder),
      p.file.link,
      count,
      `${prio.icon} ${shortAge}`
    ];
  })
);
~~~
