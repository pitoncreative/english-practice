# -*- coding: utf-8 -*-
"""Refresh deck/card counts in SNAPSHOT.md from data/flashcards.json."""
import json, re, sys
from datetime import date

d = json.load(open("data/flashcards.json", encoding="utf-8"))
s = open("SNAPSHOT.md", encoding="utf-8").read()
n = sum(len(x["cards"]) for x in d["decks"])
k = len(d["decks"])
rows = "\n".join(f"| `{x['id']}` | {x['title']} | {len(x['cards'])} |" for x in d["decks"])
s = re.sub(r"(\| id \| title \| cards \|\n\|---\|---\|---\|\n)(?:\|.*\n)+", lambda m: m.group(1) + rows + "\n", s, count=1)
s = re.sub(r"\*\*Last updated:\*\* .*", f"**Last updated:** {date.today()} (content: {k} decks / {n} cards)", s)
s = re.sub(r"\| Decks \| \*\*\d+\*\* \|", f"| Decks | **{k}** |", s)
s = re.sub(r"\| Cards \(total\) \| \*\*\d+\*\* \|", f"| Cards (total) | **{n}** |", s)
s = re.sub(r"always one stream over all \d+ cards", f"always one stream over all {n} cards", s)
open("SNAPSHOT.md", "w", encoding="utf-8", newline="\n").write(s)
print(k, n)
