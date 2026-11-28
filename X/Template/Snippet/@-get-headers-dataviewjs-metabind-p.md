---
path: '"Daily Notes"'
cssclasses:
  - wide-page
---
# Set Folder and Columns


---

| `Marker`                          | `Section Name`                  | `Expand in Table?`                  |
| ------------------------------- | ----------------------------- | --------------------------------- |
| `INPUT[text:configs[0].marker]` | `INPUT[text:configs[0].name]` | `INPUT[toggle:configs[0].expand]` |
| `INPUT[text:configs[1].marker]` | `INPUT[text:configs[1].name]` | `INPUT[toggle:configs[1].expand]` |
| `INPUT[text:configs[2].marker]` | `INPUT[text:configs[2].name]` | `INPUT[toggle:configs[2].expand]` |
| `INPUT[text:configs[3].marker]` | `INPUT[text:configs[3].name]` | `INPUT[toggle:configs[3].expand]` |
| `INPUT[text:configs[4].marker]` | `INPUT[text:configs[4].name]` | `INPUT[toggle:configs[4].expand]` |

---

# Maps and Content

```dataviewjs
const configs = dv.current().configs;
const path = dv.current().path;

if (!configs || !path) {
  dv.span("⚠️ Settings or path not defined.");
  return;
}

// Force expandable format
function makeExpandable(calloutType, title, content) {
  return `> [!${calloutType}]- ${title}\n> ${content.join("\n> ")}`;
}

// Extraction with toggle
async function extractSection(page, section) {
  const lines = (await dv.io.load(page.file.path)).split("\n");
  let content = [];
  let capturing = false;

  for (let i = 0; i < lines.length; i++) {
    const line = lines[i];

    if (line.includes(section.marker) && section.marker.trim() !== "") {
      capturing = true;
      continue;
    }

    if (capturing) {
      if (configs.some(c => c.marker && line.includes(c.marker)) && !line.includes(section.marker)) break;
      if (/^#{2,3}\s/.test(line) && line.trim() !== section.marker.trim()) break;
      if (line.trim() === "" && lines[i + 1]?.trim() === "") break;
      if (line.trim()) content.push(line.trim());
    }
  }

  if (content.length > 0) {
    if (section.expand) {
      // 🔹 Uses a "clean" callout with a title
      const calloutType = section.marker.match(/\[!(.*?)\]/)?.[1] || "info";
      const title = section.name || section.title || "";
      return makeExpandable(calloutType, title, content);
    } else {
      // 🔹 Return raw content only
      return content.join("\n");
    }
  }
  return "";
}

// Build table
const pages = dv.pages(path).sort(p => p.file.name, "asc");
const rows = [];

for (const page of pages) {
  const row = [page.file.link];
  for (const section of configs) {
    row.push(await extractSection(page, section));
  }
  if (row.some((cell, i) => i > 0 && cell)) rows.push(row);
}

dv.table(["Lesson", ...configs.map(s => s.name || "(No Name)")], rows);

```