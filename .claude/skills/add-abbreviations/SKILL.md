---
name: add-abbreviations
description: Add one abbreviation or acronym (FA, MSB, MUX…) to the vault's global abbreviations file so the Abbreviations and Acronyms plugin shows its expansion on hover. Use when the user names a single abbreviation to add, define, fix or remove.
---

# Add global abbreviations

The **Abbreviations and Acronyms** plugin (`abbreviations-mark`) marks every abbreviation found in its global file across all notes and shows the full term on hover.

### The global file
- Its path is `globalFile` in `.obsidian/plugins/abbreviations-mark/data.json` (currently `global abbreviations.md`, vault root), and the list key is `metadataKeyword` there (currently `abbr`). Read both from `data.json` each run.
- `useMarkdownExtraSyntax` is `false`, so the plugin reads **only the frontmatter list**; anything in the body is ignored. This file is the one exception to the vault's no-frontmatter rule.
- Format, one quoted `KEY: title` string per item:

```
---
abbr:
  - "FA: Full Adder (מחבר מלא)"
  - "MSB: Most Significant Bit (הביט המשמעותי ביותר)"
---
```

- The key is everything before the first `:`, so a key never contains `:`; the title may.
- Matching is exact and case-sensitive on whole words: `FA` marks `FA` but not `ה-FA`, `FAים` or `fa`. The plugin counts `-` and `&` as part of a word, so `ה-FA` is one word. The vault therefore joins Hebrew prefixes with a non-breaking hyphen (U+2011, `ה‑FA`), which the plugin treats as a word break, so the single `FA` entry covers every prefix. Don't add prefixed entries. If a note still has a normal hyphen before the key, replace it with U+2011 in that note.
- An entry with an empty title (`"FA:"`) switches the key off.

### Steps
The skill handles exactly the one word the user names, written as they typed it (case included). Other abbreviations in the attached note stay untouched.

1. **Write the title.** Use the user's expansion if they gave one. Otherwise take it from the attached note or the vault, in the form: English expansion, then the Hebrew term the vault uses in parentheses when one exists: `HA: Half Adder (חצי מחבר)`. A pure gate name like `XOR` takes the English only: `XOR: Exclusive OR`. Ask only when the meaning is ambiguous (e.g. `CS`).
2. **Merge into the file.** Read the file, then edit with Edit/Write (an empty file gets the whole frontmatter block). When the key already exists, keep the old title unless the user asked to change it, and say so. Keep the list sorted alphabetically by key.
3. **Done when** the key is in the list exactly once, the frontmatter parses (opening and closing `---`, every item quoted), and you have replied with the one line you wrote, e.g. `Added FA: Full Adder (מחבר מלא)`.
