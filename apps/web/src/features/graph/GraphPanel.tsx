import { SectionCard } from "@/components/SectionCard";
import { DemoResponse } from "@/types/demo";


export function GraphPanel({ data }: { data: DemoResponse }) {
  const primary = data.impact_reports.find((report) => report.obligation_id === "obl_amendment") ?? data.impact_reports[0];

  return (
    <SectionCard title="Dependency Reasoning" eyebrow="Step 3">
      <div className="graph-shell">
        <div className="graph-node obligation">{primary?.obligation_id}</div>
        <div className="graph-links">
          {primary?.targets.map((target) => (
            <div className="graph-edge" key={target.id}>
              <span className="edge-label">{target.type.toUpperCase()}</span>
              <div className="graph-node target">
                <strong>{target.name}</strong>
                <span>{target.action_hint}</span>
              </div>
            </div>
          ))}
        </div>
      </div>
      <div className="impact-summary">
        <h3>Impact summary</h3>
        <p>{primary?.summary}</p>
      </div>
    </SectionCard>
  );
}

