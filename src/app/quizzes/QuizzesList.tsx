"use client";

import Link from "next/link";
import { useLiveQuery } from "dexie-react-hooks";
import { ChevronRight } from "lucide-react";
import { getDB } from "@/lib/db";
import { Card, CardDescription, CardTitle } from "@/components/ui/Card";
import { ProgressBar } from "@/components/ui/ProgressBar";
import { formatPercent } from "@/lib/utils";

export interface TopicSummary {
  id: string;
  title: string;
  description: string;
  questionCount: number;
}

export function QuizzesList({ topics }: { topics: TopicSummary[] }) {
  const attempts = useLiveQuery(
    async () => (typeof window === "undefined" ? [] : getDB().quizAttempts.toArray()),
    []
  );

  const statsByTopic = new Map<
    string,
    { attempts: number; bestPct: number; lastPct: number }
  >();
  for (const a of attempts ?? []) {
    const pct = a.total ? a.correct / a.total : 0;
    const cur = statsByTopic.get(a.topicId) ?? {
      attempts: 0,
      bestPct: 0,
      lastPct: 0,
    };
    cur.attempts += 1;
    cur.bestPct = Math.max(cur.bestPct, pct);
    cur.lastPct = pct;
    statsByTopic.set(a.topicId, cur);
  }

  if (topics.length === 0) {
    return (
      <div className="px-5 py-10 text-center text-muted">
        No quizzes yet. Add topics to{" "}
        <code className="text-white">data/quizzes.json</code>.
      </div>
    );
  }

  return (
    <div className="px-5 space-y-3 animate-fade-in">
      {topics.map((topic) => {
        const stat = statsByTopic.get(topic.id);
        const pct = stat ? Math.round(stat.bestPct * 100) : 0;
        return (
          <Link key={topic.id} href={`/quizzes/${topic.id}`}>
            <Card className="active:bg-surfaceHover transition-colors">
              <div className="flex items-start gap-3">
                <div className="flex-1 min-w-0">
                  <CardTitle>{topic.title}</CardTitle>
                  <CardDescription className="mt-1 line-clamp-2">
                    {topic.description}
                  </CardDescription>
                  <div className="mt-3 flex items-center gap-3 text-xs text-muted">
                    <span>{topic.questionCount} questions</span>
                    {stat ? (
                      <>
                        <span className="text-border">·</span>
                        <span>
                          Best{" "}
                          <span className="text-white font-medium">
                            {formatPercent(stat.bestPct * 100, 100)}
                          </span>
                        </span>
                        <span className="text-border">·</span>
                        <span>
                          {stat.attempts} {stat.attempts === 1 ? "try" : "tries"}
                        </span>
                      </>
                    ) : (
                      <span className="text-primary font-medium">New</span>
                    )}
                  </div>
                  <div className="mt-3">
                    <ProgressBar value={pct} />
                  </div>
                </div>
                <ChevronRight size={18} className="mt-1 text-muted shrink-0" />
              </div>
            </Card>
          </Link>
        );
      })}
    </div>
  );
}
