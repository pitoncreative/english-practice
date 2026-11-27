# -*- coding: utf-8 -*-
"""One-off: add cards from 2026-11 lessons (shopping & city, Lebanese food, outages,
scandal & media language, business & finance, career, phrases).

Hard dedup by normalized front across all decks. New cards go to the END of
cards[]; new decks to the END of decks[]. All text is English; examples are
generic (no real people or companies).

Card tuple: (type, front, back, example); type: w = word, s = phrase.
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
        "id": "scandal-media",
        "title": "Scandal & Media Language",
        "description": "How the news reports scandals, spying, allegations, denials and comebacks.",
        "cards": [],
    },
]

NEW = {
    "everyday-travel-vocab": [
        ("s", "I expected it to be colder", "I thought in advance that it would be colder than it is.",
         "I packed a heavy coat because I expected it to be colder."),
        ("w", "Anomaly", "Something that is different from what is normal or expected.",
         "A warm week in January is an anomaly here."),
        ("w", "Severe weather conditions", "Dangerous weather such as storms, strong wind, heavy snow or extreme heat.",
         "Flights were cancelled due to severe weather conditions."),
        ("w", "Walk around", "To stroll through a place without a fixed route.",
         "We spent the afternoon walking around the old town."),
        ("w", "Raincoat", "A light waterproof coat worn in the rain.",
         "Take a raincoat; showers are expected after lunch."),
        ("w", "Rain boots", "High rubber boots that keep your feet dry (BrE also: wellies).",
         "The children jumped in the puddles in their rain boots."),
        ("w", "Waterproof", "Not letting water get through.",
         "Make sure your jacket is waterproof, not just water-resistant."),
        ("s", "Walking the dog", "Taking a dog outside for a walk.",
         "I usually listen to podcasts while walking the dog."),
        ("w", "A piece of luggage", "One bag or suitcase. Luggage is uncountable, so you count it in pieces.",
         "Each passenger may check in one piece of luggage."),
        ("w", "Give something away", "To let someone have something for free.",
         "We gave the old sofa away to a neighbour."),
        ("s", "Fingers crossed", "Used to say you hope for good luck.",
         "The forecast says sun tomorrow. Fingers crossed!"),
        ("w", "Subsidize", "To pay part of the cost of something so the price stays low (BrE also: subsidise).",
         "The city subsidizes public transport for students."),
        ("w", "Elderly people", "Old people (a polite term).",
         "The bus is free for elderly people after 10 am."),
        ("w", "Hub", "A central point of activity or transport.",
         "The station is the main transport hub of the region."),
        ("w", "Predisposed", "Naturally inclined towards something or likely to suffer from it.",
         "Some dogs are predisposed to joint problems."),
        ("w", "Personnel", "The people who work for an organisation; staff. Stress on the last syllable: per-so-NNEL.",
         "Only authorised personnel may enter this area."),
        ("w", "Dubbed", "With the original voices replaced by actors speaking another language.",
         "I prefer films with subtitles, not dubbed versions."),
    ],
    "food-and-eating": [
        ("w", "Lebanese cuisine", "The traditional cooking of Lebanon: mezze, grilled meat, salads, chickpeas and herbs.",
         "Lebanese cuisine is great for sharing lots of small dishes."),
        ("w", "Hummus", "A thick dip made from chickpeas, sesame paste, lemon and garlic.",
         "We started with hummus and warm bread."),
        ("w", "Falafel", "Deep-fried balls made from ground chickpeas or beans and herbs.",
         "The falafel was crispy outside and soft inside."),
        ("w", "Flatbread", "Thin, usually round bread made without much rising.",
         "Tear the flatbread and use it to scoop up the dip."),
        ("w", "Wrap", "A sandwich made by rolling a filling inside a thin flatbread.",
         "I had a chicken wrap for lunch."),
        ("w", "Pistachio", "A small green nut, often used in desserts and ice cream.",
         "The dessert was topped with crushed pistachios."),
        ("w", "Eggplant", "(AmE) A large purple vegetable, soft when cooked (BrE: aubergine).",
         "The smoky eggplant dip was the best dish on the table."),
        ("w", "Mashed", "Crushed into a soft paste (mashed potato). Compare: smashed = broken violently.",
         "The dish comes with mashed potato and gravy."),
        ("s", "It was recommended to us", "Someone advised us to try it.",
         "We ordered the lamb because it was recommended to us."),
        ("s", "On the house", "Free; paid for by the restaurant or bar.",
         "The waiter brought us dessert on the house."),
        ("w", "Complimentary", "Given free of charge (formal). Not the same as complementary = completing something.",
         "Every table gets complimentary bread and olives."),
    ],
    "chips-energy": [
        ("w", "Outage", "A period when a service such as power or the internet is not working.",
         "The power outage lasted three hours."),
        ("s", "To be down", "To be temporarily not working (the system is down).",
         "The booking site is down, so call the hotel directly."),
        ("w", "Air traffic controllers", "People who direct planes on the ground and in the air from a control tower.",
         "Air traffic controllers had to switch to backup systems."),
        ("w", "Collapse", "To fall down suddenly; or (of a system) to stop working completely.",
         "The network collapsed under the sudden load."),
        ("s", "Resume operations", "To start working again after a stop.",
         "The airport resumed operations late in the evening."),
        ("w", "Gradually", "Slowly, over a period of time, in small steps.",
         "Services were gradually restored across the country."),
        ("w", "Workflow", "The sequence of steps in a piece of work.",
         "The new tool fits neatly into our workflow."),
        ("w", "The basics", "The fundamental knowledge of a subject (always plural).",
         "Learn the basics before you try advanced features."),
        ("w", "Algorithm", "A set of rules or steps a computer follows to solve a problem.",
         "The algorithm decides which posts you see first."),
        ("w", "Manually", "By hand, not automatically.",
         "During the outage, staff checked passengers in manually."),
        ("w", "Hints and tips", "Small pieces of practical advice.",
         "The app gives hints and tips as you go."),
        ("w", "Gamified", "Designed with game elements such as points, levels and rewards to keep people motivated.",
         "The course is gamified, so you earn badges for each lesson."),
        ("w", "Lines of code", "Individual lines of a computer program; often used to measure its size.",
         "The script is only fifty lines of code."),
        ("s", "Write code", "To program a computer. Code is uncountable here: write code, not 'write codes'.",
         "She learned to write code in her spare time."),
    ],
    "scandal-media": [
        ("w", "Spy plot", "A secret plan involving espionage.",
         "The newspaper claimed to have uncovered a spy plot."),
        ("s", "Capture on camera", "To record something in a photo or video.",
         "The meeting was captured on camera by a passer-by."),
        ("s", "Give someone a peck on the cheek", "To give someone a quick, light kiss on the cheek.",
         "She gave him a peck on the cheek and left."),
        ("w", "Intelligence officials", "People who work for a government intelligence service.",
         "Intelligence officials declined to comment on the report."),
        ("w", "Intelligence asset", "A person who secretly supplies information to an intelligence service.",
         "The businessman was accused of being a foreign intelligence asset."),
        ("s", "Pass information back to", "To secretly send information to someone, usually your handlers.",
         "The report says he passed information back to his contacts abroad."),
        ("w", "To brief", "To give someone the information or instructions they need.",
         "The minister was briefed before the press conference."),
        ("w", "To debrief", "To question someone after a task to learn what happened.",
         "The agents were debriefed after the operation."),
        ("w", "Allegations", "Claims that someone did something wrong, not yet proven.",
         "He denies all the allegations against him."),
        ("w", "Unfounded speculation", "Guesses with no factual basis.",
         "The company dismissed the rumours as unfounded speculation."),
        ("w", "Supposedly", "As is generally believed or said, though it may not be true.",
         "The documents were supposedly destroyed years ago."),
        ("w", "Reportedly", "According to reports in the news (not yet confirmed).",
         "The two sides reportedly met in secret last spring."),
        ("s", "Take the matter seriously", "To treat an issue as important and act on it.",
         "The university says it takes the matter very seriously."),
        ("s", "Be committed to doing something", "To have promised and fully intend to do something (committed to + -ing).",
         "We are committed to finding out what happened."),
        ("s", "Get to the facts behind", "To find out what really happened behind a story.",
         "The inquiry aims to get to the facts behind the leak."),
        ("s", "Get to the bottom of it", "To find the real cause or truth of something.",
         "We won't stop until we get to the bottom of it."),
        ("w", "Blacklisted", "Put on a list of banned or untrusted people or organisations.",
         "The supplier was blacklisted after the fraud case."),
        ("w", "Defend", "To stand up for someone or something, usually with words or arguments.",
         "His lawyer defended him in an interview on Sunday."),
        ("w", "Protect", "To keep someone or something safe from physical harm or damage.",
         "Guards were hired to protect the witnesses."),
        ("w", "To smear", "To damage someone's reputation with false or unfair accusations.",
         "He says the story is an attempt to smear him."),
        ("w", "To vilify", "To speak or write about someone in a very negative way, making them seem evil.",
         "She was vilified in the press for months."),
        ("s", "Reject the findings", "To refuse to accept the results of an investigation.",
         "The company rejected the findings of the report."),
        ("w", "Disgraced", "Having lost respect and reputation because of something bad you did.",
         "The disgraced official resigned the next morning."),
        ("w", "Comeback", "A return to a former position, popularity or success.",
         "After years away, the singer is planning a comeback."),
        ("s", "Be held responsible", "To be blamed and made to answer for something.",
         "Managers will be held responsible for any safety failures."),
        ("w", "Frivolous", "Careless and not serious, in a way that is not appropriate (negative).",
         "The judge dismissed the lawsuit as frivolous."),
        ("w", "Cautious", "Careful to avoid risk or danger.",
         "Investors are cautious until the facts are clear."),
        ("w", "Awkward", "Embarrassing or uncomfortable; difficult to deal with.",
         "There was an awkward silence after the question."),
        ("s", "Raise alarms", "To cause worry or concern.",
         "The unusual payments raised alarms at the bank."),
        ("w", "Insight into", "A clear, deep understanding of something.",
         "The emails give a rare insight into how decisions were made."),
        ("s", "Lavish praise on", "To praise someone or something very generously.",
         "Critics lavished praise on the documentary."),
        ("w", "Namesake", "A person or thing with the same name as another.",
         "The journalist is not related to his famous namesake."),
        ("w", "Bogus", "Fake; not genuine.",
         "The documents turned out to be bogus."),
        ("w", "Child's play", "Something very easy to do.",
         "For an experienced hacker, getting in was child's play."),
        ("w", "Trade secrets", "Confidential business information that gives a company an advantage.",
         "An engineer was accused of selling trade secrets to a rival."),
        ("w", "Diversion", "Redirecting goods away from their approved destination (also: a change of route for traffic).",
         "Investigators suspect the diversion of restricted parts through third countries."),
        ("s", "The tip of the iceberg", "A small visible part of a much bigger problem.",
         "These cases are just the tip of the iceberg."),
        ("s", "Hard to imagine", "Difficult to believe or picture.",
         "It's hard to imagine nobody noticed the missing money."),
        ("w", "Stunning", "Extremely surprising or impressive.",
         "The resignation was a stunning turn of events."),
        ("w", "Stunned", "So shocked that you cannot react.",
         "Colleagues were stunned by the news."),
        ("w", "Threaten", "To say you will harm someone or do something bad if they do not do what you want.",
         "He threatened to sue the newspaper."),
        ("s", "Retain a law firm", "To hire lawyers and keep them working on your side.",
         "The company has retained a law firm to handle the case."),
        ("w", "Investigation into", "An official examination of the facts about something (investigation INTO, not 'of' or 'about').",
         "Police have opened an investigation into the leak."),
        ("s", "By his own telling", "According to what he himself says.",
         "By his own telling, he never met the agent alone."),
        ("w", "Ally", "A country or person who is on your side and helps you.",
         "She was his closest ally in the party."),
        ("w", "Allied forces", "The armies of several countries fighting together.",
         "Allied forces landed on the coast at dawn."),
    ],
    "finance-vocab": [
        ("w", "Valued at", "Estimated to be worth a certain amount.",
         "The start-up is now valued at two billion dollars."),
        ("w", "Market capitalization", "The total market value of all of a company's shares (often shortened to market cap).",
         "Its market capitalization doubled in a year."),
        ("w", "Valuation", "An estimate of how much something is worth.",
         "Investors questioned the high valuation."),
        ("s", "To the value of", "Used to state the total amount something is worth (formal).",
         "They signed contracts to the value of 50 million euros."),
        ("s", "Worth of", "Used after an amount to say how much of something there is in total ($4.8 billion worth of chips).",
         "The company ordered 4.8 billion dollars' worth of chips."),
        ("w", "Circular financing", "When companies invest in each other in a loop, so the same money goes round and round.",
         "Analysts warned that circular financing can make growth look bigger than it is."),
        ("w", "Interdependent", "Relying on each other.",
         "The two firms are now so interdependent that one cannot fail alone."),
        ("w", "Domino effect", "A situation where one event causes a chain of similar events.",
         "One bankruptcy could trigger a domino effect across the sector."),
        ("s", "On condition that", "Only if (used to set a condition).",
         "They will invest on condition that the company cuts costs."),
        ("w", "Climb back", "To gradually rise again after falling.",
         "Shares climbed back to their earlier level by Friday."),
        ("w", "Politically motivated", "Done for political reasons rather than for fair or practical ones.",
         "The company says the investigation is politically motivated."),
        ("w", "Subsidiary", "A company that is owned and controlled by another company.",
         "The software is made by a subsidiary in Ireland."),
        ("w", "The broader economy", "The economy as a whole, beyond a single sector or market.",
         "Rising rates are starting to hurt the broader economy."),
        ("w", "The real economy", "The part of the economy that produces actual goods and services, as opposed to financial markets.",
         "The stock market is booming, but the real economy is slowing."),
        ("w", "Underpin", "To form the basis of something; to support it from below.",
         "Strong demand underpins the company's growth."),
        ("w", "Unstoppable trajectory", "A path of development that seems impossible to stop.",
         "The sector seemed to be on an unstoppable trajectory."),
        ("w", "Hurtle towards", "To move very fast in a particular direction, often towards danger.",
         "Some economists fear markets are hurtling towards a crash."),
    ],
    "work-compensation": [
        ("w", "Step down", "To leave an important job or position.",
         "The chief executive will step down at the end of the year."),
        ("w", "Internal promotion", "Filling a position by promoting someone who already works in the organisation.",
         "The new director was an internal promotion."),
        ("w", "Outside appointment", "Filling a position by hiring someone from outside the organisation.",
         "The board preferred an outside appointment to bring fresh ideas."),
        ("w", "Rewarding", "Giving satisfaction or valuable results.",
         "Teaching is hard work but very rewarding."),
        ("w", "Requirement", "Something that is needed or that you must have or do.",
         "Fluent English is a requirement for this role."),
    ],
    "recent-lessons": [
        ("s", "It remains to be seen", "It is not yet known; we will find out later.",
         "It remains to be seen whether the plan will work."),
        ("s", "How it plays out", "How a situation develops over time.",
         "Let's wait and see how it plays out."),
        ("s", "With your hands", "Using your hands (with, not 'by your hands').",
         "He likes making things with his hands."),
        ("s", "Do it yourself", "To make or repair things yourself instead of paying a professional (DIY).",
         "Why hire a painter? Let's do it ourselves."),
        ("s", "The reason for", "Why something happens (reason FOR, not 'of').",
         "What was the reason for the delay?"),
        ("s", "The cause of", "What makes something happen (cause OF, not 'for').",
         "The cause of the fire is still unknown."),
        ("w", "Alma mater", "The university or school someone attended.",
         "She returned to her alma mater to give a lecture."),
        ("w", "Ample", "More than enough.",
         "There is ample parking behind the building."),
        ("w", "Trademark (adjective)", "Typical of a person and easy to recognise.",
         "He arrived with his trademark smile."),
        ("s", "Appeared to be", "Seemed to be (from what people could see).",
         "The office appeared to be empty."),
        ("s", "She remembers seeing them", "remember + -ing = have a memory of doing or seeing something in the past.",
         "She remembers seeing them leave together."),
        ("s", "They might", "It is possible that they will (might = a weaker possibility than may).",
         "They might come later if the meeting finishes early."),
        ("s", "Comment on something", "To express an opinion about something (comment ON).",
         "The company refused to comment on the rumours."),
        ("s", "One of my friends", "one of + plural noun ('one of my friends', not 'one of my friend').",
         "One of my friends works in a lab."),
    ],
}

SKIPPED_SOURCE = [
    ("crossroads", "dup: recent-lessons 'Crossroads'"),
    ("upgrade", "dup: finance-vocab 'Upgrade'"),
    ("lift a ban", "dup: recent-lessons 'Lift (a ban)'"),
    ("lift restrictions", "near-dup: recent-lessons 'Lift (a ban)'"),
    ("to spot", "dup: recent-lessons 'Spot'"),
    ("bring it up", "dup: phrasal-verbs 'To bring up'"),
    ("in demand", "dup: news-current-affairs 'In demand'"),
    ("IPO", "dup: finance-vocab 'IPO'"),
]

existing = {}
for d in data["decks"]:
    for c in d["cards"]:
        existing.setdefault(loose(c["front"]), []).append((d["id"], c["front"]))

for nd in NEW_DECKS:
    assert nd["id"] not in decks, nd["id"]
    data["decks"].append(nd)
    decks[nd["id"]] = nd

added = {"w": 0, "s": 0}
per_deck = {}
skipped = []
seen_new = set()
for deck_id, cards in NEW.items():
    deck = decks[deck_id]
    nums = [int(m.group(1)) for c in deck["cards"] if (m := re.fullmatch(r"c(\d+)", c["id"]))]
    next_n = max(nums, default=0) + 1
    for typ, front, back, example in cards:
        key = loose(front)
        if key in existing:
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
cyr_hits = [(d["id"], c["id"], f) for d in data["decks"] for c in d["cards"]
            for f in ("front", "back", "example") if CYR.search(c.get(f) or "")]
cyr_hits += [(d["id"], f) for d in data["decks"] for f in ("title", "description") if CYR.search(d.get(f) or "")]

with open(PATH, "w", encoding="utf-8", newline="\n") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
    f.write("\n")

print("Skipped at write time:", skipped)
print("Skipped from source:", len(SKIPPED_SOURCE))
print("Added by type:", added, "total:", sum(added.values()))
for k, v in per_deck.items():
    print(f"  {k}: +{v} -> {len(decks[k]['cards'])}")
print(f"Decks: {len(data['decks'])}. Total cards: {sum(len(d['cards']) for d in data['decks'])}")
print("Cyrillic hits:", len(cyr_hits), cyr_hits)
