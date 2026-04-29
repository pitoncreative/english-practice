import { notFound } from "next/navigation";
import { getFlashcardDeck, getFlashcardDecks } from "@/lib/data";
import { DeckRunner } from "./DeckRunner";

export function generateStaticParams() {
  return getFlashcardDecks().map((d) => ({ deckId: d.id }));
}

export default function DeckPage({ params }: { params: { deckId: string } }) {
  const deck = getFlashcardDeck(params.deckId);
  if (!deck) notFound();
  return <DeckRunner deck={deck} />;
}
