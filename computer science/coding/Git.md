**Git** היא מערכת לניהול גרסאות (version control): עוקבת אחרי שינויים בקוד, משמשת גיבוי ומאפשרת עבודת צוות.

### פקודות בסיס
- `git add`: מעביר שינויים מתיקיית העבודה (workspace) ל‑index.
- `git commit`: שומר אותם ב‑repository המקומי.
- `git push`: שולח ל‑repository המרוחק.
- `git pull` / `git clone`: מביאים מה‑repository המרוחק לתיקיית העבודה.
- `git checkout`, `git checkout HEAD`: מחזירים קבצים מה‑index או מה‑commit האחרון.
- `git diff`, `git diff HEAD`: משווים את תיקיית העבודה ל‑index או ל‑commit האחרון.

![[Git workflow.excalidraw]]

### Branching
מפצלים ענפים (branches) מהענף הראשי כדי לפתח פיצ'רים במקביל, ואחר כך ממזגים אותם חזרה.
