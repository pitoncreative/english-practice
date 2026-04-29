import type { CardState } from "@/lib/db";

/**
 * Lightweight Leitner-style spaced repetition.
 * Box 1 = always due, Box 5 = stable. Wrong answer drops to Box 1.
 */

// Box index 0 unused. Box 1 = always due. Box 2 = 2 days. Box 3 = 1 week.
// Box 4 = 2 weeks. Box 5 = 1 month.
const INTERVALS_HOURS = [0, 0, 48, 168, 336, 720];

export function scheduleAfter(
  state: CardState | undefined,
  cardId: string,
  deckId: string,
  knew: boolean,
  now: number = Date.now()
): CardState {
  const prev: CardState = state ?? {
    cardId,
    deckId,
    box: 1,
    lastSeenAt: 0,
    nextDueAt: 0,
    consecutiveKnown: 0,
    consecutiveUnknown: 0,
  };

  const nextBox = knew ? Math.min(5, prev.box + 1) : 1;
  const intervalMs = INTERVALS_HOURS[nextBox] * 60 * 60 * 1000;

  return {
    cardId,
    deckId,
    box: nextBox,
    lastSeenAt: now,
    nextDueAt: now + intervalMs,
    consecutiveKnown: knew ? prev.consecutiveKnown + 1 : 0,
    consecutiveUnknown: knew ? 0 : prev.consecutiveUnknown + 1,
  };
}

/**
 * Order cards within a deck for review.
 * Priority:
 *   1. Cards with no state (never seen) — first.
 *   2. Cards in low boxes (struggling) — next.
 *   3. Cards whose nextDueAt is in the past.
 *   4. Cards not yet due — last (and only included if `includeNotDue`).
 *
 * Within the same priority bucket, weight items by recency.
 */
export function buildReviewQueue<T extends { id: string }>(
  cards: T[],
  states: Map<string, CardState>,
  options: { includeNotDue?: boolean; now?: number } = {}
): T[] {
  const now = options.now ?? Date.now();
  const includeNotDue = options.includeNotDue ?? true;

  const scored = cards.map((card) => {
    const st = states.get(card.id);
    if (!st) return { card, score: 0, due: true };
    const due = st.nextDueAt <= now;
    // Lower score = higher priority. Box 1 unknown = 1, box 5 known = 5.
    const score = st.box - (due ? 0.5 : 0);
    return { card, score, due };
  });

  const filtered = includeNotDue ? scored : scored.filter((s) => s.due);
  filtered.sort((a, b) => a.score - b.score);
  return filtered.map((s) => s.card);
}
