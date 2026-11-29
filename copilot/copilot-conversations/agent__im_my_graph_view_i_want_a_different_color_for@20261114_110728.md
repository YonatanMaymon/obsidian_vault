---
epoch: 1794647248453
mode: agent
backendId: claude
sessionId: "07d90375-8236-4e87-9e3e-d660816f3f35"
topic: "im my graph view i want a different color for each folder un…"
tags:
  - copilot-conversation
usage: '{"usedTokens":41850,"contextWindow":1000000,"inputTokens":2,"outputTokens":8,"cacheReadTokens":41613,"cacheWriteTokens":227,"updatedAt":1794647514054}'
---

**user**: im my graph view i want a different color for each folder under computer science
[Timestamp: 2026/11/14 11:07:28]

**ai**: I added a separate colour for each of the 5 folders under `computer science` in `.obsidian/graph.json`:

| **Folder** | **Colour** |
|---|---|
| CLRS | orange `#FF8C42` |
| Math | purple `#B57EDC` |
| coding | teal `#2EC4B6` |
| computer structure | pink `#FF6FB5` |
| data structures | blue `#1E88E5` |

I kept your old `path:"computer science"` group (light green). It now only colours notes that sit directly in `computer science` and not in one of these folders.

`★ Insight ─────────────────────────────────────`
- **Order matters:** Obsidian gives a note the colour of the first group it matches, top to bottom. So the folder groups have to sit above the general `computer science` group, or that group would colour everything green.
- **Subfolders are included:** `path:` matches any note whose path contains the text. That's why notes deeper down, like [[המקדם הבינומי]] (`Math/הסתברות/קומבינטוריקה/`), still get the Math colour.
`─────────────────────────────────────────────────`

**If the colours don't show up:** Obsidian keeps the graph settings in memory while a graph view is open and can save over the file. Close the graph tab and reopen it. If that doesn't work, run **Reload app without saving** from the command palette (Ctrl+P). You can change any colour later under graph settings → **Groups**.
[Timestamp: 2026/11/14 11:07:28]

**user**: is the folder computer science/data structures the same as computer science/CLRS/data structures?
[Timestamp: 2026/11/14 11:10:58]

**ai**: No, they're two separate folders. They hold almost the same notes, so `computer science/data structures` looks like an older copy of `CLRS/data structures`.

| | **`computer science/data structures`** | **`CLRS/data structures`** |
|---|---|---|
| Notes | 14 | 15 |
| `Data structures.md` (hub) | Missing the links to [[Graph]], [[ייצוג גרפים\|Graph representations]] and [[DAG]] | Has those links (edited 2026-11-06) |
| `Priority queue.md` | Missing the opening definition line | Has it (edited 2026-11-12) |
| `ייצוג גרפים.md` | Missing | Present |

The other 12 notes are identical. The `CLRS` copy has everything the other folder has, plus newer edits. The top-level folder's own date is 2026-11-12 16:00, but its notes are dated January. That suggests it was copied back from an older version recently, maybe by Google Drive sync or a drag-and-drop.

**Why it matters:**
- **Links:** Every note exists twice with the same name, so a link like `[[Stack]]` could open either copy. You might end up editing the old one.
- **Graph:** The `CLRS` copy gets the CLRS colour (orange) and the top-level copy gets the data structures colour (blue). So the graph shows the same notes twice in two colours.

I haven't changed anything. If you agree it's a stray copy, I can delete `computer science/data structures` and remove its graph colour group. Before deleting, I'll check that nothing links to that folder by path. Should I go ahead?
[Timestamp: 2026/11/14 11:10:58]

**user**: yes do that
[Timestamp: 2026/11/14 11:11:24]

**ai**: Only old chat logs mention the path, and no note links to it. Before deleting, I'll check where [[Graph]] and [[DAG]] live, since one old chat says they were created in the top-level folder.I removed the duplicate folder and its graph colour.

- **Folder:** I moved `computer science/data structures` to `.trash/data structures (old copy)` instead of deleting it for good. Obsidian hides `.trash`, so it won't show in your notes or graph, and you can move it back if you ever need to. Before moving it, I checked that nothing was lost. Every note in it also exists in `CLRS/data structures`, in the same or a newer version. Your [[Graph]] and [[DAG]] notes are in `Math/graph theory`, so they weren't affected.
- **Links:** No note linked to the old folder by path. Links like [[Stack]] or [[Data structures]] now go only to the `CLRS` copy.
- **Graph:** I removed the blue `data structures` colour group. Those notes now show in the CLRS orange.

`★ Insight ─────────────────────────────────────`
- **Same-name notes:** Obsidian links by note name, not by folder. When two notes share a name, a link like `[[Stack]]` quietly goes to just one of them, and nothing warns you. Duplicate folders are risky for that reason.
- **Graph colours by folder level:** A `path:` group only matches the exact folder path you give it. The old `computer science/data structures` group never matched `CLRS/data structures`, which is why the two copies showed in different colours.
`─────────────────────────────────────────────────`

If the graph still shows the old blue group, close and reopen the graph tab. If you want `CLRS/data structures` to have its own colour separate from the rest of CLRS, I can add a group for it above the CLRS one.
[Timestamp: 2026/11/14 11:11:24]