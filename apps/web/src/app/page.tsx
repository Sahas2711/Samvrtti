"use client";

import { useState, useTransition } from "react";

import { InboxPanel } from "@/features/inbox/InboxPanel";
import { ObligationsPanel } from "@/features/obligations/ObligationsPanel";
import { GraphPanel } from "@/features/graph/GraphPanel";
import { TasksPanel } from "@/features/tasks/TasksPanel";
import { AuditPanel } from "@/features/audit/AuditPanel";
import { ReviewPanel } from "@/features/review/ReviewPanel";
import { runDemo } from "@/lib/api";
import { DemoResponse } from "@/types/demo";


export default function Page() {
  const [data, setData] = useState<DemoResponse | null>(null);
  const [useCached, setUseCached] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [isPending, startTransition] = useTransition();

  const onRunDemo = () => {
    setError(null);
    startTransition(async () => {
      try {
        const response = await runDemo(useCached);
        setData(response);
      } catch (caughtError) {
        setError(caughtError instanceof Error ? caughtError.message : "Unknown error");
      }
    });
  };

  const nonCompliant = data?.validation_results.find((item) => item.status === "non_compliant");

  return (
    <main className="page-shell">
      <section className="hero">
        <div className="hero-copy">
          <p className="eyebrow">Autonomous Regulatory Intelligence</p>
          <h1>Saṁvṛtti</h1>
          <p className="lead">
            Trigger one RBI-style circular and watch the system extract obligations, propagate impact, generate action
            items, detect a compliance gap, and assemble an integrity-ready audit package.
          </p>
          <div className="hero-actions">
            <button className="primary-btn" onClick={onRunDemo} disabled={isPending}>
              {isPending ? "Running agent workflow..." : "Trigger Midnight Circular"}
            </button>
            <label className="toggle">
              <input checked={useCached} onChange={(event) => setUseCached(event.target.checked)} type="checkbox" />
              <span>Use cached extraction fallback</span>
            </label>
          </div>
        </div>
        <div className="hero-metrics">
          <div className="metric-card">
            <span>Agentic flow</span>
            <strong>Ingest {"->"} Extract {"->"} Reason {"->"} Validate {"->"} Audit</strong>
          </div>
          <div className="metric-card">
            <span>Demo objective</span>
            <strong>Working live demo with graceful fallback</strong>
          </div>
        </div>
      </section>

      {error ? <div className="error-banner">Demo flow failed: {error}</div> : null}

      {data ? (
        <>
          <section className="timeline-bar">
            {data.agent_runs.map((run) => (
              <div className="timeline-pill" key={run.id}>
                <strong>{run.agent}</strong>
                <span>{run.message}</span>
              </div>
            ))}
          </section>

          {nonCompliant ? (
            <section className="alert-card">
              <p className="eyebrow">Critical anomaly</p>
              <h2>{nonCompliant.summary}</h2>
              <ul>
                {nonCompliant.remediation.map((step) => (
                  <li key={step}>{step}</li>
                ))}
              </ul>
            </section>
          ) : null}

          <InboxPanel data={data} />
          <ObligationsPanel data={data} />
          <GraphPanel data={data} />
          <TasksPanel data={data} />
          <AuditPanel data={data} />
          <ReviewPanel data={data} />
        </>
      ) : (
        <section className="empty-state">
          <p className="eyebrow">Demo status</p>
          <h2>Ready for the golden scenario</h2>
          <p>Use the trigger above to load the seeded RBI circular and run the full orchestration path.</p>
        </section>
      )}
    </main>
  );
}
