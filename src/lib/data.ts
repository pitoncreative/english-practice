import quizzesJson from "@/data/quizzes.json";
import flashcardsJson from "@/data/flashcards.json";
import dialoguesJson from "@/data/dialogues.json";
import type {
  QuizzesData,
  FlashcardsData,
  DialoguesData,
  QuizTopic,
  FlashcardDeck,
  DialogueScenario,
} from "@/types";

const quizzes = quizzesJson as QuizzesData;
const flashcards = flashcardsJson as FlashcardsData;
const dialogues = dialoguesJson as DialoguesData;

export function getQuizTopics(): QuizTopic[] {
  return quizzes.topics;
}

export function getQuizTopic(id: string): QuizTopic | undefined {
  return quizzes.topics.find((t) => t.id === id);
}

export function getFlashcardDecks(): FlashcardDeck[] {
  return flashcards.decks;
}

export function getFlashcardDeck(id: string): FlashcardDeck | undefined {
  return flashcards.decks.find((d) => d.id === id);
}

export function getDialogueScenarios(): DialogueScenario[] {
  return dialogues.scenarios;
}

export function getDialogueScenario(id: string): DialogueScenario | undefined {
  return dialogues.scenarios.find((s) => s.id === id);
}
