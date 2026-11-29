"""List the normal hyphens in a note that should be U+2011 (non-breaking hyphen).

Usage:
  python -I find_hyphens.py "<note.md>"

A candidate is a "-" with a letter or digit before it and a letter, digit or "$"
after it (ה-MSB, Clk-Q, T-FF, ש-$Q$). Skipped: frontmatter, code blocks, inline
code, $$...$$ and $...$ math, [[links]] and ![[embeds]], (url) link targets, bare
URLs. List markers, table rules and minus signs never match.

Prints "line: word" per candidate, then a count. Exit code 1 if any remain.
"""
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

# Masked with spaces: nothing inside can match, newlines kept for line numbers.
BLOCKS = re.compile(r"\A---\n.*?\n---\n|^(```|~~~).*?^\1|\$\$.*?\$\$", re.S | re.M)
# Inner text masked with "x", delimiters kept, so a hyphen inside never matches.
SPANS = re.compile(r"`[^`\n]*`|\$[^$\n]+\$|!?\[\[[^\]\n]*\]\]|\]\([^)\n]*\)|https?://\S+")
HYPHEN = re.compile(r"(?<=[^\W_])-(?=[^\W_]|\$)")


def mask(text):
    text = BLOCKS.sub(lambda m: re.sub(r"[^\n]", " ", m.group()), text)
    # Keeping "$" lets the lookahead match "ל-$FF_1$".
    return SPANS.sub(lambda m: m.group()[0] + "x" * (len(m.group()) - 2) + m.group()[-1], text)


def main():
    path = sys.argv[1]
    with open(path, encoding="utf-8") as f:
        text = f.read()
    masked = mask(text)
    found = 0
    for no, (line, mline) in enumerate(zip(text.split("\n"), masked.split("\n")), 1):
        for m in HYPHEN.finditer(mline):
            start = line.rfind(" ", 0, m.start()) + 1
            end = line.find(" ", m.end())
            print(f"{no}: {line[start:end if end != -1 else len(line)]}")
            found += 1
    print(f"{found} hyphen(s) to replace")
    sys.exit(1 if found else 0)


if __name__ == "__main__":
    main()
