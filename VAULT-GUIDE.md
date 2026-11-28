---
title: Vault Guide
cssclasses:
  - wide-page
---

# Vault Guide

> [!info] What this file is
> This is the owner's manual for this Obsidian vault. It describes the **current, cleaned state**: English content, the original folder system and templates, updated Bases, and all 44 declared community plugins installed.
>
> Last reviewed: **2026-10-24**. Start with section 1; the rest is reference.

---

## 1. Quick start

### 1.1 What this vault is

This is a personal knowledge management (PKM) system, not a plain folder of notes. It combines:

- **PARA-style flow** — inbox → knowledge → projects → archive.
- **Johnny Decimal numbering** inside `Knowlegde/` (`00`–`05`).
- **Hubs / MOCs** in `X/hubs` for topic-based navigation.
- **Templates** (Templater) for every note type.
- **Databases** — native Obsidian **Bases** (`.base`) and **Dataview** queries.
- **Daily notes, memos, writing drafts, book notes, and a video/content pipeline.**
- **Git** for version history.

### 1.2 Five things to remember

1. **`+` is the inbox.** New notes, clippings, and loose thoughts land there.
2. **`X` is the system.** Templates, snippets, hubs, media, scripts, and Dataview dashboards live there. Do not put normal notes in `X`.
3. **`Knowlegde` and `Write` are permanent storage.** Knowledge goes in `Knowlegde`; your own writing goes in `Write`.
4. **Notes connect through YAML properties and wikilinks.** The important properties are `dateCreated`, `tags`, `type`, `area`, `project`, `subject`, and `related`.
5. **`Index & Bases` contains the dashboards.** `.base` files and Dataview queries read notes automatically. If a folder path or property name changes, the dashboard goes empty.

### 1.3 First 10 minutes

1. **Restart Obsidian once.** The 21 newly installed plugins only load after a restart.
2. Open **`INDEX.md`** — the home dashboard.
3. Open today's daily note with `Ctrl+Shift+D` and write one capture.
4. Skim the folder map in section 2.
5. Before adding personal notes, change the Git remote (section 11). The vault still points to the previous owner's public repository.

> [!warning] Do not push yet
> `origin` is still `https://github.com/NonakaVal/MyObsidianSetup.git`. Pushing personal notes there would publish them to someone else's repository.

---

## 2. Folder map

### 2.1 Top level

| Folder | Purpose | What belongs there | What should not |
|---|---|---|---|
| **`+`** | Global inbox | Clippings, quick notes, temporary fragments, imported files | Permanent knowledge, project notes |
| **`Daily Notes`** | Daily journal | `YYYY-MM-DD.md` notes created by the Daily Notes plugin | Anything else |
| **`Index & Bases`** | Dashboards | `.base` databases, maps, boards, canvases | Normal notes |
| `Index & Bases/Bases` | All `.base` files | Boards, Books, Calendar, Concepts, Knowlegde, Media, Memos, MOC, Orphanage, Recents, ShareNotes, Snippets, Write | — |
| `Index & Bases/Maps & Boards` | Visual maps | Kanban boards, canvases, manual MOCs | — |
| **`Knowlegde`** | Permanent knowledge | Concepts, resources, books, code, work, fleeting "Dots" | Personal journal, writing drafts |
| `Knowlegde/00 Dots` | Fleeting insights | Small ideas not yet developed | Long articles |
| `Knowlegde/01 Recources` | References | PDFs, docs, checklists, external material | Your own opinion |
| `Knowlegde/02 Concept` | Concepts | Explanations, definitions, technical notes | Book summaries |
| `Knowlegde/03 Books` | Book notes | One note per book, with metadata | Reading list only |
| `Knowlegde/04 Code` | Code/tech | Configs, scripts, projects, toolbox, workflows | General programming concepts (those go in `02 Concept`) |
| `Knowlegde/05 Work` | Work | Areas/projects for work | Personal writing |
| **`Memos`** | Quick personal notes | Short thoughts, quotes, moments | Long essays |
| `Memos/Open` | Active memos | New memos awaiting review | Archived memos |
| `Memos/Archived` | Old memos | Processed/aged memos | Active memos |
| **`Write`** | Your own writing | Ideas, drafts, references, thinking, scripts, media notes | Knowledge notes |
| `Write/+` | Writing inbox | Raw fragments, lines, seeds | Finished drafts |
| `Write/01 Drafts` | Drafts | Work-in-progress pieces | Final versions |
| `Write/02 References` | Research | Sources, inspiration | Your own drafts |
| `Write/03 Thinking` | Thinking | Essays, reflections, arguments | Source material |
| `Write/04 Roteiros` | Scripts | Video scripts, talks | Final video files |
| `Write/05 Music & Games & Movies` | Media notes | Lyrics, reviews, lists | — |
| **`X`** | System | Templates, snippets, hubs, media, scripts, Dataview dashboards | Personal notes |
| `X/Template/Format` | Note templates | Templates that create a whole note | Insertable snippets |
| `X/Template/Journaling` | Journaling prompts | Standalone reflective templates | Daily note template |
| `X/Template/Snippet` | Insertable snippets | Small chunks inserted into an existing note | Whole-note templates |
| `X/hubs` | MOCs | Hub notes that link topics by `subject` | Long articles |
| `X/Assets/Dataview` | Query library | Reusable Dataview/DataviewJS dashboards | Rendered dashboards (copy them into notes) |
| `X/Media` | Attachments | Images, GIFs, PDFs, screenshots | Notes |
| `X/Shell Commands` | Python toolbox | Git, transcription, local server, CSS helpers | Active commands (only 2 are wired) |
| **`0-Vault-Logo`** | Logo assets | Only `.placeholder` currently | — |

> [!note] Spelling is intentional
> The folders **`Knowlegde`** and **`01 Recources`** keep their original spelling. Dozens of Bases, templates, and queries depend on these exact paths. Do not rename them without updating every reference.

### 2.2 Current content

The vault is intentionally **content-light** right now: the system layer is complete, but the previous owner's notes were removed. What remains:

- `Knowlegde/01 Recources` — two reference documents (Linux commands, Dataview snippets).
- `Write/02 References/03.1 Researches` — one research note on book-writing templates.
- `X` — the full system layer.
- Empty folders contain a `.gitkeep` so Git preserves them.

Create your own notes in `+`, `Daily Notes`, `Knowlegde`, `Memos`, or `Write`.

### 2.3 Flow

```
                    ┌──────────────────────┐
                    │      INDEX.md        │
                    │  Boards.base         │
                    │  Recents.base        │
                    │  task tabs           │
                    └──────────┬───────────┘
                               │ embeds / links
        ┌──────────────────────┼──────────────────────┐
        │                      │                      │
  Daily Notes             Bases (.base)         Maps & Boards
        │                      │                      │
        │ dateCreated          │ filters on           │ links
        ▼                      ▼ properties           ▼
     Notes ───────────────► YAML metadata ◄──────── Hubs (subject)
        │  tags / links          │
        └──────────► Knowlegde / Write / Memos
```

---

## 3. How everything is joined

### 3.1 Six ways a note is connected

| Connection | Example | Used by |
|---|---|---|
| **Wikilink** | `[[hub-python]]` | Graph, backlinks, hubs |
| **Embed** | `![[2026-03-09#Capture]]` | `Write/+captures.md` pulls daily capture sections |
| **YAML property link** | `project: "[[My Project]]"` | Bases, Dataview, graph |
| **Tag** | `#calendar/daily`, `#memo` | Search, Dataview, Bases |
| **Folder location** | `file.inFolder("Knowlegde/02 Concept")` | Bases |
| **File name** | `2026-10-24.md` | Daily notes, weekly/monthly links |

A note becomes "part of the system" when it has at least one of:

- a `dateCreated` link to a daily note, **or**
- an `area` / `project` link, **or**
- a `subject` link to a hub, **or**
- a tag that a dashboard queries.

### 3.2 Anatomy of a well-connected note

```yaml
---
dateCreated: '[[2026-10-24]]'      # backlink to the daily note
tags:
  - concept                         # used by dashboards
  - area/work                       # hierarchical area tag
type: project_note                  # used by project dashboards
project: "[[My Project]]"           # parent project
area: "[[My Area]]"                 # grandparent area
subject:
  - "[[hub-tec]]"                   # topical hub / MOC
related:
  - "[[Another Note]]"              # lateral connection
status: active
summary: One-line description.
---
# Note title

Body with `[[links]]` to other notes.
```

### 3.3 Property dictionary

| Property | Expected value | Used by | Notes |
|---|---|---|---|
| `dateCreated` | Link `[[YYYY-MM-DD]]` in most templates; daily note uses `YYYY-MM-DD @ HH:mm` | Backlinks, human navigation | The link is what puts a note on a day's backlinks. |
| `tags` | YAML list | Dataview, Bases, search | See tag dictionary below. |
| `type` | `project`, `project_note`, `area_family`, `area_note`, `Note` | Project/area dashboards | Keep values stable. |
| `area` | Link to area note/folder | `T-new-area`, `W-Collectors Guardian`, `V-01` | Usually `"[[<% tp.file.folder() %>]]"`. |
| `project` | Link to project note/folder | `T-new-project`, `Z-project note` | Parent project. |
| `subject` | List of hub links | `Concepts.base`, hubs, graph | Example: `"[[hub-tec]]"`. |
| `related` | List of links | Graph, memos, projects | Lateral connections. |
| `status` | `idea`, `in-progress`, `not-started`, `unread`, `reading`, `done`, `Finished`, `backlog`, `active` | Books.base, videos, projects | Values are inconsistent; pick a vocabulary. |
| `summary` | Short text | Tables/cards | Filled by prompts in several templates. |
| `rank` | Number | Memos/videos/projects | Manual priority. |
| `share_link`, `share_updated` | URL / ISO date | `ShareNotes.base` | Used by the Share Note workflow. |
| `banner`, `banner_y` | Image URL / number | Simple Banner | Used on INDEX and board notes. |
| `cover`, `localCover` | Image URL / local filename | Books.base cards | Book covers. |
| `author`, `genres`, `publisher`, `published`, `volume`, `isbn` | Text | Books.base | Book metadata. |
| `title`, `subtitle`, `aliases` | Text | Books, notes | `aliases` is native Obsidian. |
| `week` | Link `[[YYYY [Week] WW]]` | Daily notes | Weekly note link. |
| `daily-mood` | Emoji string, e.g. `"😄 – Happy"` | Calendar.base, mood charts | Must match the mood maps exactly. |
| `date-start`, `date-end`, `period`, `month-ref` | Dates/links | `C-Monthly-Week-Review` | Used by the review chart. |
| `cssclasses` | `wide-page`, `dashboard`, `hide-properties_reading`, `hide-properties_editing` | CSS snippets/theme | Controls layout. |
| `kanban-plugin` | `board` | Kanban plugin | Turns a note into a board. |
| `instructions` | Link | Journaling templates | Instruction notes are optional. |
| `icon` | Lucide icon name | Icon Folder plugin | Optional. |
| `id` | Button ID | Meta Bind | Used by button snippets. |

### 3.4 Tag dictionary

| Tag | Meaning | Where used |
|---|---|---|
| `dailynote` | Daily note | `B-Daily Note Template` |
| `calendar/daily` | Daily note (dashboard tag) | Mood charts, `C-Monthly-Week-Review`, `@_Garden` |
| `calendar/week` | Weekly note | `A-Weekly Note Template`, `T-content-quick-set` |
| `calendar/monthly` | Monthly note | `T-Monthly-note-template` |
| `calendar/review` | Review note | `C-Monthly-Week-Review` |
| `memo` | Memo | `T memo`, `Memos.base` |
| `book` | Book note | `T-book`, `Books.base` |
| `Dot` | Fleeting note | `T-dot` |
| `task` | Task note | `_task`, `@-videos` |
| `project` | Project | `T-new-project`, `knowldge-forge-new-note` |
| `effort` | Active effort | `knowldge-forge-new-note` |
| `area/<folder>` | Area auto-tag | `T-new-area`, `Z-new-area-note` |
| `area/youtube_channel` | YouTube channel area | `T-youtube-channel` |
| `script` | Script/video | `T-video-outline`, `T-youtube-video` |
| `content` | Content production | `T-content-quick-set` |
| `writing` | Writing | `W-New-Short-Story` |
| `resources` | Resource | `doc-vault-snippet-dataview` |
| `resources/youtube` | YouTube resource | `S-Youtube-Batch-Importer` |
| `youtube` | YouTube | `V-01-YouTube-Video-Idea` |
| `dashboard` | Dashboard | Board notes |
| `board` | Kanban board | Board notes |
| `architect/renovate` | Garden/renovation state | `Datascience Learned` |
| `garden/seed`, `garden/plant`, etc. | Digital garden states | `@_Garden` (not used by current templates) |

> [!tip] Daily tag consistency
> `B-Daily Note Template` writes both **`dailynote`** and **`calendar/daily`**. The mood charts and `C-Monthly-Week-Review` query `#calendar/daily`, so new daily notes appear correctly.

### 3.5 The daily note spine

`B-Daily Note Template` is the most important template:

1. Asks for a mood (5 emoji options, or a custom value).
2. Creates YAML: `dateCreated`, `tags: dailynote, calendar/daily`, `week` link, `daily-mood`.
3. Inserts a daily quote from `tp.web.daily_quote()`.
4. Inserts previous/next day links.
5. Places the cursor in the body.
6. Ends with a `# Capture` section.

Example:

```markdown
---
dateCreated: 2026-07-29 @ 14:27
tags:
  - dailynote
  - calendar/daily
week: '[[2026 Week 31]]'
daily-mood: "😄 – Happy"
---

// Daily quote
> [!quote] What is a weed? A plant whose virtues have not yet been discovered.
> — Ralph Emerson

[[2026-07-28|↶ Previous Day]] | [[2026-07-30|Following Day ↷]]

2026-07-29's Note

---

# Capture

- [ ] ✅ task 1 - 14:27 \ [[2026-07-29]]
```

The daily note is the **chronological hub**. When another note has `dateCreated: '[[2026-07-29]]'`, it appears in that day's **backlinks**.

`S-DailyloG` is the quick-capture snippet that appends lines to today's `# Capture` section with an emoji, time, and link back to the daily note. It runs through Templater and is bound to `Alt+Shift+D`; rebind it under **Settings → Hotkeys** or **Settings → Templater → Template hotkeys** if you prefer another key.

### 3.6 Hubs (MOCs)

Hubs are tiny notes in `X/hubs` that contain a `subject:` list:

```yaml
---
subject:
  - "[[hub-tec]]"
  - "[[hub-data-wrangling]]"
  - "[[hub-python]]"
---
```

- A normal note joins a hub by putting the hub link in its own `subject:` property.
- A hub joins a parent hub the same way.
- `Concepts.base` has a **Dev & TI** view that filters `subject.contains(link("hub-tec"))`.
- Hubs create the topical spine of the graph.

Current hubs: `hub-aoc`, `hub-css`, `hub-growth`, `hub-linux`, `hub-menagement`, `hub-mkt`, `hub-pkm`, `hub-planning`, `hub-python`, `hub-social-midia`, `hub-tec`, `hub-work`.

Some are empty (`hub-aoc`, `hub-pkm`) and some reference hubs that do not exist (`hub-bi`, `hub-copy`, `hub-ect`, `hub-git`, `hub-sql`, `hub-llm`, etc.). Create the missing hubs you need or remove those links.

### 3.7 Areas, projects, and notes

The intended hierarchy is:

```
Area (type: area_family)
└── Project (type: project)
    └── Project note (type: project_note)
```

- An **area** is a long-lived responsibility (e.g. "Work", "YouTube").
- A **project** is a finite outcome inside an area.
- A **project note** is a meeting, decision, research note, etc. inside a project.

The templates connect them by setting:

```yaml
area: "[[<% tp.file.folder() %>]]"       # area note uses its folder name
project: "[[<% tp.file.folder() %>]]"    # project note uses its folder name
```

This only works if **the note name matches the folder name**. If you create `Knowlegde/05 Work/My Area/My Area.md`, the area link resolves. If you name the note differently, the link breaks.

`T-new-area` also auto-adds a tag after the template runs:

```js
frontmatter["tags"] = `area/${tp.file.folder().toLowerCase().split(" ").join("_")}`;
```

`Z-new-area-note` adds a deeper tag: `area/<folder>/<title>`.

### 3.8 Bases — the native databases

A `.base` file is **YAML**, not Markdown. Obsidian's core **Bases** plugin renders it as an interactive table/cards view. Example:

```yaml
filters:
  and:
    - file.inFolder("Knowlegde/02 Concept")
views:
  - type: table
    name: All concepts
    order:
      - file.name
      - tags
      - file.mtime
    sort:
      - property: file.mtime
        direction: DESC
```

Embed a Base in a note with:

```markdown
![[Concepts.base]]
```

> [!warning] Empty Base views
> If a view is empty, 90% of the time it is a **folder path** or **property name** mismatch. Open the `.base` file and compare the `file.inFolder("...")` string with the real folder in the file explorer.

### 3.9 Dataview vs Bases

The vault uses **both**:

| | Bases | Dataview |
|---|---|---|
| File type | `.base` YAML | Code block inside a note |
| Syntax | `filters`, `formulas`, `views` | ` ```dataview ` / ` ```dataviewjs ` |
| Good for | Tables, cards, interactive views | Tasks, computed columns, JavaScript charts |
| Used in | `Index & Bases/Bases` | `X/Assets/Dataview`, `INDEX.md`, `C-Monthly-Week-Review` |
| Requires | Core Bases plugin (enabled) | Dataview community plugin (installed) |

Do not paste Dataview syntax into a `.base` file, and do not paste Base YAML into a Dataview block.

### 3.10 Graph and orphan detection

- `Orphanage.base` lists notes with no inlinks/outlinks, plus placeholder/uncreated links.
- `X/Assets/Dataview/@-not-created-notes.md` lists unresolved links that appear in 2+ notes.
- The graph is configured to show tags and orphans (`graph.json`).
- **Always update links** is enabled (`app.json`), so renaming/moving a note updates its links.

---

## 4. Daily, weekly, monthly use

### 4.1 Daily (5–15 minutes)

1. Open `INDEX` (home dashboard).
2. Open today's daily note with `Ctrl+Shift+D` (core Daily Notes).
   - If it does not exist, Obsidian creates it from `X/Template/Format/B-Daily Note Template`.
3. Pick a mood when prompted.
4. Write in `# Capture`:
   - Free text.
   - Tasks as `- [ ]`.
   - Quick captures with `S-DailyloG`.
5. At the end of the day, move durable ideas out of the daily note:
   - Concept → `Knowlegde/02 Concept`
   - Source/reference → `Knowlegde/01 Recources`
   - Personal thought → `Memos/Open`
   - Writing fragment → `Write/+`
6. Do not leave permanent knowledge in the daily note.

### 4.2 Weekly (20–30 minutes)

1. Create a weekly note from `A-Weekly Note Template` (Templater, or Periodic Notes after you configure it).
2. Review open tasks in `INDEX` → **To Do** tab.
3. Process the `+` inbox:
   - Move to `Knowlegde`, `Write`, or `Memos`.
   - Delete what is no longer useful.
4. Review `Memos/Open`; move stale memos to `Memos/Archived`.
5. Open `Orphanage.base`:
   - Link or delete orphans.
   - Create or remove uncreated links.
6. Update the relevant hub (`X/hubs`) with new topics.
7. Plan the next week in the weekly note.

### 4.3 Monthly (30–60 minutes)

1. Create a monthly note from `T-Monthly-note-template`; the file name must be `YYYY-MM`.
2. Create a review from `C-Monthly-Week-Review`; enter the start and end dates.
3. Check the mood chart (it reads `#calendar/daily`).
4. Review `Books.base`, `Write.base`, `Knowlegde.base`, `Media.base`.
5. Archive old projects and memos.
6. Fix broken Base paths and broken links.
7. Commit a Git checkpoint.

### 4.4 Capture → permanent pipeline

```
Quick capture
   │
   ├─► + (clippings, imports)
   ├─► Daily Notes (journal, tasks, mood)
   ├─► Memos/Open (personal thoughts)
   └─► Write/+ (writing fragments)
          │
          ▼
   Process within 1 week
          │
          ├─► Knowlegde/00 Dots (small insight)
          ├─► Knowlegde/02 Concept (developed idea)
          ├─► Knowlegde/01 Recources (source material)
          ├─► Write/01 Drafts (your piece)
          └─► Knowlegde/05 Work (work project)
```

### 4.5 Decision tree: where does this note go?

| If it is... | Put it in... | Template |
|---|---|---|
| A quick thought, quote, moment | `Memos/Open` | `T memo` |
| A clipping from the web/VS Code | `+` | none |
| A daily journal entry | `Daily Notes` | `B-Daily Note Template` |
| A small insight not yet developed | `Knowlegde/00 Dots` | `T-dot` |
| A source, PDF, checklist | `Knowlegde/01 Recources` | `A-new-note` |
| A concept you can explain | `Knowlegde/02 Concept` | `A-new-note` + `subject` |
| A book | `Knowlegde/03 Books` | `T-book` |
| Code/config/script/workflow | `Knowlegde/04 Code/04.x` | `A-new-note` |
| A work area/project | `Knowlegde/05 Work/<Area>/<Project>` | `T-new-area`, `T-new-project`, `Z-project note` |
| Your own writing fragment | `Write/+` | `A-new-note` or `W-New-Short-Story` |
| A writing draft | `Write/01 Drafts` | `W-New-Short-Story` |
| Research for writing | `Write/02 References` | `A-new-note` |
| A thinking piece | `Write/03 Thinking` | `A-new-note` |
| A video script | `Write/04 Roteiros` | `T-video-outline` |
| A video idea | a video folder (create it) | `T-youtube-video`, `V-01-YouTube-Video-Idea` |
| A task | daily note or `_task` | `_task` |
| A map/dashboard | `Index & Bases/Maps & Boards` | manual / canvas |

---

## 5. Note recipes (every format template)

All templates are in `X/Template/Format`.

| Template | Use it for | What it does | Watch out |
|---|---|---|---|
| `A-new-note.md` | Any generic note | Adds `dateCreated` link | No body structure; add your own |
| `A-Weekly Note Template.md` | Weekly note | `calendar/week` tag, prev/next week links, cursor | Configure Periodic Notes or create manually |
| `B-Daily Note Template.md` | Daily note | Mood prompt, quote, prev/next day, `# Capture`, cursor | Used by the Daily Notes plugin |
| `C-Monthly-Week-Review.md` | Monthly/weekly review | Prompts start/end dates; DataviewJS mood line chart | Queries `#calendar/daily` |
| `knowldge-forge-new-note.md` | Legacy "Knowledge Forge" project note | Project/effort tags, `hub-pkm`, example links | Edit the example links before use |
| `T memo.md` | Quick memo | Tag `memo`; auto-moves to `Memos/Open` | Creates the folder if missing |
| `T-book.md` | Book note | Book metadata, cover, status, review sections | `{{title}}` placeholders need Book Search or manual fill |
| `T-content-quick-set.md` | Content production | Tag/summary prompts, folder picker, production checklist | Generic content workflow |
| `T-dot.md` | Fleeting note | Tag `Dot`, `subject` property | `dateCreated` syntax is correct |
| `T-item-info-set.md` | Collector item research | Provenance/history checklists | No frontmatter; standalone checklist |
| `T-Monthly-note-template.md` | Monthly note | `calendar/monthly`, prev/next month links | Needs filename `YYYY-MM` |
| `T-new-area.md` | Area index | `type: area_family`, auto `area/<folder>` tag | Folder name must match note name |
| `T-new-project.md` | Project index | `type: project`, project link, description/goal/tasks/logs | Folder name must match note name |
| `T-video-outline.md` | Video script | `script` tag, summary prompt, `status: in-progress` | Set `area:` manually |
| `T-youtube-channel.md` | YouTube channel area | `area/youtube_channel` tag | Rename the tag for your own channel |
| `T-youtube-video.md` | Video idea | `script` tag, summary prompt, `status: idea`, rank/chance | Set `area:` manually |
| `V-01-YouTube-Video-Idea.md` | Video idea structure | `task`/`youtube` tags, central idea prompt, content blocks | Set `area:` manually |
| `V-_-Base-Note.md` | Generic video/content note | Folder picker under `Write/04 Roteiros`, auto-move, `created`/area/tags | Change `baseFolder` if you use another root |
| `W-Collectors Guardian.md` | Generic work area note | Folder-based area link, summary prompt, tag picker, `type: area_note`, `hub-work` | Rename the template if you prefer a neutral name |
| `W-New-Short-Story.md` | Short story | `writing` tag, summary prompt | No body structure |
| `Z-new-area-note.md` | Area note | `type: area_note`, auto `area/<folder>/<title>` tag | Parent area must exist |
| `Z-project note.md` | Project note | `type: project_note`, project link, folder picker, auto-move | Defaults to `Knowlegde/04 Code/04.3 Projects` |
| `_task.md` | Task note | `task` tag | `dateCreated` syntax is correct |

### 5.1 New memo

1. Command palette → **Templater: Insert template** → `T memo`.
2. It creates the note in `Memos/Open`.
3. Write the thought.
4. Archive it later in `Memos/Archived`.

### 5.2 New concept

There is **no general concept template** in this vault. Use `A-new-note` and add:

```yaml
---
dateCreated: '[[YYYY-MM-DD]]'
tags:
  - concept
subject:
  - "[[hub-tec]]"
---
```

Then link it to related concepts in the body. If you want, create a dedicated `T-concept.md` (section 6.3 shows how).

### 5.3 New book

1. Use `T-book`.
2. Fill in `title`, `author`, `status`, `cover` manually (the `{{...}}` fields come from the Book Search plugin, which is optional and not installed).
3. Put the note in `Knowlegde/03 Books`.
4. `Books.base` will show it if `status` matches one of its views (`reading`, `done`, `to-read`, `backlog`).

### 5.4 New area / project

1. Create the folder: `Knowlegde/05 Work/<Area>/`.
2. Create the area note inside it with the same name: `<Area>/<Area>.md` using `T-new-area` or `Z-new-area-note`.
3. Create the project folder inside the area: `<Area>/<Project>/`.
4. Create the project note inside it with the same name: `<Project>/<Project>.md` using `T-new-project`.
5. Create project notes using `Z-project note`; change its `meetingsFolder` constant if your projects live outside `Knowlegde/04 Code/04.3 Projects`.
6. Add `subject: "[[hub-work]]"` to connect to the work hub.

### 5.5 New video

1. Create a folder for the channel, e.g. `Knowlegde/05 Work/YouTube/My Channel/`.
2. Create `My Channel.md` with `T-youtube-channel`.
3. Create video ideas with `T-youtube-video` or `V-01-YouTube-Video-Idea`.
4. Create the script with `T-video-outline`.
5. Update the `area:` property to point to your real channel note.
6. `X/Assets/Dataview/@-videos.md` is a pipeline dashboard driven by `#task` notes and the `status` property. Its buttons call TaskNotes views.

### 5.6 New writing piece

1. Capture fragments in `Write/+`.
2. Move to `Write/01 Drafts` when you start drafting.
3. Use `W-New-Short-Story` for fiction, `A-new-note` for non-fiction.
4. Keep research in `Write/02 References`.
5. Move finished thinking to `Write/03 Thinking`.
6. `Write.base` groups everything by stage.

### 5.7 Journaling templates

`X/Template/Journaling` contains 8 standalone templates:

| Template | Sections |
|---|---|
| `5-Minute Morning Kickstart Template.md` | Gratitude, top priorities, mood check, quote/affirmation |
| `5-Minute Evening Reflection Template.md` | Something good, gratitude, small step, improvements |
| `Daily Highlights and Lowlights Template.md` | Highlights, lowlights, lessons, areas for improvement |
| `Gratitude Journal Template.md` | Three things, person, accomplishment, nature, unexpected positive, reflection |
| `Personal Reflection Template.md` | State of mind, experiences, values, challenges, future, gratitude, open reflection |
| `Reading Journal Template.md` | Key takeaways, quotes, reflections, rating, next goal |
| `Skill Mastery Log Template.md` | Date-based skill practice log |
| `Stress and Anxiety Relief Template.md` | Stress level, stressors, sensations, thoughts, coping, effectiveness, plan |

They use `Date` and `instructions` properties. The instruction notes they link to are optional; create them if you want the links to resolve.

---

## 6. How to create a new template

### 6.1 Which engine should you use?

The vault has **two** template systems:

| Engine | Where | What it does |
|---|---|---|
| **Core Templates** | Settings → Templates → folder `X/Template` | Inserts raw text; does **not** execute Templater code |
| **Templater** | Settings → Templater → folder `X/Template` | Executes `<% ... %>` code, prompts, moves files, changes properties |

**Use Templater.** The core Templates plugin is enabled, but if you use its "Insert template" command on a Templater template, you will paste raw `<% ... %>` code into the note.

### 6.2 Where to put the file and how to name it

- Whole-note templates → `X/Template/Format/`
- Journaling prompts → `X/Template/Journaling/`
- Insertable snippets → `X/Template/Snippet/`
- Do **not** put templates in `+`, `Knowlegde`, or `Write`.

Naming convention:

| Prefix | Meaning |
|---|---|
| `A-` | Calendar/periodic notes (weekly) |
| `B-` | Daily note |
| `C-` | Review |
| `T-` | Type templates (memo, book, project, area, video…) |
| `V-` | Video |
| `W-` | Work/writing |
| `Z-` | Note variants / child notes |
| `_` | System/base/helper |
| `S-` | Action snippets |
| `@` | Dataview/Base snippets |
| `&` | Dashboard/chart snippets |
| `%` | Meta Bind/formatting snippets |

### 6.3 Minimal working template

Create `X/Template/Format/T-meeting.md`:

```markdown
---
dateCreated: '[[<% tp.date.now("YYYY-MM-DD") %>]]'
tags:
  - meeting
type: meeting
area: "[[<% tp.file.folder() %>]]"
attendees:
summary:
---

# <% tp.file.title %>

**Date:** <% tp.date.now("YYYY-MM-DD") %>
**Attendees:** <% await tp.system.prompt("Attendees") %>

## Agenda
<% tp.file.cursor() %>

## Decisions
- 

## Action items
- [ ] 
```

### 6.4 Templater syntax cheat sheet

| Syntax | What it does |
|---|---|
| `<% ... %>` | Run one expression |
| `<%* ... %>` | Run multi-line JavaScript (no output unless you use `tR +=`) |
| `<%_ ... %>` | Run and trim surrounding whitespace |
| `<%- ... %>` | Trim the newline before the tag |
| `<% tp.date.now("YYYY-MM-DD") %>` | Today's date |
| `<% tp.date.now("YYYY-MM-DD", -1) %>` | Yesterday (`1` = tomorrow) |
| `<% tp.date.now("YYYY [Week] WW") %>` | Week label, e.g. `2026 Week 43` |
| `<% tp.date.weekday("YYYY-MM-DD", 0) %>` | Weekday date (see `_ tp all days week` for 0–6) |
| `<% tp.date.yesterday("YYYY-MM-DD") %>` | Yesterday |
| `<% tp.date.tomorrow("YYYY-MM-DD") %>` | Tomorrow |
| `<% await tp.system.prompt("Question") %>` | Ask for text |
| `<% await tp.system.prompt("Question", "default") %>` | Ask with a default |
| `<% await tp.system.suggester(["A","B"], ["a","b"]) %>` | Pick from a list |
| `<% tp.system.clipboard() %>` | Read the clipboard |
| `<% tp.file.title %>` | Current file name |
| `<% tp.file.folder() %>` | Current folder name |
| `<% tp.file.path(true) %>` | Vault-relative path |
| `<% tp.file.cursor() %>` | Place the cursor here |
| `<% tp.file.move("Folder/Name") %>` | Move the file |
| `<% tp.file.rename("New name") %>` | Rename the file |
| `<% tp.file.content %>` | Current file content |
| `<% tp.frontmatter.cover %>` | Read a YAML property |
| `<% tp.web.daily_quote() %>` | Fetch a daily quote (needs internet) |
| `<% tp.app %>` / `app` | Obsidian app object |
| `<% tp.obsidian %>` | Obsidian API namespace |
| `<% tp.hooks.on_all_templates_executed(async () => { ... }) %>` | Run code after all templates finish |
| `tR += "text"` | Append output inside `<%* ... %>` |

> [!tip] `tp.file.cursor()` only works when the template is inserted into a note, not when previewing the template file.

### 6.5 Registering and using the template

1. Make sure **Settings → Templater → Template folder location** is `X/Template` (already set).
2. Keep **Trigger Templater on new file creation** on (already set).
3. Open the note where you want to insert the template.
4. Command palette → **Templater: Insert template** → choose your file.
5. Or assign a hotkey:
   - Settings → Hotkeys → search `Templater: Insert template`, or
   - Settings → Templater → **Template hotkeys** → add your template → assign a key.
6. To create a brand-new note from a template:
   - Command palette → **Templater: Create new note from template**.
   - New notes default to `+` (`app.json` → `newFileFolderPath`).

### 6.6 Auto-apply a template to a folder

Settings → Templater → **Folder Templates** → Add:

| Folder | Template |
|---|---|
| `Knowlegde/02 Concept` | `X/Template/Format/T-concept.md` |
| `Memos/Open` | `X/Template/Format/T memo.md` |
| `Write/01 Drafts` | `X/Template/Format/W-New-Short-Story.md` |

No folder rules are configured yet. When you add one, a new note in that folder receives the template automatically.

> [!warning] Folder templates + moving files
> Do not combine a folder template that moves the file with a folder rule for the destination, or you can get a loop. For example, `T memo` moves the file to `Memos/Open`; do not also set a folder template for `Memos/Open` that moves it again.

### 6.7 Daily, weekly, monthly templates

- **Daily**: Settings → Daily Notes → Template file location = `X/Template/Format/B-Daily Note Template`. Folder = `Daily Notes`. Already configured.
- **Weekly/monthly**: Periodic Notes is installed but not configured. Either configure it in **Settings → Periodic Notes**, or create the notes manually from `A-Weekly Note Template` / `T-Monthly-note-template` via Templater.
- If you replace the daily template, also update the constant in `X/Template/Snippet/S-DailyloG.md`:
  ```js
  const dailyNoteFolder = "Daily Notes";
  const dailyNoteTemplate = "X/Template/Format/B-Daily Note Template.md";
  ```

### 6.8 Snippets vs templates

- A **template** creates a whole note and usually includes YAML.
- A **snippet** is inserted into an existing note and usually contains only a block of text/code.
- Snippets live in `X/Template/Snippet`.
- Some snippets are **single lines or partial blocks** (for example, `_ tp created meta.md` is a frontmatter line, and `_ tp const folderpath.md` is a JavaScript block). Read the snippet before inserting it.
- All Templater snippets now have balanced `<% ... %>` tags and can be inserted directly. Snippets that contain only YAML lines are meant to be pasted into the frontmatter.

### 6.9 Worked example: a meeting template

Already shown in 6.3. To make it auto-apply:

1. Create folder `Knowlegde/05 Work/Meetings`.
2. Settings → Templater → Folder Templates → add `Knowlegde/05 Work/Meetings` → `T-meeting`.
3. New note in that folder → meeting template runs.

To add it to a hub, put this in the template:

```yaml
subject:
  - "[[hub-work]]"
```

### 6.10 Worked example: a new Base

Create `Index & Bases/Bases/Meetings.base`:

```yaml
filters:
  and:
    - file.inFolder("Knowlegde/05 Work/Meetings")
views:
  - type: table
    name: All meetings
    order:
      - file.name
      - dateCreated
      - attendees
      - file.mtime
    sort:
      - property: file.mtime
        direction: DESC
  - type: cards
    name: Cards
    order:
      - file.name
      - summary
    cardSize: 180
```

Embed it in a note:

```markdown
![[Meetings.base]]
```

If it is empty, check the folder name and the exact property spelling (`attendees`, not `Attendees`).

### 6.11 Worked example: a new hub

Create `X/hubs/hub-meetings.md`:

```yaml
---
subject:
  - "[[hub-work]]"
---
```

Then in a meeting note:

```yaml
subject:
  - "[[hub-meetings]]"
```

Add `hub-meetings` to the parent hub if you want a hierarchy. You do not need to add it to a Base; `X/hubs` is scanned by the graph and by any query that looks at `subject`.

### 6.12 Worked example: a new area/project

1. Folder: `Knowlegde/05 Work/My Area/`.
2. Area note: `My Area/My Area.md`, template `T-new-area`.
3. Project folder: `My Area/My Project/`.
4. Project note: `My Project/My Project.md`, template `T-new-project`.
5. Project notes: `My Project/Note.md`, template `Z-project note` (change its `meetingsFolder` constant if needed).
6. In each note, keep `area` and `project` links consistent.

### 6.13 Debugging templates

| Symptom | Likely cause | Fix |
|---|---|---|
| Raw `<% ... %>` appears in the note | Template was inserted by core Templates, not Templater | Use **Templater: Insert template** |
| Nothing happens on new file | Trigger on new file creation is off, or the template is not in a folder rule | Enable the setting; add a folder template |
| `tp is not defined` | Templater did not process the file | Insert via Templater; check the template folder |
| Prompts do not appear | Missing `await`, or a syntax error earlier in the template | Check the Templater console/developer console; simplify to one tag |
| File does not move | `tp.file.move` path is wrong or the folder does not exist | Create the folder first; use a full vault-relative path |
| Properties are not updated | `processFrontMatter` runs before the file exists | Use `tp.hooks.on_all_templates_executed` |
| Base view is empty | Folder/property mismatch | Compare the `.base` filter with the real path |
| Dataview block shows an error | Plugin disabled or wrong fence language | Enable Dataview; use `dataview` or `dataviewjs` |

---

## 7. Plugin and feature inventory

### 7.1 Installed plugins

**44 community plugins are declared in `.obsidian/community-plugins.json` and installed.** Every plugin folder contains a valid `manifest.json` whose `id` matches its folder name, plus `main.js`.

> [!important] Restart required
> The plugins were installed while Obsidian was running. **Restart Obsidian** before relying on them.

Core workflow plugins:

| Plugin | What it does in this vault |
|---|---|
| **Dataview** | Tables, task lists, DataviewJS charts, orphan detection |
| **Templater** | All templates, prompts, file moves, property updates |
| **Bases** (core) | Renders `.base` files (tables/cards) |
| **QuickAdd** | Installed; no choices configured yet |
| **Meta Bind** | Buttons and inline inputs in snippets and `@-videos` |
| **Periodic Notes** | Installed; weekly/monthly config is empty |
| **Calendar** | Calendar sidebar; daily note navigation |
| **TaskNotes** | Installed; task/kanban/calendar views are unconfigured |
| **Tabs** | ````tabs` blocks in INDEX, template browser, task views |
| **Kanban** | Renders notes with `kanban-plugin: board` as boards |
| **Charts** | `window.renderChart` in mood/review charts |

Capture, writing, and navigation:

| Plugin | What it does |
|---|---|
| **Omnisearch** | Full-text search (`Ctrl+Shift+S`) |
| **Recent Files** | Recent files sidebar |
| **Tag Wrangler** | Rename/merge tags |
| **Note Refactor** | Split notes into linked notes |
| **Checklist** | Checklist sidebar |
| **Dashboard Navigator** | Dashboard switcher |
| **GridExplorer** | Grid view of notes |
| **Journaling** | Journal-style daily view |
| **Chronology** | Timeline view |
| **Insta TOC** | Table of contents generator |
| **CustomJS** | Reusable JavaScript classes |
| **Global Search and Replace** | Vault-wide replace |
| **HTML Reader** | Render HTML files |
| **Paste Image Rename** | Rename pasted images |
| **Persistent Graph** | Keeps graph settings between sessions |
| **VSCode Editor** | VS Code-like editing |
| **Widgets** | Dashboard widgets |
| **Settings Search** | Search Obsidian settings |
| **Periodic Para** | Periodic note helper |
| **LifeOS** | Life-tracking dashboard |

Interface and formatting:

| Plugin | What it does |
|---|---|
| **Style Settings** | Theme controls (Shiba Inu, AnuPpuccin settings) |
| **Icon Folder** | Folder icons |
| **Simple Banner** | `banner` property on INDEX and board notes |
| **View Mode by Frontmatter** | Forces `X/Template` to source mode; INDEX/README to preview |
| **Callout Manager** | Manage callout types (`Alt+C`) |
| **List Callouts** | Styling for list-based callouts |
| **Outliner** | Better list editing |
| **Mind Map** | Markmap preview (`Ctrl+M`) |
| **Auto Link Title** | Fetches page titles for pasted links |
| **URL Into Selection** | Turns selected text into a link |
| **Customizable Page Header Buttons** | Back/forward/home buttons in the header |
| **Reveal Active File Button** | Reveals the active file in the explorer |
| **Remember Cursor Position** | Restores cursor position |
| **Shell Commands** | Two active commands: open vault in VS Code, open snippets folder |
| **Hotkeys for Specific Files** | `README.md` (`Alt+H`) and `INDEX.md` (`Alt+Shift+H`) |

Optional additions:

- **Book Search** — fills the `{{title}}`, `{{author}}`, etc. placeholders in `T-book`. Without it, fill those fields manually.
- **Homepage**, **Share Note**, **Obsidian Git** — not installed and no longer referenced by hotkeys. Use the Git CLI instead of Obsidian Git.

### 7.2 Core plugins

Enabled: File explorer, Global search, Quick switcher, Graph, Backlinks, Canvas, Outgoing links, Tag pane, Properties, Page preview, Daily notes, Templates, Note composer, Command palette, Editor status, Bookmarks, Outline, Word count, Workspaces, File recovery, Bases.

Disabled: Footnotes, Slash command, Markdown importer, Zettelkasten prefixer, Random note, Slides, Audio recorder, Publish, Sync, Web viewer.

### 7.3 Plugin configuration status

| Plugin | Status |
|---|---|
| Templater | Template folder `X/Template`; trigger on new file creation ON; no folder rules |
| Daily Notes | Folder `Daily Notes`; template `B-Daily Note Template` |
| Calendar | Daily notes enabled; weekly notes disabled |
| Periodic Notes | Installed; no weekly/monthly configuration |
| QuickAdd | Installed; no choices configured |
| TaskNotes | Installed; no task data/configuration |
| Shell Commands | Two commands active (open vault in VS Code, open snippets folder) |
| CSS snippets | 27 files; 25 enabled; all enabled files exist |

---

## 8. Bases and Dataview

### 8.1 Bases (13)

| Base | Purpose | Status |
|---|---|---|
| `Boards.base` | Cards of `Maps & Boards` (excludes canvas) | Works |
| `Books.base` | Book cards/tables by status/rating | Works |
| `Calendar.base` | Daily notes table + weekly/monthly/journaling views | Works; weekly/monthly/journaling use tags |
| `Concepts.base` | Concept tables/cards, Dev & TI view | Works |
| `Knowlegde.base` | All knowledge notes grouped by folder | Works |
| `Media.base` | Image/canvas/PDF inventory, orphaned images | Works |
| `Memos.base` | Memos table + relative-age alert | Works |
| `MOC.base` | Index of `Index & Bases` | Works |
| `Orphanage.base` | Notes with no in/out links, uncreated links | Works |
| `Recents.base` | Recent/created files by folder | Works; excludes `calendar/daily` |
| `ShareNotes.base` | Notes with `share_link` | Works for existing links |
| `Snippets.base` | Templates, snippets, and journaling files | Works |
| `Write.base` | Writing notes by stage | Works |

`++.base` in `+` is a simple table grouped by folder.

### 8.2 Dataview dashboards (21)

In `X/Assets/Dataview`:

`@-assets`, `@-memos`, `@-mood-and-work-tracker`, `@-not-created-notes`, `@-not-created`, `@-project-Archived`, `@-templates`, `@-videos`, `@_Architect`, `@_areas`, `@_created`, `@_Efforts`, `@_Garden`, `@_js_Charts`, `@_modified`, `@_projects`, `@_recent-created`, `@_vault-snippets-dates`, `dataviewcharts`, `_modified`, `@ Garden & Archtect Review`.

Highlights:

- `@-templates` — browsable template/snippet/journaling list with tabs and search.
- `@-memos` — memo dashboard with age priority.
- `@-not-created-notes` — unresolved links.
- `@-videos` — video pipeline; statuses `idea`, `in-progress`, `script`, `recording`, `editing`, `review`, `published`.
- `@_Garden` — digital garden aging dashboard (uses `#garden/...` tags).
- `@-mood-and-work-tracker` — mood/work chart for a fixed date range.

---

## 9. Hotkeys

`X/Assets/Hotkeys.md` is a **reference, not the source of truth**. Trust **Settings → Hotkeys**. The active bindings were curated: every shortcut below is unique, and no binding points to a deleted note or an uninstalled plugin.

| Shortcut | Action |
|---|---|
| `Ctrl+Shift+D` | Open today's daily note |
| `Ctrl+Shift+W` / `Ctrl+Shift+M` / `Ctrl+Shift+Y` | Weekly / monthly / yearly note |
| `Ctrl+Shift+P` | File explorer |
| `Ctrl+Shift+O` | Outline |
| `Ctrl+Shift+B` | Bookmarks |
| `Ctrl+Shift+S` | Omnisearch |
| `Ctrl+Shift+H` | Recent files |
| `Ctrl+Shift+T` | TaskNotes tasks view |
| `Ctrl+Shift+K` | TaskNotes kanban view |
| `Ctrl+Shift+C` | Checklist |
| `Ctrl+M` | Mind map preview |
| `Alt+Shift+D` | Quick capture (`S-DailyloG`) |
| `Alt+G` | Local graph |
| `Alt+Shift+G` | GridExplorer |
| `Alt+M` | Move file |
| `Alt+F` | Pin/unpin tab |
| `Alt+[` / `Alt+]` | Toggle sidebars |
| `Alt+A` | Workspaces |
| `Ctrl+1`…`Ctrl+9` | Go to tab |

File and tool shortcuts:

| Shortcut | Action |
|---|---|
| `Alt+H` | Open `README.md` in a new tab |
| `Alt+Shift+H` | Open `INDEX.md` in a new tab |
| ``Alt+` `` | Open the vault in VS Code |
| ``Ctrl+` `` | Open the CSS snippets folder |
| `Alt+.` / `Alt+,` | Previous / next daily note |

> [!tip] Adding shortcuts
> Obsidian allows duplicate bindings, but only one command runs. Before assigning a key, search for it in **Settings → Hotkeys** to make sure it is free.

For `S-DailyloG`, search **DailyLoG** in Settings → Hotkeys or add it under **Templater → Template hotkeys**. It is already bound to `Alt+Shift+D`; rebind it if you prefer another key.

---

## 10. Shell commands, CSS, and theme

### 10.1 Python toolbox

Two active commands in `.obsidian/plugins/obsidian-shellcommands/data.json`:

| Command | What it runs | Notes |
|---|---|---|
| `>_ Open vault in vs code` | `code --goto {{vault_path}}` | Works when `code` is on PATH |
| `>_ Open Css Snippets Folder` | `code --goto {{vault_path}}/.obsidian/snippets` | Works when `code` is on PATH |

The `X/Shell Commands` folder contains the vault's Python scripts:

| Script | Purpose | Status |
|---|---|---|
| `config.py` | Shared paths | Resolves the vault from the script location; defines `REPO_PATH` |
| `git_pull.py` / `git_push.py` | Git pull/push | Work on Windows; use your configured Git credentials |
| `transcription.py` / `quick-transcriptor.py` | Whisper audio transcription | Needs `whisper`, `numpy`, and `ffmpeg`; set `AUDIO_PATH` (defaults to `~/Music`) |
| `localserver.py` | Local HTTP file browser on port 5000 | Needs `Flask`; serves the vault and your user folders |
| `cycle_focus.py` | Cycles CSS focus modes in `ux-focus.css` | Works; rewrites the FOCUS blocks in place |
| `show_folders.py` | Enables/disables `ux-customize.css` | Works; edits `appearance.json` |
| `set_templater_folder.py` | Toggles Templater between `X/Template` and `X/Template/Snippet` | Works; edits Templater's `data.json` |

Paths are resolved from the script location, so the scripts work on Windows without edits. Only the external tools (`ffmpeg`, `whisper`, `Flask`) need to be installed.

### 10.2 CSS and theme

- Theme: **Night Owl**, accent `#62e0f9`, font `Aldo`, base font 14, ribbon hidden.
- **27 CSS snippet files** exist in `.obsidian/snippets`.
- **25 snippets are enabled**, and all enabled files exist. The 11 files that previously lived only in `.obsidian/themes/snippets` are now in `.obsidian/snippets`; the redundant theme copy was removed.
- Two files are present but not enabled: `2-hiden-folder.css` and `Kanban _banner.css`.
- **Focus modes:** `ux-focus.css` supports `ALL`, `G1`, `G2`, `G3`, and `ZALL`. Run `X/Shell Commands/cycle_focus.py` to cycle them. `+` and `X` stay visible in every mode.
- **Folder styling:** `ux-customize.css` adds section spacing, separators, and colored sidebars for the current top-level folders. Toggle it with `X/Shell Commands/show_folders.py`.

Other notable snippets:

- `vault-logo.css` — vault logo styling (the `0-Vault-Logo` folder is only a placeholder).
- `vertical-sidemenu.css` — sidebar layout.
- `dim-support-files.css` — dims template/system files.
- `hidePropertiesBase.css` — hides properties in Bases.
- `layout_dashboard_plus.css`, `layout_image_gallery.css`, `layout_mcl_wide_views.css`, `workspace_table_view.css`, `workspace_minor_fixes.css`, `Minor_adds.css`, `empty-tab.css`, `callout_*` — enabled.

If a snippet does not appear, reload Obsidian and check **Settings → Appearance → CSS snippets**.

### 10.3 Maps, boards, and media

- `Index & Bases/Maps & Boards` is currently empty (`.gitkeep` only). Add Kanban boards or canvases there.
- `X/Media` is empty. Pasted images will go there (`app.json` → `attachmentFolderPath`).
- The Kanban plugin renders notes with `kanban-plugin: board` as boards.

---

## 11. Git and backup

- Remote: `https://github.com/NonakaVal/MyObsidianSetup.git`
- Branch: `main`
- Last commit: `38787b9 sync: atualizacao automatica 2026-10-13`
- `.gitattributes` normalises Markdown/JSON/Python to LF.
- `.gitignore` only ignores `.auto-claude/`.
- The working tree currently contains many uncommitted deletions and modifications from the cleanup.

**Privacy warning:** this is the previous owner's public repository. If you add personal notes and push, they will go to that repository. Create your own repository and change the remote:

```powershell
git remote set-url origin https://github.com/<your-user>/<your-repo>.git
```

Or remove it:

```powershell
git remote remove origin
```

Commit a checkpoint before making big changes:

```powershell
git add -A
git commit -m "checkpoint: my vault before cleanup"
```

A full backup of the vault **before** the cleanup is at:

```
C:\Users\Sidha\AppData\Local\Temp\opencode\note-backup-2026-10-24.zip
```

Deleted notes are also recoverable from Git `HEAD`:

```powershell
git show HEAD:"Daily Notes/2026-07-29.md"
git checkout HEAD -- "Daily Notes/2026-07-29.md"
```

---

## 12. Maintenance and troubleshooting

### 12.1 Known rough edges

| Item | Status | What to do |
|---|---|---|
| `promptDelete` | `true` — deleting a note asks for confirmation | Keep it on |
| Bookmarks | All six bookmarks point to existing files | Re-check bookmarks after restart |
| Workspaces | Old saved workspaces were removed | Save your own layouts under **Workspaces** |
| QuickAdd | Installed, no choices | Create your own choices in Settings → QuickAdd |
| TaskNotes | Installed, no configuration | Configure it if you want the `@-videos` buttons to open populated views |
| Periodic Notes | Installed, no weekly/monthly config | Configure it or create weekly/monthly notes manually |
| Hotkeys | Curated set; no duplicate bindings in `hotkeys.json` | Review in Settings → Hotkeys for conflicts with Obsidian defaults |
| Shell commands | Two commands; `code` must be on PATH | Update the command if VS Code is installed elsewhere |
| `T-book` | Uses `{{...}}` placeholders | Fill manually or install Book Search |
| `0-Vault-Logo` | Only `.placeholder` | Add a logo if you use `vault-logo.css` |

### 12.2 Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| A plugin is missing | Not enabled or Obsidian not restarted | Settings → Community plugins → enable; restart |
| Base view is empty | Folder/property mismatch | Compare `file.inFolder("...")` with the real folder |
| Dataview block shows an error | Dataview disabled or wrong fence | Enable Dataview; use `dataview` / `dataviewjs` |
| Template shows raw `<% ... %>` | Inserted with core Templates | Use **Templater: Insert template** |
| Template does not move the file | Destination folder missing | Create the folder first |
| Properties are not updated | `processFrontMatter` ran too early | Use `tp.hooks.on_all_templates_executed` |
| A link is unresolved | Note was deleted or renamed | Use `@-not-created-notes` and `Orphanage.base` |
| Search does not find a note | It is in `X/Template` (ignored) | Search the folder directly or remove the ignore filter |
| Graph looks empty | Notes have no links/properties | Add `dateCreated`, `subject`, or tags |

### 12.3 Useful commands

**Templater**

- Insert a template: command palette → `Templater: Insert template`
- Create a note from a template: `Templater: Create new note from template`
- Open Templater settings: `Templater: Open settings`

**Daily notes**

- Today: `Ctrl+Shift+D`
- Previous/next: `Alt+.` / `Alt+,` (check Settings → Hotkeys)

**Dataview**

- ` ```dataview ` for queries
- ` ```dataviewjs ` for JavaScript
- `TASK FROM "Daily Notes" WHERE !completed` for tasks
- `TABLE file.name, tags FROM "Knowlegde/02 Concept"` for a table

**Bases**

- Create: command palette → `Bases: Create new base`
- Embed: `![[Name.base]]`
- Open a Base file directly to edit its YAML

**Git**

```powershell
git status
git log --oneline -10
git diff --stat
git add -A
git commit -m "message"
git push
```

---

## 13. Rules to keep it organized

1. **One inbox.** `+` is the only global inbox. Process it weekly. Do not create a second inbox.
2. **One daily notes folder.** `Daily Notes`. Do not scatter daily notes elsewhere.
3. **One memo inbox.** `Memos/Open`; archive to `Memos/Archived`.
4. **One writing inbox.** `Write/+`; move drafts forward through `01`→`05`.
5. **One idea per note.** If a note has two topics, split it.
6. **Link before you file.** A note with no link and no property is invisible to the system.
7. **Use the property names in section 3.3.** Do not invent variants (`created`, `date`, `projectName`) unless you update the Bases.
8. **Use hierarchical tags** (`area/work`, `calendar/daily`, `resources/youtube`). Avoid spaces.
9. **Do not put content in `X`.** It is the system layer and is excluded from search (`X/Template/`) or treated as support files.
10. **Do not rename folders casually.** Bases and templates use hardcoded paths.
11. **Do not maintain manual indexes that Bases can generate.** Use Bases for tables/cards; use hubs for meaning.
12. **Review weekly, archive monthly.** Entropy wins if you skip reviews.
13. **Commit before big changes.** Git is your undo button.
14. **Keep templates small.** One purpose per template; use snippets for reusable chunks.
15. **Test a new template on a throwaway note in `+` before using it on real notes.**

---

> [!tip] The best way to learn this vault
> Use it for one week with only four habits: **daily note**, **one memo**, **one concept note linked to a hub**, and a **weekly review**. The structure will make sense much faster than reading all the templates.
