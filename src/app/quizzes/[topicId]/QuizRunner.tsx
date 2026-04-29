"use client";

import { useState, useMemo } from "react";
import Link from "next/link";
import { CheckCircle2, XCircle, RotateCcw } from "lucide-react";
import type { Letter, QuizTopic } from "@/types";
import { Button } from "@/components/ui/Button";
import { Card, CardTitle } from "@/components/ui/Card";
import { PageHeader } from "@/components/ui/PageHeader";
import { ProgressBar } from "@/components/ui/ProgressBar";
import { cn } from "@/lib/utils";
import { getDB } from "@/lib/db";
import { bumpActivity } from "@/lib/activity";

const LETTERS: Letter[] = ["A", "B", "C", "D"];

interface RunnerState {
  index: number;
  selected: Letter | null;
  answered: boolean;
  answers: { questionId: string; selected: Letter; correct: Letter }[];
  startedAt: number;
}

function letterFromOption(opt: string, idx: number): Letter {
  // Accepts "B. text" or just "text". Falls back to position.
  const m = opt.match(/^([A-D])[\.\)]/i);
  if (m) return m[1].toUpperCase() as Letter;
  return LETTERS[idx];
}

function stripPrefix(opt: string) {
  return opt.replace(/^[A-D][\.\)]\s*/i, "");
}

export function QuizRunner({ topic }: { topic: QuizTopic }) {
  const [state, setState] = useState<RunnerState>(() => ({
    index: 0,
    selected: null,
    answered: false,
    answers: [],
    startedAt: Date.now(),
  }));

  const total = topic.questions.length;
  const isFinished = state.index >= total;
  const current = isFinished ? null : topic.questions[state.index];

  const correctCount = state.answers.filter(
    (a) => a.selected === a.correct
  ).length;

  const wrong = useMemo(
    () =>
      state.answers
        .filter((a) => a.selected !== a.correct)
        .map((a) => topic.questions.find((q) => q.id === a.questionId)!)
        .filter(Boolean),
    [state.answers, topic.questions]
  );

  function pickAnswer(letter: Letter) {
    if (!current || state.answered) return;
    setState((s) => ({ ...s, selected: letter, answered: true }));
  }

  async function nextQuestion() {
    if (!current || !state.selected) return;
    const answer = {
      questionId: current.id,
      selected: state.selected,
      correct: current.correct,
    };
    const newAnswers = [...state.answers, answer];
    const isLast = state.index + 1 >= total;

    setState((s) => ({
      ...s,
      index: s.index + 1,
      selected: null,
      answered: false,
      answers: newAnswers,
    }));

    const db = getDB();
    const qKey = `${topic.id}:${current.id}`;
    const existingStat = await db.questionStats.get(qKey);
    await db.questionStats.put({
      questionId: qKey,
      topicId: topic.id,
      attempts: (existingStat?.attempts ?? 0) + 1,
      correctAttempts:
        (existingStat?.correctAttempts ?? 0) +
        (answer.selected === answer.correct ? 1 : 0),
      lastSeenAt: Date.now(),
    });

    await bumpActivity({
      quizQuestions: 1,
      quizCorrect: answer.selected === answer.correct ? 1 : 0,
    });

    if (isLast) {
      const correct = newAnswers.filter((a) => a.selected === a.correct).length;
      await db.quizAttempts.add({
        topicId: topic.id,
        startedAt: state.startedAt,
        finishedAt: Date.now(),
        total,
        correct,
        wrongQuestionIds: newAnswers
          .filter((a) => a.selected !== a.correct)
          .map((a) => a.questionId),
      });
    }
  }

  function restart() {
    setState({
      index: 0,
      selected: null,
      answered: false,
      answers: [],
      startedAt: Date.now(),
    });
  }

  if (total === 0) {
    return (
      <>
        <PageHeader title={topic.title} back="/quizzes" />
        <div className="px-5 text-muted">No questions in this topic yet.</div>
      </>
    );
  }

  if (isFinished) {
    const pct = Math.round((correctCount / total) * 100);
    return (
      <>
        <PageHeader title="Results" subtitle={topic.title} back="/quizzes" />
        <div className="px-5 space-y-4 animate-fade-in">
          <Card>
            <div className="text-center py-3">
              <div className="text-5xl font-bold">{pct}%</div>
              <div className="text-muted text-sm mt-1">
                {correctCount} / {total} correct
              </div>
            </div>
          </Card>

          {wrong.length > 0 && (
            <div>
              <h3 className="text-sm font-semibold text-muted uppercase tracking-wide px-1 mb-2">
                Mistakes ({wrong.length})
              </h3>
              <div className="space-y-3">
                {wrong.map((q) => (
                  <Card key={q.id}>
                    <p className="font-medium">{q.question}</p>
                    <p className="text-sm mt-2 text-success">
                      Correct: {q.correct}.{" "}
                      {stripPrefix(
                        q.options[LETTERS.indexOf(q.correct)] ?? ""
                      )}
                    </p>
                    <p className="text-sm mt-2 text-muted">{q.explanation}</p>
                  </Card>
                ))}
              </div>
            </div>
          )}

          <div className="flex gap-3 pt-2">
            <Button variant="secondary" size="lg" className="flex-1" onClick={restart}>
              <RotateCcw size={18} /> Try again
            </Button>
            <Link href="/quizzes" className="flex-1">
              <Button variant="primary" size="lg" className="w-full">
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
        title={topic.title}
        subtitle={`Question ${state.index + 1} of ${total}`}
        back="/quizzes"
      />
      <div className="px-5">
        <ProgressBar value={(state.index / total) * 100} />
      </div>
      <div className="px-5 mt-6 space-y-3 animate-fade-in">
        <Card className="bg-surface">
          <p className="text-lg font-medium leading-snug">{current!.question}</p>
        </Card>

        <div className="space-y-2">
          {current!.options.map((opt, idx) => {
            const letter = letterFromOption(opt, idx);
            const isSelected = state.selected === letter;
            const isCorrect = letter === current!.correct;
            const showState = state.answered;

            return (
              <button
                key={letter}
                onClick={() => pickAnswer(letter)}
                disabled={state.answered}
                className={cn(
                  "w-full text-left rounded-2xl border p-4 transition-all",
                  "flex items-start gap-3 active:scale-[0.99]",
                  !showState &&
                    "bg-surface border-border hover:bg-surfaceHover",
                  showState &&
                    isCorrect &&
                    "bg-success/15 border-success/50 text-white",
                  showState &&
                    !isCorrect &&
                    isSelected &&
                    "bg-danger/15 border-danger/50 text-white",
                  showState &&
                    !isCorrect &&
                    !isSelected &&
                    "bg-surface border-border opacity-60"
                )}
              >
                <div
                  className={cn(
                    "shrink-0 w-7 h-7 rounded-full grid place-items-center text-sm font-bold",
                    !showState && "bg-background border border-border",
                    showState && isCorrect && "bg-success text-white",
                    showState &&
                      !isCorrect &&
                      isSelected &&
                      "bg-danger text-white",
                    showState &&
                      !isCorrect &&
                      !isSelected &&
                      "bg-background border border-border"
                  )}
                >
                  {letter}
                </div>
                <span className="flex-1 leading-relaxed">{stripPrefix(opt)}</span>
                {showState && isCorrect && (
                  <CheckCircle2 size={20} className="text-success shrink-0" />
                )}
                {showState && !isCorrect && isSelected && (
                  <XCircle size={20} className="text-danger shrink-0" />
                )}
              </button>
            );
          })}
        </div>

        {state.answered && (
          <Card className="bg-surface/60 animate-slide-up">
            <CardTitle className="text-sm uppercase tracking-wide text-muted">
              Explanation
            </CardTitle>
            <p className="mt-2 text-sm leading-relaxed">{current!.explanation}</p>
          </Card>
        )}

        {state.answered && (
          <Button size="lg" className="w-full" onClick={nextQuestion}>
            {state.index + 1 >= total ? "Finish" : "Next question"}
          </Button>
        )}
      </div>
    </>
  );
}
