import type { CardState, CardStatus } from "@/lib/db";

export type { CardStatus };

/**
 * Spaced-ranking model.
 *
 * Every card sits in one of four knowledge statuses (plus "new" for cards that
 * have never been seen). The status controls how long until the card is due
 * again. The user moves a card between statuses with four review buttons.
 */

/** The four review buttons. */
export type Grade = "again" | "hard" | "know" | "easy";

const HOUR = 60 * 60 * 1000;

/** How long (ms) until a card in each status becomes due again. */
export const STATUS_INTERVAL_MS: Record<Exclude<CardStatus, "new">, number> = {
  unknown: 0, //            🔴 every session
  hard: 48 * HOUR, //       🟡 ~2 days
  known: 168 * HOUR, //     🟢 ~1 week
  mastered: 720 * HOUR, //  ✅ ~1 month
};

/** Display metadata for each status (used by landing / progress tiles). */
export const STATUS_META: Record<
  CardStatus,
  { label: string; emoji: string }
> = {
  new: { label: "New", emoji: "🆕" },
  unknown: { label: "Don't know", emoji: "🔴" },
  hard: { label: "Hard", emoji: "🟡" },
  known: { label: "Know", emoji: "🟢" },
  mastered: { label: "Mastered", emoji: "✅" },
};

/** Knowledge ladder, lowest first. "new" sits at the same level as "unknown". */
const LADDER: Exclude<CardStatus, "new">[] = [
  "unknown",
  "hard",
  "known",
  "mastered",
];

function levelOf(status: CardStatus): number {
  if (status === "new") return 0;
  return LADDER.indexOf(status);
}

function statusAtLevel(level: number): Exclude<CardStatus, "new"> {
  const i = Math.max(0, Math.min(LADDER.length - 1, level));
  return LADDER[i];
}

/**
 * Map a review-button grade to the next status, relative to the current one.
 *   again — always reset to the bottom (unknown)
 *   hard  — demote one level
 *   know  — promote one level
 *   easy  — promote two levels
 * "new" is treated as level 0 (same as unknown) for these moves.
 */
export function nextStatus(
  current: CardStatus,
  grade: Grade
): Exclude<CardStatus, "new"> {
  const lvl = levelOf(current);
  switch (grade) {
    case "again":
      return "unknown";
    case "hard":
      return statusAtLevel(lvl - 1);
    case "know":
      return statusAtLevel(lvl + 1);
    case "easy":
      return statusAtLevel(lvl + 2);
  }
}

/**
 * Resolve the effective status of a stored state, migrating legacy records:
 *   - if `status` is set, use it
 *   - else map the old grade (again→unknown, hard→hard, good→known, easy→mastered)
 *   - else (nothing stored) the card is new
 */
export function resolveStatus(state: CardState | undefined): CardStatus {
  if (!state) return "new";
  if (state.status) return state.status;
  switch (state.grade) {
    case "again":
      return "unknown";
    case "hard":
      return "hard";
    case "good":
      return "known";
    case "easy":
      return "mastered";
    default:
      return "new";
  }
}

/**
 * When is this stored card next due? For records already on the new system the
 * stored `nextDueAt` is authoritative; legacy records get a due time derived
 * from their migrated status so existing progress is never lost.
 */
export function resolveDueAt(
  state: CardState | undefined,
  now: number = Date.now()
): number {
  if (!state) return now; // a brand-new card is always ready
  const status = resolveStatus(state);
  if (status === "new") return now;
  if (state.status && typeof state.nextDueAt === "number") {
    return state.nextDueAt;
  }
  // Legacy record: derive due time from last review + the status interval.
  const base = state.lastSeenAt || 0;
  return base + STATUS_INTERVAL_MS[status];
}

/** Apply a grade and produce the updated card state. */
export function gradeCard(
  state: CardState | undefined,
  cardId: string,
  deckId: string,
  grade: Grade,
  now: number = Date.now()
): CardState {
  const status = nextStatus(resolveStatus(state), grade);
  return {
    ...(state ?? {}),
    cardId,
    deckId,
    status,
    lastSeenAt: now,
    nextDueAt: now + STATUS_INTERVAL_MS[status],
  };
}

/* -------- Shuffle preference -------- */

/** localStorage key for the user's shuffle-order preference. */
export const SHUFFLE_STORAGE_KEY = "flashcards:shuffle";

/** Read the persisted shuffle preference (browser-only; defaults to false). */
export function getShufflePref(): boolean {
  if (typeof window === "undefined") return false;
  return window.localStorage.getItem(SHUFFLE_STORAGE_KEY) === "1";
}

/** Persist the shuffle preference. */
export function setShufflePref(enabled: boolean): void {
  if (typeof window === "undefined") return;
  window.localStorage.setItem(SHUFFLE_STORAGE_KEY, enabled ? "1" : "0");
}

/** Fisher-Yates shuffle on a copy of the array. */
function shuffled<T>(arr: T[]): T[] {
  const out = [...arr];
  for (let i = out.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [out[i], out[j]] = [out[j], out[i]];
  }
  return out;
}

/* -------- Queue building -------- */

/**
 * Build the study queue from the whole catalog.
 *
 * Group order is always: NEW first, then DUE (cards whose nextDueAt <= now).
 *   1. NEW   — never-seen cards, in reverse JSON order (newest lesson first).
 *   2. DUE   — by status low→high (unknown → hard → known → mastered);
 *              within a status, the most overdue (earliest due) first.
 * Cards that are not yet due (nextDueAt > now) are excluded from the queue.
 *
 * When `shuffle` is true, cards are randomized *within* each group, but the
 * group order (new → due, and the status order inside due) is preserved.
 */
export function buildQueue<T extends { id: string }>(
  cards: T[],
  stateMap: Map<string, CardState>,
  options: { now?: number; shuffle?: boolean } = {}
): T[] {
  const now = options.now ?? Date.now();
  const shuffle = options.shuffle ?? false;

  const fresh: T[] = [];
  const dueByStatus: Record<
    Exclude<CardStatus, "new">,
    { card: T; due: number }[]
  > = { unknown: [], hard: [], known: [], mastered: [] };

  for (const card of cards) {
    const state = stateMap.get(card.id);
    const status = resolveStatus(state);
    if (status === "new") {
      fresh.push(card);
      continue;
    }
    const due = resolveDueAt(state, now);
    if (due <= now) dueByStatus[status].push({ card, due });
  }

  // NEW group: newest-added JSON entries come first.
  let newQ = [...fresh].reverse();
  if (shuffle) newQ = shuffled(newQ);

  // DUE group: status low→high, most overdue first inside each status.
  const dueQ: T[] = [];
  for (const status of LADDER) {
    let group = dueByStatus[status]
      .sort((a, b) => a.due - b.due)
      .map((x) => x.card);
    if (shuffle) group = shuffled(group);
    dueQ.push(...group);
  }

  return [...newQ, ...dueQ];
}

export interface QueueSummary {
  /** Count of cards in each status (covers all cards). */
  counts: Record<CardStatus, number>;
  /** Cards currently due (have a record and nextDueAt <= now; excludes new). */
  dueCount: number;
  /** Never-seen cards. */
  newCount: number;
  /** What "Start review" launches: due + new. */
  readyCount: number;
  /** Soonest future due time among not-yet-due cards, or null if none. */
  nextDueAt: number | null;
}

/** Summarize the catalog for the landing / progress screens. */
export function summarizeQueue<T extends { id: string }>(
  cards: T[],
  stateMap: Map<string, CardState>,
  now: number = Date.now()
): QueueSummary {
  const counts: Record<CardStatus, number> = {
    new: 0,
    unknown: 0,
    hard: 0,
    known: 0,
    mastered: 0,
  };
  let dueCount = 0;
  let nextDueAt: number | null = null;

  for (const card of cards) {
    const state = stateMap.get(card.id);
    const status = resolveStatus(state);
    counts[status] += 1;
    if (status === "new") continue;
    const due = resolveDueAt(state, now);
    if (due <= now) {
      dueCount += 1;
    } else if (nextDueAt === null || due < nextDueAt) {
      nextDueAt = due;
    }
  }

  return {
    counts,
    dueCount,
    newCount: counts.new,
    readyCount: dueCount + counts.new,
    nextDueAt,
  };
}
