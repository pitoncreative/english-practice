# -*- coding: utf-8 -*-
"""One-off: add cards from 2026-11 lessons (furniture delivery, weather, city,
food, chips & energy, investing, tech learning).

Hard dedup by normalized front across all decks. New cards go to the END of
cards[]; new decks to the END of decks[].

Exception: "To harness" (verb, put to use) is added even though the noun
"Harness" (safety straps) already exists.

Card tuple: (type, front, back, example); type: w = word, s = phrase, g = pattern.
All text is English.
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


# Verb sense is a different meaning from the noun card "Harness".
# normalize() strips a leading "to", so the key is "harness".
ALLOW_DUP = {"harness"}

NEW_DECKS = [
    {
        "id": "weather-storms",
        "title": "Weather & Storms",
        "description": "Storm warnings, weather systems, floods and the words used to describe them.",
        "cards": [],
    },
    {
        "id": "chips-energy",
        "title": "Chips & Energy",
        "description": "Microchip factories, data centers, electricity and the debates around them.",
        "cards": [],
    },
]

NEW = {
    "real-estate-renovation": [
        ("g", "We expect it to arrive", "expect + object + to-infinitive = believe something will happen at a certain time. It does not mean you are physically waiting there.",
         "We expect the sofa to arrive on Thursday."),
        ("g", "We expect it to be delivered", "The same pattern in the passive: expect it to be + past participle = believe someone will deliver it.",
         "We expect it to be delivered before the weekend."),
        ("w", "Out of stock", "Not available to buy because the shop has none left.",
         "The grey sofa is out of stock until March."),
        ("s", "Only available in grey", "No other colour can be bought; grey is the only option (AmE: gray).",
         "This model is only available in grey."),
        ("w", "Convertible sofa", "A sofa that can be unfolded and turned into a bed.",
         "The guest room has a convertible sofa instead of a bed."),
        ("s", "Convert into a bed", "To change something so that it becomes a bed.",
         "The sofa converts into a bed in under a minute."),
        ("w", "Recline", "To lean or tilt a seat backwards.",
         "You can recline the backrest if you want to watch a film."),
        ("w", "Upright position", "A vertical position, straight up rather than tilted back.",
         "Put the seat back in the upright position before you lock the sofa."),
        ("w", "Electrically adjustable", "Moved into different positions by an electric motor, not by hand.",
         "The bed is electrically adjustable, so you can raise the head with a button."),
        ("g", "Insist on sending", "insist on + -ing = demand firmly that something happen. Never 'insist to send'.",
         "The shop insists on sending its own team to deliver the sofa."),
        ("s", "Ask for a refund", "To request that the seller return your money.",
         "If the sofa arrives damaged, ask for a refund or a replacement."),
    ],
    "weather-storms": [
        ("w", "Storm warning", "An official alert that a dangerous storm is expected.",
         "A storm warning was issued for the whole coast."),
        ("w", "Cyclone warning", "An official alert that a cyclone is approaching.",
         "The cyclone warning told residents to stay indoors."),
        ("g", "It was supposed to hit", "was supposed to = was expected to. Often means it did not actually happen.",
         "The storm was supposed to hit the coast at midnight, but it turned east."),
        ("s", "The cyclone hit Madeira", "hit = reached and struck a place.",
         "The cyclone hit Madeira on Saturday and cut power to the island."),
        ("s", "Track a storm", "To follow the movement of a storm. Compare: trace = find where something came from.",
         "Satellites track a storm from the moment it forms."),
        ("w", "Hurricane", "A violent tropical storm with very strong rotating winds.",
         "The hurricane weakened after it moved inland."),
        ("w", "Epicentre", "The point on the surface directly above the origin of an earthquake; also the centre of a storm or a crisis (AmE: epicenter).",
         "The island was at the epicentre of the cyclone."),
        ("w", "Depression (weather)", "An area of low atmospheric pressure, which often brings wind and rain. Not the medical meaning.",
         "A deep depression is moving in from the Atlantic."),
        ("w", "Atmospheric pressure", "The force of the air pressing down on the Earth's surface.",
         "Atmospheric pressure falls quickly just before a storm."),
        ("w", "Mountain range", "A long connected line of mountains.",
         "The mountain range blocks the rain, so the inland side is dry."),
        ("w", "Flood", "A large amount of water covering land that is usually dry.",
         "The flood closed every road into the town."),
        ("w", "Creek", "A small narrow stream (especially AmE).",
         "After the rain the creek rose over the footbridge."),
        ("w", "Stream", "A small river; a body of flowing water smaller than a river.",
         "The stream behind the house turns into a torrent in heavy rain."),
        ("w", "Roadworks", "Work being done to build or repair a road (AmE usually: road construction).",
         "The roadworks were flooded and the lane stayed closed."),
        ("w", "Phenomenon / phenomena", "Something unusual that happens or exists. Phenomenon is singular; phenomena is the plural.",
         "A cyclone is a violent weather phenomenon. Such phenomena are becoming more common."),
        ("w", "Tier", "One of several thick levels stacked one above another (a three-tier cake, a two-tier system).",
         "The warning system has three tiers, from a watch to a severe alert."),
        ("w", "Layer", "A thin coat or sheet of something lying on or under another (a layer of paint, a layer of cloud).",
         "A thick layer of cloud sat over the valley all day."),
        ("w", "Recede", "To move back or away.",
         "The floodwater receded overnight and the road reopened."),
        ("w", "Loss of life", "Deaths, especially in a disaster (formal).",
         "The storm caused serious damage but no loss of life."),
        ("w", "Heavy rain", "Rain that falls hard and in large amounts.",
         "Heavy rain is expected from Friday evening."),
        ("w", "Measuring equipment", "Instruments used to measure something, such as pressure, rainfall or wind.",
         "The measuring equipment on the hill recorded record wind speeds."),
    ],
    "everyday-travel-vocab": [
        ("w", "Varied", "Including many different kinds; showing variety within one thing.",
         "The city has a varied skyline of old towers and new glass blocks."),
        ("w", "Various", "Several different ones (various = a number of different items).",
         "Various bus routes were diverted because of the roadworks."),
        ("w", "Merge", "To combine two or more things into one; also of traffic, to join one lane with another.",
         "The two tram lines merge at the central station."),
        ("w", "Underground", "Below the surface of the ground. Also (BrE) the London metro: the Underground.",
         "The new line runs underground through the city centre."),
        ("s", "Above ground", "On or above the surface, not under it.",
         "Outside the centre the line runs above ground."),
        ("w", "Agglomeration", "A large urban area made of a city plus the towns that have grown into it.",
         "The agglomeration has about three million people."),
    ],
    "food-and-eating": [
        ("s", "It doesn't appeal to me", "appeal to someone = seem attractive to them. 'It doesn't appeal to me' = I don't find it tempting.",
         "Fried food doesn't appeal to me in this heat."),
        ("w", "Fatty", "Containing a lot of fat.",
         "The sauce is too fatty for me."),
        ("w", "Pastry", "A rich dough of flour, fat and water; also a small cake made from it.",
         "The pastry on this pie is light and crisp."),
        ("w", "High-calorie", "Containing a large number of calories.",
         "Nuts are healthy but high-calorie, so a handful is enough."),
        ("s", "Have a sweet tooth", "To like sweet food very much.",
         "I have a sweet tooth, so hide the cake from me."),
        ("s", "Burn it off", "To use up calories by being physically active. Compare: burnout = exhaustion from working too hard.",
         "We walked for an hour to burn it off after dinner."),
        ("s", "Watch your weight", "To be careful not to gain weight.",
         "I'm watching my weight, so I'll skip dessert."),
        ("s", "Avoid extra calories", "To stay away from food that adds calories you do not need.",
         "Black coffee lets you avoid extra calories."),
        ("w", "Open fire", "A fire burning in the open, not inside a stove, often used for cooking. (Also: to open fire = to start shooting.)",
         "They grilled the fish over an open fire."),
        ("s", "Covered with cheese", "Having a layer of cheese on top.",
         "The potatoes came covered with cheese and bacon."),
    ],
    "chips-energy": [
        ("w", "Fab", "A factory where microchips are made (short for fabrication plant).",
         "The new fab will produce chips for data centers."),
        ("w", "Clean room", "A room kept almost free of dust, used for making chips.",
         "Workers wear full suits inside the clean room."),
        ("w", "Silicon wafer", "A thin round slice of silicon on which circuits are printed.",
         "Hundreds of chips are printed on a single silicon wafer."),
        ("w", "Grain of sand", "A tiny piece of sand. The silicon in a chip is refined from sand.",
         "Every chip begins, in a sense, as a grain of sand."),
        ("w", "Disrupt", "To interrupt something, or to change an industry so completely that old companies struggle.",
         "A power cut can disrupt a fab within seconds."),
        ("w", "Apocalypse", "A catastrophic ending; in debate, an exaggerated picture of total disaster.",
         "Calling every new chip plant an energy apocalypse does not help the discussion."),
        ("w", "Power grid", "The network of power stations and lines that delivers electricity. Data centers are now among its largest users.",
         "The fab needs its own link to the power grid."),
        ("w", "Power demand", "The amount of electricity that users need.",
         "Power demand from data centers is rising every year."),
        ("w", "Power conversion", "Changing electricity from one form to another, for example AC to DC or one voltage to another.",
         "Power conversion wastes heat, so the building needs heavy cooling."),
        ("w", "Power delivery", "Getting electricity from the source to the machines that use it.",
         "Power delivery inside a data center is a science of its own."),
        ("w", "Computing power", "How much calculation a computer or chip can do.",
         "Training the model took enormous computing power."),
        ("w", "Power-efficient", "Doing the same work while using less electricity.",
         "The new chips are more power-efficient than last year's."),
        ("s", "Handle the increase", "To cope with a rise, for example in demand or traffic.",
         "The local grid cannot handle the increase from the new data center."),
        ("w", "Raise a question", "To bring a question up for discussion.",
         "The report raises a question about water use."),
        ("w", "Address a question", "To start dealing with a question, not only mention it.",
         "The company has still not addressed the question of backup power."),
        ("w", "Environmental impact", "The effect of an activity on nature, air, water and climate.",
         "The environmental impact of the fab is still being studied."),
        ("w", "To harness", "To bring something under control and put it to use (energy, data, a skill). The noun harness is a set of safety straps, which is a different meaning.",
         "The town wants to harness the river to power a community of 20,000 homes."),
        ("w", "Advancements", "Developments that move a technology or a field forward.",
         "Recent advancements have cut the energy used per calculation."),
        ("w", "To power", "To supply something with energy.",
         "One plant can power a community the size of a small town."),
        ("w", "Free-for-all", "A chaotic situation with no rules, where everyone acts for themselves.",
         "Without planning rules, connecting new fabs to the grid would be a free-for-all."),
        ("w", "Electrical circuit", "A closed path that an electric current can travel around.",
         "Each chip contains billions of tiny electrical circuits."),
        ("w", "Short circuit", "A fault in which current takes a shorter, unintended path, often causing heat or a fire.",
         "A short circuit shut down the whole floor."),
        ("w", "Circuit breaker", "An automatic safety switch that cuts the current when there is a fault.",
         "The circuit breaker tripped and the lights went out."),
        ("w", "Fuse", "A small safety part that melts and breaks the circuit if the current is too high. It must then be replaced.",
         "The fuse blew, so the oven would not turn on."),
        ("w", "Fuse box", "The box that holds the fuses or circuit breakers for a building.",
         "The fuse box is in the cupboard by the front door."),
        ("w", "To prep", "To prepare (informal).",
         "They spent a year prepping the site before construction."),
        ("w", "Automated", "Done by machines with little or no human control.",
         "Most of the clean room is fully automated."),
        ("w", "GPU", "Graphics processing unit: a chip made for images and now widely used to train AI models.",
         "The cluster runs thousands of GPUs day and night."),
        ("w", "Brought on by", "Caused by.",
         "The blackout was brought on by a sudden spike in demand."),
        ("w", "Deviation", "A departure from the expected line or from the normal value. Compare: fluctuations = repeated rises and falls.",
         "Any deviation from the set temperature stops the line."),
        ("w", "Divisive issue", "A topic that splits people into opposing camps.",
         "Where to build the next fab is a divisive issue in the town."),
        ("w", "Build-out", "The construction or large-scale expansion of infrastructure.",
         "The grid build-out will take longer than the fab itself."),
        ("s", "Discount the downside", "To treat the disadvantages as unimportant.",
         "Don't discount the downside: the plant will use as much power as a small city."),
        ("w", "Hold up", "To delay or block something.",
         "A permit dispute is holding up the project."),
        ("s", "Pursue a project", "To continue with a project and try to complete it.",
         "They decided to pursue the project despite local opposition."),
        ("w", "Flow of traffic", "The way vehicles or people move along a route.",
         "The new plant will change the flow of traffic on the coast road."),
        ("w", "Stoplights", "Traffic lights (AmE). BrE: traffic lights.",
         "They added stoplights at the factory entrance."),
    ],
    "finance-vocab": [
        ("w", "Yield", "The return or output produced, such as profit on an investment or a crop from a field.",
         "The bond offers a yield of 4% a year."),
        ("s", "In the long term", "Over a long period of time, not in the next weeks or months.",
         "In the long term, the fund has beaten the market."),
        ("s", "On average", "As a typical amount, taking all cases together.",
         "On average, the portfolio gains about 6% a year."),
        ("w", "Chart", "Any visual display of data: a line, bars or a pie. A graph is a line chart only.",
         "The chart shows five years of prices."),
        ("w", "Spikes and dips", "Sharp short rises (spikes) and short temporary falls (dips) on a chart.",
         "Ignore the daily spikes and dips and look at the trend."),
        ("w", "Dip", "A short temporary fall.",
         "There was a dip in March, then prices recovered."),
        ("w", "Volatility", "The tendency of a price to change quickly and sharply. Compare: velocity = speed.",
         "Volatility makes the stock hard to hold with calm."),
        ("w", "To speculate", "To buy and sell in the hope of a quick profit, at a high risk of loss.",
         "He speculated on oil and lost most of the money."),
        ("s", "Wipe out your entire deposit", "To lose the whole sum you put in, so that nothing is left.",
         "One bad week can wipe out your entire deposit."),
        ("s", "As long as necessary", "For the whole time that is needed, with no fixed end.",
         "We can keep the position open as long as necessary."),
        ("w", "Stock market", "The organised system for buying and selling shares.",
         "The stock market fell after the rate decision."),
        ("w", "Profitable", "Making a profit.",
         "The fund was profitable in three of the last four years."),
        ("w", "Predictable", "Behaving in a way you can expect; not surprising.",
         "Returns here are steadier and more predictable."),
        ("w", "24/7", "Twenty-four hours a day, seven days a week; all the time.",
         "The exchange does not run 24/7; it closes on weekends."),
    ],
    "recent-lessons": [
        ("s", "My computer crashed", "crash (of a computer) = stop working suddenly and unexpectedly.",
         "My computer crashed in the middle of the exam and I lost the file."),
        ("w", "Broke down", "Stopped working (of a machine, a vehicle or a system).",
         "The laptop broke down two days before the deadline."),
        ("w", "Manageable", "Possible to deal with; not too large or too hard.",
         "The workload is heavy but still manageable."),
        ("w", "Paid courses", "Courses you must pay for, as opposed to free ones.",
         "I learned more from one paid course than from ten free videos."),
        ("s", "Take a course", "To enrol in a course and study it (the usual American verb).",
         "I want to take a course in data analysis."),
        ("s", "Do a course", "To study a course (the usual British verb; AmE prefers 'take').",
         "She's doing a course in Spanish this term."),
        ("s", "Set up a wallet", "To create and configure a digital wallet for payments or crypto.",
         "Set up a wallet before you buy your first coins."),
        ("w", "Similarities", "Ways in which two things are like each other.",
         "The similarities between the two models are obvious."),
        ("s", "It requires a lot of time and effort", "It needs a large amount of time and hard work.",
         "Learning a language requires a lot of time and effort."),
        ("g", "Much easier", "much + comparative (easier, faster, better), never 'more easier'.",
         "The new editor is much easier to use."),
        ("w", "Dictionary", "A reference book or site that lists words with their meanings.",
         "Look the word up in a dictionary before you guess."),
        ("w", "Vocabulary", "The set of words a person knows or uses.",
         "Reading is the fastest way to grow your vocabulary."),
        ("w", "Outdated", "No longer useful or correct because it is too old.",
         "That tutorial is outdated; the menu has changed."),
        ("s", "When I was at school", "Past simple for a finished period of your life.",
         "When I was at school, we had no laptops in class."),
        ("s", "On YouTube", "on + the name of a platform: found or published there.",
         "I watched the lecture on YouTube."),
    ],
}

SKIPPED_SOURCE = [
    ("despite", "near-dup: time-manner-expressions 'Despite / In spite of'"),
    ("in spite of", "near-dup: time-manner-expressions 'Despite / In spite of'"),
    ("replacement", "dup: recent-lessons 'Replacement'"),
    ("pick up", "dup: everyday-travel-vocab 'Pick up'"),
    ("deposit", "dup: renting-housing 'Deposit'"),
    ("to impact", "dup: news-current-affairs 'Impact' (normalized front drops 'to')"),
    ("gain value", "dup: finance-vocab 'Gain value'"),
    ("lose value", "dup: finance-vocab 'Lose value'"),
    ("to harness", "KEPT as an exception: verb, distinct from noun 'Harness'"),
]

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
    nums = [int(m.group(1)) for c in deck["cards"] if (m := re.fullmatch(r"c(\d+)", c["id"]))]
    next_n = max(nums, default=0) + 1
    for typ, front, back, example in cards:
        key = loose(front)
        if key in existing and key not in ALLOW_DUP:
            skipped.append((front, existing[key]))
            continue
        if key in seen_new:
            skipped.append((front, "internal"))
            continue
        seen_new.add(key)
        deck["cards"].append({"id": f"c{next_n}", "front": front, "back": back, "example": example})
        next_n += 1
        added[typ] += 1
        per_deck[deck_id] = per_deck.get(deck_id, 0) + 1

CYR = re.compile(r"[\u0400-\u04FF]")
cyr_hits = []
for d in data["decks"]:
    for field in ("title", "description"):
        if CYR.search(d.get(field) or ""):
            cyr_hits.append((d["id"], field, d[field]))
    for c in d["cards"]:
        for field in ("front", "back", "example"):
            if CYR.search(c.get(field) or ""):
                cyr_hits.append((d["id"], c["id"], field, c[field][:180]))

with open(PATH, "w", encoding="utf-8", newline="\n") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
    f.write("\n")

print("Skipped at write time:", skipped)
print("Skipped from source:", len([s for s in SKIPPED_SOURCE if not s[1].startswith("KEPT")]))
print("Added by type:", added, "total:", sum(added.values()))
for k, v in per_deck.items():
    print(f"  {k}: +{v} -> {len(decks[k]['cards'])}")
print(f"Decks: {len(data['decks'])}. Total cards: {sum(len(d['cards']) for d in data['decks'])}")
print("Cyrillic hits:", len(cyr_hits))
for h in cyr_hits:
    print(" ", h)
