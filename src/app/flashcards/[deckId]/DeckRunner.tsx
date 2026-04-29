"use client";

import { useEffect, useMemo, useState } from "react";
import Link from "next/link";
import { motion, AnimatePresence, useMotionValue, useTransform } from "framer-motion";
import { Check, X, RotateCcw, Sparkles } from "lucide-react";
import type { FlashcardDeck } from "@/types";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import { PageHeader } from "@/components/ui/PageHeader";
import { ProgressBar } from "@/components/ui/ProgressBar";
import { getDB } from "@/lib/db";
import { buildReviewQueue, scheduleAfter } from "@/lib/srs";
import { bumpActivity } from "@/lib/activity";
import { cn } from "@/lib/utils";

const SWIPE_THRESHOLD = 100;

export function DeckRunner({ deck }: { deck: FlashcardDeck }) {
  const [queue, setQueue] = useState<typeof deck.cards | null>(null);
  const [index, setIndex] = useState(0);
  const [flipped, setFlipped] = useState(false);
  const [stats, setStats] = useState({ known: 0, unknown: 0 });

  const x = useMotionValue(0);
  const rotate = useTransform(x, [-200, 0, 200], [-15, 0, 15]);
  const opacityLeft = useTransform(x, [-150, -30], [1, 0]);
  const opacityRight = useTransform(x, [30, 150], [0, 1]);

  useEffect(() => {
    let cancelled = false;
    (async () => {
      const db = getDB();
      const states = await db.cardStates
        .where("deckId")
        .equals(deck.id)
        .toArray();
      if (cancelled) return;
      const stateMap = new Map(states.map((s) => [s.cardId.split(":")[1], s]));
      const ordered = buildReviewQueue(deck.cards, stateMap, {
        includeNotDue: true,
      });
      setQueue(ordered);
    })();
    return () => {
      cancelled = true;
    };
  }, [deck.id, deck.cards]);

  const total = queue?.length ?? 0;
  const finished = queue !== null && index >= total;
  const current = queue && !finished ? queue[index] : null;

  async function handleAnswer(known: boolean) {
    if (!current) return;
    const db = getDB();
    const fullId = `${deck.id}:${current.id}`;
    const existing = await db.cardStates.get(fullId);
    const next = scheduleAfter(existing, fullId, deck.id, known);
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
      handleAnswer(false); // right = need practice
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
        <PageHeader title={deck.title} back="/flashcards" />
        <div className="px-5 text-muted">Loading…</div>
      </>
    );
  }

  if (total === 0) {
    return (
      <>
        <PageHeader title={deck.title} back="/flashcards" />
        <div className="px-5 text-muted">No cards in this deck yet.</div>
      </>
    );
  }

  if (finished) {
    return (
      <>
        <PageHeader title="Session complete" subtitle={deck.title} back="/flashcards" />
        <div className="px-5 space-y-4 animate-fade-in">
          <Card>
            <div className="text-center py-3">
              <Sparkles className="mx-auto text-primary" size={28} />
              <div className="mt-3 text-3xl font-bold">{stats.known + stats.unknown}</div>
              <div className="text-sm text-muted mt-1">cards reviewed</div>
              <div className="mt-4 grid grid-cols-2 gap-3 text-sm">
                <div className="rounded-xl bg-success/10 p-3">
                  <div className="text-success font-bold text-xl">{stats.known}</div>
                  <div className="text-muted text-xs">Known</div>
                </div>
                <div className="rounded-xl bg-danger/10 p-3">
                  <div className="text-danger font-bold text-xl">{stats.unknown}</div>
                  <div className="text-muted text-xs">Need practice</div>
                </div>
              </div>
            </div>
          </Card>
          <div className="flex gap-3">
            <Button variant="secondary" size="lg" className="flex-1" onClick={restart}>
              <RotateCcw size={18} /> Again
            </Button>
            <Link href="/flashcards" className="flex-1">
              <Button size="lg" className="w-full">Done</Button>
            </Link>
          </div>
        </div>
      </>
    );
  }

  return (
    <>
      <PageHeader
        title={deck.title}
        subtitle={`${index + 1} / ${total}`}
        back="/flashcards"
      />
      <div className="px-5">
        <ProgressBar value={progressPct} />
      </div>

      <div className="px-5 mt-6">
        <div className="relative h-[420px] select-none">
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
                <div className="text-xs font-semibold uppercase tracking-wider text-muted">
                  {flipped ? "Meaning" : "Phrase"}
                </div>
                <div className="flex-1 grid place-items-center text-center">
                  {!flipped ? (
                    <p className="text-2xl font-semibold leading-snug">
                      {current!.front}
                    </p>
                  ) : (
                    <div className="space-y-4">
                      <p className="text-lg leading-relaxed">{current!.back}</p>
                      {current!.example && (
                        <p className="text-sm text-muted italic leading-relaxed">
                          “{current!.example}”
                        </p>
                      )}
                    </div>
                  )}
                </div>
                <div className="text-center text-xs text-muted">
                  Tap to flip · swipe ← know · swipe → practice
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
