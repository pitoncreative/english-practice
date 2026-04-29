import { getDB } from "@/lib/db";
import { todayKey } from "@/lib/utils";

type ActivityDelta = {
  quizQuestions?: number;
  quizCorrect?: number;
  cardsReviewed?: number;
  dialoguesReviewed?: number;
};

export async function bumpActivity(delta: ActivityDelta) {
  const db = getDB();
  const key = todayKey();
  await db.transaction("rw", db.dailyActivity, async () => {
    const existing = await db.dailyActivity.get(key);
    if (!existing) {
      await db.dailyActivity.put({
        dateKey: key,
        quizQuestions: delta.quizQuestions ?? 0,
        quizCorrect: delta.quizCorrect ?? 0,
        cardsReviewed: delta.cardsReviewed ?? 0,
        dialoguesReviewed: delta.dialoguesReviewed ?? 0,
      });
    } else {
      await db.dailyActivity.put({
        ...existing,
        quizQuestions: existing.quizQuestions + (delta.quizQuestions ?? 0),
        quizCorrect: existing.quizCorrect + (delta.quizCorrect ?? 0),
        cardsReviewed: existing.cardsReviewed + (delta.cardsReviewed ?? 0),
        dialoguesReviewed:
          existing.dialoguesReviewed + (delta.dialoguesReviewed ?? 0),
      });
    }
  });
}
