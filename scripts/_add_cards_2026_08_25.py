# -*- coding: utf-8 -*-
"""One-off: add cards from lessons 2026-08-25 (such/enough/I'd rather, renting, real estate, character)."""
import json, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

PATH = "data/flashcards.json"
data = json.load(open(PATH, encoding="utf-8"))
decks = {d["id"]: d for d in data["decks"]}

for d in data["decks"]:
    if d["id"] == "slang-informal":
        for c in d["cards"]:
            if c["id"] == "c11":
                print("existing bargain card:", json.dumps(c, ensure_ascii=False))

NEW_DECK = {
    "id": "renting-housing",
    "title": "Renting & Housing",
    "description": "Vocabulary for renting a flat: viewings, deposits, amenities, and living arrangements.",
    "cards": [],
}

NEW = {
    "recent-lessons": [
        ("I'd rather go", "I'd rather + bare infinitive (no 'to'). Expresses preference.",
         "I'd rather go by train. / I'd rather buy a flat than rent one."),
        ("I'd prefer to go", "I'd prefer + to-infinitive (compare: I'd rather + bare infinitive).",
         "I'd prefer to go out tonight, if you don't mind."),
        ("Such a nice person", "such + a + adjective + singular countable noun.",
         "He's such a nice person."),
        ("Such good weather", "such + adjective + uncountable noun — no article.",
         "We had such good weather on holiday."),
        ("Such nice people", "such + adjective + plural noun — no article.",
         "They're such nice people."),
        ("So nice", "so + adjective (no noun after it); compare: such + adjective + noun.",
         "Your friends are so nice."),
        ("So long / very long / too long", "so = strong emphasis; very = neutral; too = more than is acceptable.",
         "The film was so long. In fact, it was too long to watch in one evening."),
        ("Such a long film", "such + a + adjective + noun (compare: so long — adjective only).",
         "It was such a long film that we left halfway through."),
        ("Long enough", "adjective + enough — 'enough' comes AFTER adjectives and adverbs.",
         "The cable isn't long enough to reach the socket."),
        ("Enough money / enough room", "enough + noun — 'enough' comes BEFORE nouns.",
         "We don't have enough money, and there isn't enough room anyway."),
        ("Than her", "After 'than', object pronouns (me, him, her) are normal in spoken English.",
         "My sister is two years older than her."),
        ("Was woken up", "Passive of 'wake somebody up' — someone or something woke you.",
         "I was woken up by the neighbours at 3 a.m."),
        ("Kept waking me up", "keep + -ing = to do something again and again.",
         "The mosquitoes kept waking me up all night."),
        ("Explain to me", "explain + something + TO + person — never 'explain me something'.",
         "Can you explain this rule to me?"),
        ("Impose", "To force something official (a rule, a ban, a tax) on people.",
         "The government imposed a ban on night flights."),
        ("Lift (a ban)", "To officially end a ban or restriction.",
         "The ban on short-term rentals was finally lifted."),
        ("Keep it to yourself", "To not tell anyone; to keep information secret.",
         "I'll tell you the news, but keep it to yourself."),
        ("Give way", "To let other road users go first; to yield.",
         "You must give way to traffic coming from the right."),
        ("Crossroads", "A place where two roads cross each other.",
         "Turn left at the next crossroads."),
    ],
    "renting-housing": [
        ("Burden", "Something heavy or difficult that you are responsible for.",
         "The rent became a real burden for the family."),
        ("Take turns", "To do something one after another, alternating.",
         "We take turns cleaning the kitchen."),
        ("Workload", "The amount of work that has to be done.",
         "With three flatmates, the household workload is easy to share."),
        ("Viewing", "A visit to see a house or flat that you might rent or buy.",
         "We booked a viewing for Saturday morning."),
        ("Meet requirements", "To satisfy the conditions that are asked for.",
         "The flat meets all our requirements except the price."),
        ("It looks...", "it looks + adjective — an impression based on what you see.",
         "It looks perfect in the photos, but let's book a viewing first."),
        ("Near the seafront", "Close to the part of town directly next to the sea.",
         "The apartment is near the seafront, ten minutes' walk from the beach."),
        ("Cooler", "A little colder, often in a pleasant way (comparative of cool).",
         "Flats near the sea stay cooler in summer."),
        ("Amenities", "Useful features of a building or area: pool, gym, parking, shops.",
         "The building has great amenities: a gym and an underground garage."),
        ("Needs maintenance", "Requires regular repair work to stay in good condition.",
         "The house is charming but clearly needs maintenance."),
        ("Deposit", "Money paid in advance as security, returned if nothing is damaged.",
         "The landlord asks for a two-month deposit."),
        ("Rent", "Money paid regularly to live in someone's property; also the verb.",
         "The rent is 1,200 euros a month, bills included."),
        ("Stay at home", "To remain in your house instead of going out.",
         "It's raining — I'd rather stay at home tonight."),
        ("Promenade", "A wide path along the seafront where people walk.",
         "Every evening we walked along the promenade."),
        ("Neighbourhood", "The area of a town where people live; the people who live there.",
         "It's a quiet neighbourhood with good schools."),
        ("Negotiable", "Able to be discussed and changed, especially a price.",
         "The rent is negotiable if you sign a long-term contract."),
        ("If it is possible", "A polite phrase for making a request.",
         "If it is possible, we'd like to move in next week."),
        ("Granny flat", "A small separate flat attached to a house, e.g. for an elderly relative.",
         "The house has a granny flat above the garage."),
        ("Search", "The act of looking for something; to look for something.",
         "Our search for a two-bedroom flat took three months."),
        ("Have a look at", "To examine or check something, usually quickly.",
         "Could we have a look at the kitchen again?"),
        ("Too late", "After the right or expected time; no longer possible.",
         "We called about the flat, but it was too late — someone had taken it."),
        ("Get a discount", "To receive a reduced price.",
         "You can get a discount if you pay six months in advance."),
    ],
    "real-estate-renovation": [
        ("Real estate market", "The buying and selling of land and buildings in an area.",
         "The real estate market in the city has finally cooled down."),
        ("Real estate agent", "A person whose job is to sell or rent properties (BrE: estate agent).",
         "Our real estate agent showed us five houses in one day."),
        ("Boom", "A period of sudden rapid growth, e.g. in the economy or in prices.",
         "The city went through a property boom in the noughties."),
        ("Tech giants", "The biggest technology companies, such as Google, Apple or Amazon.",
         "When the tech giants moved in, housing prices exploded."),
        ("Set up shop", "To start a business or begin operating in a place.",
         "Several startups set up shop in the old warehouse district."),
        ("Take out (a mortgage)", "To arrange to get something official from a bank, e.g. a loan.",
         "They took out a mortgage to buy their first home."),
        ("Overbid", "To offer more money than other buyers in order to win.",
         "Buyers kept overbidding each other on every decent house."),
        ("Newly-minted", "Very recently created, or having just become something.",
         "Newly-minted millionaires from the IPO bought up the whole street."),
        ("Desirable destination", "A place that many people want to move to or live in.",
         "The area became a desirable destination for young families."),
        ("Glamour", "An attractive, exciting quality connected with wealth and style.",
         "The district lost its old glamour after the crisis."),
        ("Urban decline", "The process of a city area becoming poorer and run-down.",
         "Empty shops and graffiti are classic signs of urban decline."),
        ("Petty crime", "Minor crimes such as shoplifting or vandalism.",
         "Petty crime rose sharply in the once-fashionable district."),
        ("Unlivable", "Not good or safe enough to live in.",
         "Without urgent repairs the building will become unlivable."),
        ("Property", "A building or land that someone owns; real estate in general.",
         "Property in the city centre doubled in price in five years."),
        ("Stock options", "The right a company gives employees to buy its shares at a fixed price.",
         "His stock options were suddenly worth a fortune after the IPO."),
        ("Equities", "Shares in companies; stocks as a type of investment.",
         "She moved her savings from equities into property."),
        ("Noughties", "The decade from 2000 to 2009.",
         "House prices exploded in the noughties."),
        ("Nought", "Zero (British English).",
         "Interest rates were close to nought back then."),
        (".com explosion", "The rapid growth of internet companies in the late 1990s (the dot-com boom).",
         "The .com explosion created thousands of tech millionaires overnight."),
        ("Well-heeled", "Rich; having plenty of money.",
         "Well-heeled buyers pushed prices out of reach for locals."),
        ("Down payment", "The first large payment when buying something expensive, e.g. a house.",
         "They saved for years for a down payment on a flat."),
        ("Rate", "The level of a payment or charge, e.g. an interest or mortgage rate.",
         "Mortgage rates have gone up twice this year."),
        ("Funds available", "The money that you actually have ready to spend.",
         "The bank checked whether we had funds available for the down payment."),
        ("Drive up the costs", "To make prices or costs rise.",
         "Demand from tech workers drove up the costs of housing."),
    ],
    "character-description": [
        ("Persistent", "Continuing to try and refusing to give up, even when it is difficult.",
         "Be persistent — call the agent every week until they answer."),
        ("A pain", "An annoying person or thing (informal).",
         "Filling in all these rental forms is such a pain."),
        ("Jerk", "A rude, annoying person (informal, insulting).",
         "Our old landlord was a real jerk about repairs."),
        ("Opinionated", "Having very strong opinions and expressing them too confidently.",
         "He's so opinionated that nobody argues with him anymore."),
        ("Stubborn", "Refusing to change your mind, plans or behaviour.",
         "She's too stubborn to admit she was wrong."),
        ("Extravagant", "Spending too much money; more expensive or showy than necessary.",
         "Buying a penthouse was a bit extravagant for a first flat."),
    ],
}

data["decks"].append(NEW_DECK)
decks["renting-housing"] = NEW_DECK

total = 0
for deck_id, cards in NEW.items():
    deck = decks[deck_id]
    next_n = max((int(c["id"][1:]) for c in deck["cards"]), default=0) + 1
    for front, back, example in cards:
        deck["cards"].append({"id": f"c{next_n}", "front": front, "back": back, "example": example})
        print(f"{deck_id}: c{next_n} '{front}'")
        next_n += 1
        total += 1

with open(PATH, "w", encoding="utf-8", newline="\n") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
    f.write("\n")

print(f"\nAdded {total} cards. Decks: {len(data['decks'])}. New total: {sum(len(d['cards']) for d in data['decks'])}")
