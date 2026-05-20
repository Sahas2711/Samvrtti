import { SectionCard } from "@/components/SectionCard";
import { DemoResponse } from "@/types/demo";


export function ReviewPanel({ data }: { data: DemoResponse }) {
  const reviewItem = data.obligations.find((obligation) => obligation.status === "review_required");

  return (
    <SectionCard title="Human Review Queue" eyebrow="Step 7">
      {reviewItem ? (
        <article className="list-card warning">
          <div className="pill-row">
            <span className="pill warn">Low confidence</span>
            <span className="pill neutral">{Math.round(reviewItem.confidence * 100)}% confidence</span>
          </div>
          <h3>{reviewItem.title}</h3>
          <p>{reviewItem.action}</p>
          <p className="quote">“{reviewItem.provenance.source_quote}”</p>
          <p>{reviewItem.provenance.explanation}</p>
          <div className="draft-box">Recommendation: Clarify whether the control should be technical, process-based, or both.</div>
        </article>
      ) : (
        <p>No review items pending.</p>
      )}
    </SectionCard>
  );
}

