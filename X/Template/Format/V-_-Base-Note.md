<%*
// ── V-_ · BASE NOTE ──────────────────────────────────────────────────
// Generic template for any note in a video/content area
// Lets you choose the destination folder manually
const baseFolder = "Write/04 Roteiros";
const allFolders = tp.app.vault.getAllLoadedFiles()
  .filter(f => f instanceof tp.obsidian.TFolder && f.path.startsWith(baseFolder));

const selectedFolder = await tp.system.suggester(
  (f) => f.path.replace(baseFolder + "/", ""),
  allFolders,
  false,
  "Select the destination folder:"
);

const destFolder = selectedFolder ? selectedFolder.path : baseFolder;
-%>
---
created: '[[<% tp.date.now("YYYY-MM-DD") %>]]'
area:
tags:
  - work
---

<%tp.file.cursor()%>

<%*
await tp.file.move(`${destFolder}/${tp.file.title}`);
-%>
