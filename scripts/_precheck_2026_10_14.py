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
for d in data["decks"]:
    print(f"  {d['id']}: {len(d['cards'])}")

existing = {}
for d in data["decks"]:
    for c in d["cards"]:
        existing.setdefault(loose(c["front"]), []).append((d["id"], c["front"]))

cands = """politics|democratic|republican|the media|1st Amendment|First Amendment|freedom of speech|bias|biased|unbiased|in my capacity as|strike down|pathetic|common denominator|appeal to|witness|infamous|tax-payer|taxpayer|in the public sector|public sector|designated|enforce|law enforcement|law-enforcement|pose a challenge|
hard pass|badge|security|conveyor belt|tap on to a card reader|card reader|type in a four-digit pin|turn red|didn't accept|hand over|provide the explanation as to why|as to why|can I have back|would be keeping it|no further info|clear case|lanyard|collect|the grounds|follow up on|follow up|check point|checkpoint|walk past the building|walk past|he watched me walk in|security guard|companion|service dog|
leafy greens|scarce|lettuce|food security|sustainability|operational|tailor-made|attention to detail|compromise on|from my perspective|nutrients|sealed|food poisoning|leak|better stocked|well stocked|dairy products|dairy|building|ensure efficiency|high tech solutions|high-tech|perishable|
career path|my major was|major|work practice|internship|offer|change jobs|main responsibility|alumni|demand that I come back|consulting role|take to compliance|taken over|take over|players|put on hold|on hold|really lovely time|
stage|hold|track|circuit|what would he have thought|few countries can match|little room for errors|room for error|two years on|crash out|unforgiving|a different ball game|ball game|overtake|become commonplace|commonplace|finish for the day|refreshing|collide|made it to the line|rookie|overwhelming|split-second decisions|split-second decision|superior|inferior|inferiority complex|perception|
examine|on workdays|join properly|tenant|so as not to pay|so as not to|arrive in|was stuck|stuck|casually|vintage|filled with personal things|out of interest|soulful|renew|the other bank|on the other bank|provided us with|kind of her|hard to judge|behind it|origin|buzzer|chose|by one month|transfer|coverage|there was a problem|audible|we walked home|
demand that|panel discussion|math problems|advanced math|intersection|training|utility bills|driverless|put at risk|mention|remind of|shipments|shipment"""
cands = [c.strip() for c in cands.replace("\n", "").split("|") if c.strip()]
print("\n=== EXACT/LOOSE DUPES ===")
for c in cands:
    k = loose(c)
    if k in existing:
        print(f"  DUP {c!r} -> {existing[k]}")
print("\n=== SUBSTRING HITS (manual review) ===")
fronts = [(d["id"], c["front"], normalize(c["front"])) for d in data["decks"] for c in d["cards"]]
for c in cands:
    n = normalize(c)
    if loose(c) in existing or len(n) < 4:
        continue
    hits = [(i, f) for i, f, nf in fronts if re.search(r"\b" + re.escape(n) + r"\b", nf)]
    if hits:
        print(f"  {c!r}: {hits[:6]}")
