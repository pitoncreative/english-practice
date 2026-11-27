# -*- coding: utf-8 -*-
"""One-off: add new cards from lesson 2026-08-23 (conversation & driverless cars)."""
import json, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

PATH = "data/flashcards.json"
data = json.load(open(PATH, encoding="utf-8"))
decks = {d["id"]: d for d in data["decks"]}

NEW = {
    "recent-lessons": [
        ("Thingy", "An informal word for an object whose name you have forgotten or don't know.",
         "Can you pass me that thingy next to the keyboard?"),
        ("Replacement", "A person or thing that takes the place of another.",
         "We're still looking for a replacement for our office manager."),
        ("Easily", "Without difficulty or effort.",
         "You can easily get there by metro in twenty minutes."),
        ("I've had it for...", "Present perfect for possession: says how long you have owned something.",
         "I've had it for five years and it still works perfectly."),
        ("Listen to", "To pay attention to sounds or speech; always used with 'to'.",
         "I listen to podcasts on my way to work."),
        ("Delve into", "To explore or examine something deeply and in detail.",
         "Let's delve into the details of this contract."),
        ("Format", "The way something is arranged or organized (a lesson, document, event).",
         "I really like the format of these online lessons."),
        ("Raise your hand", "To lift your hand to ask a question or to volunteer.",
         "Raise your hand if you don't understand something."),
        ("Get off the topic", "To start talking about something unrelated to the main subject.",
         "We only have ten minutes left, so let's not get off the topic."),
        ("In-depth", "Detailed and thorough.",
         "The report gives an in-depth analysis of the market."),
        ("Advanced", "At a high level; more developed or difficult.",
         "She's moved up to the advanced English group."),
        ("Disgraceful", "Shameful and completely unacceptable.",
         "The state of the road outside our office is disgraceful."),
        ("Put yourself down", "To criticize yourself and make yourself seem less capable than you are.",
         "Don't put yourself down — your English is much better than you think."),
        ("Boast / brag", "To talk too proudly about what you have or what you have done.",
         "He keeps bragging about his new car."),
        ("Got chatting", "Started a casual conversation with someone, often by chance.",
         "We got chatting at the bus stop and ended up having coffee together."),
        ("Add to", "To increase something or make a feeling or situation stronger.",
         "The bad weather only added to our problems."),
        ("Hands-on", "Practical; involving doing something yourself rather than just studying theory.",
         "The course gives you hands-on experience with real projects."),
        ("Fill in / fill out", "To complete a form with information (fill in — British, fill out — American).",
         "Please fill out this form and sign at the bottom."),
        ("Join", "To become a member of a group, or to come and do something together with someone.",
         "Why don't you join us for dinner tonight?"),
        ("Struggle", "To try hard to do something difficult; to have serious problems doing it.",
         "I still struggle with English articles."),
        ("Recognise", "To know someone or something because you have seen them before; to accept something as true.",
         "I didn't recognise him with his new beard."),
        ("TU", "Short for Technical University (e.g. TU Delft in the Netherlands).",
         "She's studying robotics at TU Delft."),
        ("Existential threat", "A danger that threatens the very existence of something.",
         "Some experts call uncontrolled AI an existential threat to humanity."),
        ("Suggest that he pay", "Subjunctive: suggest + that + person + base verb (no -s, no 'to').",
         "I suggest that he pay for the damage himself."),
        ("Suggested I help", "After 'suggest' use the base form of the verb, never 'to' + infinitive.",
         "She suggested I help them with the move."),
    ],
    "autonomous-vehicles": [
        ("Driverless", "Operating without a human driver.",
         "Driverless taxis are already carrying passengers in several cities."),
        ("None of us is driving", "Nobody in the group is controlling the car ('none of us' takes a singular verb in formal English).",
         "It suddenly hit me: none of us is driving this car."),
        ("Steering wheel", "The wheel the driver turns to control the direction of a car.",
         "The car changed lanes with no hands on the steering wheel."),
        ("Jittery", "Nervous and shaky; making small sudden movements.",
         "The ride felt a bit jittery at first, but soon smoothed out."),
        ("Surveillance", "Close observation of people, especially by cameras or authorities.",
         "The cameras inside the robotaxi raised concerns about surveillance."),
        ("Pick up speed", "To gradually go faster.",
         "The car picked up speed as it merged onto the highway."),
        ("Cruise", "To travel at a steady, comfortable speed.",
         "We cruised down the freeway at a steady 60 mph."),
        ("Under the speed limit", "Slower than the maximum speed allowed.",
         "The robotaxi always stays slightly under the speed limit."),
        ("Over the speed limit", "Faster than the maximum speed allowed.",
         "He was caught driving 20 km/h over the speed limit."),
        ("Hazard lights / hazards on", "The flashing warning lights used when a car is stopped or in trouble.",
         "The car pulled over and put its hazards on."),
        ("Debris", "Pieces of broken material scattered around, for example on the road.",
         "Debris came into view, and the car smoothly changed lanes to avoid it."),
        ("Shoulder (of the road)", "The strip at the edge of a road where cars can stop in an emergency.",
         "The car pulled onto the shoulder and turned on its hazard lights."),
        ("Pass (another car)", "To overtake; to go past a slower vehicle.",
         "The truck was slow, so we passed it on the left."),
        ("Change lanes", "To move from one traffic lane to another.",
         "Always check your mirrors before you change lanes."),
        ("Eliminate", "To remove or get rid of something completely.",
         "Self-driving cars could eliminate most accidents caused by human error."),
        ("Mandatory", "Required by law or by the rules; compulsory.",
         "Seat belts are mandatory in every car."),
        ("Get distracted", "To lose concentration because your attention goes elsewhere.",
         "Human drivers get distracted by their phones; computers don't."),
        ("Get confused", "To become unable to understand what is happening.",
         "The system got confused by the roadworks and simply stopped."),
        ("Go further", "To move a greater distance; to develop beyond the current point.",
         "This technology will go further than anyone expected."),
        ("Go faster", "To increase speed; to develop more quickly.",
         "Every year these systems go faster and get cheaper."),
        ("Inevitable", "Certain to happen; impossible to avoid.",
         "Many believe driverless transport is inevitable."),
        ("Operate", "To work or function; to run a service or a machine.",
         "The company operates hundreds of robotaxis in Phoenix."),
        ("Roll out", "To launch or introduce a product or service gradually.",
         "The service will be rolled out to more cities next year."),
        ("Foreseeable future", "The period of time ahead that we can reasonably predict.",
         "Human drivers won't disappear in the foreseeable future."),
        ("Put out of work", "To cause someone to lose their job.",
         "Automation could put millions of drivers out of work."),
        ("Mountainous", "Having many mountains.",
         "The software still struggles in mountainous regions."),
        ("Urban", "Relating to a city or town.",
         "Robotaxis were first deployed in dense urban areas."),
    ],
    "driving-traffic": [
        ("Gear stick", "The lever used to change gears in a manual car (AmE: gear shift).",
         "European driving schools still teach with a gear stick."),
        ("Clutch", "The pedal you press when changing gears in a manual car.",
         "Press the clutch fully before shifting into first gear."),
        ("Dashboard", "The panel in front of the driver with instruments and controls.",
         "A warning light suddenly appeared on the dashboard."),
        ("Boot (of a car)", "The luggage space at the back of a car (AmE: trunk).",
         "Put the suitcases in the boot."),
        ("Rear view mirror", "The mirror inside the car used to see the road behind you.",
         "Check your rear view mirror before you brake."),
        ("In the right lane", "Driving in the right-hand lane of the road.",
         "Stay in the right lane unless you're overtaking."),
    ],
    "everyday-travel-vocab": [
        ("The Dutch", "The people of the Netherlands (nationality used with 'the').",
         "The Dutch are famous for cycling everywhere."),
        ("Expat", "A person who lives outside their native country.",
         "Amsterdam has a large community of English-speaking expats."),
    ],
}

total = 0
for deck_id, cards in NEW.items():
    deck = decks[deck_id]
    next_n = max(int(c["id"][1:]) for c in deck["cards"]) + 1
    for front, back, example in cards:
        deck["cards"].append({"id": f"c{next_n}", "front": front, "back": back, "example": example})
        print(f"{deck_id}: c{next_n} '{front}'")
        next_n += 1
        total += 1

with open(PATH, "w", encoding="utf-8", newline="\n") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
    f.write("\n")

print(f"\nAdded {total} cards. New total: {sum(len(d['cards']) for d in data['decks'])}")
