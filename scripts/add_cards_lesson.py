"""One-off: add new flashcards from the latest lesson.

- Appends cards to the END of each target deck's `cards` array.
- New decks are appended to the END of `decks` (app shows newest first).
- Dedup by normalized `front` (lowercase, strip leading to/a/the, drop
  parentheticals, punctuation -> space) across ALL decks. Skips existing.
- Card ids are unique within a deck, scheme c{n}, continuing from the max.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).parent.parent
FC = ROOT / "data" / "flashcards.json"


def normalize(s: str) -> str:
    s = s.lower()
    s = re.sub(r"^to\s+", "", s)
    s = re.sub(r"^a\s+", "", s)
    s = re.sub(r"^the\s+", "", s)
    s = re.sub(r"\(.*?\)", "", s)
    s = re.sub(r"[^\w\s'-]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


# New decks to create (appended to end of decks[]).
NEW_DECKS = [
    {
        "id": "tax-property",
        "title": "Tax & Property",
        "description": "Vocabulary about estates, property upkeep, taxation and reform.",
        "cards": [
            ("Estate", "A large area of land with a big house; all the property someone owns.", "The family has owned the estate for generations."),
            ("Accounts", "Financial records of money received and spent.", "The accountant reviews the company's accounts every quarter."),
            ("Upkeep", "The cost or process of keeping something in good condition.", "The upkeep of an old house can be very expensive."),
            ("Tax on", "A charge imposed by the government on a particular thing.", "The government introduced a new tax on luxury cars."),
            ("Top rate of tax", "The highest percentage of income that is taxed.", "High earners pay the top rate of tax on part of their income."),
            ("It is telling", "It is revealing or significant in what it shows.", "It is telling that nobody defended his decision."),
            ("Thriving", "Growing, developing or succeeding very well.", "The town has a thriving local economy."),
            ("Reveal", "To make something known or show something hidden.", "The report revealed serious problems in the system."),
            ("Conceal", "To hide something or keep it secret.", "He tried to conceal his disappointment."),
            ("Peek", "A quick or secret look.", "She took a peek at the presents before her birthday."),
            ("Swap", "To exchange one thing for another.", "Let's swap seats so you can see better."),
            ("To reform", "To change something in order to improve it.", "The government promised to reform the tax system."),
        ],
    },
]

# Additions to existing decks (deck_id -> list of (front, back, example)).
ADDITIONS = {
    "everyday-travel-vocab": [
        # Beach & Weather
        ("At the seaside", "At or near the coast, especially as a holiday spot.", "We spent the whole afternoon at the seaside."),
        ("Shallow", "Having only a short distance from top to bottom; not deep.", "Children can play safely in the shallow water near the shore."),
        ("Overcast", "Covered with cloud; dull and grey (of the sky).", "The morning was overcast, so we delayed the picnic."),
        ("Oppressive", "Uncomfortably heavy and hard to bear, especially of heat or atmosphere.", "The oppressive heat made it impossible to sleep."),
        ("On foot", "Walking rather than using a vehicle.", "The village is small enough to explore on foot."),
        ("Near/nearby", "A short distance away; close.", "There's a good café nearby if you're hungry."),
        ("Vibe", "The general feeling, mood or atmosphere of a place or situation.", "This little beach bar has such a relaxed vibe."),
        ("Booth", "A small enclosed space, stall or cabin.", "We sat in a quiet booth at the back of the diner."),
        ("Mattress", "A large, soft pad you lie on to sleep.", "The hotel mattress was wonderfully comfortable."),
        ("Top layer", "The uppermost part or covering of something.", "The top layer of sand was hot, but underneath it was cool."),
    ],
    "sports-competition": [
        ("Pace", "The speed at which someone moves or something happens.", "She set a fast pace from the start of the race."),
        ("Blades", "The thin metal runners of skates, or oars/limbs used in some sports.", "The skater's blades cut sharply into the ice."),
        ("Stroke", "A single movement of the arms in swimming, or a hit in some sports.", "He won the race with a powerful final stroke."),
        ("Nerve-shredding", "Extremely tense and stressful to watch or experience.", "The penalty shootout was absolutely nerve-shredding."),
        ("Take a breath", "To pause briefly to breathe or to calm down.", "Take a breath before the final sprint."),
        ("Signature style", "A distinctive way of doing something that someone is known for.", "That spinning kick is his signature style."),
        ("The goal counts", "The goal is officially valid and accepted.", "After the video review, the referee confirmed the goal counts."),
        ("Contagious", "Spreading easily from one person to another (of feelings or illness).", "Her enthusiasm on the pitch is contagious."),
        ("Rub off on", "To pass a quality or habit to someone through contact.", "His positive attitude soon rubbed off on the whole team."),
        ("Make a difference", "To have a noticeable effect or impact.", "One determined player can make a difference in a tight match."),
        ("Tension", "A feeling of nervousness or strain before or during an event.", "You could feel the tension in the stadium before kick-off."),
        ("Define legacy", "To determine how someone will be remembered.", "This final could define his legacy as a champion."),
    ],
    "recent-lessons": [
        # Exams & Study
        ("In exams", "During formal tests of knowledge or ability.", "Students often feel anxious in exams."),
        ("Spot", "To notice or catch sight of something.", "Can you spot the mistake in this sentence?"),
        ("In a certain way", "In a particular, specific manner.", "He always organises his notes in a certain way."),
        ("Keep up with", "To stay level with; to not fall behind.", "It's hard to keep up with all the new vocabulary."),
        ("Disable", "To switch off or make something stop working.", "You can disable notifications in the settings."),
        ("Powered", "Supplied with energy or driven by a source of power.", "The device is powered by a small battery."),
        ("Rigid", "Stiff and not able to bend; strict and inflexible.", "The school has a rigid timetable with no free periods."),
        ("Stressful", "Causing a lot of worry or mental strain.", "Preparing for finals can be really stressful."),
        # Phrases & Expressions
        ("When it was going to end", "Asking or wondering about the time something would finish.", "I had no idea when it was going to end."),
        ("I expected it to be", "Expresses what you thought something would be like.", "I expected it to be much harder than it actually was."),
        ("Get out of", "To avoid a duty; to leave or escape from something.", "He always tries to get out of doing the dishes."),
        ("Attitude to", "The way you think and feel about something.", "Her attitude to work is very professional."),
        ("Look forward to", "To feel happy and excited about something that will happen.", "I'm really looking forward to the weekend."),
        ("I expect him to tell me", "Expresses an expectation that someone will do something.", "I expect him to tell me the truth about what happened."),
        ("I could do with", "Used to say you would like or need something.", "I could do with a strong coffee right now."),
    ],
}


def next_id(cards):
    mx = 0
    for c in cards:
        m = re.match(r"^c(\d+)$", str(c.get("id", "")))
        if m:
            mx = max(mx, int(m.group(1)))
    return mx


def main():
    data = json.loads(FC.read_text(encoding="utf-8"))
    decks = data["decks"]
    by_id = {d["id"]: d for d in decks}

    seen = set()
    for d in decks:
        for c in d["cards"]:
            seen.add(normalize(c["front"]))

    added = 0
    skipped = []

    def add_to_deck(deck, items):
        nonlocal added
        n = next_id(deck["cards"])
        for front, back, example in items:
            key = normalize(front)
            if key in seen:
                skipped.append((deck["id"], front))
                continue
            seen.add(key)
            n += 1
            deck["cards"].append({
                "id": f"c{n}",
                "front": front,
                "back": back,
                "example": example,
            })
            added += 1

    # 1) Existing decks
    for deck_id, items in ADDITIONS.items():
        if deck_id not in by_id:
            raise SystemExit(f"Deck not found: {deck_id}")
        add_to_deck(by_id[deck_id], items)

    # 2) New decks appended to end
    for nd in NEW_DECKS:
        if nd["id"] in by_id:
            raise SystemExit(f"Deck already exists: {nd['id']}")
        deck = {"id": nd["id"], "title": nd["title"], "description": nd["description"], "cards": []}
        decks.append(deck)
        by_id[nd["id"]] = deck
        add_to_deck(deck, nd["cards"])

    FC.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    total_cards = sum(len(d["cards"]) for d in decks)
    print(f"Added: {added}")
    print(f"Skipped (dedup): {len(skipped)}")
    for deck_id, front in skipped:
        print(f"  - [{deck_id}] {front}")
    print(f"Decks now: {len(decks)}")
    print(f"Cards now: {total_cards}")


if __name__ == "__main__":
    main()
