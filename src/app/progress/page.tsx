import { PageHeader } from "@/components/ui/PageHeader";
import { getQuizTopics, getFlashcardDecks } from "@/lib/data";
import { ProgressDashboard } from "./ProgressDashboard";

export default function ProgressPage() {
  const topics = getQuizTopics().map((t) => ({
    id: t.id,
    title: t.title,
    questionCount: t.questions.length,
  }));
  const totalFlashcards = getFlashcardDecks().reduce(
    (sum, d) => sum + d.cards.length,
    0
  );
  return (
    <>
      <PageHeader title="Progress" subtitle="Your stats & weak spots." />
      <ProgressDashboard topics={topics} totalFlashcards={totalFlashcards} />
    </>
  );
}
