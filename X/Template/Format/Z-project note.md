---
project: "[[<% tp.file.folder() %>]]"
summary:
tags:
type: project_note
dateCreated: '[[<% tp.date.now("YYYY-MM-DD") %>]]'
---




<%*
// Get details about the folder (change this to the desired parent folder)
const meetingsFolder = "Knowlegde/04 Code/04.3 Projects";
const meetingsTFolder = tp.app.vault.getAbstractFileByPath(meetingsFolder);
const companies = meetingsTFolder.children.filter(subfolder => subfolder instanceof tp.obsidian.TFolder);
let selectedCompany;

// Prompt user to select company if there are any companies
if (companies.length > 0) {
  selectedCompany = (await tp.system.suggester((company) => company.name, companies))?.name;
}

// If no company selected or no companies to select from, prompt for new company
if (!selectedCompany) {
  selectedCompany = await tp.system.prompt("New company");
}

// Move file to company folder, creating the company folder if needed
await tp.file.move(`${meetingsFolder}/${selectedCompany}/${tp.file.title}`);
-%>

