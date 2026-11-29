---
name: fix-hyphens
description: Replace the normal hyphens in a note's text with U+2011 non-breaking hyphens (ה‑MSB, Clk‑Q) so the abbreviations plugin marks the joined words. Use when the user asks to fix a note's hyphens, or an abbreviation in a note shows no hover.
---

# Fix hyphens

The abbreviations plugin counts a normal `-` as part of a word, so `ה-MSB` and `Clk-Q` are single words it never marks. U+2011 (`‑`) looks the same but counts as a word break.

### Scope
- One note: the one the user names or attaches.
- Candidates are hyphens that join two words in the text. Hyphens inside math, code, `[[link targets]]`, embeds and URLs stay normal, since changing them breaks the formula or the link. List markers, table rules and minus signs aren't candidates. The script below applies all of this.

### Steps
1. **Find.** Run the finder on the note:
   ```
   python -I ".claude/skills/fix-hyphens/scripts/find_hyphens.py" "<note.md>"
   ```
   It prints `line: word` for every candidate.
2. **Replace** each listed hyphen with `‑` (U+2011) using Edit, so Copilot shows the diff. When every occurrence of a word is listed (e.g. `T-FF` twice), one Edit with `replace_all` covers them all.
   - **Headings** are link targets too (`[[note#heading]]`). Before changing a hyphen in a heading, grep the vault for `#<heading text>`. Update any links you find so they keep working.
3. **Done when** the finder prints `0 hyphen(s) to replace`. Reply with how many hyphens you replaced and which words they were in.
