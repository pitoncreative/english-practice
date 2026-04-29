export type Letter = "A" | "B" | "C" | "D";

export interface QuizQuestion {
  id: string;
  question: string;
  options: string[];
  correct: Letter;
  explanation: string;
}

export interface QuizTopic {
  id: string;
  title: string;
  description: string;
  questions: QuizQuestion[];
}

export interface QuizzesData {
  topics: QuizTopic[];
}

export interface Flashcard {
  id: string;
  front: string;
  back: string;
  example?: string;
}

export interface FlashcardDeck {
  id: string;
  title: string;
  cards: Flashcard[];
}

export interface FlashcardsData {
  decks: FlashcardDeck[];
}

export interface DialogueExchange {
  question: string;
  modelAnswer: string;
  tips: string[];
}

export interface DialogueScenario {
  id: string;
  title: string;
  context: string;
  exchanges: DialogueExchange[];
}

export interface DialoguesData {
  scenarios: DialogueScenario[];
}
