"use client";

import { useLiveQuery } from "dexie-react-hooks";
import { Flame, Target, BookOpenCheck, Layers } from "lucide-react";
import { getDB } from "@/lib/db";
import { Card, CardTitle, CardDescription } from "@/components/ui/Card";
import { ProgressBar } from "@/components/ui/ProgressBar";
import { daysAgoKey, todayKey } from "@/lib/utils";

interface TopicMeta {
  id: string;
  title: string;
  questionCount: number;
}

const DAYS_WINDOW = 14;

function computeStreak(activeDays: Set<string>): number {
  let streak = 0;
  for (let i = 0; i < 365; i++) {
    const key = daysAgoKey(i);
    if (activeDays.has(key)) streak += 1;
    else if (i === 0) {
      // Allow streak to start from yesterday if today is empty
      continue;
    } else break;
  }
  return streak;
}

export function ProgressDashboard({
  topics,
  totalFlashcards,
}: {
  topics: TopicMeta[];
  totalFlashcards: number;
}) {
  const data = useLiveQuery(async () => {
    if (typeof window === "undefined") return null;
    const db = getDB();
    const [attempts, qStats, daily, cards] = await Promise.all([
      db.quizAttempts.toArray(),
      db.questionStats.toArray(),
      db.dailyActivity.toArray(),
      db.cardStates.toArray(),
    ]);
    return { attempts, qStats, daily, cards };
  }, []);

  if (!data) {
    return <div className="px-5 text-muted">Loading…</div>;
  }

  const { attempts, qStats, daily, cards } = data;

  const totalQ = qStats.reduce((sum, s) => sum + s.attempts, 0);
  const totalCorrect = qStats.reduce((sum, s) => sum + s.correctAttempts, 0);
  const accuracy = totalQ ? Math.round((totalCorrect / totalQ) * 100) : 0;

  const activeDays = new Set(
    daily
      .filter(
        (d) =>
          d.quizQuestions > 0 || d.cardsReviewed > 0 || d.dialoguesReviewed > 0
      )
      .map((d) => d.dateKey)
  );
  const streak = computeStreak(activeDays);

  const topicAccuracy = topics
    .map((t) => {
      const stats = qStats.filter((s) => s.topicId === t.id);
      const seen = stats.length;
      const att = stats.reduce((sum, s) => sum + s.attempts, 0);
      const corr = stats.reduce((sum, s) => sum + s.correctAttempts, 0);
      const pct = att ? Math.round((corr / att) * 100) : null;
      return { ...t, attempts: att, correct: corr, pct, seen };
    })
    .filter((t) => t.attempts > 0);

  const weakTopics = [...topicAccuracy]
    .sort((a, b) => (a.pct ?? 100) - (b.pct ?? 100))
    .slice(0, 3);

  // Distribution across the 5 SRS boxes.
  const boxCounts = [0, 0, 0, 0, 0];
  for (const c of cards) {
    if (c.box >= 1 && c.box <= 5) boxCounts[c.box - 1] += 1;
  }
  const masteredCards = boxCounts[4];
  const seenCards = cards.length;
  const newCards = Math.max(totalFlashcards - seenCards, 0);
  const maxBox = Math.max(...boxCounts, newCards, 1);

  // Build daily chart for last DAYS_WINDOW days
  const dailyMap = new Map(daily.map((d) => [d.dateKey, d]));
  const chart: { key: string; total: number; label: string }[] = [];
  let maxTotal = 0;
  for (let i = DAYS_WINDOW - 1; i >= 0; i--) {
    const key = daysAgoKey(i);
    const d = dailyMap.get(key);
    const total =
      (d?.quizQuestions ?? 0) +
      (d?.cardsReviewed ?? 0) +
      (d?.dialoguesReviewed ?? 0);
    if (total > maxTotal) maxTotal = total;
    const dt = new Date(key);
    chart.push({ key, total, label: dt.toLocaleDateString("en", { weekday: "short" })[0] });
  }

  return (
    <div className="px-5 space-y-4 animate-fade-in">
      <div className="grid grid-cols-2 gap-3">
        <StatTile
          icon={<Target size={18} />}
          label="Accuracy"
          value={`${accuracy}%`}
          hint={`${totalQ} answers`}
        />
        <StatTile
          icon={<Flame size={18} />}
          label="Streak"
          value={`${streak}`}
          hint={streak === 1 ? "day" : "days"}
          tone="primary"
        />
        <StatTile
          icon={<BookOpenCheck size={18} />}
          label="Quiz attempts"
          value={`${attempts.length}`}
        />
        <StatTile
          icon={<Layers size={18} />}
          label="Cards"
          value={`${masteredCards}/${totalFlashcards}`}
          hint="mastered"
        />
      </div>

      <Card>
        <CardTitle>Flashcards by box</CardTitle>
        <CardDescription className="mt-0.5">
          Spaced-repetition distribution. Box 5 = mastered.
        </CardDescription>
        <div className="mt-4 grid grid-cols-6 gap-1.5">
          <BoxBar label="New" count={newCards} max={maxBox} tone="muted" />
          {boxCounts.map((count, i) => (
            <BoxBar
              key={i}
              label={`Box ${i + 1}`}
              count={count}
              max={maxBox}
              tone={i === 4 ? "success" : "primary"}
            />
          ))}
        </div>
        <div className="mt-3 grid grid-cols-6 gap-1.5 text-[10px] text-muted text-center">
          <span>not seen</span>
          <span>always</span>
          <span>2 days</span>
          <span>1 week</span>
          <span>2 weeks</span>
          <span>1 month</span>
        </div>
      </Card>

      <Card>
        <CardTitle>Last 14 days</CardTitle>
        <CardDescription className="mt-0.5">
          Quiz answers + cards + dialogues per day.
        </CardDescription>
        <div className="mt-4 flex items-end gap-1.5 h-28">
          {chart.map((d) => {
            const h = maxTotal ? (d.total / maxTotal) * 100 : 0;
            return (
              <div key={d.key} className="flex-1 flex flex-col items-center gap-1">
                <div className="w-full flex-1 flex items-end">
                  <div
                    className="w-full rounded-md bg-primary/60"
                    style={{ height: `${Math.max(h, d.total ? 6 : 2)}%`, opacity: d.total ? 1 : 0.25 }}
                    title={`${d.key}: ${d.total}`}
                  />
                </div>
                <span className="text-[10px] text-muted">{d.label}</span>
              </div>
            );
          })}
        </div>
        <div className="mt-2 text-xs text-muted">
          Today: {dailyMap.get(todayKey())?.quizQuestions ?? 0} quiz ·{" "}
          {dailyMap.get(todayKey())?.cardsReviewed ?? 0} cards ·{" "}
          {dailyMap.get(todayKey())?.dialoguesReviewed ?? 0} dialogues
        </div>
      </Card>

      <Card>
        <CardTitle>Weak spots</CardTitle>
        <CardDescription className="mt-0.5">
          Topics with the lowest accuracy.
        </CardDescription>
        <div className="mt-4 space-y-3">
          {weakTopics.length === 0 && (
            <p className="text-sm text-muted">
              No data yet. Answer a few quiz questions to surface weak topics.
            </p>
          )}
          {weakTopics.map((t) => (
            <div key={t.id}>
              <div className="flex justify-between text-sm">
                <span className="font-medium truncate pr-3">{t.title}</span>
                <span className="text-muted">{t.pct}%</span>
              </div>
              <div className="mt-1.5">
                <ProgressBar
                  value={t.pct ?? 0}
                  tone={
                    (t.pct ?? 0) < 60
                      ? "danger"
                      : (t.pct ?? 0) < 80
                        ? "primary"
                        : "success"
                  }
                />
              </div>
              <div className="mt-1 text-xs text-muted">
                {t.correct}/{t.attempts} correct
              </div>
            </div>
          ))}
        </div>
      </Card>
    </div>
  );
}

function BoxBar({
  label,
  count,
  max,
  tone,
}: {
  label: string;
  count: number;
  max: number;
  tone: "primary" | "success" | "muted";
}) {
  const heightPct = (count / Math.max(max, 1)) * 100;
  const colorClass =
    tone === "success"
      ? "bg-success"
      : tone === "muted"
        ? "bg-border"
        : "bg-primary/70";
  return (
    <div className="flex flex-col items-center gap-1">
      <div className="w-full h-16 flex items-end">
        <div
          className={"w-full rounded-md " + colorClass}
          style={{
            height: `${Math.max(heightPct, count ? 8 : 2)}%`,
            opacity: count ? 1 : 0.3,
          }}
          title={`${label}: ${count}`}
        />
      </div>
      <div className="text-[10px] text-muted">{label}</div>
      <div className="text-xs font-semibold">{count}</div>
    </div>
  );
}

function StatTile({
  icon,
  label,
  value,
  hint,
  tone,
}: {
  icon: React.ReactNode;
  label: string;
  value: string;
  hint?: string;
  tone?: "primary";
}) {
  return (
    <div className="rounded-2xl bg-surface border border-border p-4">
      <div
        className={
          "inline-flex items-center gap-1.5 text-xs uppercase tracking-wider font-semibold " +
          (tone === "primary" ? "text-primary" : "text-muted")
        }
      >
        {icon}
        {label}
      </div>
      <div className="mt-2 text-2xl font-bold">{value}</div>
      {hint && <div className="text-xs text-muted mt-0.5">{hint}</div>}
    </div>
  );
}
