~~~dataviewjs
//-----------------------------------------------------
// CONFIGURATION
//-----------------------------------------------------
const DUE_ICONS = {
    ON_TRACK: "🟢",
    DUE_SOON: "🟡",
    LATE: "🔴",
    NO_DATE: "⚪"
};

//-----------------------------------------------------
// HELPER FUNCTIONS
//-----------------------------------------------------
function getDueIcon(due) {
    if (!due) return DUE_ICONS.NO_DATE;

    const now = dv.luxon.DateTime.now();
    const dueDate = dv.date(due);
    const diff = Math.floor(dueDate.diff(now, "days").days);

    if (diff < 0) return DUE_ICONS.LATE;
    if (diff <= 7) return DUE_ICONS.DUE_SOON;
    return DUE_ICONS.ON_TRACK;
}

function styleLink(p) {
    return `**${dv.fileLink(p.file.path, false, p.file.name)}**`;
}

function daysRemaining(due) {
    if (!due) return "-";
    const now = dv.luxon.DateTime.now();
    const dueDate = dv.date(due);
    const diff = Math.floor(dueDate.diff(now, "days").days);
    return diff >= 0 ? `${diff} d` : `${diff} d (late)`;
}

//-----------------------------------------------------
// COLLECTION AND FILTER
//-----------------------------------------------------
const pages = dv.pages()
    .where(p => p.type && p.type == "project")
    .sort(p => p.file.mtime, 'desc');

//-----------------------------------------------------
// DISPLAY
//-----------------------------------------------------
dv.table(
    ["", "📄", "📅 Due", "⭐ Status", "⏳ Deadline"],
    pages.map(p => [
        getDueIcon(p.due),
        styleLink(p),
        p.due ? `\`${dv.date(p.due).toFormat("yyyy-MM-dd")}\`` : "-",
        p.status ?? "-",
        daysRemaining(p.due)
    ])
);
~~~
