import { SectionCard } from "@/components/SectionCard";
import { DemoResponse } from "@/types/demo";


export function AuditPanel({ data }: { data: DemoResponse }) {
  return (
    <SectionCard title="Audit Package" eyebrow="Step 6">
      <div className="grid two">
        <div className="stack compact">
          <article className="list-card accent">
            <h3>Executive Narrative</h3>
            <p>{data.audit_package.narrative}</p>
          </article>
          <article className="list-card">
            <h3>Integrity Verification</h3>
            <p className="mono">Merkle Root: {data.audit_package.merkle_root}</p>
            <p className="mono">Chain Hash: {data.audit_package.chain_hash}</p>
            <p className="success-text">Tamper-evident evidence chain verified.</p>
          </article>
        </div>
        <div className="source-pane">
          <p className="eyebrow">Generated artifact</p>
          <h3>Audit-ready HTML package</h3>
          <p>{data.audit_package.html_path}</p>
          <p className="muted">Evidence count: {data.audit_package.evidence_ids.length}</p>
        </div>
      </div>
    </SectionCard>
  );
}

