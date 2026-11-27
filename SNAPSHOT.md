# English Practice — Content & Logic Snapshot

> Snapshot for syncing with an external assistant (Claude) that prepares prompts for new content.
> Source: `english-practice/`. Content = three JSON files in `data/`; user progress lives only in browser IndexedDB (Dexie) and is not in the repo.
>
> **Last updated:** 2026-11-16 (content: 39 decks / 1843 cards)

---

## 1. Current statistics

| Entity | Count |
|---|---|
| Decks | **39** |
| Cards (total) | **1843** |
| Quiz topics | **32** |
| Questions (total) | **257** |
| Dialogue scenarios | **6** |
| Exchanges (total) | **19** |

> Note: the **live app currently ships the Flashcards module only**. `data/quizzes.json` and `data/dialogues.json` exist and are counted above, but there are no `/quizzes`, `/dialogues`, or `/progress` routes in `src/app` yet. The flashcard status distribution that would belong on a `/progress` page is shown on the `/flashcards` landing.

---

## 2. Flashcard decks (`data/flashcards.json`)

Card schema: `{ id, front, back, example? }`. Deck schema: `{ id, title, description, cards[] }`.

| id | title | cards |
|---|---|---|
| `business-idioms` | Business Idioms | 35 |
| `vocabulary-verbs` | Vocabulary — Verbs | 30 |
| `vocabulary-adjectives` | Vocabulary — Adjectives | 38 |
| `finance-vocab` | Finance Vocabulary | 74 |
| `phrasal-verbs` | Phrasal Verbs | 35 |
| `food-idioms` | Food Idioms | 12 |
| `sports-body-idioms` | Sports & Body Idioms | 13 |
| `casual-expressions` | Casual Expressions | 21 |
| `character-description` | Character & Appearance | 23 |
| `time-manner-expressions` | Time & Manner Expressions | 15 |
| `news-current-affairs` | News & Current Affairs | 76 |
| `proverbs-wisdom` | Proverbs & Wisdom | 11 |
| `everyday-travel-vocab` | Everyday & Travel Vocabulary | 212 |
| `character-feelings-extended` | Character & Feelings (Extended) | 34 |
| `work-compensation` | Work & Compensation | 33 |
| `food-and-eating` | Food & Eating | 38 |
| `body-lifestyle` | Body & Lifestyle | 17 |
| `slang-informal` | Slang & Informal Speech | 14 |
| `emotional-personal` | Emotional & Personal Vocabulary | 20 |
| `legal-court-vocab` | Legal & Court Vocabulary | 31 |
| `recent-lessons` | Recent Lessons | 293 |
| `cybersecurity-crime` | Cybersecurity & Crime | 143 |
| `health-medical` | Health & Medical | 30 |
| `sports-competition` | Sports & Competition | 25 |
| `autonomous-vehicles` | Self-Driving Cars & Tech | 48 |
| `driving-traffic` | Driving & Traffic Rules | 40 |
| `concerts-events` | Concerts & Events | 19 |
| `tax-property` | Tax & Property | 12 |
| `real-estate-renovation` | Real Estate & Renovation | 176 |
| `pets-animals` | Pets & Animals | 14 |
| `renting-housing` | Renting & Housing | 36 |
| `fitness-hyrox` | Fitness & Hyrox | 27 |
| `politics-law` | Politics & Free Speech | 21 |
| `food-agriculture` | Food & Agriculture | 19 |
| `motorsport-racing` | Motorsport & Racing | 24 |
| `logistics-pricing` | Logistics & Pricing | 16 |
| `weather-storms` | Weather & Storms | 21 |
| `chips-energy` | Chips & Energy | 51 |
| `scandal-media` | Scandal & Media Language | 46 |

Descriptions and 3 sample cards per deck are in section 2 of the original handoff; deck themes map 1:1 to their titles.

---

## 3. Quiz topics (`data/quizzes.json`)

Question schema: `{ id, question, options[4], correct ("A"|"B"|"C"|"D"), explanation }`. Topic schema: `{ id, title, description, questions[] }`.

32 topics, 257 questions total — Lessons 1–29 (grammar + vocabulary) plus `extra-needn-have`, `extra-few-little`, and `conditionals-would`.

---

## 4. Dialogues (`data/dialogues.json`)

Schema: `scenario { id, title, context, exchanges[] }`, `exchange { question, modelAnswer, tips[] }`.

| id | title | exchanges |
|---|---|---|
| `elevator-pitch` | Elevator Pitch | 2 |
| `adidas-production-transfer` | Adidas Production Transfer Project | 3 |
| `color-cosmetics` | Managing Color Cosmetics (Complex Category) | 4 |
| `initiative-tracker` | Initiative Tracker Tool & Python Automation | 4 |
| `problem-stock` | Problem Stock & Shelf-life Management | 3 |
| `co-packing` | Co-packing & Packaging Production | 3 |

---

## 5. Card-adding logic

There is **no runtime add/dedup logic in the app** — content is edited by hand in `data/flashcards.json`. Conventions:

- **Routing by theme** (from each deck's `description`): medicine/body → `body-lifestyle`; food taste/products → `food-and-eating`, food **idioms** → `food-idioms`; business idioms → `business-idioms`; finance → `finance-vocab`; verbs/adjectives/phrasal verbs → their dedicated decks; legal → `legal-court-vocab`; cybersecurity → `cybersecurity-crime`; news → `news-current-affairs`; emotions/character → `emotional-personal` / `character-*`; slang → `slang-informal`; misc daily/travel → `everyday-travel-vocab`; proverbs → `proverbs-wisdom`; mixed recent material → `recent-lessons`.
- **Actively growing buckets:** `everyday-travel-vocab` (103), `news-current-affairs` (76), `vocabulary-adjectives` (38), `business-idioms`/`phrasal-verbs` (35), `character-feelings-extended` (34), `recent-lessons` (31), `legal-court-vocab` (29).
- **Mostly static (curated):** `proverbs-wisdom`, `food-idioms`, `sports-body-idioms`, `slang-informal`, the `extra-*` quizzes.
- **Dedup** exists only in the one-off analysis script `scripts/count_vocab.py` (`normalize()` / `loose_normalize()`): lowercase, strip leading `to`/`a`/`the`, drop parentheticals, punctuation→space; loose form also strips spaces/hyphens/apostrophes. A duplicate = matching **normalized `front`** (case-insensitive; `back`/`example` not compared). `id` must be unique within its deck (review id becomes `"{deckId}:{cardId}"`).

---

## 6. SRS & card-display logic — **spaced-ranking system**

Implemented in `src/lib/srs.ts`. Cards live in a single continuous stream; each review button moves a card between four knowledge statuses, and the status controls how soon the card is due again.

### Statuses & intervals
| Status | Tile | Interval until due again |
|---|---|---|
| `new` | 🆕 New | shown every session (never-seen, no `cardStates` record) |
| `unknown` | 🔴 Don't know | **0** — every session |
| `hard` | 🟡 Hard | **48 h** (~2 days) |
| `known` | 🟢 Know | **168 h** (~1 week) |
| `mastered` | ✅ Mastered | **720 h** (~1 month) |

Constant: `STATUS_INTERVAL_MS` in `srs.ts`.

### Four buttons → status transitions
Ladder (low→high): `unknown(0) → hard(1) → known(2) → mastered(3)`; `new` is treated as level 0.

| Button | Move | Examples |
|---|---|---|
| **Don't know** (`again`, red) | reset to `unknown` | anything → unknown |
| **Hard** (`hard`, amber) | −1 level | mastered→known, known→hard, hard→unknown, unknown→unknown |
| **Know** (`know`, green) | +1 level | new/unknown→hard, hard→known, known→mastered, mastered→mastered |
| **Easy** (`easy`, primary) | +2 levels | new/unknown→known, hard→mastered, mastered→mastered |

On every grade: write `status`, `lastSeenAt = now`, `nextDueAt = now + interval(status)` to `cardStates` (IndexedDB). Logic: `nextStatus()` + `gradeCard()`.

### Queue order (`buildQueue`)
Group order is always **NEW → DUE**:
1. **NEW** — cards with no `cardStates` record. Within the group: reverse JSON order (newest-added lesson first).
2. **DUE** — cards with `nextDueAt <= now`. Sorted by status low→high (`unknown → hard → known → mastered`); within a status, most overdue (earliest `nextDueAt`) first.
3. Cards not yet due (`nextDueAt > now`) are **excluded** from the stream.

**Shuffle** (toggle on `/flashcards`, `localStorage` key `flashcards:shuffle`): Fisher–Yates **within each group** (new group, and each due status), while preserving group order (new → due).

When no new/due cards remain, the review screen shows **"All caught up! Come back later"** plus the time until the next card becomes due (`summarizeQueue().nextDueAt`).

### Migration (legacy records)
`resolveStatus()` migrates softly: if `status` is set, use it; else map the old grade (`again→unknown`, `hard→hard`, `good→known`, `easy→mastered`); else (nothing) the card is `new`. `resolveDueAt()` recomputes a due time for legacy records from `lastSeenAt + interval(status)`, so existing progress is never lost.

### Landing distribution (`/flashcards`)
Five tiles — 🆕 New, 🔴 Don't know, 🟡 Hard, 🟢 Know, ✅ Mastered — with counts from `summarizeQueue()`. A big **"Start review · N"** button launches the stream (N = due + new). Deck/mode selection has been removed — always one stream over all 1843 cards.

### Card screen (`/flashcards/review`)
Front → tap to flip → back + example. Four buttons (Don't know / Hard / Know / Easy). Swipe: left = Know, right = Don't know (buttons are the primary input). A pill shows the source deck title; header shows session progress `X / N`.

---

## 7. Deploy

- **Platform:** Vercel. Project `english-practice`, scope `petrs-projects-c8491184` (`.vercel/project.json`, `projectId prj_SOB9JRGjyl6ZXnlWdgmDOEKoHLVc`).
- **Method:** manual `vercel --prod` from the project root. Git auto-deploy is **not** active (repo `github.com/pitoncreative/english-practice` has only the initial commit; production deploys are issued from the CLI).
- **Stack:** Next.js 14 (App Router) + TypeScript, Tailwind, PWA (`next-pwa`); progress in IndexedDB (Dexie). No backend/auth/analytics. Content (`data/*.json`) ships with the code and is picked up automatically — no migrations.
