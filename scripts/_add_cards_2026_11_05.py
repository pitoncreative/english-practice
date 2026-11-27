# -*- coding: utf-8 -*-
"""One-off: crypto-heist, moving/furniture, road-trip and phrase cards (2026-11-05).

Hard dedup by normalized front across all decks (lowercase, strip a leading
to/a/the, drop parentheticals, punctuation to space, then strip spaces,
hyphens and apostrophes). New cards append to the target deck's cards[].
Also rewrites Cyrillic glosses in front/back/example to English. Ids and
card order of existing cards stay the same.
"""
import io
import json
import re
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

PATH = "data/flashcards.json"
CYR = re.compile(r"[\u0400-\u04FF]")

# (deck_id, card_id) -> new back. Front and example stay; Russian gloss only.
CYRILLIC_FIXES = {
    ("everyday-travel-vocab", "c182"): (
        "To drive someone somewhere in your car (BrE lift, AmE ride).",
    ),
    ("driving-traffic", "c29"): (
        "Away from paved roads; (of a vehicle) designed to drive on rough ground.",
    ),
    ("real-estate-renovation", "c127"): (
        "A place where you collect parcels or goods you ordered.",
    ),
    ("real-estate-renovation", "c128"): (
        "It has been arranged and is working properly.",
    ),
    ("real-estate-renovation", "c133"): (
        "Metal containers of compressed gas (butane/propane) used for cooking or heating.",
    ),
    ("real-estate-renovation", "c134"): (
        "A lazy person who avoids work.",
    ),
    ("real-estate-renovation", "c137"): (
        "Money you must pay as a punishment for breaking a rule.",
    ),
    ("real-estate-renovation", "c140"): (
        "The numbers shown on a gas, water or electricity meter.",
    ),
    ("real-estate-renovation", "c142"): (
        "To tell someone about a fact or problem they have not noticed (pointed it out = told them about it).",
    ),
    ("real-estate-renovation", "c146"): (
        "Built or treated so that noise cannot get in or out.",
    ),
    ("logistics-pricing", "c1"): (
        "A journey carrying goods, especially by truck; to transport goods (a freight run).",
    ),
    ("logistics-pricing", "c6"): (
        "To fill a tank or container completely (fill it to the top; BrE also: top up).",
    ),
    ("logistics-pricing", "c8"): (
        "A point where a process slows down because of limited capacity.",
    ),
    ("logistics-pricing", "c9"): (
        "A sudden, sharp increase in prices (a sharp jump).",
    ),
    ("logistics-pricing", "c10"): (
        "To gradually reach people or levels further down a chain (often of prices or effects).",
    ),
    ("logistics-pricing", "c12"): (
        "An extra amount added to the usual price (an extra charge on top).",
    ),
    ("logistics-pricing", "c13"): (
        "This situation will last a long time; we are committed for a long period.",
    ),
    ("logistics-pricing", "c14"): (
        "To fall very quickly and suddenly (to drop sharply).",
    ),
    ("logistics-pricing", "c16"): (
        "A factory where crude oil is processed into fuel (an oil refinery).",
    ),
}

# Cards we intentionally do not add. Reason is for the report.
SKIP_PLANNED = [
    ("Funds", "character-feelings-extended", "Funds", "same headword: money available for a purpose"),
    ("Assets", "finance-vocab", "Asset", "same headword (singular Asset already in finance)"),
    ("Law enforcement", "politics-law", "Law enforcement", "exact front"),
    ("Eventually", "time-manner-expressions", "Eventually", "exact front"),
    ("Hilly", "real-estate-renovation", "Hilly", "exact front"),
    ("The right lane", "driving-traffic", "In the right lane", "same phrase, already a driving card"),
    ("Get away with it", "recent-lessons", "Get away with", "same idiom: avoid punishment"),
    ("Boot", "driving-traffic", "Boot (of a car)", "same word: luggage space at the back of a car"),
]

NEW = {
    "cybersecurity-crime": [
        ("Heist",
         "A large, spectacular robbery.",
         "Thieves pulled off a heist and left with millions in crypto."),
        ("The biggest heist on record",
         "The largest robbery ever documented. On record means ever officially recorded.",
         "Reporters called it the biggest heist on record."),
        ("Crypto exchange",
         "A platform where people buy, sell and hold cryptocurrency.",
         "The crypto exchange halted trading after the overnight attack."),
        ("Withdrawal",
         "Money taken out of an account, or the act of taking it out.",
         "Customers panicked and requested a withdrawal of every coin they held."),
        ("To suspend withdrawals",
         "To stop withdrawals for a time. Suspend means to stop something temporarily. A suspension bridge is a bridge that hangs from cables.",
         "The exchange suspended withdrawals while investigators checked the wallets."),
        ("Emergency fund",
         "Money kept aside to pay for a sudden loss or emergency.",
         "The company used its emergency fund to repay what customers had lost."),
        ("To cover losses",
         "To provide enough money to make up for what was lost.",
         "The insurer refused to cover losses caused by the hack."),
        ("Early investor",
         "A person who put money into a project near the start.",
         "Early investors watched the token price fall to zero."),
        ("To troll",
         "To deliberately annoy or mock someone, often in public or online.",
         "The attacker trolled the company online and posted screenshots of the empty wallets."),
        ("Wipe out",
         "To destroy completely, or to reduce something to nothing.",
         "One bad weekend wiped out a year of trading gains."),
        ("Entire",
         "Whole; including every part.",
         "The entire hot wallet was drained in under twenty minutes."),
        ("Breach of trust",
         "Breaking a duty of confidence or honesty. An abstract violation, not only a technical break-in.",
         "Moving client coins into a personal wallet was a breach of trust."),
        ("Money laundering",
         "Moving illegal money through ordinary channels so that it looks legitimate.",
         "Prosecutors charged the group with money laundering as well as theft."),
        ("Designed for",
         "Made for a particular use or purpose.",
         "The mixer was designed for privacy, which also hid the stolen coins."),
        ("Bounce money between wallets",
         "To move funds from wallet to wallet again and again, to hide where they started.",
         "They bounced money between wallets for three days before it went quiet."),
        ("Illicit",
         "Illegal; forbidden by law.",
         "Banks must report illicit transfers to the authorities."),
        ("A bunch of wallets",
         "Several wallets; an unspecified group of them.",
         "The coins ended up in a bunch of wallets created that same morning."),
        ("Cat-and-mouse game",
         "A chase in which one side keeps escaping and the other keeps following.",
         "Tracking the funds turned into a cat-and-mouse game with the hackers."),
        ("Empty the drawer",
         "To take everything out of a drawer. A drawer is a sliding box in a desk or a till; it is pronounced \"dror\".",
         "The note said: empty the drawer and do not call the police."),
        ("Hand over the cash",
         "To give the money to someone, usually because you are forced to.",
         "Staff were told to hand over the cash and lie on the floor."),
        ("Traceable",
         "Able to be followed back to a source.",
         "Unlike cash, most crypto transfers are traceable on a public ledger."),
        ("Traceability",
         "How far something can be followed back to where it began.",
         "Poor traceability made it hard to say whose coins had been stolen."),
        ("To trace",
         "To follow the path of something to find where it came from or where it went.",
         "Analysts traced the first transfer to a wallet opened in July."),
        ("Intelligence",
         "Information gathered by spy agencies. The CIA is the Central Intelligence Agency.",
         "Intelligence services briefed the banks on the group behind the theft."),
        ("Intel report",
         "A written report from an intelligence agency. Intel is short for intelligence.",
         "An intel report named the city where the servers were sitting."),
        ("Unauthorized",
         "Done without permission. British spelling: unauthorised.",
         "Any unauthorized transfer over ten thousand dollars triggers an alert."),
        ("Gain access to",
         "To succeed in entering a place, system or account. Stress access on the first syllable: AK-sess.",
         "The intruders gained access to the admin panel with a reused password."),
        ("Originate in",
         "To begin in a particular place or situation.",
         "The fraudulent orders originated in an account that had been quiet for a year."),
        ("Freeze funds",
         "To block money so that nobody can move it or take it out.",
         "Partner exchanges agreed to freeze funds linked to the stolen addresses."),
        ("Loot",
         "Goods stolen by force, especially during a robbery.",
         "Part of the loot had already been turned into cash by sunrise."),
        ("Looting",
         "Stealing on a wide scale during chaos or a breakdown of order.",
         "Looting spread through the warehouse once the alarms were cut."),
        ("Amid",
         "In the middle of something, or while it is going on. Stress the second syllable: a-MID.",
         "Amid the confusion, a second transfer went through unnoticed."),
        ("Frenetic",
         "Wild, chaotic and full of nervous energy.",
         "The response channel was frenetic, with a new alert every few seconds."),
        ("Evidence",
         "Facts, records or objects that help prove what happened.",
         "The chat logs became key evidence against the operators."),
        ("Attribute something to",
         "To identify who or what is responsible for it.",
         "Researchers attributed the breach to a crew that had hit three exchanges before."),
        ("Robust",
         "Strong, healthy and resilient. Of stock: there is plenty on hand (the stock is robust).",
         "The firm said its reserves were robust, but the audit did not agree."),
        ("Doomed",
         "Certain to fail, or certain to suffer a bad outcome.",
         "Without the backup keys, the remaining wallet was doomed."),
        ("Magnitude",
         "The size or scale of something. Also a measure of how strong an earthquake is.",
         "The magnitude of the loss became clear only after the audit."),
        ("In the old days",
         "In the past; the way things used to be.",
         "In the old days you robbed a vault. Now you rob a wallet."),
        ("Appreciate the value",
         "To understand how much something is worth, or why it matters.",
         "Few people appreciated the value of the archive until it was gone."),
        ("Pave a road with banknotes",
         "A picture of extreme wealth or waste: so much paper money that you could cover a road with it.",
         "The bonus was absurd — enough, someone said, to pave a road with banknotes."),
    ],
    "real-estate-renovation": [
        ("A flaw",
         "A defect; something wrong that should not be there.",
         "There is a flaw in the tabletop, a deep crack near one corner."),
        ("It doesn't fit",
         "It is the wrong size or shape for the space.",
         "The wardrobe doesn't fit through the bedroom door."),
        ("Misaligned",
         "Not lined up; set at the wrong angle.",
         "The cupboard doors are misaligned, so they will not close."),
        ("To complain",
         "To say that you are dissatisfied and that you want something put right.",
         "We complained to the store because the table arrived with a cracked leg."),
        ("A letter of complaint",
         "A formal letter that says what went wrong and what you want done about it.",
         "She sent a letter of complaint and asked them to collect the damaged bed."),
        ("Claim something back",
         "To demand the return of something that belongs to you, or of money you are owed.",
         "The mirror was smashed in transit, so we claimed the delivery fee back."),
        ("Turn something upside down",
         "To turn it so the top is at the bottom. Also: to search a place thoroughly.",
         "We turned the drawer upside down and the missing bolts fell out."),
        ("Fixtures",
         "Fittings and fasteners that hold furniture together, such as screws, bolts and brackets.",
         "The instructions listed every fixture, but two bolts were missing from the box."),
        ("Manufacturer",
         "The company that produces a product.",
         "The shop told us to contact the manufacturer for a spare shelf."),
        ("Automatic response",
         "A reply sent by a system without a person writing it.",
         "I emailed support and got only an automatic response with a ticket number."),
        ("Out of view",
         "Hidden; not able to be seen from where you are.",
         "The stain is out of view once the sofa is against the wall."),
        ("Make friends",
         "To become friends with someone.",
         "It took a month in the new building before we made friends with the neighbours."),
        ("Housekeeper",
         "A person whose job is to clean and look after a house.",
         "The housekeeper comes on Thursdays while we are still unpacking."),
        ("Do the laundry",
         "To wash clothes. Laundry is the clothes you wash, or the job of washing them.",
         "The machine is in the basement, so we do the laundry on Sundays."),
        ("Take no notice",
         "To ignore something; to pay it no attention.",
         "The landlord took no notice of our note about the leaking tap."),
        ("Go on / carry on / keep on",
         "To continue. Go on, carry on and keep on all mean that something does not stop.",
         "The rain went on all afternoon, so we carried on indoors. The alarm kept on ringing."),
    ],
    "everyday-travel-vocab": [
        ("Vineyard",
         "A plantation of grapevines, where grapes are grown for wine. Pronounced VIN-yard.",
         "We stopped at a vineyard and bought two bottles for the rest of the drive."),
        ("Vine",
         "A climbing plant that grapes grow on.",
         "The vines along the road were heavy with dark grapes."),
        ("This time of the year",
         "During this part of the year; the season we are in now.",
         "This time of the year the coast road is quiet and the light stays low."),
        ("The leaves have changed colour",
         "The leaves are no longer green; they have turned the colours of autumn.",
         "The leaves have changed colour, so the hills look red and gold."),
        ("Wine region",
         "An area known for growing grapes and making wine.",
         "We spent the afternoon driving through a wine region and stopped at two cellars."),
        ("Drop-off box",
         "A box where you leave something, such as keys or a parcel, without handing it to a person.",
         "The rental desk was closed, so we left the keys in the drop-off box."),
    ],
    "driving-traffic": [
        ("We did 360 km",
         "We drove a distance of 360 kilometres. Did plus a distance means you covered that distance.",
         "We did 360 km before lunch and still had the mountains ahead."),
        ("I was doing 120",
         "I was driving at 120 kilometres per hour. Doing plus a number is the speed you were travelling at.",
         "I was doing 120 when the side mirror started to shake."),
        ("Narrow",
         "Not wide; with little space from one side to the other.",
         "The road was so narrow that we had to fold the mirror in."),
        ("The mirror folded",
         "The side mirror bent flat against the car. Fold means to bend something flat against a surface.",
         "A truck passed too close and the mirror folded in."),
        ("Break off",
         "To become detached; to snap away from what it was joined to.",
         "The mirror housing broke off and bounced down the road."),
        ("Screeching noise",
         "A loud, high, harsh sound, like metal scraping.",
         "A screeching noise started every time we turned the wheel."),
        ("Scratch",
         "A thin mark where a surface has been scraped. Also the verb: to make that mark.",
         "The folded mirror left a long scratch along the door."),
        ("Polish",
         "To rub a surface so it becomes smooth and shiny. Also the substance you rub on.",
         "We polished the door, but you can still see the scratch."),
        ("Head-on collision",
         "A crash in which the fronts of two vehicles hit each other.",
         "A head-on collision on the valley road blocked both lanes for an hour."),
        ("Under the influence",
         "Affected by alcohol or drugs. Driving under the influence is a legal offence.",
         "He was stopped for driving under the influence after the car drifted across the line."),
        ("DUI",
         "Driving under the influence: the offence of driving while drunk or on drugs.",
         "A DUI can cost you your licence as well as a heavy fine."),
    ],
    "recent-lessons": [
        ("Is it me, or...?",
         "A way of asking whether other people notice the same thing, or whether you are only imagining it.",
         "Is it me, or is this room colder than it was yesterday?"),
        ("Back to normal",
         "Returned to the earlier, stable state.",
         "After a week of delays, the deliveries are back to normal."),
        ("Back on track",
         "Moving in the right direction again after a delay or a problem.",
         "We missed two deadlines, but the project is back on track."),
        ("Take over from someone",
         "To assume someone's duties and start doing that person's job.",
         "Can you take over from me at noon? I have to meet the movers."),
        ("Hand over to someone",
         "To pass your duties, or a task, on to someone else.",
         "I will finish this call, and then I hand over to Sara."),
        ("The question has been addressed",
         "The issue has been dealt with, or an answer has been given.",
         "The question of parking has been addressed in the new house rules."),
        ("Temporarily",
         "For a limited time only; not permanently.",
         "The lift is temporarily out of order, so please use the stairs."),
        ("Necessarily",
         "As a necessary result. Not necessarily means not always, or not for certain.",
         "The cheapest quote is not necessarily the one we should accept."),
    ],
}


def normalize(s: str) -> str:
    s = s.lower()
    s = re.sub(r"^to\s+", "", s)
    s = re.sub(r"^a\s+", "", s)
    s = re.sub(r"^the\s+", "", s)
    s = re.sub(r"\(.*?\)", "", s)
    s = re.sub(r"[^\w\s'-]", " ", s, flags=re.UNICODE)
    return re.sub(r"\s+", " ", s).strip()


def loose(s: str) -> str:
    return normalize(s).replace(" ", "").replace("-", "").replace("'", "")


def main() -> None:
    data = json.load(open(PATH, encoding="utf-8"))
    decks = {d["id"]: d for d in data["decks"]}

    fixed = []
    for (deck_id, card_id), (new_back,) in CYRILLIC_FIXES.items():
        deck = decks[deck_id]
        card = next(c for c in deck["cards"] if c["id"] == card_id)
        old_back = card["back"]
        if not CYR.search(old_back):
            raise SystemExit(f"expected Cyrillic in {deck_id}:{card_id}")
        if CYR.search(card["front"]) or CYR.search(card.get("example") or "") or CYR.search(new_back):
            raise SystemExit(f"Cyrillic outside back, or still in replacement: {deck_id}:{card_id}")
        card["back"] = new_back
        fixed.append((deck_id, card_id, card["front"], old_back, new_back))

    # Any Cyrillic we did not plan to fix?
    leftover = []
    for d in data["decks"]:
        for c in d["cards"]:
            for field in ("front", "back", "example"):
                val = c.get(field) or ""
                if CYR.search(val):
                    leftover.append(f"{d['id']}:{c['id']}:{field}")
    if leftover:
        raise SystemExit("unfixed Cyrillic: " + ", ".join(leftover))

    existing = {}
    for d in data["decks"]:
        for c in d["cards"]:
            existing.setdefault(loose(c["front"]), []).append((d["id"], c["id"], c["front"]))

    added = []
    skipped = []
    seen_new = set()
    for deck_id, cards in NEW.items():
        deck = decks[deck_id]
        ids = [c["id"] for c in deck["cards"]]
        if any(not re.fullmatch(r"c\d+", i) for i in ids):
            raise SystemExit(f"unexpected id in {deck_id}")
        next_n = max(int(i[1:]) for i in ids) + 1
        for front, back, example in cards:
            if CYR.search(front) or CYR.search(back) or CYR.search(example):
                raise SystemExit(f"Cyrillic in new card: {front}")
            key = loose(front)
            if key in existing:
                skipped.append((front, existing[key]))
                continue
            if key in seen_new:
                skipped.append((front, "internal"))
                continue
            seen_new.add(key)
            card = {"id": f"c{next_n}", "front": front, "back": back, "example": example}
            deck["cards"].append(card)
            next_n += 1
            added.append((deck_id, card["id"], front))

    with open(PATH, "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print(f"FIXED {len(fixed)}")
    for deck_id, card_id, front, old, new in fixed:
        print(f"FIX\t{deck_id}\t{card_id}\t{front}")
        print(f"  WAS: {old}")
        print(f"  NOW: {new}")
    print(f"ADDED {len(added)}")
    for deck_id, card_id, front in added:
        print(f"ADD\t{deck_id}\t{card_id}\t{front}")
    print(f"SKIPPED_AT_WRITE {len(skipped)}")
    for item in skipped:
        print("SKIP", item)
    print("PLANNED_SKIPS")
    for front, deck_id, existing_front, why in SKIP_PLANNED:
        print(f"PLAN\t{front}\t{deck_id}\t{existing_front}\t{why}")
    print(f"DECKS {len(data['decks'])} CARDS {sum(len(d['cards']) for d in data['decks'])}")
    for deck_id in NEW:
        print(f"  {deck_id}: {len(decks[deck_id]['cards'])}")


if __name__ == "__main__":
    main()
