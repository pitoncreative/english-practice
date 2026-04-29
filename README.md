# English Practice

Personal Progressive Web App for English language practice. Single-user, fully offline, installable on iPhone like a native app.

- **Quizzes** — multiple-choice with explanations and per-topic stats
- **Flashcards** — swipe + Leitner-style spaced repetition
- **Dialogues** — type your answer, then compare with a model answer
- **Progress** — accuracy, streak, weak topics, 14-day activity chart

All data (content + your progress) lives entirely on the device — no backend, no auth, no analytics.

## Stack

- Next.js 14 (App Router) + TypeScript
- Tailwind CSS (custom dark theme, `#0a0a0a` background, `#7c3aed` accent)
- IndexedDB via [Dexie.js](https://dexie.org)
- PWA via [`next-pwa`](https://github.com/shadowwalker/next-pwa)
- `framer-motion` for the swipe gesture, `lucide-react` for icons

## Getting started

```bash
npm install
npm run dev
```

Open [http://localhost:3000](http://localhost:3000). Service worker is disabled in dev — to test PWA features run a production build:

```bash
npm run build
npm run start
```

## Adding / editing content

Content is plain JSON in `/data`. Edit, save, refresh — that's the whole flow.

| File | Holds | Used by |
| --- | --- | --- |
| `data/quizzes.json` | Topics with multiple-choice questions | `/quizzes` |
| `data/flashcards.json` | Decks of front/back/example cards | `/flashcards` |
| `data/dialogues.json` | Scenarios with `question → modelAnswer + tips` exchanges | `/dialogues` |

Schemas are in `src/types/index.ts`. New content shows up automatically — no migration needed.

> Note: **content** is shipped with the app, but **your progress** (quiz attempts, card SRS state, dialogue marks, daily activity) is stored in IndexedDB on the device. Clearing site data resets your progress.

## Install on iPhone (Add to Home Screen)

1. Open the deployed site in **Safari** (Chrome on iOS won't install PWAs).
2. Tap the **Share** button (square with up arrow).
3. Scroll down → **Add to Home Screen**.
4. Tap **Add**. The app launches in standalone mode (no Safari chrome) with the purple "E" icon.

The site works fully offline after first load — service worker caches the JS / CSS / JSON, and IndexedDB keeps your progress locally.

## Deploy to Vercel (free)

```bash
npm install -g vercel
vercel login        # one-time
vercel --prod       # from the project root
```

Vercel auto-detects Next.js. No env vars, no build config needed. After the first deploy you get a public URL like `https://english-practice-xxxx.vercel.app` — open that in iPhone Safari and follow the install steps above.

For subsequent updates: `git push` (if you connected a Git repo via the dashboard) or rerun `vercel --prod`.

## Forking for another language

The whole app is content-driven — you can adapt it to French, Spanish, Russian-as-a-second-language, anything — without touching React code.

```bash
git clone https://github.com/<your-github-username>/english-practice.git my-language-practice
cd my-language-practice
npm install
npm run dev
```

Then edit the three JSON files in `data/`:

| File | What to replace |
| --- | --- |
| `data/quizzes.json` | Topics (`id`, `title`, `category`) and `questions[]` (each with `prompt`, `choices`, `answer`, `explanation`) |
| `data/flashcards.json` | Decks with `cards[]` (`front`, `back`, optional `example`) — keep deck `id` URL-safe |
| `data/dialogues.json` | Scenarios with `exchanges[]` (`prompt`, `modelAnswer`, `tips`) — these are conversation drills |

Schemas are typed in `src/types/index.ts`. UI strings (page titles, buttons) stay English by default — search-and-replace in `src/app/**/*.tsx` if you want them localized.

Optional cosmetics:
- App name + colors → `public/manifest.json` and `src/app/layout.tsx` (`metadata`)
- Icon → replace `public/icon.svg`, then run `scripts/generate-icons.ps1` (Windows) to regenerate the PNG set

Deploy your own copy:

```bash
npm install -g vercel
vercel login
vercel --prod
```

> **Each fork gets its own Vercel deployment with its own URL and its own progress storage.** Progress (quiz attempts, SRS state, streak) lives in the browser's IndexedDB on each device, scoped to the URL — so two people using two different deployments will never see each other's data, even if they use the same browser. Likewise, installing the same fork on iPhone Safari and on a desktop browser gives you two independent progress histories.

## Project layout

```
english-practice/
├── data/                    # editable content (JSON)
│   ├── quizzes.json
│   ├── flashcards.json
│   └── dialogues.json
├── public/                  # static assets + PWA manifest & icons
│   ├── manifest.json
│   ├── icon-192.png / icon-512.png / apple-touch-icon.png
│   └── icon.svg
├── scripts/
│   └── generate-icons.ps1   # regenerates PNG icons from scratch (Windows)
└── src/
    ├── app/                 # Next.js App Router routes
    │   ├── quizzes/
    │   ├── flashcards/
    │   ├── dialogues/
    │   ├── progress/
    │   ├── layout.tsx
    │   ├── page.tsx         # redirects to /quizzes
    │   └── globals.css
    ├── components/
    │   ├── BottomNav.tsx
    │   └── ui/              # Button, Card, ProgressBar, PageHeader
    ├── lib/
    │   ├── db.ts            # Dexie schema (5 tables)
    │   ├── srs.ts           # Leitner spaced repetition
    │   ├── data.ts          # JSON loaders
    │   ├── activity.ts      # daily counters
    │   └── utils.ts
    └── types/index.ts
```

## Customizing the icon

Icons live in `public/`. To re-generate the PNG set after editing `public/icon.svg`, run:

```powershell
powershell -ExecutionPolicy Bypass -File scripts/generate-icons.ps1
```

This produces `icon-192.png`, `icon-512.png`, `apple-touch-icon.png`, and `favicon.png`.
