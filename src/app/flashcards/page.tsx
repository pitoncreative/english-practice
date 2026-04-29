import { getFlashcardDecks } from "@/lib/data";
import { PageHeader } from "@/components/ui/PageHeader";
import { ReviewLanding } from "./ReviewLanding";

export default function FlashcardsPage() {
  const decks = getFlashcardDecks();
  const totalCards = decks.reduce((sum, d) => sum + d.cards.length, 0);

  // Flatten all cards with their deck metadata, used by the landing client
  // component to count what's new vs. due and pass through to the review runner.
  const allCards = decks.flatMap((deck) =>
    deck.cards.map((card) => ({
      id: `${deck.id}:${card.id}`,
      deckId: deck.id,
      deckTitle: deck.title,
    }))
  );

  return (
    <>
      <PageHeader
        title="Flashcards"
        subtitle={`${totalCards} cards · spaced repetition`}
      />
      <ReviewLanding cards={allCards} totalCards={totalCards} />
    </>
  );
}
