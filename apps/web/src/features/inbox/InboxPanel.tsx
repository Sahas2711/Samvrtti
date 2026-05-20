import { SectionCard } from "@/components/SectionCard";
import { DemoResponse } from "@/types/demo";


export function InboxPanel({ data }: { data: DemoResponse }) {
  return (
    <SectionCard title="Regulatory Inbox" eyebrow="Step 1">
      <div className="hero-doc">
        <div>
          <p className="muted">New circular</p>
          <h3>{data.document.title}</h3>
          <p>{data.document.summary}</p>
        </div>
        <div className="hero-doc-meta">
          <span>{data.document.doc_type.replace("_", " ")}</span>
          <span>{new Date(data.document.issued_at).toLocaleString()}</span>
          <span>{data.document.source}</span>
        </div>
      </div>
    </SectionCard>
  );
}

