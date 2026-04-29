import { QuizzesList } from "./QuizzesList";
import { getQuizTopics } from "@/lib/data";
import { PageHeader } from "@/components/ui/PageHeader";

export default function QuizzesPage() {
  const topics = getQuizTopics();
  const totalQuestions = topics.reduce((sum, t) => sum + t.questions.length, 0);
  return (
    <>
      <PageHeader
        title="Quizzes"
        subtitle={`${topics.length} topics · ${totalQuestions} questions`}
      />
      <QuizzesList
        topics={topics.map((t) => ({
          id: t.id,
          title: t.title,
          description: t.description,
          questionCount: t.questions.length,
        }))}
      />
    </>
  );
}
