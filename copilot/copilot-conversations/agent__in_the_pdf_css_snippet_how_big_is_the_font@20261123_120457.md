---
epoch: 1795428297888
mode: agent
backendId: claude
sessionId: "c0d634b7-2b86-4c6b-bf57-abb11d15e809"
topic: "in the pdf css snippet how big is the font?"
tags:
  - copilot-conversation
usage: '{"usedTokens":37404,"contextWindow":1000000,"inputTokens":2,"outputTokens":204,"cacheReadTokens":36884,"cacheWriteTokens":314,"updatedAt":1795428374216}'
---

**user**: in the pdf css snippet how big is the font?
[Timestamp: 2026/11/23 12:04:57]

**ai**: `uni-pdf.css` doesn't set a font size. None of your other snippets set one either.

That means the PDF uses Obsidian's own export settings. The "Export to PDF" dialog has a **Default font size** option, and if you haven't changed it, it's usually about 16px.

If you want a fixed size every time, I can add a rule as a new section in `uni-pdf.css`, for example 12pt.
[Timestamp: 2026/11/23 12:04:57]

**user**: make the font in the pdf 16px
[Timestamp: 2026/11/23 12:05:52]

**ai**: I added a "Font size" section to `uni-pdf.css`, so body text in exported PDFs will be 16px. I haven't exported a PDF to check that it works.

- **What it does:** it sets both Obsidian's text-size setting and the note text to 16px. Headings stay proportionally larger.
- **Which notes:** it covers every note you export, not only notes with the `uni` class, the same as the page-break rule.
- **Export dialog:** this rule overrides the dialog's **Default font size**, so changing that setting won't change the PDF anymore.

The snippet is already turned on, so it applies the next time you export.
[Timestamp: 2026/11/23 12:05:52]