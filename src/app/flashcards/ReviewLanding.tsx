"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { useLiveQuery } from "dexie-react-hooks";
import { Layers, Zap, Shuffle, Clock } from "lucide-react";
import { getDB } from "@/lib/db";
import {
  getShufflePref,
  setShufflePref,
  summarizeQueue,
  STATUS_META,
  type CardStatus,
} from "@/lib/srs";
import { Card, CardDescription, CardTitle } from "@/components/ui/Card";
import { Button } from "@/components/ui/Button";

interface CardMeta {
  id: string;
  deckId: string;
  deckTitle: string;
}

const TILE_ORDER: CardStatus[] = [
  "new",
  "unknown",
  "hard",
  "known",
  "mastered",
];

const TILE_STYLE: Record<CardStatus, string> = {
  new: "bg-muted/10 text-white",
  unknown: "bg-danger/10 text-danger",
  hard: "bg-amber-500/10 text-amber-400",
  known: "bg-success/10 text-success",
  mastered: "bg-primary/10 text-primary",
};

function formatNextDue(nextDueAt: number | null, now: number): string | null {
  if (nextDueAt === null) return null;
  const ms = nextDueAt - now;
  if (ms <= 0) return null;
  const hours = Math.round(ms / (60 * 60 * 1000));
  if (hours < 1) return "in under an hour";
  if (hours < 24) return `in ${hours} h`;
  const days = Math.round(hours / 24);
  return `in ${days} day${days === 1 ? "" : "s"}`;
}

export function ReviewLanding({
  cards,
  totalCards,
}: {
  cards: CardMeta[];
  totalCards: number;
}) {
  const states = useLiveQuery(
    async () =>
      typeof window === "undefined" ? [] : getDB().cardStates.toArray(),
    []
  );

  const [shuffle, setShuffle] = useState(false);
  useEffect(() => {
    setShuffle(getShufflePref());
  }, []);

  function toggleShuffle() {
    setShuffle((prev) => {
      const next = !prev;
      setShufflePref(next);
      return next;
    });
  }

  const now = Date.now();
  const stateMap = new Map((states ?? []).map((s) => [s.cardId, s]));
  const summary = summarizeQueue(cards, stateMap, now);
  const nextDueLabel = formatNextDue(summary.nextDueAt, now);

  return (
    <div className="px-5 space-y-4 animate-fade-in">
      <Card className="bg-gradient-to-br from-primary/15 to-surface border-primary/30">
        <div className="flex items-start gap-3">
          <div className="shrink-0 w-12 h-12 rounded-2xl bg-primary text-white grid place-items-center">
            <Layers size={22} />
          </div>
          <div className="flex-1 min-w-0">
            <CardTitle className="text-lg">Word catalog</CardTitle>
            <CardDescription className="mt-1">
              {totalCards} words · one stream, spaced by how well you know each.
            </CardDescription>
            <div className="mt-2 text-sm">
              <span className="font-semibold text-white">
                {summary.readyCount}
              </span>
              <span className="text-muted"> ready now</span>
              {summary.newCount > 0 && (
                <span className="text-muted">
                  {" "}
                  · {summary.newCount} new
                </span>
              )}
            </div>
          </div>
        </div>

        <div className="mt-5 flex gap-3">
          <Link href="/flashcards/review" className="flex-1">
            <Button
              size="lg"
              className="w-full"
              disabled={summary.readyCount === 0}
            >
              <Zap size={18} />
              Start review · {summary.readyCount}
            </Button>
          </Link>
          <Button
            size="lg"
            variant="secondary"
            onClick={toggleShuffle}
            aria-pressed={shuffle}
            title={shuffle ? "Shuffle on" : "Shuffle off"}
            className={shuffle ? "text-primary border-primary/40" : "text-muted"}
          >
            <Shuffle size={18} />
            {shuffle ? "Shuffle on" : "Shuffle"}
          </Button>
        </div>
        <p className="mt-2 text-xs text-muted">
          {summary.readyCount === 0 ? (
            nextDueLabel ? (
              <span className="inline-flex items-center gap-1">
                <Clock size={12} /> All caught up — next cards due {nextDueLabel}
                .
              </span>
            ) : (
              "All caught up."
            )
          ) : shuffle ? (
            "🔀 Random order within each group (new → due)."
          ) : (
            "New words first, then due cards (lowest status first)."
          )}
        </p>
      </Card>

      <Card>
        <CardTitle>Cards by status</CardTitle>
        <CardDescription className="mt-0.5">
          How your words are spread across the knowledge statuses.
        </CardDescription>

        <div className="mt-5 grid grid-cols-5 gap-2">
          {TILE_ORDER.map((status) => {
            const meta = STATUS_META[status];
            return (
              <div
                key={status}
                className={
                  "rounded-xl p-2.5 text-center " + TILE_STYLE[status]
                }
              >
                <div className="text-base leading-none">{meta.emoji}</div>
                <div className="mt-1.5 text-xl font-bold">
                  {summary.counts[status]}
                </div>
                <div className="text-[10px] text-muted leading-tight mt-0.5">
                  {meta.label}
                </div>
              </div>
            );
          })}
        </div>
      </Card>
    </div>
  );
}
