# -*- coding: utf-8 -*-
import json, io, re, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
data = json.load(open("data/flashcards.json", encoding="utf-8"))

def normalize(s):
    s = s.lower()
    s = re.sub(r"^to\s+", "", s); s = re.sub(r"^a\s+", "", s); s = re.sub(r"^the\s+", "", s)
    s = re.sub(r"\(.*?\)", "", s); s = re.sub(r"[^\w\s'-]", " ", s)
    return re.sub(r"\s+", " ", s).strip()

def loose(s):
    return normalize(s).replace(" ", "").replace("-", "").replace("'", "")

print(len(data["decks"]), sum(len(d["cards"]) for d in data["decks"]))
existing = {}
for d in data["decks"]:
    for c in d["cards"]:
        existing.setdefault(loose(c["front"]), []).append((d["id"], c["front"]))

cands = """I expected it to be colder|anomaly|severe weather conditions|walk around|raincoat|rain boots|waterproof|walking the dog|walk the dog|a piece of luggage|luggage|give something away|give away|fingers crossed|subsidize|subsidise|elderly people|elderly|crossroads|hub|predisposed|personnel|dubbed|
Lebanese cuisine|hummus|falafel|flatbread|wrap|pistachio|eggplant|aubergine|mashed|it was recommended to us|on the house|complimentary|
outage|to be down|air traffic controllers|air traffic controller|upgrade|collapse|lift a ban|lift restrictions|lift|resume operations|resume|gradually|workflow|the basics|basics|algorithm|manually|hints and tips|gamified|lines of code|write code|
spy plot|capture on camera|to spot|spot|give someone a peck on the cheek|peck on the cheek|intelligence officials|intelligence|intelligence asset|asset|pass information back to|to brief|brief|to debrief|debrief|allegations|allegation|unfounded speculation|speculation|supposedly|reportedly|allegedly|take the matter seriously|take seriously|be committed to doing something|committed to|get to the facts behind|get to the bottom of it|blacklisted|defend|protect|to smear|smear|to vilify|reject the findings|findings|disgraced|comeback|be held responsible|held responsible|frivolous|cautious|awkward|raise alarms|raise the alarm|insight into|insight|lavish praise on|namesake|bogus|child's play|trade secrets|diversion|bring it up|bring up|the tip of the iceberg|tip of the iceberg|hard to imagine|stunning|stunned|threaten|retain a law firm|investigation into|investigation|by his own telling|ally|allied forces|
valued at|market capitalization|market cap|valuation|in demand|to the value of|worth of|circular financing|interdependent|interconnected|domino effect|on condition that|climb back|IPO|politically motivated|subsidiary|the broader economy|the real economy|underpin|unstoppable trajectory|trajectory|hurtle towards|
step down|internal promotion|outside appointment|rewarding|requirement|requirements|
it remains to be seen|how it plays out|play out|with your hands|do it yourself|DIY|the reason for|the cause of|alma mater|ample|trademark|appeared to be|she remembers seeing them|remember seeing|they might|comment on something|comment on|one of my friends|
take a course|do a course|utility bills|much easier|outdated|check it out|affordable|disrupt|debunk|conspiracy theory|high-profile|revenue|hard to say|the origin|origin|dip|track shipments|legacy|straightforward|automated|quit|yield"""
cands = [c.strip() for c in cands.replace("\n", "").split("|") if c.strip()]
print("\n=== EXACT/LOOSE DUPES ===")
for c in cands:
    k = loose(c)
    if k in existing:
        print(f"  DUP {c!r} -> {existing[k]}")
print("\n=== WORD-BOUNDARY HITS ===")
fronts = [(d["id"], c["front"], normalize(c["front"])) for d in data["decks"] for c in d["cards"]]
seen = set()
for c in cands:
    n = normalize(c)
    if loose(c) in existing or len(n) < 3 or n in seen:
        continue
    seen.add(n)
    hits = [(i, f) for i, f, nf in fronts if re.search(r"\b" + re.escape(n) + r"\b", nf)]
    if hits:
        print(f"  {c!r}: {hits[:5]}")

print("\n=== CYRILLIC IN FLASHCARDS ===")
CYR = re.compile(r"[\u0400-\u04FF]+")
n = 0
for d in data["decks"]:
    for field in ("title", "description"):
        if CYR.search(d.get(field) or ""):
            n += 1; print(f"  DECK {d['id']} {field}")
    for c in d["cards"]:
        for field in ("front", "back", "example"):
            if CYR.search(c.get(field) or ""):
                n += 1; print(f"  {d['id']} {c['id']} {field}: {(c.get(field) or '')[:160]}")
print("hits", n)
