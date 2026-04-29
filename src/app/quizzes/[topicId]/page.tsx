import { notFound } from "next/navigation";
import { getQuizTopic, getQuizTopics } from "@/lib/data";
import { QuizRunner } from "./QuizRunner";

export function generateStaticParams() {
  return getQuizTopics().map((t) => ({ topicId: t.id }));
}

export default function TopicPage({
  params,
}: {
  params: { topicId: string };
}) {
  const topic = getQuizTopic(params.topicId);
  if (!topic) notFound();
  return <QuizRunner topic={topic} />;
}
