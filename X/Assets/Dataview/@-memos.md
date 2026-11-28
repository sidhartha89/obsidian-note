~~~dataviewjs  
const folderPath = "Memos/Open";

// ── PRIORITY ──
const PRIORITY = {
  FRESH:   { maxDays: 0.042,  icon: "⚡" },
  TODAY:   { maxDays: 1,      icon: "🟢" },
  WEEK:    { maxDays: 7,      icon: "🟡" },
  MONTH:   { maxDays: 30,     icon: "🟠" },
  OLD:     { maxDays: 90,     icon: "🔴" },
  ANCIENT: { maxDays: Infinity, icon: "💀" },
};

// ── HELPERS ──
const getAgeDays = d => {
  if (!d) return null;
  return (Date.now() - d.toJSDate().getTime()) / 864e5;
};

const formatAge = d => {
  if (!d) return "—";
  const totalMinutes = (Date.now() - d.toJSDate().getTime()) / 6e4;

  if (totalMinutes < 1) return "now";
  if (totalMinutes < 60) return `${totalMinutes | 0}min`;

  const hours = totalMinutes / 60;
  if (hours < 24) return `${hours | 0}h`;

  const days = hours / 24;
  if (days < 30) return `${days | 0}d`;

  const months = days / 30.44;
  if (months < 12) return `${months | 0}m`;

  return `${(months / 12) | 0}a`;
};

const formatExact = d => {
  if (!d) return "";
  const days = getAgeDays(d);

  if (days < 1) {
    const h = (days * 24) | 0;
    const m = ((days * 1440) % 60) | 0;
    return h > 0 ? `${h}h ${m}min ago` : `${m}min ago`;
  }

  if (days < 2) return `${(days * 24) | 0}h ago`;
  if (days < 30) return `${days | 0} days ago`;

  const months = days / 30.44;
  if (months < 12) return `${months | 0} months ago`;

  const years = months / 12;
  return `${years | 0} years ago`;
};

const getPriority = d => {
  const age = getAgeDays(d);
  if (age === null) return { icon: "❓" };

  for (const level of Object.values(PRIORITY)) {
    if (age <= level.maxDays) return level;
  }

  return PRIORITY.ANCIENT;
};

// ── COLLECTION ──
const pages = dv.pages()
  .where(p => p.file.path.startsWith(folderPath + "/"))
  .array()
  .sort((a, b) => (a.file.mtime?.ts || 0) - (b.file.mtime?.ts || 0));

// ── TABLE ──
dv.table(
  ["",""],
  pages.map(p => {
    const prio  = getPriority(p.file.mtime);
    const shortAge = formatAge(p.file.mtime);
    const exact = formatExact(p.file.mtime);

    const ageEl = dv.el("span", `${prio.icon} ${shortAge}`);
    ageEl.title = exact;

    return [
      ageEl,
      p.file.link
    ];
  })
);
~~~
