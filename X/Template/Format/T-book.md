---
tags:
  - book
aliases:
  - '"{{subtitle}}"'
title: "{{title}}"
subtitle: "{{subtitle}}"
author:
  - "{{author}}"
genres:
  - "{{category}}"
publisher: "{{publisher}}"
published: "{{publishDate}}"
volume: "{{totalPage}}"
isbn: "{{isbn10}} {{isbn13}}"
cover: "{{coverUrl}}"
localCover: "{{localCoverImage}}"
status: unread
dateCreated: '[[<% tp.date.now("YYYY-MM-DD") %>]]'
---


%% To use an image URL from the server, use the following syntax: %%
<%* if (tp.frontmatter.cover && tp.frontmatter.cover.trim() !== "") { tR += `![cover|150](${tp.frontmatter.cover})` } %>

%% To save images locally, enable the 'Enable Cover Image Save' option in the settings and enter as follows: %%
<%* if (tp.frontmatter.localCover && tp.frontmatter.localCover.trim() !== "") { tR += `![[${tp.frontmatter.localCover}|150]]` } %>

# {{title}}



# Key Takeaways 📚
_Summarize the main points or lessons you learned from the book._
- 
- 
- 

# Favorite Quotes 💬
_Write down the passages or quotes that resonated most with you._
- 
- 
- 

# Personal Reflections ✨
_Share your thoughts, opinions, and how the book impacted you._
- 

# Rating ⭐
_Rate the book based on your personal experience (e.g., 1–5 stars)._
- 

# Next Reading Goal 📖
_Set an intention for your next reading journey._
- 
