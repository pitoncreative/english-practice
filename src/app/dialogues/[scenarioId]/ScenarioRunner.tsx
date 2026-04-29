"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { Eye, ThumbsUp, RefreshCw, ChevronRight } from "lucide-react";
import type { DialogueScenario } from "@/types";
import { Button } from "@/components/ui/Button";
import { Card, CardTitle } from "@/components/ui/Card";
import { PageHeader } from "@/components/ui/PageHeader";
import { ProgressBar } from "@/components/ui/ProgressBar";
import { getDB } from "@/lib/db";
import { bumpActivity } from "@/lib/activity";

export function ScenarioRunner({ scenario }: { scenario: DialogueScenario }) {
  const [index, setIndex] = useState(0);
  const [userAnswer, setUserAnswer] = useState("");
  const [revealed, setRevealed] = useState(false);
  const [previousStatus, setPreviousStatus] = useState<
    "got-it" | "need-practice" | null
  >(null);

  const total = scenario.exchanges.length;
  const isFinished = index >= total;
  const current = isFinished ? null : scenario.exchanges[index];
  const exchangeKey = current ? `${scenario.id}:${index}` : null;

  useEffect(() => {
    if (!exchangeKey) return;
    let cancelled = false;
    (async () => {
      const existing = await getDB().dialogueProgress.get(exchangeKey);
      if (cancelled) return;
      setUserAnswer(existing?.userAnswer ?? "");
      setPreviousStatus(existing?.status ?? null);
      setRevealed(false);
    })();
    return () => {
      cancelled = true;
    };
  }, [exchangeKey]);

  async function saveStatus(status: "got-it" | "need-practice") {
    if (!exchangeKey || !current) return;
    await getDB().dialogueProgress.put({
      exchangeId: exchangeKey,
      scenarioId: scenario.id,
      status,
      userAnswer,
      updatedAt: Date.now(),
    });
    await bumpActivity({ dialoguesReviewed: 1 });
    setIndex((i) => i + 1);
  }

  function restart() {
    setIndex(0);
    setRevealed(false);
    setUserAnswer("");
    setPreviousStatus(null);
  }

  if (total === 0) {
    return (
      <>
        <PageHeader title={scenario.title} back="/dialogues" />
        <div className="px-5 text-muted">No exchanges in this scenario yet.</div>
      </>
    );
  }

  if (isFinished) {
    return (
      <>
        <PageHeader title="Scenario complete" subtitle={scenario.title} back="/dialogues" />
        <div className="px-5 space-y-4 animate-fade-in">
          <Card>
            <div className="text-center py-3">
              <ThumbsUp className="mx-auto text-primary" size={28} />
              <div className="mt-3 text-2xl font-bold">Nice work</div>
              <p className="text-muted text-sm mt-2">
                You&apos;ve gone through all {total} exchange{total === 1 ? "" : "s"}.
              </p>
            </div>
          </Card>
          <div className="flex gap-3">
            <Button variant="secondary" size="lg" className="flex-1" onClick={restart}>
              <RefreshCw size={18} /> Restart
            </Button>
            <Link href="/dialogues" className="flex-1">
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
        title={scenario.title}
        subtitle={`Exchange ${index + 1} of ${total}`}
        back="/dialogues"
      />
      <div className="px-5">
        <ProgressBar value={(index / total) * 100} />
      </div>
      <div className="px-5 mt-6 space-y-4 animate-fade-in">
        <Card className="bg-primary/10 border-primary/30">
          <div className="text-xs uppercase tracking-wider text-primary font-semibold">
            Context
          </div>
          <p className="mt-2 text-sm leading-relaxed">{scenario.context}</p>
        </Card>

        <Card>
          <div className="text-xs uppercase tracking-wider text-muted font-semibold">
            Colleague says
          </div>
          <p className="mt-2 text-base leading-relaxed">{current!.question}</p>
        </Card>

        <div>
          <label className="block text-xs uppercase tracking-wider text-muted font-semibold mb-2 px-1">
            Your answer
          </label>
          <textarea
            value={userAnswer}
            onChange={(e) => setUserAnswer(e.target.value)}
            placeholder="Type how you would respond…"
            rows={5}
            className="w-full rounded-2xl bg-surface border border-border p-4 text-base leading-relaxed placeholder:text-muted focus:outline-none focus:border-primary"
          />
          {previousStatus && (
            <div className="mt-2 px-1 text-xs text-muted">
              Last time:{" "}
              <span
                className={
                  previousStatus === "got-it" ? "text-success" : "text-primary"
                }
              >
                {previousStatus === "got-it" ? "Got it" : "Need practice"}
              </span>
            </div>
          )}
        </div>

        {!revealed ? (
          <Button
            variant="secondary"
            size="lg"
            className="w-full"
            onClick={() => setRevealed(true)}
          >
            <Eye size={18} /> Show model answer
          </Button>
        ) : (
          <>
            <Card className="bg-success/10 border-success/30 animate-slide-up">
              <CardTitle className="text-success">Model answer</CardTitle>
              <p className="mt-2 leading-relaxed">{current!.modelAnswer}</p>
              {current!.tips.length > 0 && (
                <>
                  <div className="mt-4 text-xs uppercase tracking-wider text-muted font-semibold">
                    Tips
                  </div>
                  <ul className="mt-2 space-y-1.5">
                    {current!.tips.map((tip, i) => (
                      <li key={i} className="flex gap-2 text-sm">
                        <ChevronRight
                          size={16}
                          className="text-primary shrink-0 mt-0.5"
                        />
                        <span className="leading-relaxed">{tip}</span>
                      </li>
                    ))}
                  </ul>
                </>
              )}
            </Card>

            <div className="flex gap-3 pt-1">
              <Button
                variant="secondary"
                size="lg"
                className="flex-1"
                onClick={() => saveStatus("need-practice")}
              >
                Need practice
              </Button>
              <Button
                variant="success"
                size="lg"
                className="flex-1"
                onClick={() => saveStatus("got-it")}
              >
                Got it
              </Button>
            </div>
          </>
        )}
      </div>
    </>
  );
}
