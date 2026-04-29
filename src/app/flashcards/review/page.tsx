import { getFlashcardDecks } from "@/lib/data";
import { ReviewRunner } from "./ReviewRunner";

export default function ReviewPage() {
  // Build a flat list of every card across every deck. The deck title is
  // preserved as a per-card category tag so the runner can display it.
  const cards = getFlashcardDecks().flatMap((deck) =>
    deck.cards.map((card) => ({
      id: `${deck.id}:${card.id}`,
      deckId: deck.id,
      category: deck.title,
      front: card.front,
      back: card.back,
      example: card.example,
    }))
  );

  return <ReviewRunner cards={cards} />;
}
