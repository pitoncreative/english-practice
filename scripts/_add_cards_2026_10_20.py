# -*- coding: utf-8 -*-
"""One-off: add cards from lessons 2026-10 (renting & landlord, logistics & pricing, transport favours,
grammar patterns). Hard dedup by normalized front across all decks. New cards go to the END of cards[];
new decks to the END of decks[].

Card tuple: (type, front, back, example); type: w = word/idiom, s = sentence/phrase, g = grammar pattern.
"""
import json, io, re, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

PATH = "data/flashcards.json"
data = json.load(open(PATH, encoding="utf-8"))
decks = {d["id"]: d for d in data["decks"]}


def normalize(s: str) -> str:
    s = s.lower()
    s = re.sub(r"^to\s+", "", s)
    s = re.sub(r"^a\s+", "", s)
    s = re.sub(r"^the\s+", "", s)
    s = re.sub(r"\(.*?\)", "", s)
    s = re.sub(r"[^\w\s'-]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def loose(s: str) -> str:
    return normalize(s).replace(" ", "").replace("-", "").replace("'", "")


NEW_DECKS = [
    {
        "id": "logistics-pricing",
        "title": "Logistics & Pricing",
        "description": "Freight, fuel, capacity, supply bottlenecks and how prices rise, fall and pass along the chain.",
        "cards": [],
    },
]

NEW = {
    "real-estate-renovation": [
        ("g", "Busy with", "busy with + noun / busy + -ing = occupied with something (not 'busy with doing').",
         "The landlord is busy with another viewing. / He's busy fixing the boiler."),
        ("w", "Yell", "To shout loudly, often in anger (yell at someone).",
         "The neighbour yelled at us for parking in his spot."),
        ("w", "Pick-up point", "A place where you collect parcels or goods you ordered (пункт выдачи).",
         "The parcel was delivered to the pick-up point around the corner."),
        ("s", "It is in place", "It has been arranged and is working properly (на месте, налажено).",
         "The new rental agreement is in place from next month."),
        ("s", "Have a good reason", "To have a fair, acceptable explanation for doing something.",
         "The landlord can only enter the flat if he has a good reason."),
        ("s", "So far it's been warm", "Present perfect with 'so far' = up to now.",
         "We haven't needed the heating — so far it's been warm."),
        ("w", "Cooker", "(BrE) A large kitchen appliance with an oven and hobs for cooking (AmE: stove).",
         "The cooker is old, but the oven still works fine."),
        ("w", "Cooktop", "A flat surface with burners or heating zones for cooking, without an oven (BrE: hob).",
         "The kitchen has an induction cooktop instead of a gas one."),
        ("w", "Gas bottles", "Metal containers of compressed gas (butane/propane) used for cooking or heating (газовые баллоны).",
         "Many old flats in Spain still cook with gas bottles."),
        ("w", "Slacker", "A lazy person who avoids work (лентяй, разгильдяй).",
         "The previous tenant was a slacker — he never cleaned anything."),
        ("w", "Turn off", "To stop a machine, light or supply by using a switch or tap.",
         "Turn off the gas before you leave for the holidays."),
        ("s", "Get it back", "To have something returned to you (e.g. a deposit).",
         "If you leave the flat clean, you'll get it back in full."),
        ("w", "A fine", "Money you must pay as a punishment for breaking a rule (штраф).",
         "We got a fine for putting the rubbish out on the wrong day."),
        ("s", "Left town", "Went away from the town, usually for some time.",
         "The landlord left town for the summer, so repairs had to wait."),
        ("s", "In town", "Present in the town or city where you live / are visiting.",
         "Let me know when you're in town and I'll show you the flat."),
        ("w", "Meter readings", "The numbers shown on a gas, water or electricity meter (показания счётчика).",
         "Please send us the meter readings on the last day of the month."),
        ("g", "He has never been late", "Present perfect + never = not once in the whole period up to now.",
         "Our tenant has never been late with the rent."),
        ("w", "Point out", "To tell someone about a fact or problem they have not noticed (pointed it out = указал на это).",
         "I noticed a crack in the wall and pointed it out to the agent."),
        ("w", "Cover (the cost)", "To pay for something; to be enough money for something.",
         "The deposit should cover the cost of any damage."),
        ("s", "I suggested I fix it", "suggest (that) + subject + base form: proposing an action (fix, not 'to fix').",
         "The tap was leaking, so I suggested I fix it myself and deduct it from the rent."),
        ("w", "Inland", "In or towards the middle of a country, away from the coast.",
         "Rents are much cheaper if you move inland."),
        ("w", "Sound-proofed", "Built or treated so that noise cannot get in or out (звукоизолированный).",
         "The bedroom is sound-proofed, so you can't hear the street."),
        ("w", "River bank", "The land along the side of a river.",
         "The flat overlooks the river bank."),
        ("w", "Take it off", "To remove something (from a surface, a price, a list or your body).",
         "If you pay six months upfront, he'll take 10% off the rent."),
        ("s", "On the same day", "During that very day; without delay.",
         "We viewed the flat and signed the contract on the same day."),
    ],
    "logistics-pricing": [
        ("w", "Haul", "A journey carrying goods, especially by truck; to transport goods (грузовой рейс).",
         "Fuel is the biggest cost on a long haul across the country."),
        ("w", "Pass along", "To transfer something, e.g. a cost, to the next person in a chain (≈ pass on).",
         "Carriers pass along higher fuel costs to their customers."),
        ("w", "Run at capacity", "To work at maximum possible level of production or use.",
         "The warehouse has been running at capacity since September."),
        ("w", "Groceries", "Food and household goods bought in a supermarket.",
         "Higher transport costs push up the price of groceries."),
        ("s", "Hit a new record", "To reach the highest (or lowest) level ever.",
         "Diesel prices hit a new record this week."),
        ("w", "Top off", "To fill a tank or container completely (долить/дозаправить до полного; BrE also: top up).",
         "Drivers are topping off their tanks before prices rise again."),
        ("w", "Raise / lower prices", "To make prices higher / lower (raise takes an object; prices rise by themselves).",
         "The supplier will raise prices in January, but competitors may lower prices to win clients."),
        ("w", "Bottleneck", "A point where a process slows down because of limited capacity (узкое место).",
         "The port has become the main bottleneck in the supply chain."),
        ("w", "A spike in prices", "A sudden, sharp increase in prices (резкий скачок цен).",
         "The storm caused a spike in prices for fresh vegetables."),
        ("w", "Trickle down", "To gradually reach people or levels further down a chain (о ценах/эффектах).",
         "Higher fuel costs eventually trickle down to consumers."),
        ("w", "Adjust", "To change something slightly to fit new conditions.",
         "We adjust our prices every quarter based on freight costs."),
        ("w", "A surcharge", "An extra amount added to the usual price (доплата, надбавка).",
         "The carrier added a fuel surcharge of 8%."),
        ("s", "We're in for the long run", "This situation will last a long time; we are committed for a long period (нам это надолго).",
         "Prices aren't coming down soon — we're in for the long run."),
        ("w", "Drop like a rock", "To fall very quickly and suddenly (резко упасть).",
         "Oil prices dropped like a rock after the announcement."),
        ("w", "Restrictions", "Official limits on what you can do (export restrictions, fuel restrictions).",
         "New export restrictions have reduced fuel supply."),
        ("w", "Refinery", "A factory where crude oil is processed into fuel (нефтеперерабатывающий завод).",
         "A fire at the refinery cut diesel output for a month."),
    ],
    "everyday-travel-vocab": [
        ("s", "He took me along", "take someone along = bring someone with you when you go somewhere.",
         "He was driving to the coast and took me along."),
        ("s", "Give someone a lift / a ride", "To drive someone somewhere in your car (BrE lift, AmE ride) — подвезти.",
         "My neighbour gave me a lift to the station. / Can you give me a ride home?"),
        ("w", "Take on a job", "To accept a job or piece of work and start doing it.",
         "He took on a delivery job to earn extra money."),
    ],
    "driving-traffic": [
        ("w", "Off-road", "Away from paved roads; (of a vehicle) designed to drive on rough ground (внедорожный).",
         "Off-road vehicles use more fuel than normal cars."),
    ],
    "recent-lessons": [
        ("g", "If he had had", "Third conditional — the past perfect of 'have' is 'had had'.",
         "If he had had the keys, he would have let us in."),
        ("g", "What would he have said", "Third conditional question — would have + V3.",
         "What would he have said if he had known?"),
        ("g", "We've made it through", "Present perfect — survived or got through a hard period (make it through).",
         "We've made it through worse."),
        ("g", "It is worth + -ing", "worth + -ing — the action has value and is recommended.",
         "It is worth checking the meter readings."),
        ("g", "Pay attention to", "pay attention TO + noun / -ing (never 'pay attention on/at').",
         "Pay attention to the end date in the contract."),
    ],
}

SKIPPED_SOURCE = [
    ("AC", "dup: everyday-travel-vocab 'AC'"),
    ("landlord", "dup: renting-housing 'Landlord'"),
    ("landlady", "dup: renting-housing 'Landlady'"),
    ("authority", "dup: recent-lessons 'Authority'"),
    ("viewing", "dup: renting-housing 'Viewing'"),
    ("some mold", "dup: everyday-travel-vocab 'Mold'"),
    ("perishable", "dup: food-agriculture 'Perishable'"),
    ("cut down on", "dup: body-lifestyle 'To cut down on (something)'"),
    ("dairy", "dup: food-and-eating 'Dairy section' / food-agriculture 'Dairy products'"),
    ("I expect", "dup: recent-lessons 'I expect him to tell me'"),
    ("restrictions (transport)", "internal: kept in logistics-pricing"),
    ("off road (logistics)", "internal: kept in driving-traffic as 'Off-road'"),
    ("gave me a lift / gave me a ride", "internal: merged into 'Give someone a lift / a ride'"),
    ("meter / readings", "internal: merged into 'Meter readings'"),
    ("lower prices / raise prices", "internal: merged into 'Raise / lower prices'"),
    ("a call / some calls", "too basic"),
    ("it exists", "too basic"),
    ("ready to", "fragment without context"),
]

# ---------------------------------------------------------------------------
existing = {}
for d in data["decks"]:
    for c in d["cards"]:
        existing.setdefault(loose(c["front"]), []).append((d["id"], c["front"]))

for nd in NEW_DECKS:
    assert nd["id"] not in decks, nd["id"]
    data["decks"].append(nd)
    decks[nd["id"]] = nd

added = {"w": 0, "s": 0, "g": 0}
per_deck = {}
skipped = []
seen_new = set()
for deck_id, cards in NEW.items():
    deck = decks[deck_id]
    next_n = max((int(c["id"][1:]) for c in deck["cards"]), default=0) + 1
    for typ, front, back, example in cards:
        key = loose(front)
        if key in existing:
            skipped.append((front, existing[key])); continue
        if key in seen_new:
            skipped.append((front, "internal")); continue
        seen_new.add(key)
        deck["cards"].append({"id": f"c{next_n}", "front": front, "back": back, "example": example})
        next_n += 1
        added[typ] += 1
        per_deck[deck_id] = per_deck.get(deck_id, 0) + 1

with open(PATH, "w", encoding="utf-8", newline="\n") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
    f.write("\n")

print("Skipped at write time (should be empty):", skipped)
print("Skipped from source:", len(SKIPPED_SOURCE))
print("Added by type:", added, "total:", sum(added.values()))
for k, v in per_deck.items():
    print(f"  {k}: +{v} -> {len(decks[k]['cards'])}")
print(f"Decks: {len(data['decks'])}. New total: {sum(len(d['cards']) for d in data['decks'])}")
