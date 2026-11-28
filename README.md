# MyObsidianSetup

A short reference for this Obsidian vault: conventions, structure, and usage.

## Main structure

- `+` — Quick capture and clippings
- `Daily Notes` — Daily notes (`YYYY-MM-DD.md`)
- `Index & Bases` — Indexes and databases (Bases / Dataview)
	- `Bases/` — `.base` files (Boards, Books, Concepts, Memos, MOC, etc.)
	- `Maps & Boards/` — Maps and boards (canvas, kanban)
- `Knowlegde` — Organised knowledge (Johnny Decimal style)
	- `00 Dots` — Loose notes and insights
	- `01 Recources` — Resources and references (PDFs, docs)
	- `02 Concept` — Concepts
	- `03 Books` — Book summaries and notes
	- `04 Code` — Code and technical material
	- `04.1 Configs` — Configs and dotfiles
	- `04.2 Scripts` — Scripts and automation
	- `04.3 Projects` — Projects
	- `04.4 Toolbox` — Tools and utilities
	- `04.5 Workflow` — Workflows and procedures
	- `05 Work` — Work
- `Memos` — Quick memos (`Open/` and `Archived/`)
- `Write` — Writing and content
	- `+` — Writing inbox
	- `01 Drafts` — Drafts
	- `02 References` — References and research
	- `03 Thinking` — Thinking
	- `04 Roteiros` — Scripts
	- `05 Music & Games & Movies` — Media notes
- `X` — Vault system (templates, hubs, scripts, assets)
	- `hubs/` — Topic hubs / MOCs (`hub-linux`, `hub-python`, `hub-css`, etc.)
	- `Template/` — Templates (`Format`, `Journaling`, `Snippet`)
	- `Shell Commands/` — Python scripts (git, server, transcription)
	- `Assets/` — Assets (Dataview, hotkeys)
- `INDEX.md` — Main dashboard with tasks

> [!note] Spelling
> The folders `Knowlegde` and `01 Recources` keep their original spelling on purpose. Many Bases and templates depend on these exact paths, so do not rename them without updating those files.

## Quick conventions

- Daily notes are named `YYYY-MM-DD.md`.
- Knowledge is organised inside `Knowlegde/` using the Johnny Decimal system.
- Hubs (MOCs) live in `X/hubs/` and connect notes by topic.
- Bases (`.base`) in `Index & Bases/Bases/` aggregate notes through filters and formulas.
- Version larger changes as short, descriptive commits.
