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
print([d["id"] for d in data["decks"]])

existing = {}
for d in data["decks"]:
    for c in d["cards"]:
        existing.setdefault(loose(c["front"]), []).append((d["id"], c["front"]))

cands = """busy with|yell|pick up point|pick-up point|I expect|it exists|it is in place|in place|have a good reason|a call|some calls|AC|air conditioning|so far it's been warm|so far|cooker|cooktop|gas bottles|slacker|turn off|get it back|a fine|fine|landlord|landlady|left town|leave town|meter|authority|authorities|readings|meter readings|viewing|viewings|has never been late|some mold|mold|mould|pointed it out|point out|ready to|in town|cover|I suggested I fix it|inland|sound-proofed|soundproof|river bank|take it off|take off|on the same day|
haul|perishable|dairy|pass along|pass on|run at capacity|at capacity|groceries|hit a new record|top off|top up|lower prices|raise prices|bottleneck|cut down on|cut down|a spike in prices|spike|trickle down|adjust|a surcharge|surcharge|in for the long run|in the long run|drop like a rock|restrictions|refinery|off road|off-road|
he took me along|take along|gave me a lift|give a lift|gave me a ride|give a ride|take on a job|take on|
if he had had|what would he have said|we've made it through|made it through|it is worth|worth|pay attention to|pay attention|mention|hard to say|cooker"""
cands = [c.strip() for c in cands.replace("\n", "").split("|") if c.strip()]
print("\n=== EXACT/LOOSE DUPES ===")
for c in cands:
    k = loose(c)
    if k in existing:
        print(f"  DUP {c!r} -> {existing[k]}")
print("\n=== WORD-BOUNDARY HITS ===")
fronts = [(d["id"], c["front"], normalize(c["front"])) for d in data["decks"] for c in d["cards"]]
for c in cands:
    n = normalize(c)
    if loose(c) in existing or len(n) < 3:
        continue
    hits = [(i, f) for i, f, nf in fronts if re.search(r"\b" + re.escape(n) + r"\b", nf)]
    if hits:
        print(f"  {c!r}: {hits[:6]}")
