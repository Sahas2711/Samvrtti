export type Obligation = {
  id: string;
  title: string;
  actor: string;
  action: string;
  deadline: string;
  condition?: string | null;
  confidence: number;
  status: "ready" | "review_required";
  provenance: {
    paragraph_id: string;
    source_quote: string;
    explanation: string;
  };
};

export type DependencyLink = {
  source_id: string;
  target_id: string;
  relation: string;
  rationale: string;
};

export type ImpactReport = {
  obligation_id: string;
  summary: string;
  targets: Array<{
    type: "policy" | "department" | "system" | "control";
    id: string;
    name: string;
    owner?: string | null;
    action_hint?: string | null;
  }>;
};

export type ActionItem = {
  id: string;
  obligation_id: string;
  title: string;
  assignee: string;
  department: string;
  deadline: string;
  draft_artifact: string;
  status: "open" | "in_progress" | "completed";
};

export type ComplianceCheck = {
  id: string;
  obligation_id: string;
  status: "compliant" | "non_compliant" | "unknown";
  severity: "low" | "medium" | "high";
  summary: string;
  evidence_ids: string[];
  remediation: string[];
};

export type AgentRun = {
  id: string;
  agent: string;
  correlation_id: string;
  status: "started" | "completed" | "failed";
  message: string;
  metadata: Record<string, unknown>;
};

export type DemoResponse = {
  correlation_id: string;
  status: string;
  fallback_mode: boolean;
  document: {
    id: string;
    title: string;
    doc_type: string;
    issued_at: string;
    source: string;
    summary: string;
    document_text: string;
  };
  obligations: Obligation[];
  dependency_links: DependencyLink[];
  impact_reports: ImpactReport[];
  action_items: ActionItem[];
  validation_results: ComplianceCheck[];
  audit_package: {
    id: string;
    document_id: string;
    generated_at: string;
    narrative: string;
    evidence_ids: string[];
    merkle_root: string;
    chain_hash: string;
    html_path: string;
  };
  agent_runs: AgentRun[];
  generated_at: string;
};

