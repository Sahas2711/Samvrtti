import { SectionCard } from "@/components/SectionCard";
import { DemoResponse } from "@/types/demo";


export function ObligationsPanel({ data }: { data: DemoResponse }) {
  return (
    <SectionCard title="Obligation Extraction" eyebrow="Step 2">
      <div className="grid two">
        <div className="stack">
          {data.obligations.map((obligation) => (
            <article className="list-card" key={obligation.id}>
              <div className="pill-row">
                <span className={`pill ${obligation.status === "review_required" ? "warn" : "ok"}`}>
                  {obligation.status === "review_required" ? "Human review" : "Auto-cleared"}
                </span>
                <span className="pill neutral">{Math.round(obligation.confidence * 100)}% confidence</span>
              </div>
              <h3>{obligation.title}</h3>
              <p>{obligation.action}</p>
              <p className="muted">Actor: {obligation.actor}</p>
              <p className="muted">Deadline: {obligation.deadline}</p>
            </article>
          ))}
        </div>
        <div className="source-pane">
          <p className="eyebrow">Explainability</p>
          <h3>Paragraph-level provenance</h3>
          <p className="quote">“{data.obligations[0]?.provenance.source_quote}”</p>
          <p>{data.obligations[0]?.provenance.explanation}</p>
          {data.fallback_mode ? <p className="fallback-note">Using cached extraction from prior validated run.</p> : null}
        </div>
      </div>
    </SectionCard>
  );
}

