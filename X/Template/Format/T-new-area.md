---
area: "[[<% tp.file.folder() %>]]"
tags:
type: area_family
dateCreated: '[[<% tp.date.now("YYYY-MM-DD") %>]]'
---

## 🧾 Area Description



___

## 🎯 Objective


## ✅ Tasks
- 

## 📦 Resources
- 

## 📂 Records
- 

<%* tp.hooks.on_all_templates_executed(async () => { 
    const file = tp.file.find_tfile(tp.file.path(true)); 
    const task_tag_value = tp.file.folder().toLowerCase().split(" ").join("_");
    await app.fileManager.processFrontMatter(file, (frontmatter) => { 
        frontmatter["tags"] = `area/${task_tag_value}`; 
    }); 
}); -%>
