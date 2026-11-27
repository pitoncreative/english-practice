"use client";

import { useEffect, useMemo, useRef, useState } from "react";
import Link from "next/link";
import {
  motion,
  AnimatePresence,
  useMotionValue,
  useTransform,
} from "framer-motion";
import { Check, X, RotateCcw, Sparkles, CheckCircle2, Star, Clock } from "lucide-react";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { PageHeader } from "@/components/ui/PageHeader";
import { ProgressBar } from "@/components/ui/ProgressBar";
import { getDB, type CardState } from "@/lib/db";
import {
  buildQueue,
  summarizeQueue,
  gradeCard,
  getShufflePref,
  type Grade,
} from "@/lib/srs";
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

type GradeStats = Record<Grade, number>;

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

export function ReviewRunner({ cards }: { cards: ReviewCard[] }) {
  const [queue, setQueue] = useState<ReviewCard[] | null>(null);
  const baseQueue = useRef<ReviewCard[]>([]);
  const [nextDueAt, setNextDueAt] = useState<number | null>(null);
  const [index, setIndex] = useState(0);
  const [flipped, setFlipped] = useState(false);
  const [stats, setStats] = useState<GradeStats>({
    again: 0,
    hard: 0,
    know: 0,
    easy: 0,
  });

  const x = useMotionValue(0);
  const rotate = useTransform(x, [-200, 0, 200], [-15, 0, 15]);
  const opacityLeft = useTransform(x, [-150, -30], [1, 0]);
  const opacityRight = useTransform(x, [30, 150], [0, 1]);

  // Build the queue once on mount from the persisted card states.
  useEffect(() => {
    let cancelled = false;
    (async () => {
      let stateMap = new Map<string, CardState>();
      try {
        const states = await getDB().cardStates.toArray();
        stateMap = new Map(states.map((s) => [s.cardId, s]));
      } catch {
        /* ignore storage errors — treat everything as new */
      }
      if (cancelled) return;
      const now = Date.now();
      const ordered = buildQueue(cards, stateMap, {
        now,
        shuffle: getShufflePref(),
      });
      const summary = summarizeQueue(cards, stateMap, now);
      baseQueue.current = ordered;
      setNextDueAt(summary.nextDueAt);
      setQueue(ordered);
    })();
    return () => {
      cancelled = true;
    };
  }, [cards]);

  const total = queue?.length ?? 0;
  const finished = queue !== null && index >= total;
  const current = queue && !finished ? queue[index] : null;

  async function handleAnswer(grade: Grade) {
    if (!current) return;
    const card = current;
    setStats((s) => ({ ...s, [grade]: s[grade] + 1 }));
    setIndex((i) => i + 1);
    setFlipped(false);
    x.set(0);

    // Persist the new status. Failures must never block the next card.
    try {
      const db = getDB();
      const existing = await db.cardStates.get(card.id);
      const next = gradeCard(existing, card.id, card.deckId, grade);
      await db.cardStates.put(next);
      await bumpActivity({ cardsReviewed: 1 });
    } catch {
      /* ignore storage errors */
    }
  }

  function handleDragEnd(_: unknown, info: { offset: { x: number } }) {
    if (info.offset.x > SWIPE_THRESHOLD) {
      handleAnswer("again"); // right = don't know
    } else if (info.offset.x < -SWIPE_THRESHOLD) {
      handleAnswer("know"); // left = know
    } else {
      x.set(0);
    }
  }

  function restart() {
    setQueue(baseQueue.current);
    setIndex(0);
    setStats({ again: 0, hard: 0, know: 0, easy: 0 });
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
    const dueLabel = formatNextDue(nextDueAt, Date.now());
    return (
      <>
        <PageHeader title="Review" back="/flashcards" />
        <div className="px-5 space-y-4 animate-fade-in">
          <Card>
            <div className="text-center py-6">
              <CheckCircle2 className="mx-auto text-success" size={36} />
              <div className="mt-3 text-2xl font-bold">All caught up!</div>
              <p className="mt-2 text-sm text-muted leading-relaxed">
                {dueLabel ? (
                  <span className="inline-flex items-center gap-1">
                    <Clock size={14} /> Come back later — next cards due{" "}
                    {dueLabel}.
                  </span>
                ) : (
                  "No cards are due right now. Come back later."
                )}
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
                {stats.again + stats.hard + stats.know + stats.easy}
              </div>
              <div className="text-sm text-muted mt-1">cards reviewed</div>
              <div className="mt-4 grid grid-cols-2 gap-3 text-sm">
                <div className="rounded-xl bg-danger/10 p-3">
                  <div className="text-danger font-bold text-xl">
                    {stats.again}
                  </div>
                  <div className="text-muted text-xs">Don&apos;t know</div>
                </div>
                <div className="rounded-xl bg-amber-500/10 p-3">
                  <div className="text-amber-400 font-bold text-xl">
                    {stats.hard}
                  </div>
                  <div className="text-muted text-xs">Hard</div>
                </div>
                <div className="rounded-xl bg-success/10 p-3">
                  <div className="text-success font-bold text-xl">
                    {stats.know}
                  </div>
                  <div className="text-muted text-xs">Know</div>
                </div>
                <div className="rounded-xl bg-primary/10 p-3">
                  <div className="text-primary font-bold text-xl">
                    {stats.easy}
                  </div>
                  <div className="text-muted text-xs">Easy</div>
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
                KNOW
              </motion.div>
              <motion.div
                style={{ opacity: opacityRight }}
                className="absolute top-6 right-6 px-3 py-1.5 rounded-lg bg-danger/20 border border-danger/40 text-danger font-semibold text-sm"
              >
                DON&apos;T KNOW
              </motion.div>
            </motion.div>
          </AnimatePresence>
        </div>

        <div className="mt-6 grid grid-cols-2 gap-3">
          <Button
            variant="danger"
            size="lg"
            onClick={() => handleAnswer("again")}
          >
            <X size={20} /> Don&apos;t know
          </Button>
          <Button
            variant="secondary"
            size="lg"
            className="border-0 bg-amber-500/15 text-amber-400 hover:bg-amber-500/25"
            onClick={() => handleAnswer("hard")}
          >
            <RotateCcw size={20} /> Hard
          </Button>
          <Button
            variant="success"
            size="lg"
            onClick={() => handleAnswer("know")}
          >
            <Check size={20} /> Know
          </Button>
          <Button
            variant="primary"
            size="lg"
            onClick={() => handleAnswer("easy")}
          >
            <Star size={20} /> Easy
          </Button>
        </div>
        <p className="mt-3 text-center text-xs text-muted">
          Swipe left — Know · right — Don&apos;t know
        </p>
      </div>
    </>
  );
}
