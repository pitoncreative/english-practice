import Dexie, { type Table } from "dexie";

/* -------- Persisted records -------- */

export interface QuizAttempt {
  id?: number;
  topicId: string;
  startedAt: number;
  finishedAt: number;
  total: number;
  correct: number;
  // ids of incorrectly answered questions
  wrongQuestionIds: string[];
}

export interface QuestionStat {
  questionId: string; // primary key, "{topicId}:{questionId}"
  topicId: string;
  attempts: number;
  correctAttempts: number;
  lastSeenAt: number;
}

export type CardKnowledge = "known" | "unknown";

/**
 * Knowledge status of a card in the spaced-ranking system.
 *   new       — never seen (no cardStates record exists)
 *   unknown   — "Don't know"  · due every session (interval 0)
 *   hard      — "Hard"        · due after ~2 days (48h)
 *   known     — "Know"        · due after ~1 week (168h)
 *   mastered  — "Mastered"    · due after ~1 month (720h)
 */
export type CardStatus = "new" | "unknown" | "hard" | "known" | "mastered";

// Legacy four-grade model (pre-status). Kept only for migrating old records.
export type CardGrade = "again" | "hard" | "good" | "easy";

export interface CardState {
  cardId: string; // primary key, "{deckId}:{cardId}"
  deckId: string;
  // Current knowledge status (spaced-ranking system).
  status?: CardStatus;
  // When the card was last reviewed and when it next becomes due.
  lastSeenAt: number;
  nextDueAt: number;
  // Legacy fields (kept for backward compatibility / migration).
  grade?: CardGrade;
  box?: number;
  consecutiveKnown?: number;
  consecutiveUnknown?: number;
}

export interface DialogueProgress {
  exchangeId: string; // primary key, "{scenarioId}:{index}"
  scenarioId: string;
  status: "got-it" | "need-practice";
  userAnswer: string;
  updatedAt: number;
}

export interface DailyActivity {
  dateKey: string; // primary key, YYYY-MM-DD
  quizQuestions: number;
  quizCorrect: number;
  cardsReviewed: number;
  dialoguesReviewed: number;
}

export class AppDB extends Dexie {
  quizAttempts!: Table<QuizAttempt, number>;
  questionStats!: Table<QuestionStat, string>;
  cardStates!: Table<CardState, string>;
  dialogueProgress!: Table<DialogueProgress, string>;
  dailyActivity!: Table<DailyActivity, string>;

  constructor() {
    super("english-practice");
    this.version(1).stores({
      quizAttempts: "++id, topicId, startedAt",
      questionStats: "questionId, topicId",
      cardStates: "cardId, deckId, nextDueAt",
      dialogueProgress: "exchangeId, scenarioId",
      dailyActivity: "dateKey",
    });
  }
}

let _db: AppDB | null = null;
export function getDB(): AppDB {
  if (typeof window === "undefined") {
    throw new Error("DB is only available in the browser");
  }
  if (!_db) _db = new AppDB();
  return _db;
}
