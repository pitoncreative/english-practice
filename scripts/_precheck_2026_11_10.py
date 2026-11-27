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

cands = """despite|in spite of|we expect it to arrive|we expect it to be delivered|out of stock|only available in grey|convertible sofa|convert into a bed|recline|upright position|upright|electrically adjustable|insist on sending|insist on|ask for a refund|refund|replacement|pick up|pick someone up|
storm warning|cyclone warning|it was supposed to hit|the cyclone hit Madeira|track a storm|track|hurricane|epicentre|epicenter|depression|atmospheric pressure|mountain range|flood|creek|stream|roadworks|phenomenon|phenomena|tier|layer|recede|loss of life|heavy rain|measuring equipment|
varied|various|merge|underground|above ground|agglomeration|
it doesn't appeal to me|appeal to|fatty|pastry|high-calorie|have a sweet tooth|sweet tooth|burn it off|burnout|watch your weight|avoid extra calories|open fire|covered with cheese|deposit|
fab|clean room|silicon wafer|wafer|grain of sand|disrupt|disruption|apocalypse|power grid|the grid|power demand|power conversion|power delivery|computing power|power-efficient|handle the increase|handle|raise a question|address a question|environmental impact|to impact|impact|to harness|harness|advancements|advancement|to power a community|power|free-for-all|electrical circuit|circuit|short circuit|circuit breaker|fuse|fuse box|to prep|prep|automated|GPU|brought on by|deviation|divisive issue|build-out|build out|discount the downside|hold up|pursue a project|pursue|proceed with|flow of traffic|stoplights|traffic lights|
yield|in the long term|long term|on average|gain value|lose value|chart|spikes and dips|spike|dip|volatility|volatile|to speculate|speculate|wipe out your entire deposit|wipe out|as long as necessary|stock market|profitable|predictable|24/7|
my computer crashed|crash|broke down|break down|manageable|paid courses|take a course|do a course|set up a wallet|similarities|it requires a lot of time and effort|much easier|dictionary|vocabulary|outdated|when I was at school|on YouTube|
complaint|automatic response|at stake|backlash|fluctuations|assets|stressful|gas bottle|gas bottles|good value|delicious|rocket science|interest rate|reliable|tram|meter|trace"""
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
    if loose(c) in existing or len(n) < 4 or n in seen:
        continue
    seen.add(n)
    hits = [(i, f) for i, f, nf in fronts if re.search(r"\b" + re.escape(n) + r"\b", nf)]
    if hits:
        print(f"  {c!r}: {hits[:5]}")

print("\n=== CYRILLIC IN FLASHCARDS ===")
CYR = re.compile(r"[\u0400-\u04FF]+")
n = 0
for d in data["decks"]:
    for c in d["cards"]:
        for field in ("front", "back", "example"):
            m = CYR.findall(c.get(field) or "")
            if m:
                n += 1
                print(f"  {d['id']} {c['id']} {field}: {m} | {(c.get(field) or '')[:160]}")
    for field in ("title", "description"):
        m = CYR.findall(d.get(field) or "")
        if m:
            n += 1
            print(f"  DECK {d['id']} {field}: {m}")
print("hits", n)
