import { notFound } from "next/navigation";
import {
  getDialogueScenario,
  getDialogueScenarios,
} from "@/lib/data";
import { ScenarioRunner } from "./ScenarioRunner";

export function generateStaticParams() {
  return getDialogueScenarios().map((s) => ({ scenarioId: s.id }));
}

export default function ScenarioPage({
  params,
}: {
  params: { scenarioId: string };
}) {
  const scenario = getDialogueScenario(params.scenarioId);
  if (!scenario) notFound();
  return <ScenarioRunner scenario={scenario} />;
}
