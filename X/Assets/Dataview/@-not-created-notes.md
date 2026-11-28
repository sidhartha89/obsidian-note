~~~dataviewjs
//-----------------------------------------------------------
// 🧩 UNRESOLVED LINK DETECTOR (with exclusions)
//-----------------------------------------------------------

const count = 2;
let d = {};

// 🧱 Folders to ignore (add more here if needed)
const ignoredFolders = ["X"];

// Check whether a path belongs to an ignored folder
function isIgnored(path) {
  return ignoredFolders.some(folder => path.toLowerCase().includes(folder.toLowerCase()));
}

// Check whether a link comes from YAML properties
function linkInFrontmatter(file, link) {
  const cache = app.metadataCache.getCache(file);
  if (!cache || !cache.frontmatterLinks) return false;
  return cache.frontmatterLinks.some(l => l.link === link);
}

function process(k, v) {
  if (isIgnored(k)) return; // Skip notes in the list

  Object.keys(v).forEach(function (x) {
    if (isIgnored(x)) return;            // Skip links from ignored folders
    if (linkInFrontmatter(k, x)) return; // Skip links coming from YAML

    if (!d[x]) d[x] = [];
    d[x].push(dv.fileLink(k));
  });
}

// Filter and process valid notes only
Object.entries(dv.app.metadataCache.unresolvedLinks)
  .filter(([k, v]) => !isIgnored(k) && Object.keys(v).length)
  .forEach(([k, v]) => process(k, v));

// Build the final table
dv.table(
  ["Uncreated Notes", "Linked from"],
  Object.entries(d)
    .filter(([k, v]) => v.length >= count)
    .sort((a, b) => b[1].length - a[1].length)
    .map(([k, v]) => [dv.fileLink(k), v.join(" • ")])
);

~~~
