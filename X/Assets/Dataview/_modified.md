---
{}
---
```dataview
TABLE WITHOUT ID
file.link AS "Note",

choice(
(date(now) - file.mtime).days >= 1,
floor((date(now) - file.mtime).days) + " days",
choice(
(date(now) - file.mtime).hours >= 1,
floor((date(now) - file.mtime).hours) + " h",
choice(
(date(now) - file.mtime).minutes >= 1,
floor((date(now) - file.mtime).minutes) + " min",
"now"
)
)
) AS "Last modified"

FROM ""
SORT file.mtime DESC
LIMIT 9

```
