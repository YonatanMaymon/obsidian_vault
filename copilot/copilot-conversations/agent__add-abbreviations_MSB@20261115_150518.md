---
epoch: 1794747918068
mode: agent
backendId: claude
sessionId: "7680c10f-0877-40c5-abe6-1ab63f8e78b9"
topic: "/add-abbreviations MSB"
tags:
  - copilot-conversation
usage: '{"usedTokens":67073,"contextWindow":1000000,"inputTokens":2,"outputTokens":791,"cacheReadTokens":64877,"cacheWriteTokens":1403,"updatedAt":1794748708110}'
lastAccessedAt: 1794748297273
---

**user**: /add-abbreviations MSB
[Timestamp: 2026/11/15 15:05:19]

**ai**: The global file was empty, so I wrote the whole frontmatter block.Added `MSB: Most Significant Bit (הביט המשמעותי ביותר)` to [[global abbreviations]].

`★ Insight ─────────────────────────────────────`
- The file was empty, so MSB is its first entry. I wrote it with the opening and closing `---` around it, because the plugin only reads that frontmatter list.
- None of your notes uses a Hebrew term for MSB, so I took "הביט המשמעותי ביותר" from the skill's own example.
- Matches are whole words only, so `ה-MSB` (as on line 50) gets the hover. Inside math like `$C_{in,MSB}$` it probably won't, because math is rendered separately from the text.
`─────────────────────────────────────────────────`
[Timestamp: 2026/11/15 15:05:21]

**user**: why is the note empty
[Timestamp: 2026/11/15 15:07:40]

**ai**: The note isn't empty. The file has the MSB entry (85 bytes), but Obsidian is set to hide it from view.

The plugin only reads abbreviations from the note's frontmatter (the `---` block at the top). Obsidian shows frontmatter as **Properties**, and your vault has `"propertiesInDocument": "hidden"` in `.obsidian/app.json`. So Obsidian hides the whole block in the editor. The note has no other text, so it looks blank.

**Ways to see it:**
- **Source mode:** Settings → Editor → Default editing mode → Source mode, or toggle it from the note's ⋯ menu. The raw `---` block will show.
- **Show properties:** Settings → Editor → Properties in document → **Visible**. The `abbr` list will show as a property. This changes it in every note, though, and you chose hidden on purpose.
- **File properties panel:** open "Show file properties" from the command palette to see this note's properties in the side panel.

I didn't change your settings, since Obsidian rewrites its config files while it's open.

If you'd like, I can add a line of body text under the frontmatter so the note doesn't look broken, something like "Abbreviations live in the properties above; edit in Source mode." The plugin ignores body text, so it won't affect the hovers.
[Timestamp: 2026/11/15 15:07:44]

**user**: ok but why it doest show here, the global abriviation should be global
[Timestamp: 2026/11/15 15:09:37]

**ai**: It is global. The setup is correct, and the note just hasn't redrawn since MSB was added.

I checked the plugin's code:
- The plugin is enabled and points to `global abbreviations.md`.
- Your file parses correctly. The `MSB` you typed in the body is ignored, which is harmless.
- When the global file changes, the plugin re-reads its list. But it doesn't redraw notes that are already open, so they keep using the old list until they're redrawn. Your Ripple-Carry note was opened while the list was still empty.
- I wrote the file from outside Obsidian, and your vault syncs through Google Drive. Obsidian may not have seen the change yet, so the list itself may also still be the old one.

**To fix it**, do one of these, from fastest to most reliable:
1. Close the Ripple-Carry note and open it again, or switch it to Reading view and back.
2. If it still doesn't show, press Ctrl+P and run **"Reload app without saving"**. The plugin will read the global file fresh.

After that, hovering `ה-MSB` on line 50 should show "Most Significant Bit (הביט המשמעותי ביותר)".

Two cases where it won't show even when everything works:
- **Source mode:** your `markInSourceMode` setting is off, so marks only appear in Live Preview and Reading view.
- **Inside math:** `$C_{in,MSB}$` is rendered as a formula, so the plugin can't mark the MSB in it.

If it's still missing after a reload, tell me which view you're in and I'll look further.
[Timestamp: 2026/11/15 15:09:42]

**user**: done all that still does not work
[Timestamp: 2026/11/15 15:13:00]

**ai**: Fixing the wrong claim in the skill too, so later runs add prefixed forms:I found the real cause. Reloading would never have fixed it, and my earlier explanation was wrong.

**Why it didn't work:** the plugin treats `-` as part of a word, not as a break between words. I ran its own word-splitting code on your line, and it reads `ה-MSB` as a single word. That word doesn't equal `MSB`, so it never gets marked. A plain `MSB` with no prefix would have shown the hover all along. The skill told me `ה-FA` would match `FA`, and that was false.

The plugin's affix option can't solve this, because it only handles suffixes, not prefixes like `ה-`.

**What I changed:**
- **[[global abbreviations]]:** added a second entry for the form your note uses:
  `ה-MSB: Most Significant Bit (הביט המשמעותי ביותר)`
- **The add-abbreviations skill:** corrected the false rule. From now on it will also add each prefixed form (`ה-FA`, `ב-FA` and so on) that appears in your notes.

Close and reopen the Ripple-Carry note, and the hover should appear on `ה-MSB` on line 50. If you also write `ב-MSB` or `ל-MSB` somewhere, each of those needs its own entry. Tell me and I'll add them.

The `MSB` line you typed in the body of the global file is harmless, because the plugin ignores body text. You can keep it or delete it.
[Timestamp: 2026/11/15 15:13:00]

**user**: now it works only for some of the words, this one is still not showing
[Timestamp: 2026/11/15 15:14:51]

**ai**: Line 28 says `ל-MSB`, which is a different prefix. I'll find every prefixed form of MSB in the vault and add them all at once.Your notes use three forms: `ה-MSB`, `ל-MSB` and `מה-MSB`. Copilot chats also use `ב-MSB`, so I'll add that one too.I added the missing prefixed forms to [[global abbreviations]]. It now has five MSB entries:

- `MSB`
- `ב-MSB`
- `ה-MSB`
- `ל-MSB`: line 28 uses this one
- `מה-MSB`: used on line 50 and in [[מקודד (Encoder)]]

Close and reopen the note, and line 28 should show the hover.

You'll need to keep doing this: the plugin can't strip Hebrew prefixes, so each new prefix needs its own entry. If you later write `כש-MSB` or `ש-MSB`, ask me to add it.

If you'd rather avoid entries like these, there's one other option: write the abbreviation without a hyphen, as in `ה MSB`, or as `ה‑MSB` with a non-breaking hyphen (U+2011). The plugin doesn't treat U+2011 as part of a word, so the plain `MSB` entry would cover every prefix. The catch is that you'd have to type it that way in your notes.
[Timestamp: 2026/11/15 15:14:51]

**user**: ok yes lets do with with a non-breaking hyphen, add it to claude.md and run threw all of the note in computer science/computer structure to make sure it like that
[Timestamp: 2026/11/15 15:17:18]

**ai**: First I'll check that the plugin really treats U+2011 as a word break, then do a dry run over the folder.U+2011 works: `MSB` comes out as its own word. Now a dry run that only reports the matches. It changes a Hebrew letter + `-` + Latin letter, and skips code, math and link targets:139 replacements in 22 files. Before applying, I'll check that none of them falls inside a link. Three file names contain such hyphens, like `ב-CMOS`:Nothing risky: there are no aliases or markdown links with these hyphens, and embeds and link targets are protected. I'll back up the folder outside the vault, then apply:All 139 replacements are in, and a second pass finds none left. The prefixed entries in the global file aren't needed anymore, so I'll remove them:I switched every note in `computer science/computer structure` to non-breaking hyphens, and a second pass found no normal ones left.

**Notes:** I replaced 139 hyphens in 22 notes. A normal `-` was changed only between a Hebrew prefix and an English word, like `ה‑MSB`, `ל‑carry`, `כשה‑gate` and `וה‑OR`. I left normal hyphens alone in three places:
- math, like `$C_{in,MSB}$`, and code
- link targets and embeds, like `![[Ripple-carry adder.excalidraw]]`, so no links broke
- file names, like `זמן והספק ב-CMOS.md`

I changed every English term, not just MSB, so any abbreviation you add later will work after a prefix without extra entries.

**[[global abbreviations]]:** I removed the four prefixed entries, so only `MSB` is left. It now covers `ה‑MSB`, `ל‑MSB`, `מה‑MSB` and any other prefix.

**`.claude/CLAUDE.md`:** added a Note style rule. Use U+2011 between a Hebrew prefix and an English term, and keep normal hyphens in math, code, link targets and file names.

**The add-abbreviations skill:** it no longer adds prefixed entries. If it finds a normal hyphen before the abbreviation, it fixes the note instead.

Reopen the Ripple-Carry note, and both line 28 and line 50 should show the hover.

**Things to know:**
- **Your typing:** the keyboard's `-` key gives a normal hyphen, so new text you type yourself won't follow the rule automatically. I'll use U+2011 whenever I write. For your own notes, ask me to rerun this pass on a folder, or set up a text-expander shortcut for `‑`.
- **Search:** searching `ה-MSB` with a normal hyphen won't find `ה‑MSB` anymore. Searching `MSB` still finds everything.
- **Display:** if a hyphen ever shows as a box, your font lacks the U+2011 character. That's unlikely in Obsidian's default fonts.
- **Backup:** the original folder is backed up outside the vault at `C:\Users\tanim\AppData\Local\Temp\nbh\backup`, in case anything looks wrong.

`★ Insight ─────────────────────────────────────`
- The plugin decides where words start and end by Unicode category. A letter, a number, `-` or `&` counts as part of a word, and anything else is a break. U+2011 is dash punctuation, so it's a break, even though it looks exactly like `-`.
- One character change in your notes replaced a list of entries for every prefix.
`─────────────────────────────────────────────────`
[Timestamp: 2026/11/15 15:17:18]