"use client";

import Link from "next/link";
import { useLiveQuery } from "dexie-react-hooks";
import { Layers, Sparkles, Zap, CheckCircle2 } from "lucide-react";
import { getDB } from "@/lib/db";
import { Card, CardDescription, CardTitle } from "@/components/ui/Card";
import { Button } from "@/components/ui/Button";
import { ProgressBar } from "@/components/ui/ProgressBar";

interface CardMeta {
  id: string;
  deckId: string;
  deckTitle: string;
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

  const stateMap = new Map((states ?? []).map((s) => [s.cardId, s]));
  const now = Date.now();

  let newCount = 0;
  let dueCount = 0;
  let masteredCount = 0;
  const boxCounts = [0, 0, 0, 0, 0]; // box 1..5

  for (const card of cards) {
    const st = stateMap.get(card.id);
    if (!st) {
      newCount += 1;
      dueCount += 1; // never seen → due
      continue;
    }
    boxCounts[st.box - 1] += 1;
    if (st.box >= 5) masteredCount += 1;
    if (st.nextDueAt <= now) dueCount += 1;
  }

  const seenCount = totalCards - newCount;
  const masteryPct =
    totalCards > 0 ? Math.round((masteredCount / totalCards) * 100) : 0;

  return (
    <div className="px-5 space-y-4 animate-fade-in">
      <Card className="bg-gradient-to-br from-primary/15 to-surface border-primary/30">
        <div className="flex items-start gap-3">
          <div className="shrink-0 w-12 h-12 rounded-2xl bg-primary text-white grid place-items-center">
            <Layers size={22} />
          </div>
          <div className="flex-1 min-w-0">
            <CardTitle className="text-lg">All Cards</CardTitle>
            <CardDescription className="mt-1">
              One global stack across every category. Cards you don't know come
              back faster.
            </CardDescription>
          </div>
        </div>

        <div className="mt-5 grid grid-cols-3 gap-3 text-center">
          <Stat label="Due now" value={dueCount} tone="primary" />
          <Stat label="New" value={newCount} />
          <Stat label="Total" value={totalCards} />
        </div>

        <div className="mt-5">
          <Link href="/flashcards/review">
            <Button size="lg" className="w-full" disabled={totalCards === 0}>
              <Zap size={18} />
              {dueCount > 0
                ? `Start review · ${dueCount} due`
                : "Review anyway"}
            </Button>
          </Link>
        </div>
      </Card>

      <Card>
        <CardTitle>Mastery</CardTitle>
        <CardDescription className="mt-0.5">
          Cards you've moved into the final box (1-month interval).
        </CardDescription>
        <div className="mt-4 flex items-center gap-3">
          <CheckCircle2 size={28} className="text-success shrink-0" />
          <div className="flex-1">
            <div className="flex items-baseline justify-between text-sm">
              <span className="font-semibold">
                {masteredCount} / {totalCards}
              </span>
              <span className="text-muted">{masteryPct}%</span>
            </div>
            <div className="mt-1.5">
              <ProgressBar value={masteryPct} tone="success" />
            </div>
          </div>
        </div>

        <div className="mt-5 grid grid-cols-5 gap-1.5">
          {boxCounts.map((count, i) => {
            const max = Math.max(...boxCounts, newCount, 1);
            const denom = Math.max(max, 1);
            const heightPct = (count / denom) * 100;
            return (
              <div key={i} className="flex flex-col items-center gap-1">
                <div className="w-full h-12 flex items-end">
                  <div
                    className="w-full rounded-md bg-primary/70"
                    style={{
                      height: `${Math.max(heightPct, count ? 8 : 2)}%`,
                      opacity: count ? 1 : 0.25,
                    }}
                    title={`Box ${i + 1}: ${count} cards`}
                  />
                </div>
                <div className="text-[10px] text-muted">Box {i + 1}</div>
                <div className="text-xs font-semibold">{count}</div>
              </div>
            );
          })}
        </div>
        <div className="mt-3 grid grid-cols-5 gap-1.5 text-[10px] text-muted text-center">
          <span>always</span>
          <span>2 days</span>
          <span>1 week</span>
          <span>2 weeks</span>
          <span>1 month</span>
        </div>
      </Card>

      {seenCount > 0 && (
        <Card>
          <div className="flex items-center gap-3">
            <Sparkles size={20} className="text-primary shrink-0" />
            <div className="text-sm">
              <span className="font-semibold">{seenCount}</span> seen ·{" "}
              <span className="text-muted">{newCount} still new</span>
            </div>
          </div>
        </Card>
      )}
    </div>
  );
}

function Stat({
  label,
  value,
  tone,
}: {
  label: string;
  value: number;
  tone?: "primary";
}) {
  return (
    <div
      className={
        "rounded-xl p-3 " +
        (tone === "primary"
          ? "bg-primary/15 text-primary"
          : "bg-surfaceHover text-white")
      }
    >
      <div className="text-2xl font-bold">{value}</div>
      <div className="text-[11px] uppercase tracking-wider mt-0.5 text-muted">
        {label}
      </div>
    </div>
  );
}
