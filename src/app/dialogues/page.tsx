import { getDialogueScenarios } from "@/lib/data";
import { PageHeader } from "@/components/ui/PageHeader";
import { ScenariosList } from "./ScenariosList";

export default function DialoguesPage() {
  const scenarios = getDialogueScenarios();
  const totalExchanges = scenarios.reduce(
    (sum, s) => sum + s.exchanges.length,
    0
  );
  return (
    <>
      <PageHeader
        title="Dialogues"
        subtitle={`${scenarios.length} scenarios · ${totalExchanges} exchanges`}
      />
      <ScenariosList
        scenarios={scenarios.map((s) => ({
          id: s.id,
          title: s.title,
          context: s.context,
          exchangeCount: s.exchanges.length,
        }))}
      />
    </>
  );
}
