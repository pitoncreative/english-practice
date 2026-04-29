"use client";

import { useEffect, useMemo, useState } from "react";
import Link from "next/link";
import {
  motion,
  AnimatePresence,
  useMotionValue,
  useTransform,
} from "framer-motion";
import { Check, X, RotateCcw, Sparkles, CheckCircle2 } from "lucide-react";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { PageHeader } from "@/components/ui/PageHeader";
import { ProgressBar } from "@/components/ui/ProgressBar";
import { getDB } from "@/lib/db";
import { buildReviewQueue, scheduleAfter } from "@/lib/srs";
import { bumpActivity } from "@/lib/activity";
import { cn } from "@/lib/utils";

const SWIPE_THRESHOLD = 100;

interface ReviewCard {
  id: string;
  deckId: string;
  category: string;
  front: string;
  back: string;
  example?: string;
}

export function ReviewRunner({ cards }: { cards: ReviewCard[] }) {
  const [queue, setQueue] = useState<ReviewCard[] | null>(null);
  const [index, setIndex] = useState(0);
  const [flipped, setFlipped] = useState(false);
  const [stats, setStats] = useState({ known: 0, unknown: 0 });

  const x = useMotionValue(0);
  const rotate = useTransform(x, [-200, 0, 200], [-15, 0, 15]);
  const opacityLeft = useTransform(x, [-150, -30], [1, 0]);
  const opacityRight = useTransform(x, [30, 150], [0, 1]);

  // Build the global review queue once on mount.
  useEffect(() => {
    let cancelled = false;
    (async () => {
      const db = getDB();
      const states = await db.cardStates.toArray();
      if (cancelled) return;

      const stateMap = new Map(states.map((s) => [s.cardId, s]));
      const now = Date.now();

      // 1. Cards never seen (highest priority, then due cards, then everything
      //    else). buildReviewQueue handles ordering via box+due score.
      // 2. Filter to only cards that are due OR never seen. If none, fall back
      //    to the full set so the user can still review.
      const dueOrNew = cards.filter((c) => {
        const st = stateMap.get(c.id);
        return !st || st.nextDueAt <= now;
      });

      const source = dueOrNew.length > 0 ? dueOrNew : cards;
      const ordered = buildReviewQueue(source, stateMap, {
        includeNotDue: dueOrNew.length === 0,
        now,
      });
      setQueue(ordered);
    })();
    return () => {
      cancelled = true;
    };
  }, [cards]);

  const total = queue?.length ?? 0;
  const finished = queue !== null && index >= total;
  const current = queue && !finished ? queue[index] : null;

  async function handleAnswer(known: boolean) {
    if (!current) return;
    const db = getDB();
    const existing = await db.cardStates.get(current.id);
    const next = scheduleAfter(existing, current.id, current.deckId, known);
    await db.cardStates.put(next);
    await bumpActivity({ cardsReviewed: 1 });
    setStats((s) => ({
      known: s.known + (known ? 1 : 0),
      unknown: s.unknown + (known ? 0 : 1),
    }));
    setIndex((i) => i + 1);
    setFlipped(false);
    x.set(0);
  }

  function handleDragEnd(_: unknown, info: { offset: { x: number } }) {
    if (info.offset.x > SWIPE_THRESHOLD) {
      handleAnswer(false); // right = practice
    } else if (info.offset.x < -SWIPE_THRESHOLD) {
      handleAnswer(true); // left = know
    } else {
      x.set(0);
    }
  }

  function restart() {
    setIndex(0);
    setStats({ known: 0, unknown: 0 });
    setFlipped(false);
  }

  const progressPct = useMemo(
    () => (total ? Math.round((index / total) * 100) : 0),
    [index, total]
  );

  if (queue === null) {
    return (
      <>
        <PageHeader title="Review" back="/flashcards" />
        <div className="px-5 text-muted">Loading…</div>
      </>
    );
  }

  if (total === 0) {
    return (
      <>
        <PageHeader title="Review" back="/flashcards" />
        <div className="px-5 space-y-4 animate-fade-in">
          <Card>
            <div className="text-center py-6">
              <CheckCircle2 className="mx-auto text-success" size={36} />
              <div className="mt-3 text-2xl font-bold">All caught up!</div>
              <p className="mt-2 text-sm text-muted leading-relaxed">
                Nothing is due right now. Come back later when more cards are
                ready for review.
              </p>
            </div>
          </Card>
          <Link href="/flashcards">
            <Button size="lg" className="w-full" variant="secondary">
              Back to Flashcards
            </Button>
          </Link>
        </div>
      </>
    );
  }

  if (finished) {
    return (
      <>
        <PageHeader title="Session complete" back="/flashcards" />
        <div className="px-5 space-y-4 animate-fade-in">
          <Card>
            <div className="text-center py-3">
              <Sparkles className="mx-auto text-primary" size={28} />
              <div className="mt-3 text-3xl font-bold">
                {stats.known + stats.unknown}
              </div>
              <div className="text-sm text-muted mt-1">cards reviewed</div>
              <div className="mt-4 grid grid-cols-2 gap-3 text-sm">
                <div className="rounded-xl bg-success/10 p-3">
                  <div className="text-success font-bold text-xl">
                    {stats.known}
                  </div>
                  <div className="text-muted text-xs">Known</div>
                </div>
                <div className="rounded-xl bg-danger/10 p-3">
                  <div className="text-danger font-bold text-xl">
                    {stats.unknown}
                  </div>
                  <div className="text-muted text-xs">Need practice</div>
                </div>
              </div>
            </div>
          </Card>
          <div className="flex gap-3">
            <Button
              variant="secondary"
              size="lg"
              className="flex-1"
              onClick={restart}
            >
              <RotateCcw size={18} /> Again
            </Button>
            <Link href="/flashcards" className="flex-1">
              <Button size="lg" className="w-full">
                Done
              </Button>
            </Link>
          </div>
        </div>
      </>
    );
  }

  return (
    <>
      <PageHeader
        title="Review"
        subtitle={`${index + 1} / ${total}`}
        back="/flashcards"
      />
      <div className="px-5">
        <ProgressBar value={progressPct} />
      </div>

      <div className="px-5 mt-6">
        <div className="relative h-[440px] select-none">
          <AnimatePresence mode="popLayout">
            <motion.div
              key={current!.id}
              className="absolute inset-0"
              style={{ x, rotate }}
              drag="x"
              dragConstraints={{ left: 0, right: 0 }}
              onDragEnd={handleDragEnd}
              initial={{ opacity: 0, scale: 0.96 }}
              animate={{ opacity: 1, scale: 1 }}
              exit={{ opacity: 0, scale: 0.94 }}
              transition={{ type: "spring", stiffness: 250, damping: 24 }}
            >
              <button
                onClick={() => setFlipped((f) => !f)}
                className={cn(
                  "w-full h-full rounded-3xl border border-border p-6 text-left",
                  "flex flex-col bg-surface active:bg-surfaceHover transition-colors"
                )}
              >
                <div className="flex items-center justify-between text-xs">
                  <span className="font-semibold uppercase tracking-wider text-muted">
                    {flipped ? "Meaning" : "Phrase"}
                  </span>
                  <span className="px-2 py-0.5 rounded-full bg-primary/15 text-primary font-medium normal-case">
                    {current!.category}
                  </span>
                </div>

                <div className="flex-1 grid place-items-center text-center">
                  {!flipped ? (
                    <p className="text-4xl font-semibold leading-snug">
                      {current!.front}
                    </p>
                  ) : (
                    <div className="space-y-4">
                      <p className="text-3xl leading-relaxed">{current!.back}</p>
                      {current!.example && (
                        <p className="text-lg text-muted italic leading-relaxed">
                          “{current!.example}”
                        </p>
                      )}
                    </div>
                  )}
                </div>
              </button>

              <motion.div
                style={{ opacity: opacityLeft }}
                className="absolute top-6 left-6 px-3 py-1.5 rounded-lg bg-success/20 border border-success/40 text-success font-semibold text-sm"
              >
                I KNOW
              </motion.div>
              <motion.div
                style={{ opacity: opacityRight }}
                className="absolute top-6 right-6 px-3 py-1.5 rounded-lg bg-danger/20 border border-danger/40 text-danger font-semibold text-sm"
              >
                PRACTICE
              </motion.div>
            </motion.div>
          </AnimatePresence>
        </div>

        <div className="mt-6 flex gap-3">
          <Button
            variant="success"
            size="lg"
            className="flex-1"
            onClick={() => handleAnswer(true)}
          >
            <Check size={20} /> Know it
          </Button>
          <Button
            variant="danger"
            size="lg"
            className="flex-1"
            onClick={() => handleAnswer(false)}
          >
            <X size={20} /> Practice
          </Button>
        </div>
      </div>
    </>
  );
}
