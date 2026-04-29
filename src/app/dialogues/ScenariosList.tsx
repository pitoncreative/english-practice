"use client";

import Link from "next/link";
import { ChevronRight, MessagesSquare } from "lucide-react";
import { useLiveQuery } from "dexie-react-hooks";
import { getDB } from "@/lib/db";
import { Card, CardDescription, CardTitle } from "@/components/ui/Card";

interface ScenarioSummary {
  id: string;
  title: string;
  context: string;
  exchangeCount: number;
}

export function ScenariosList({
  scenarios,
}: {
  scenarios: ScenarioSummary[];
}) {
  const progress = useLiveQuery(
    async () =>
      typeof window === "undefined" ? [] : getDB().dialogueProgress.toArray(),
    []
  );

  const byScenario = new Map<string, { gotIt: number; needPractice: number }>();
  for (const p of progress ?? []) {
    const cur = byScenario.get(p.scenarioId) ?? { gotIt: 0, needPractice: 0 };
    if (p.status === "got-it") cur.gotIt += 1;
    else cur.needPractice += 1;
    byScenario.set(p.scenarioId, cur);
  }

  if (scenarios.length === 0) {
    return (
      <div className="px-5 py-10 text-center text-muted">
        No scenarios yet. Add some to{" "}
        <code className="text-white">data/dialogues.json</code>.
      </div>
    );
  }

  return (
    <div className="px-5 space-y-3 animate-fade-in">
      {scenarios.map((s) => {
        const stat = byScenario.get(s.id);
        return (
          <Link key={s.id} href={`/dialogues/${s.id}`}>
            <Card className="active:bg-surfaceHover transition-colors">
              <div className="flex items-start gap-3">
                <div className="shrink-0 w-11 h-11 rounded-xl bg-primary/15 text-primary grid place-items-center">
                  <MessagesSquare size={20} />
                </div>
                <div className="flex-1 min-w-0">
                  <CardTitle>{s.title}</CardTitle>
                  <CardDescription className="mt-1 line-clamp-2">
                    {s.context}
                  </CardDescription>
                  <div className="mt-2 flex flex-wrap gap-2 text-xs">
                    <span className="px-2 py-0.5 rounded-full bg-surfaceHover text-muted">
                      {s.exchangeCount} exchanges
                    </span>
                    {stat?.gotIt ? (
                      <span className="px-2 py-0.5 rounded-full bg-success/15 text-success font-medium">
                        {stat.gotIt} got it
                      </span>
                    ) : null}
                    {stat?.needPractice ? (
                      <span className="px-2 py-0.5 rounded-full bg-primary/15 text-primary font-medium">
                        {stat.needPractice} to practice
                      </span>
                    ) : null}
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
