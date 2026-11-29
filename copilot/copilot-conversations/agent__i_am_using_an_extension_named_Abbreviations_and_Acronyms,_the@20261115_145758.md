---
epoch: 1794747478661
mode: agent
backendId: claude
sessionId: "666aca71-9ad1-4004-a3a2-70a555d49793"
topic: "i am using an extension named Abbreviations and Acronyms, th…"
tags:
  - copilot-conversation
usage: '{"usedTokens":58041,"contextWindow":1000000,"inputTokens":2,"outputTokens":485,"cacheReadTokens":56036,"cacheWriteTokens":1518,"updatedAt":1794747752146}'
---

**user**: i am using an extension named Abbreviations and Acronyms, the global Abbreviations  is at [[global abbreviations]] , i want you to create a skill for adding Abbreviations
[Timestamp: 2026/11/15 14:57:58]

**ai**: Reading the plugin's code to learn the exact format the global file expects (it's empty right now).I have what I need. Writing the skill now.I created the skill at `.claude/skills/add-abbreviations/SKILL.md`. It runs when you ask to add, fix or remove an abbreviation, or to collect the abbreviations used in a note.

Your [[global abbreviations]] file is empty right now, so I read the plugin's code to learn the format it expects:

`★ Insight ─────────────────────────────────────`
- **Only the frontmatter is read.** "Markdown Extra syntax" is off in your settings (`useMarkdownExtraSyntax: false`), so the plugin only reads an `abbr:` list in the frontmatter. Lines like `*[FA]: Full Adder` in the body are ignored. This file is the one place in the vault that needs frontmatter, and the skill says so.
- **Matching is exact, whole-word and case-sensitive.** `ה-FA` gets marked because the hyphen separates the words, but `FAים` doesn't. A form like that needs its own entry, or you'd have to turn on "detect suffixes" in the plugin settings.
- **The key ends at the first colon.** The plugin also treats an entry with an empty title as "turn this key off". Both are in the skill.
`─────────────────────────────────────────────────`

**What the skill does:**
1. Reads the file path and list key from the plugin's `data.json` on every run, so it keeps working if you rename the file.
2. Takes abbreviations from your list. For a note, it scans for uppercase tokens like `FA`, `MUX` and `MSB` and shows you proposed titles to confirm first.
3. Merges them into the file without duplicates, keeps the list sorted, and tells you what it added, updated or skipped.

**One choice for you:** I set the title format to the English expansion, then the Hebrew term in parentheses, like `FA: Full Adder (מחבר מלא)`. You know best what you want to see on hover. It's step 2 of the skill and takes one line to change, so you could use English only or Hebrew first instead.

I could run it on [[חיבור וחיסור - Ripple-Carry]] as a first test. That note has FA, HA, MSB, MUX, XOR and NOT.
[Timestamp: 2026/11/15 14:57:58]

**user**: i want to use a skill only on one word i tell you at a time, change the skill to fit that
[Timestamp: 2026/11/15 15:02:14]

**ai**: I changed the skill so it adds one abbreviation at a time, only the word you name.

**What changed:**
- **Description:** it now runs when you name a single abbreviation to add, define, fix or remove. It no longer runs on requests to collect a note's abbreviations.
- **Steps:**
  - Scanning a whole note is gone.
  - The skill handles only your word, with the case as you typed it. Other abbreviations in an attached note are left alone.
- **No confirmation round:**
  - If you give the expansion, it uses yours.
  - If you don't, it takes the meaning from the attached note or your other notes and adds it right away.
  - It asks only when a word could mean several things, like `CS`.
- **Reply:** one line showing exactly what it wrote, e.g. `Added FA: Full Adder (מחבר מלא)`. If the title is wrong, you can correct it right there.

`★ Insight ─────────────────────────────────────`
- **The description controls when the skill runs**, so I changed it along with the steps. If it had still mentioned collecting a note's abbreviations, the skill would still run on requests like "add the abbreviations in this note".
- **No confirmation step:** with a single word, a wrong title takes one line to fix. So adding right away and showing you the result is quicker than asking first.
`─────────────────────────────────────────────────`

To use it, say something like "add MUX". If you attach the note that uses the word, it can take the Hebrew term from there.
[Timestamp: 2026/11/15 15:02:14]