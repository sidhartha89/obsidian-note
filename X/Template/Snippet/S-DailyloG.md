<%*
// --- CONFIGURATION ---
const dailyNoteFolder = "Daily Notes";
const dailyNoteTemplate = "X/Template/Format/B-Daily Note Template.md";
const captureSection = "# Capture";
// --------------------

// Capture types (label shown in the suggester → [emoji, isTask])
const types = [
  ["🧭 Intention",      "🧭",  false],
  ["✅ New Task",       "✅",  true ],
  ["🌱 Motivation",     "🌱",  false],
  ["💬 Gratitude",      "💬",  false],
  ["😴 Event",          "😴",  false],
  ["💀 Dang",           "💀",  false],
  ["⭐ Something good", "⭐",  false],
  ["💩 Screw-up",       "💩",  false],
  ["❓ wtf?",           "❓",  false],
];

const notice = (msg) => new Notice(msg, 8000);

// 1. Choose type
const chosen = await tp.system.suggester(
  types.map(t => t[0]),
  types,
  true,
  "What type of capture?"
);
if (!chosen) return;

const [_, emoji, isTask] = chosen;

// 2. Enter the value
const value = await tp.system.prompt(`${emoji} ...`);
if (!value || value.trim() === "") return;

// 3. Build date/time
const date    = tp.date.now("YYYY-MM-DD");
const time    = tp.date.now("HH:mm");
const dateLink = `[[${date}]]`;

// 4. Build the final line
let line;
if (isTask) {
  line = `- [ ] ✅ ${value} - ${time} \\ ${dateLink}`;
} else {
  line = `- ${emoji} ${value} - ${time} \\ ${dateLink}`;
}

// 5. Ensure the daily note exists
const dailyPath = `${dailyNoteFolder}/${date}.md`;
let dailyFile = app.vault.getAbstractFileByPath(dailyPath);

if (!dailyFile) {
  // Create from the template
  const templateFile = app.vault.getAbstractFileByPath(dailyNoteTemplate);
  if (!templateFile) {
    notice("❌ Daily note template not found.");
    return;
  }
  const templateContent = await app.vault.read(templateFile);
  dailyFile = await app.vault.create(dailyPath, templateContent);
  // Let Templater process the newly created file if needed
  await new Promise(r => setTimeout(r, 300));
  dailyFile = app.vault.getAbstractFileByPath(dailyPath);
}

// 6. Read content and insert after the # Capture section
let content = await app.vault.read(dailyFile);

if (content.includes(captureSection)) {
  // Insert after the heading, at the end of the block
  const idx = content.indexOf(captureSection) + captureSection.length;
  // Find the next heading or end of file
  const afterSection = content.slice(idx);
  const nextHeading  = afterSection.search(/\n#+ /);
  
  if (nextHeading === -1) {
    // No next heading — insert at the end
    content = content + "\n" + line;
  } else {
    // Insert before the next heading
    const insertAt = idx + nextHeading;
    content = content.slice(0, insertAt) + "\n" + line + content.slice(insertAt);
  }
} else {
  // Section does not exist — create at the end
  content = content + "\n" + captureSection + "\n" + line;
}

await app.vault.modify(dailyFile, content);
notice(`${emoji} Capture saved to daily ${date}`);
%>