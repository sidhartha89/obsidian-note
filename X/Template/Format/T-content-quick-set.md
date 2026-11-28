---
tags:
  - calendar/week
  - content
  - <% tp.system.suggester(item => item, Object.keys(tp.app.metadataCache.getTags()).map(x => x.replace("#", "")))%>
dateCreated: '[[<% tp.date.now("YYYY-MM-DD") %>]]'
status: idea
summary: <% tp.system.prompt("summary")%>
---

<%*

// Get all folders

const items = tp.app.vault.getAllLoadedFiles().filter(x => x instanceof tp.obsidian.TFolder);

// Prompt user to select folder

const selectedItem = (await tp.system.suggester((item) => item.path, items)).path;

// Move current file to be in selected folder

if (selectedItem) {

await tp.file.move(`${selectedItem}/${tp.file.title}`);

}

-%>

# MAIN TEMPLATE — CONTENT PRODUCTION

---

## _1) Before Turning On the Camera (Strategy)_

### Content Type
- [ ] **Authority** (Evergreen)
- [ ] **Engagement** (Stories / Reels)
- [ ] **Prestige Shielding** (NFS)
- [ ] **Conversion** (Auction / Offer)

### Core Item
- **Item name:** ______________________________________
- **Category:**
  - [ ] Console
  - [ ] Figure
  - [ ] Special Edition
  - [ ] Document

### Main Message (1 mandatory sentence)
> "This content exists to prove that ______________________________________________."

### Dominant Trigger
- [ ] Technical authority
- [ ] Scarcity
- [ ] Exclusivity
- [ ] Market education

### Expected Result
> The audience should leave understanding: ______________________________________________.

---

## _2) Set and Lighting Decision_

### Item Complexity
- [ ] **High** (reflective, many details)
- [ ] **Medium**
- [ ] **Low**

### Automatic Set Decision
- **If High** → White Counter + Clean Background
- **If Medium** → Counter + Gray Niches
- **If Low** → Display Case or Collection Shelf

### Required Lighting
- **Key Light:** Diffused, frontal
- **Color separation:** (Red / Blue / None)
- **High CRI Spot:**
  - [ ] Yes
  - [ ] No

### Visible Identity Elements
- [ ] Red Horizon Line
- [ ] **武** Kanji
- [ ] Backlit Logo

> **Rule:** If **2 of these 3** are missing → incomplete set.

---

## _3) Video Structure (Script)_

### Act 1 — The Call (5–8s)
**Close-up type:**
- [ ] Macro
- [ ] Detail
- [ ] Texture

**What must be obvious without speaking?**
> ____________________________________________________________

---

### Act 2 — The Curation (20–40s)
**Camera movement:**
- [ ] Pan
- [ ] Tilt
- [ ] Technical static

**Authority element in frame:**
- [ ] Branding
- [ ] Collection in the background
- [ ] Technical tool

---

### Act 3 — Closing (5–10s)
**Where does the camera end?**
> ____________________________________________________________

**The audience should feel:**
- [ ] Confidence
- [ ] Desire
- [ ] Respect
- [ ] Urgency

---

## _4) Final Check (Before Recording)_
- [ ] Main message defined
- [ ] Set matches the complexity
- [ ] 2+ visible identity elements
- [ ] Correct lighting
- [ ] Planned ending
