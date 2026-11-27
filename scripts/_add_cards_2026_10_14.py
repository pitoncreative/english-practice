# -*- coding: utf-8 -*-
"""One-off: add cards from lessons 2026-10 (politics & free speech, access control, food & agriculture,
career, motorsport, housing, grammar). Hard dedup by normalized front across all decks.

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
        "id": "politics-law",
        "title": "Politics & Free Speech",
        "description": "Politics, media, free speech, the public sector and law enforcement.",
        "cards": [],
    },
    {
        "id": "food-agriculture",
        "title": "Food & Agriculture",
        "description": "Vertical farming, food security, food safety, storage and supply.",
        "cards": [],
    },
    {
        "id": "motorsport-racing",
        "title": "Motorsport & Racing",
        "description": "Formula 1 and racing: tracks, overtaking, crashes, rookies and race commentary.",
        "cards": [],
    },
]

NEW = {
    "politics-law": [
        ("w", "Politics", "Activities connected with governing a country and competing for power; also a person's political views.",
         "I try not to talk about politics at family dinners."),
        ("w", "Democratic", "(1) Based on democracy — power held by the people through elections. (2) Democratic = connected with the US Democratic Party.",
         "Free elections are the basis of any democratic system."),
        ("w", "Republican", "(1) Supporting a republic rather than a monarchy. (2) Republican = a member or supporter of the US Republican Party.",
         "The Republican candidate won the state by a narrow margin."),
        ("w", "The media", "Newspapers, TV, radio and online news as a group (usually takes a plural or singular verb).",
         "The media were quick to blame the government."),
        ("w", "The First Amendment", "The part of the US Constitution that protects freedom of speech, religion, the press and assembly (often written 1st Amendment).",
         "The newspaper argued that the ban violated the First Amendment."),
        ("w", "Freedom of speech", "The right to express your opinions publicly without being punished by the state.",
         "Freedom of speech doesn't mean freedom from criticism."),
        ("w", "Bias / biased", "Bias (n.) = an unfair preference for or against someone; biased (adj.) = showing such a preference. Bias against / towards.",
         "The report was biased against small companies. / There's a clear bias in the coverage."),
        ("w", "Unbiased", "Fair; not influenced by personal opinions or preferences (≈ impartial).",
         "We need an unbiased view before we decide."),
        ("g", "In my capacity as", "in my/his/her capacity as + role = acting in an official role (not as a private person).",
         "In my capacity as chair of the committee, I have to stay neutral."),
        ("w", "Strike down", "(of a court) To officially cancel a law or decision because it is illegal or unconstitutional.",
         "The Supreme Court struck down the law as unconstitutional."),
        ("w", "Pathetic", "(1) So weak or bad that it makes you angry or contemptuous. (2) Making you feel pity.",
         "The government's response to the crisis was pathetic."),
        ("w", "Common denominator", "A feature or opinion shared by all members of a group (from maths: a number all denominators divide into).",
         "Fear of rising prices was the common denominator among voters."),
        ("w", "Appeal to", "(1) To be attractive or interesting to someone. (2) To make a serious request to someone. (3) To ask a higher court to change a decision.",
         "The policy appeals to young voters. / The police appealed to witnesses to come forward."),
        ("w", "Witness", "A person who sees an event happen, or who gives evidence in court; to see something happen.",
         "Two witnesses saw the car drive away. / We are witnessing a historic change."),
        ("w", "Infamous", "Famous for something bad (not the opposite of 'famous').",
         "The senator became infamous for his offensive remarks."),
        ("w", "Taxpayer", "A person who pays tax; often used to mean 'the public paying for government spending' (also tax-payer).",
         "The project cost taxpayers millions of dollars."),
        ("s", "In the public sector", "Working for or owned by the state (government, schools, hospitals), not private companies.",
         "Salaries in the public sector are lower, but jobs are more secure."),
        ("w", "Designated", "Officially chosen or set aside for a particular purpose or person.",
         "Smoking is allowed only in designated areas. / She's the designated spokesperson."),
        ("w", "Enforce", "To make sure that a law or rule is obeyed.",
         "The new rules will be hard to enforce."),
        ("w", "Law enforcement", "The police and other agencies whose job is to make people obey the law (law-enforcement officers).",
         "Law enforcement agencies are investigating the leak."),
        ("w", "Pose a challenge", "To create a difficulty that must be dealt with (also: pose a threat / a risk).",
         "Fake news poses a serious challenge to democracy."),
    ],
    "cybersecurity-crime": [
        ("w", "Hard pass", "(1) A permanent security pass giving regular access to a building (e.g. parliament, press). (2) Informal: a firm 'no thanks'.",
         "Journalists with a hard pass can enter without being escorted. / Free overtime? Hard pass."),
        ("w", "Badge", "A card or plastic tag with your name/photo that shows you may enter a building.",
         "Please wear your badge at all times inside the office."),
        ("w", "Security (at the entrance)", "The department or desk that checks people entering a building, e.g. 'go through security'.",
         "I was stopped at security because my badge didn't work."),
        ("w", "Conveyor belt", "A moving belt that carries objects, e.g. bags through an X-ray scanner.",
         "Put your bag and laptop on the conveyor belt."),
        ("s", "Tap your card on the card reader", "To touch an access card briefly against an electronic reader to open a door or gate.",
         "Tap your card on the card reader and wait for the green light."),
        ("s", "Type in a four-digit PIN", "To enter a 4-number personal code on a keypad.",
         "After tapping the card, you have to type in a four-digit PIN."),
        ("s", "The light turned red", "turn + colour = change colour (here: access refused).",
         "I tapped my badge, but the light turned red."),
        ("s", "The reader didn't accept my card", "The machine refused/didn't recognise the card.",
         "The reader didn't accept my card, so I had to call security."),
        ("w", "Hand over", "To give something to someone, often because you are asked or ordered to.",
         "The guard asked me to hand over my pass."),
        ("g", "As to why", "as to + wh-word = about/concerning (formal): 'an explanation as to why...'.",
         "They didn't provide any explanation as to why my access was blocked."),
        ("s", "Can I have it back?", "Polite request to get something returned to you (have + object + back).",
         "That's my badge — can I have it back, please?"),
        ("g", "They would be keeping it", "would be + -ing (future-in-the-past continuous) in reported speech: what was going to happen, as told earlier.",
         "The guard told me they would be keeping it until HR confirmed my status."),
        ("s", "No further information", "Nothing more was given or is available (informal: no further info).",
         "My pass was cancelled — no further information was provided."),
        ("w", "Clear case (of)", "A situation where it is obvious what happened or what is right.",
         "It was a clear case of mistaken identity."),
        ("w", "Lanyard", "A cord or strap worn around the neck to hold a badge or keys.",
         "Visitors get a red lanyard, employees a blue one."),
        ("w", "Collect", "To go and get something or someone from a place (≈ pick up).",
         "You can collect your new pass from reception tomorrow."),
        ("w", "The grounds", "The land and gardens around a large building (campus, embassy, hospital).",
         "Photography is not allowed anywhere on the grounds."),
        ("w", "Checkpoint", "A place where people or vehicles are stopped and checked by guards (also: check point).",
         "There's a second checkpoint at the car park entrance."),
        ("s", "Walk past the building", "To walk by the building without going in.",
         "I walk past the building every day on my way to work."),
        ("g", "He watched me walk in", "watch/see/hear + object + bare infinitive = the whole action was seen (watch me walking = part of it, in progress).",
         "The guard watched me walk in but didn't say a word."),
        ("w", "Security guard", "A person employed to protect a building and check who enters.",
         "The security guard asked to see my ID."),
        ("w", "Companion", "A person (or animal) who spends time or travels with you; (work) a person accompanying a visitor.",
         "Visitors must be accompanied by a companion from the company at all times."),
        ("w", "Service dog", "A dog trained to help a person with a disability (e.g. a guide dog); allowed where pets are not.",
         "Pets aren't allowed inside, but service dogs are."),
    ],
    "food-agriculture": [
        ("w", "Leafy greens", "Vegetables with edible leaves: lettuce, spinach, kale, etc.",
         "Vertical farms mostly grow leafy greens and herbs."),
        ("w", "Scarce", "Not easily available; in short supply.",
         "Fresh vegetables are scarce in the north during winter."),
        ("w", "Lettuce", "A green leafy vegetable used in salads (uncountable; a head of lettuce).",
         "One container farm produces tonnes of lettuce a year."),
        ("w", "Food security", "A situation in which everyone has reliable access to enough affordable, nutritious food.",
         "Local farming improves the region's food security."),
        ("w", "Sustainability", "Using resources in a way that can continue long-term without harming the environment.",
         "Sustainability is a key selling point for indoor farms."),
        ("w", "Operational", "(1) Working and ready to use. (2) Connected with how a business runs day to day.",
         "The new farm will be fully operational by spring. / We face operational challenges."),
        ("w", "Tailor-made", "Made specially for a particular person or purpose.",
         "They offer tailor-made growing systems for each client."),
        ("w", "Attention to detail", "Care in noticing and dealing with small things accurately.",
         "Growing plants without soil requires great attention to detail."),
        ("w", "Compromise on", "To accept lower standards in something (compromise on quality/safety).",
         "We never compromise on food safety."),
        ("s", "From my perspective", "In my opinion; from my point of view.",
         "From my perspective, the biggest risk is energy costs."),
        ("w", "Nutrients", "Substances in food or soil that living things need to grow and stay healthy.",
         "The plants get all their nutrients from the water."),
        ("w", "Sealed", "Closed tightly so that nothing can get in or out.",
         "Keep the product in a sealed container."),
        ("w", "Food poisoning", "Illness caused by eating food contaminated with bacteria or toxins.",
         "Half the guests got food poisoning from the seafood."),
        ("w", "Leak", "To let liquid or gas escape through a hole or crack; such a hole or escape.",
         "The packaging was damaged and the juice leaked."),
        ("s", "Better stocked", "Having a larger or better supply of goods (well stocked → better stocked).",
         "The supermarket in town is much better stocked than the village shop."),
        ("w", "Dairy products", "Food made from milk: cheese, yoghurt, butter, cream.",
         "Dairy products must be kept refrigerated."),
        ("s", "Ensure efficiency", "To make sure that work is done with minimum waste of time and resources.",
         "Automation helps ensure efficiency in the warehouse."),
        ("w", "High-tech solutions", "Solutions based on advanced technology.",
         "The farm uses high-tech solutions like LED lighting and sensors."),
        ("w", "Perishable", "(of food) Likely to go bad quickly; perishables = such goods.",
         "Perishable goods are shipped in refrigerated trucks."),
    ],
    "work-compensation": [
        ("w", "Career path", "The sequence of jobs and roles that make up your professional development.",
         "Consulting wasn't part of my original career path."),
        ("s", "My major was ...", "(AmE) Your major = the main subject you studied at university (BrE: I studied/read ...).",
         "My major was economics, with a minor in statistics."),
        ("w", "Work practice", "(1) A period of practical work experience as part of studies. (2) The way work is usually done in a company.",
         "I did my work practice at a logistics company."),
        ("w", "Internship", "A temporary job, often for students, to gain work experience.",
         "She got a six-month internship at a bank."),
        ("w", "Job offer", "A formal proposal of a job by an employer (receive/accept/turn down an offer).",
         "I got two job offers in the same week."),
        ("w", "Main responsibility", "The most important duty in your job.",
         "My main responsibility is managing supplier contracts."),
        ("w", "Alumni", "Former students of a school or university (singular: alumnus / alumna).",
         "The university has a strong alumni network."),
        ("w", "Consulting role", "A job in which you give expert advice to a company.",
         "After ten years in operations, he moved into a consulting role."),
        ("s", "Take it to compliance", "To report or refer an issue to the compliance department (the team that checks rules are followed).",
         "If the supplier offers you a gift, take it to compliance."),
        ("w", "Key players", "The most important companies or people in a market or situation.",
         "There are three key players in the Russian beauty market."),
        ("w", "Put on hold", "To delay or stop something for a while.",
         "The project was put on hold until the budget is approved."),
        ("s", "We had a really lovely time", "We enjoyed ourselves very much (typical BrE 'lovely').",
         "Thanks for the team dinner — we had a really lovely time."),
    ],
    "motorsport-racing": [
        ("w", "Stage", "(1) A section of a race, especially in rallies or cycling. (2) A phase of a process.",
         "He won the final stage of the rally."),
        ("s", "Hold (one's) position", "To stay in the same place in a race without being overtaken.",
         "He held his position for twenty laps despite worn tyres."),
        ("w", "Track", "A specially built road or path for racing (race track).",
         "The track was wet after the morning rain."),
        ("w", "Circuit", "A racing track that forms a closed loop; also a series of events (the F1 circuit).",
         "Monaco is the slowest circuit on the calendar."),
        ("g", "What would he have thought?", "would have + past participle: imagining someone's reaction in an unreal past.",
         "What would Senna have thought of today's cars?"),
        ("s", "Few countries can match", "Almost no other country is as good (few = not many; match = be equal to).",
         "Few countries can match Italy's passion for motor racing."),
        ("s", "Little room for error", "Almost no possibility to make a mistake safely.",
         "Monaco's walls leave little room for error."),
        ("s", "Two years on", "Two years later (used after a time expression).",
         "Two years on, he is fighting for the championship."),
        ("w", "Crash out", "To leave a race because you have crashed.",
         "He crashed out on the first lap."),
        ("w", "Unforgiving", "(of a place or situation) Punishing every mistake harshly.",
         "Street circuits are unforgiving — one mistake and you're in the wall."),
        ("w", "A different ball game", "A completely different situation (idiom).",
         "Racing in the rain is a different ball game."),
        ("w", "Overtake", "To pass another vehicle moving in the same direction.",
         "It's almost impossible to overtake in Monaco."),
        ("w", "Become commonplace", "To become ordinary and usual; to happen very often.",
         "Night races have become commonplace in Formula 1."),
        ("s", "Finish for the day", "To stop working or competing until the next day.",
         "After the red flag, the drivers finished for the day."),
        ("w", "Refreshing", "Pleasantly new and different; making you feel more energetic.",
         "It's refreshing to see a new team on the podium."),
        ("w", "Collide", "To hit something or someone while moving (collide with).",
         "The two cars collided at the first corner."),
        ("s", "Made it to the line", "Managed to reach the finish line (make it = succeed in reaching).",
         "With a damaged wing, he still made it to the line in fifth."),
        ("w", "Rookie", "A person in their first year of a sport or job.",
         "The rookie surprised everyone by finishing on the podium."),
        ("w", "Overwhelming", "Very great or strong; too much to deal with easily.",
         "The support from the fans was overwhelming."),
        ("w", "Split-second decisions", "Decisions made extremely quickly, in a fraction of a second.",
         "Racing at 300 km/h requires split-second decisions."),
        ("w", "Superior", "Better than someone or something else (superior TO, not 'than').",
         "Their car is clearly superior to ours on the straights."),
        ("w", "Inferior", "Worse or of lower quality than someone or something else (inferior TO).",
         "The team felt their engine was inferior to the competition."),
        ("w", "Inferiority complex", "A feeling that you are less important or less good than other people.",
         "Being the 'small team' gave them an inferiority complex."),
        ("w", "Perception", "The way you notice or understand something; what people believe about something.",
         "Public perception of the sport has changed with Netflix."),
    ],
    "real-estate-renovation": [
        ("s", "On workdays", "On days when you work (Monday–Friday for most people) (≈ on weekdays).",
         "On workdays the area is quiet; at weekends it's full of tourists."),
        ("w", "Tenant", "A person who pays rent to live in or use a property.",
         "The previous tenant left the flat in perfect condition."),
        ("g", "So as not to + verb", "so as not to = in order not to (negative purpose).",
         "We moved in on the 1st so as not to pay two rents at once."),
        ("g", "Arrive in / arrive at", "arrive IN + city/country; arrive AT + building/place (never 'arrive to').",
         "We arrived in Valencia on Friday and arrived at the flat at 8 pm."),
        ("w", "Casually", "In a relaxed, informal way; without much thought.",
         "The landlord casually mentioned that the rent would go up."),
        ("w", "Vintage", "Old but high-quality and fashionable (furniture, clothes, cars).",
         "The flat is furnished with vintage pieces from the 60s."),
        ("s", "Filled with personal things", "Full of the owner's own belongings.",
         "The apartment was still filled with personal things from the owner."),
        ("s", "Out of interest", "Just because I'm curious (used before asking a question).",
         "Out of interest, how much did you pay for it?"),
        ("w", "Soulful", "Full of feeling and character; with a warm atmosphere.",
         "Old houses feel much more soulful than new builds."),
        ("w", "Renew", "To extend the period of a contract, licence or document.",
         "We decided to renew the lease for another year."),
        ("g", "It's kind of her (to ...)", "It's kind/nice/good of + person + to-infinitive = praising someone's action.",
         "It was kind of her to let us move in early."),
        ("s", "Hard to judge", "Difficult to form an opinion or estimate.",
         "It's hard to judge the size of the room from photos."),
        ("s", "The story behind it", "The background or reason for something.",
         "The house has an interesting story behind it."),
        ("w", "Origin", "The place or point where something begins or comes from.",
         "The building is of Moorish origin."),
        ("w", "Buzzer", "An electric bell at an entrance, pressed to call someone (BrE also: intercom).",
         "Press the buzzer for flat 4 and I'll let you in."),
        ("g", "By one month", "by + amount = the size of a difference or change.",
         "The landlord extended the deadline by one month. / Prices rose by 5%."),
        ("w", "Bank transfer", "Sending money directly from one bank account to another.",
         "The deposit must be paid by bank transfer."),
        ("w", "Coverage", "(1) The protection an insurance policy gives. (2) Mobile signal in an area. (3) News reporting.",
         "Check whether the insurance coverage includes water damage."),
        ("w", "Audible", "Loud enough to be heard.",
         "The traffic is barely audible with the windows closed."),
    ],
    "recent-lessons": [
        ("g", "Demand that + bare infinitive", "demand/insist/require that + subject + base form (subjunctive): 'that I come', not 'that I came / comes'.",
         "My former boss demanded that I come back to the office. / They demand that he resign."),
        ("w", "Panel discussion", "A public discussion where a group of experts talk about a topic in front of an audience.",
         "I was invited to join a panel discussion on supply chains."),
        ("s", "Solve math problems", "To find answers to mathematical tasks (AmE math; BrE maths).",
         "My son enjoys solving math problems more than reading."),
        ("w", "Advanced math", "Higher-level mathematics (calculus, statistics, etc.).",
         "The course requires advanced math."),
        ("w", "Intersection", "A place where two or more roads cross (BrE also: junction, crossroads).",
         "Turn left at the next intersection."),
    ],
}

SKIPPED_SOURCE = [
    # (source item, reason)
    ("utility bills", "dup: everyday-travel-vocab 'Utility bills'"),
    ("driverless", "dup: autonomous-vehicles 'Driverless'"),
    ("taken over", "dup: phrasal-verbs 'To take over'"),
    ("the other bank", "dup: real-estate-renovation 'On the other bank'"),
    ("examine", "dup: recent-lessons 'Examined'"),
    ("was stuck", "dup: everyday-travel-vocab 'Stick / Stuck'"),
    ("follow up on", "dup: phrasal-verbs 'To follow up with someone'"),
    ("provided us with", "dup: recent-lessons 'Provide them with everything they request'"),
    ("put at risk", "dup: recent-lessons 'At risk'"),
    ("remind of", "dup: everyday-travel-vocab 'Remind me'"),
    ("bias/biased (2nd)", "internal: merged into 'Bias / biased'"),
    ("companion (career)", "internal: kept in cybersecurity-crime"),
    ("superior/inferior (phrases)", "internal: kept in motorsport-racing"),
    ("demand that I come back (career + grammar)", "internal: merged into 'Demand that + bare infinitive'"),
    ("in my capacity as (grammar)", "internal: kept in politics-law"),
    ("change jobs", "too basic"),
    ("we walked home", "too basic"),
    ("chose", "too basic"),
    ("there was a problem", "too basic"),
    ("training", "too basic"),
    ("offer", "too basic as a bare word → added as 'Job offer'"),
    ("building", "fragment without context"),
    ("join properly", "fragment without context"),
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
