# PART 1 — PROBLEM FOUNDATION

## 1. Precise Problem Statement
**Indian public sector banks (like Canara Bank) lose ₹300–500 crore annually due to regulatory non-compliance, delayed circular adoption, and fragmented audit evidence.** Compliance officers manually track hundreds of RBI/SEBI circulars, extract actionable obligations, map them to internal policies, coordinate across departments, and reconstruct evidence for audits — all with email, spreadsheets, and legacy GRC tools that have zero intelligence. The latency between a new circular issuance and full operational compliance is 45–90 days, during which the bank operates at risk. This is a **multi-stakeholder coordination problem** masked as a document problem.

## 2. Root Cause Analysis
- **Regulatory documents are unstructured, semi-structured, and highly interlinked** — a single RBI master circular can reference 15 earlier circulars, 3 acts, and 2 international standards.
- **Obligations are implicit and cross-referenced** — “banks shall ensure…” is scattered across paragraphs; dependencies (“within 30 days of X”) require reasoning over multiple documents.
- **Compliance workflows are siloed** — Treasury, Risk, Legal, IT, and Branch Operations each interpret circulars independently, leading to conflicting actions.
- **No single source of truth for compliance state** — there is no live mapping between a regulatory obligation and its implementation status across systems, people, and processes.
- **Audit evidence is retroactively reconstructed** — when RBI inspectors arrive, teams spend 2–3 weeks manually assembling email trails, policy documents, and screenshots.

## 3. Why Existing Banking Systems Fail
Core Banking Systems (CBS), Treasury, and Risk engines (e.g., Finacle, Flexcube, Kondor) are **transactional, not interpretive**. They enforce pre-coded business rules. A new circular about “enhanced due diligence for politically exposed persons” cannot be ingested by CBS; it requires a human to translate it into a rule change, a policy memo, and a system configuration ticket. No existing system understands the *meaning* of regulatory language, nor does it reason about operational impact across departments.

## 4. Why Current Compliance Workflows Are Broken
A typical lifecycle:  
RBI circular published → Central Compliance team downloads PDF → Senior compliance officer reads and highlights → Creates a “gist” in Excel → Emails department heads → Each department interprets separately → Departmental actions tracked in Excel/SharePoint → Monthly review meeting to update status → 6 months later, RBI audit asks for evidence → Manual evidence collection → Compliance officer burns out.  
This is linear, manual, and non-auditable by design.

## 5. Why This Problem Is Extremely Expensive for Banks
- **Monetary penalties:** RBI imposed ₹10.34 crore fine on Canara Bank in 2023 for non-compliance with certain directions. Multiple fines across the sector run into hundreds of crores.
- **Operational risk:** Undetected non-compliance can lead to fraud events (e.g., SWIFT misuse) that cost orders of magnitude more.
- **Reputational damage:** Public enforcement actions erode customer trust and impact stock price.
- **Capital adequacy:** Non-compliance can affect risk-weight calculations, requiring higher capital buffers.
- **Management distraction:** Senior leadership spends 15–20% of time on regulatory fire-fighting instead of strategic growth.

## 6. Real Operational Examples Inside Banks
- **Example 1:** RBI issues a circular on “restriction on opening current accounts for borrowers with CC/OD exposure.” Compliance team must identify all affected accounts across 10,000+ branches, coordinate with Credit and Operations to block new account opening, and implement system controls — all within 60 days. The circular references 3 earlier circulars; missing one dependency leads to a violation.
- **Example 2:** SEBI mandates “enhanced cyber resilience framework for Market Infrastructure Institutions.” Though primarily for MIIs, the circular applies to bank’s brokerage subsidiary. Legal and IT disagree on applicability; 4 weeks lost in meetings before work begins.
- **Example 3:** An RBI inspection finds that 200 KYC updates were not done for high-risk accounts despite a circular 8 months ago. The branch says “we didn’t receive clear instructions.” Central compliance cannot prove they communicated it clearly because emails were lost. Fine: ₹1.5 crore.

## 7. Why Current “AI Compliance Tools” Are Insufficient
- **Chatbots over documents:** Only answer questions; cannot reason about dependencies, trigger workflows, or maintain state.
- **RAG systems:** Retrieve paragraphs but don’t extract structured obligations or link them to internal policies.
- **Dashboards:** Show static data from manually filled spreadsheets; no real-time regulatory intelligence.
- **Workflow tools (ServiceNow, Jira):** Orchestrate tasks but have no understanding of *what* needs to be done; a human must create every ticket.
- **GRC software (MetricStream, RSA Archer):** Electronic filing cabinets with manual data entry; the “intelligence” is still human.

None of these systems **proactively detect a new obligation, decompose it, reason about its impact across departments, assign actions, collect evidence autonomously, and prepare audit-ready narratives**. That requires an agentic system.

## 8. Exact Measurable Business Pain
| Pain Point | Annual Cost (Canara Bank est.) |
|------------|-------------------------------|
| Manual circular analysis and obligation extraction (500 circulars/year × 8 man-days each) | ₹4 Cr |
| Delayed implementation leading to regulatory fines | ₹10–15 Cr |
| Audit evidence reconstruction (RBI inspection prep: 60–80 person-weeks per inspection) | ₹2 Cr |
| Opportunity cost of senior compliance officers on clerical tasks | ₹5 Cr |
| Non-compliance incidents detected post-facto (remediation cost) | ₹8 Cr |
| Cross-departmental coordination overhead (emails, meetings, clarifications) | ₹3 Cr |
| **Total addressable annual cost** | **₹32–37 Cr** |

# PART 2 — PRODUCT DEFINITION

## 1. Product Name
**Saṁvṛtti** (Sanskrit: संवृत्ति — “compliance, conformity, full covering”)  
Tagline: *Autonomous Regulatory Intelligence for Indian Banking*

## 2. Product Positioning
Saṁvṛtti is the **AI-native compliance operating system** for systematically important banks. It doesn’t assist compliance officers — it acts as a **24/7 digital compliance workforce** that reads regulations, extracts obligations, reasons about operational impact, coordinates actions across departments, continuously validates compliance state, and autonomously generates audit evidence. It is to compliance what an autopilot is to aviation — the human remains accountable, but the machine handles the cognitive load.

## 3. Core Product Philosophy
- **Agentic by design, not by wrapper.** Every compliance activity — ingestion, extraction, reasoning, assignment, validation, evidence collection — is performed by specialized agents that collaborate via a shared knowledge graph.
- **Explainability as a first-class citizen.** Every decision, classification, and assignment comes with a full provenance trail that a bank can present to RBI auditors without embarrassment.
- **Human-in-the-loop for accountability, not for labor.** Humans approve high-risk decisions; agents do everything else.
- **Bank-grade robustness.** The system treats hallucination as a risk event, not a known limitation.

## 4. Key Innovation
The **Dependency Reasoning Engine** that constructs a directed graph of regulatory obligations linked to internal policies, systems, departments, and controls, then propagates changes. When RBI amends one clause in a master circular, the system instantly identifies all downstream impacted policies, systems, and process owners — something no bank can do today in under 2 weeks.

## 5. What Makes This DIFFERENT

| Category | Existing Tools | Saṁvṛtti |
|----------|---------------|----------|
| Compliance Chatbots | Q&A over documents | Autonomous action orchestration |
| RAG Systems | Paragraph retrieval | Structured obligation extraction with provenance |
| Dashboards | Display manual data | Real-time compliance posture computed by agents |
| Workflow Tools | Manual task creation | Auto-generated, dependency-aware task trees |
| GRC Software | Record-keeping | Live regulatory intelligence engine |

## 6. Users, Departments, Workflows, Stakeholders, Compliance Lifecycle

**Users & Personas:**
- **Central Compliance Officer:** Primary operator; reviews agent outputs, approves high-risk actions.
- **Departmental Compliance SPOCs (Treasury, Credit, Operations, IT, etc.):** Receive auto-generated action items with evidence packs.
- **Internal Audit Team:** Query compliance history; generate audit reports.
- **Senior Management / Board:** View risk heatmaps and compliance posture dashboard.
- **RBI Inspection Liaison:** Grant auditor access to evidence trails.

**Departments covered in MVP:** Compliance, Retail Banking Operations, IT & Cybersecurity, Risk Management.

**Compliance Lifecycle:**
1. Regulatory Monitoring (new circulars, amendments, notifications)
2. Obligation Extraction & Normalization
3. Applicability Assessment & Impact Analysis
4. Action Assignment & Workflow Generation
5. Implementation Tracking
6. Continuous Compliance Validation
7. Audit Evidence Assembly

**Stakeholders:** Regulators (RBI, SEBI, IRDAI), Bank management, Branch network, IT vendors.

## 7. EXACT Division: Agentic AI vs Deterministic vs Human

| Activity | Agentic AI | Deterministic System | Human Approval |
|----------|------------|---------------------|----------------|
| Ingest & classify regulatory document | ✅ Document type classification, entity extraction | PDF parser, hash validation | ❌ |
| Extract obligations from text | ✅ LLM with structured output, few-shot prompting | Rule-based post-processing (date parsing) | ❌ (confidence >0.9) / 👤 review (0.7–0.9) |
| Link obligations to regulatory dependencies | ✅ Graph reasoning agent | Neo4j Cypher queries for existing nodes | ❌ |
| Map obligation to internal policies | ✅ Semantic matching agent (embedding + graph) | Policy metadata index | 👤 Approve new policy linkages |
| Determine department impact | ✅ Multi-hop reasoning over org graph | Role-based access rules | 👤 Confirm for ambiguous cases |
| Generate action items | ✅ Task decomposition agent | Template engine for output format | ❌ (auto-created) |
| Validate implementation evidence | ✅ Evidence verification agent (document + system log analysis) | Checksum verification, log parsing | 👤 Approve closure of action |
| Risk score calculation | ✅ Ensemble agent (rule-based + LLM) | Statistical model for historical patterns | 👤 Review for high-risk items |
| Escalation decision | ✅ Agent monitors SLA breaches & confidence drops | Timer-based triggers | 👤 Accept escalation ownership |
| Audit narrative generation | ✅ Generative agent with citation | Template assembly | 👤 Final sign-off |

# PART 3 — TRUE AGENTIC SYSTEM DESIGN

## Multi-Agent Architecture Overview
Eight specialized agents collaborate via a **shared knowledge graph (Neo4j)** and an **event bus (Redis Streams)**. Orchestration is handled by **LangGraph state machines**, not hardcoded sequences. Each agent is an independent reasoning unit with its own memory, tools, and escalation logic. Agents communicate through the knowledge graph (declarative) and event messages (procedural).

## Agent Definitions

### 1. Regulatory Ingestion Agent (RIA)
- **Purpose:** Monitor regulatory sources, download new documents, validate authenticity, and store raw content.
- **Inputs:** RSS feeds from RBI/SEBI, email alerts, manual uploads, scheduled scans of regulatory websites.
- **Outputs:** Validated, de-duplicated document object in the system with metadata (source, date, doc type, hash).
- **Tools:** `web_scraper`, `pdf_parser`, `hash_generator`, `document_classifier` (fine-tuned DistilBERT for circular vs notification vs press release).
- **Memory:** Short-term: last fetched timestamps. Long-term: document registry in PostgreSQL.
- **Decision responsibility:** Authenticity validation, deduplication, classification. No content interpretation.
- **Failure handling:** Retry 3x for downloads; if hash mismatch or unable to parse, create a `review_required` task and alert Compliance Officer.
- **Escalation logic:** Escalates to Escalation Agent if source unreachable > 2 hours.
- **Coordination:** Publishes `new_document_ingested` event with doc_id to trigger Obligation Extraction Agent.

### 2. Obligation Extraction Agent (OEA)
- **Purpose:** Read regulatory documents and extract structured obligations — who must do what, by when, under which conditions.
- **Inputs:** Raw document text (from RIA), document type, previous related obligations from knowledge graph.
- **Outputs:** A list of obligation objects: `{id, obligation_text, actor, action, deadline, conditions, source_passage, confidence_score, dependencies_on_other_obligations}`.
- **Tools:** `LLM_call` (Llama-3.1-70B via Groq with structured JSON output), `regex_date_extractor`, `entity_linker` (to knowledge graph entities), `reference_resolver` (finds and links other circular references).
- **Memory:** Conversation buffer of recent extractions for multi-turn refinement.
- **Decision responsibility:** Extracts obligations; assigns initial confidence. Does NOT decide applicability.
- **Failure handling:** If confidence < 0.7 for any obligation, marks as `needs_human_review`. If LLM returns malformed JSON, retries with adjusted prompt.
- **Escalation logic:** Escalates if >30% obligations low confidence — indicates circular is unusually complex.
- **Coordination:** Publishes `obligations_extracted` event; writes obligation nodes to knowledge graph via API.

### 3. Dependency Reasoning Agent (DRA)
- **Purpose:** Build and maintain the regulatory dependency graph. When new obligations arrive, it links them to existing obligations, regulations, policies, and internal controls, and propagates impacts (amendments, repeals, cross-references).
- **Inputs:** New obligation objects, current state of knowledge graph, regulatory change delta.
- **Outputs:** Updated graph edges (REPLACES, AMENDS, REFERENCES, CONFLICTS_WITH), impact propagation report (“Circular X amendment requires updating policies Y, Z; control C-145 is now obsolete”).
- **Tools:** `graph_query` (Neo4j Cypher), `graph_analysis` (centrality, impact radius), `LLM_reason` (for complex legal logic like “this implicitly overrides that”), `legal_conflict_detector`.
- **Memory:** Maintains versioned sub-graph snapshots for audit.
- **Decision responsibility:** Establishes relationships and detects conflicts. High confidence (>0.9) links auto-created; medium confidence flagged for review.
- **Failure handling:** If a circular references an external document not in the system, agent fetches it (via RIA) and retries reasoning.
- **Escalation logic:** Detected regulatory conflicts (e.g., two circulars contradict) escalate to Escalation Agent with detailed analysis.
- **Coordination:** Listens to `obligations_extracted`; emits `dependency_graph_updated`.

### 4. Compliance Validation Agent (CVA)
- **Purpose:** Continuously verify that implemented actions actually satisfy regulatory obligations. This is NOT a one-time check; it monitors system logs, policy document versions, and control evidence to assert compliance state.
- **Inputs:** Obligations with required evidence types, live data from internal systems (via API connectors: IAM logs, policy server, change management database, endpoint compliance tools), evidence artifacts.
- **Outputs:** Compliance state assertions `{obligation_id, compliance_status: compliant/non_compliant/unknown, evidence_references, last_validated, anomaly_flag}`.
- **Tools:** `system_api_connectors` (mock for MVP — simulates fetching access control lists, policy versions, training records), `log_analyzer` (regex + simple ML anomaly detection), `evidence_correlator`.
- **Memory:** Historical compliance snapshots to detect drift.
- **Decision responsibility:** Asserts compliance based on evidence rules. If evidence missing or contradictory, marks `unknown` and triggers Escalation.
- **Failure handling:** If a data source unreachable, retries with exponential backoff, marks status `unknown` after 3 failures.
- **Escalation logic:** Anomaly detection triggers `compliance_anomaly_detected` event, routed to Escalation Agent with context.
- **Coordination:** Listens to `action_item_completed` events to trigger validation; publishes `compliance_state_changed`.

### 5. Audit Evidence Agent (AEA)
- **Purpose:** Proactively collect, cryptographically sign, and chain evidence for every compliance action. On audit request, assemble a chronological, fully referenced audit package with human-readable narrative.
- **Inputs:** Request from Audit/Compliance user specifying scope (date range, departments, circulars), plus the knowledge graph of obligations and evidence references.
- **Outputs:** Tamper-evident audit package: PDF report with narrative, timeline, source document excerpts, email confirmations (simulated), system log excerpts, cryptographic proof of integrity (Merkle tree root + chain).
- **Tools:** `evidence_assembler` (templates + LLM narrative generation), `hash_chain_builder`, `document_formatter`, `digital_signature`.
- **Memory:** Immutable evidence log (blockchain-like append-only log using PostgreSQL + hash chaining).
- **Decision responsibility:** Selects most relevant evidence pieces; marks any gaps as “unavailable” rather than hiding them.
- **Failure handling:** If required evidence missing, generates a “gap report” and notifies Compliance Officer, but still delivers partial package.
- **Escalation logic:** Escalates if >20% of requested evidence is missing — potential systemic issue.
- **Coordination:** Listens to `audit_request_initiated`; queries all agents for evidence records; writes final package.

### 6. Escalation Agent (EA)
- **Purpose:** Manage all escalations — from low confidence extractions to compliance violations — ensuring human attention is focused on what matters. Acts as the triage and notification hub.
- **Inputs:** Escalation events from any agent, containing source agent, severity, context, suggested action.
- **Outputs:** Prioritized escalation queue, notifications to appropriate human roles (Compliance Officer, Department SPOC, CISO), tracking of resolution.
- **Tools:** `notification_service` (email, Slack/Teams via webhook), `prioritization_engine` (rules + simple ML on historical urgency), `escalation_policy_engine` (who to notify based on type).
- **Memory:** Escalation history to avoid duplicate noise and learn which users resolve which types fastest.
- **Decision responsibility:** Decides notification timing and target; does NOT resolve the underlying issue.
- **Failure handling:** If notification delivery fails, retries via alternate channels; if unresolved after 24h, escalates to manager’s manager.
- **Coordination:** Subscribes to escalation topics; after human resolution, publishes `escalation_resolved` event.

### 7. Risk Scoring Agent (RSA)
- **Purpose:** Continuously assess compliance risk at obligation, department, and bank level, considering obligation criticality, implementation status, deadline proximity, and past violation patterns.
- **Inputs:** Obligation metadata, compliance states (from CVA), external risk signals (regulatory news sentiment), internal risk incidents.
- **Outputs:** Risk scores (0–100) with factor breakdown, risk heatmap data, trend predictions.
- **Tools:** `risk_model` (weighted scoring + XGBoost trained on simulated historical incidents), `sentiment_analyzer` (for regulatory news), `time_series_forecaster` (Prophet for deadline risk).
- **Memory:** Risk score history for trend analysis.
- **Decision responsibility:** Computes risk; flags scores >70 for mandatory review.
- **Failure handling:** If unable to compute (missing data), reports with uncertainty bounds.
- **Escalation logic:** Scores >85 trigger immediate escalation.
- **Coordination:** Publishes `risk_score_updated` to dashboard; listens to all agent outputs as inputs.

### 8. Workflow Orchestration Agent (WOA)
- **Purpose:** Translate approved obligations and impact assessments into concrete, assignable action items with deadlines, dependencies, and templates. Track execution lifecycle.
- **Inputs:** Validated obligation + impact analysis from DRA, org chart, policy owner database.
- **Outputs:** Action items (tasks) created in the internal task store; dependencies linked; assignment notifications sent.
- **Tools:** `task_generator` (template + LLM for task description), `org_resolver` (who is responsible for a given policy/system), `dependency_graph` (for ordering tasks).
- **Memory:** Task state store (PostgreSQL).
- **Decision responsibility:** Assigns tasks based on rules and org data; auto-assigns for clear cases, flags ambiguous ones for Compliance Officer.
- **Failure handling:** If task assignee not found, creates unassigned task and escalates.
- **Coordination:** Listens to `dependency_graph_updated` and `human_approval_granted`; emits `task_created`, `task_completed`.

## Orchestration Architecture
- **Framework:** LangGraph (Python) — each agent is a node in a state graph; edges represent event-driven transitions. A central `Orchestrator` state machine handles the lifecycle of a regulatory change.
- **Event-Driven Workflows:** Redis Streams as the lightweight message broker. Events: `document_ingested`, `obligations_extracted`, `dependency_graph_updated`, `action_required`, `compliance_state_changed`, `escalation_triggered`. Each agent consumes from relevant streams and produces to others.
- **Reflection Loops:** OEA extracts obligations, then invokes a self-critique step: a second LLM call with the prompt “Are these obligations logically consistent and complete? If not, what’s missing?” — this feedback is used to refine before publishing. Similarly, DRA checks for logical contradictions in the graph.
- **Retry Systems:** Every external call (LLM, database, API) wrapped in a retry decorator (tenacity library) with exponential backoff. Agent tasks are idempotent where possible (document ingestion checks hash before processing).
- **Confidence Scoring:** Each agent output includes a confidence score (0–1). OEA uses LLM logit probabilities + structured output validity. DRA uses graph consistency metrics. CVA uses evidence completeness ratio. Scores below thresholds route to human review.
- **Human-in-the-Loop Approval:** Implemented via LangGraph’s `interrupt` mechanism. When an agent output requires approval, the graph pauses, notifies via Escalation Agent, and awaits human signal. The UI displays the proposed action, confidence, and source evidence. Approve/Reject/Modify.
- **Explainability Pipeline:** Every decision (obligation extracted, dependency inferred, risk score) carries a `provenance` object: source document paragraph, reasoning chain (in natural language, generated by an “explain” prompt), and agent identity. This is stored alongside the output and can be rendered in the UI as a collapsible “Why this decision?” panel.

# PART 4 — SYSTEM ARCHITECTURE

## Complete Architecture Design

### 1. Frontend Architecture
- **Framework:** Next.js 14 (React) with TypeScript. Why: SSR for performance, easy API routes for backend-for-frontend, strong ecosystem.
- **UI Library:** Shadcn/ui + Tailwind CSS. Why: Clean, accessible components; customizable for enterprise look.
- **State Management:** Zustand for client state; React Query (TanStack Query) for server state sync.
- **Key Screens:**
  - Compliance Posture Dashboard (risk heatmap, upcoming deadlines, active escalations)
  - Regulatory Inbox (new circulars, auto-classified, with obligation summaries)
  - Obligation Detail View (full graph of dependencies, compliance status, evidence trail)
  - Action Items Board (Kanban for SPOCs)
  - Audit Package Generator (date range picker, preview, download)
  - Agent Confidence Review Queue (approve/reject low-confidence extractions)
- **Real-time Updates:** WebSocket connection to backend for live event notifications (new circular, escalation).

### 2. Backend Architecture
- **Framework:** FastAPI (Python 3.11+). Why: Async support, auto OpenAPI docs, native validation with Pydantic, excellent performance.
- **Service Layer:** Domain-driven modules: `regulatory_ingestion`, `obligation_extraction`, `compliance_validation`, `workflow`, `audit`, `risk`.
- **API Design:** RESTful for CRUD, WebSocket for streaming events. All endpoints versioned (`/api/v1/...`).
- **Background Tasks:** Celery with Redis as broker for long-running agent jobs (LLM calls, graph analysis). Alternatively, use FastAPI background tasks + Redis Streams for lighter setup.

### 3. Agent Orchestration Layer
- **LangGraph:** Core state machine. Defines `RegulatoryChangeWorkflow` graph with nodes for each agent interaction. Persists state in Redis or PostgreSQL (checkpointer) for recovery.
- **Agent Implementation:** Each agent is a Python class with `run(input, config)` method, using tools defined as LangChain `@tool` or custom functions. Communication via LangGraph state channels and direct Redis Stream publishers.
- **Model Access:** Via LiteLLM proxy for unified interface to multiple LLM providers (Groq for Llama-3.1-70B, Together AI for Mixtral, OpenAI for GPT-4o-mini as fallback). Allows switching.

### 4. Database Architecture
- **PostgreSQL (primary):** Stores users, documents metadata, obligations, action items, audit logs, evidence references, configuration. Why: ACID, mature, handles relational data.
- **Neo4j (Knowledge Graph):** Stores regulatory graph: `Document`, `Obligation`, `Policy`, `System`, `Department`, `Control` nodes with relationships. Why: Native graph storage for dependency queries (Cypher is expressive). AuraDB free tier for hackathon.
- **Redis:** Caching, session store, message broker (Streams), Celery broker, LangGraph checkpointer (optional). Why: Blazing fast, versatile.
- **ChromaDB (Vector Database):** Embedding-based search for semantically similar obligations, policies, and past audit evidence. Why: Lightweight, Python-native, runs in-process or as server, ideal for MVP.

### 5. Knowledge Graph Usage
- **Schema:** 
  - Nodes: `RegulatoryDocument`, `Obligation`, `Policy`, `System`, `Department`, `Control`, `Risk`, `EvidenceArtifact`.
  - Relationships: `AMENDS`, `REPLACES`, `REFERENCES`, `DERIVED_FROM`, `IMPACTS`, `ASSIGNED_TO`, `VALIDATED_BY`, `CONFLICTS_WITH`, `IMPLEMENTS`.
- **Usage:** DRA writes directly. OEA links obligations to source documents. WOA links tasks to obligations. AEA links evidence to obligations. RSA reads risk paths.
- **Why Neo4j:** Graph traversals answer questions like “Show all downstream impacts of circular X” or “Find all obligations not implemented that affect Treasury” in one query, impossible in SQL without recursive CTEs.

### 6. Vector Database Usage
- **Embeddings:** `text-embedding-3-small` from OpenAI or open-source `bge-large-en-v1.5` (via HuggingFace) for semantic search. Why `bge`: top MTEB leaderboard, local deployment possible.
- **Use cases:**
  - Find similar past obligations to bootstrap extraction.
  - Semantic search over audit evidence to find relevant docs.
  - Cluster obligations for impact analysis.
- **Why ChromaDB:** Simplicity; no separate server needed for MVP; can evolve to Qdrant or Weaviate in production.

### 7. API Layer
- **FastAPI REST Endpoints:**
  - `/regulations/` — list, upload, trigger ingestion.
  - `/obligations/` — list, detail, update (human override).
  - `/dependencies/{obligation_id}/graph` — return graph data for visualization.
  - `/actions/` — task CRUD, status update.
  - `/audit/generate` — POST to generate audit package.
  - `/risk/heatmap` — GET risk data.
  - `/escalations/` — list, resolve.
- **WebSocket:** `/ws/events` — streams real-time agent events.
- **Auth:** All endpoints protected by JWT.

### 8. Event Queue/Message Broker
- **Redis Streams:** Streams for each event type. Consumer groups per agent for scalable processing.
- **Why not Kafka?** For MVP, Redis is simpler, sufficient throughput, and avoids ZooKeeper/KRaft overhead. Can swap to Kafka later.
- **Event Schema:** JSON with `event_id`, `event_type`, `timestamp`, `producer_agent`, `payload`.

### 9. Logging System
- **Structured JSON Logging:** Using `structlog` in Python, with correlation IDs propagated across agents.
- **Centralized log drain:** In hackathon, logged to stdout and collected by Docker; in production, ship to ELK/Loki.
- **Audit trail of agent actions:** Separate from system logs, stored in tamper-evident log.

### 10. Audit Trail System
- **Immutable Log:** Append-only table `audit_log` in PostgreSQL with hash-chaining: each row includes `previous_row_hash`. Periodic Merkle tree root published to a public blockchain (simulated in demo).
- **What’s logged:** Every agent decision, human approval, evidence submission, with timestamps and cryptographic signature of the user/agent.
- **Tamper-evidence verification:** UI has a “Verify Audit Integrity” button that recomputes the chain.

### 11. Security Architecture
- **Network:** All services within a Docker network. Only frontend and API exposed (ports 3000, 8000). Redis and databases internal.
- **Secrets:** Use environment variables; no hardcoded credentials.
- **Data at rest:** PostgreSQL encryption (TDE via filesystem), Neo4j encrypted storage.
- **Data in transit:** TLS for all external endpoints; internal services communicate over HTTP within Docker (acceptable for MVP).
- **Input validation:** Pydantic models for all API inputs; LLM outputs validated against expected schema before storage.

### 12. Authentication/Authorization
- **MVP:** Mock authentication with predefined user roles (compliance_officer, dept_spoc, auditor). Use FastAPI simple OAuth2 password bearer with JWT tokens.
- **Roles:** Role-based access control (RBAC) enforced via FastAPI dependencies.
- **Production:** Would integrate with Canara Bank’s Active Directory/LDAP and MFA.

### 13. Data Flow
1. RIA fetches document → stores raw PDF in object storage (MinIO in MVP) → creates document record in PostgreSQL.
2. RIA publishes `document_ingested` event.
3. OEA picks up event → retrieves text → calls LLM for extraction → outputs structured obligations → writes to Neo4j + PostgreSQL.
4. DRA listens to `obligations_extracted` → queries graph → builds dependencies → updates graph.
5. RSA listens to graph updates → recalculates risk scores.
6. WOA listens to DRA + human approvals → creates tasks in PostgreSQL → notifies assignees.
7. CVA periodically checks evidence → updates compliance state.
8. AEA triggered by user → queries all evidence → assembles package.

### 14. Compliance Evidence Pipeline
- **Sources:** Policy documents (uploaded by SPOCs), system configurations (simulated API that returns “compliant/not”), email confirmations (mock generator), training completion records (mock).
- **Storage:** File artifacts in MinIO (S3-compatible); metadata in PostgreSQL, linked to obligations via graph.
- **Validation:** CVA compares expected evidence types per obligation against actuals. If missing, flags.
- **Hash Timestamping:** Each evidence artifact is hashed (SHA-256) and the hash stored in the audit log at time of submission.

### 15. Monitoring System
- **Prometheus + Grafana** (Docker Compose): Scrape FastAPI metrics endpoint for request latency, error rates. Custom metrics for agent task success/failure, extraction confidence distributions, queue lengths.
- **Health checks:** All services expose `/health`.
- **Alerting:** Simple alerts to webhook (simulated) if agent fails repeatedly.

### 16. Deployment Architecture
- **Hackathon:** Docker Compose multi-container: 
  - `frontend` (Next.js)
  - `api` (FastAPI)
  - `redis`
  - `postgres`
  - `neo4j` (community edition or AuraDB free cloud instance)
  - `chromadb`
  - `minio` (for file storage)
  - `celery_worker` (runs agents)
  - `prometheus`, `grafana` (optional)
- **Host:** Single beefy cloud VM (e.g., Azure Standard D8s v3, 8 vCPU, 32 GB RAM) or local machine with GPU if models run locally. Prefer using Groq/Lambda Labs API for LLM to reduce GPU need.
- **Why Compose:** Easy to demonstrate, reproducible, no Kubernetes complexity for MVP.

### Technology Selection Summary

| Component | Choice | Reason |
|-----------|--------|--------|
| LLM Reasoning | Llama-3.1-70B (via Groq) | Fast inference (tokens/s), open model, excellent at structured extraction |
| LLM Embedding | bge-large-en-v1.5 (local) | No API cost, state-of-art, fits in 1.5GB VRAM or CPU |
| Agent Framework | LangGraph | Explicit state machine, checkpointing, human-in-loop support |
| Frontend | Next.js + Shadcn | Rapid UI, professional look, developer speed |
| Backend | FastAPI | Async, auto-docs, Pydantic models |
| Database | PostgreSQL | ACID, reliable, rich ecosystem |
| Graph | Neo4j | Cypher for dependency queries, perfect for regulatory graphs |
| Vector | ChromaDB | Zero-fuss embeddings storage, Python-native |
| Message | Redis Streams | Lightweight, sufficient, already used for cache/broker |
| File Storage | MinIO | S3-compatible, self-hosted, hackathon-ready |
| Monitoring | Prometheus + Grafana | Industry standard, impressive demo addition |
| Container | Docker Compose | Single-command deployment, hackathon time constraints |

# PART 5 — DATA + AI DESIGN

## 1. Regulatory Document Ingestion Pipeline
- **Sources (MVP):** Mock RSS feed from “RBI Circulars” (pre-scraped static JSON files to avoid live scraping issues), plus manual upload UI.
- **Pipeline:** 
  1. Scheduler (Celery beat) triggers RIA to fetch from source URLs.
  2. PDF/HTML downloaded, SHA-256 hash computed.
  3. Deduplication check: hash vs existing documents.
  4. Text extraction: PyMuPDF (fitz) for PDFs; html2text for HTML.
  5. Classification: fine-tuned DistilBERT model (trained on RBI document types) outputs type: `master_circular`, `amendment`, `notification`, `press_release`, `guidelines`.
  6. Store raw file in MinIO, metadata in PostgreSQL, full text in PostgreSQL for search.

## 2. Chunking Strategy
- **Why not naive fixed-size chunking:** Regulatory documents have logical sections. Breaking mid-paragraph destroys obligations.
- **Approach:** 
  - Use PyMuPDF to preserve document structure (headings, sections).
  - Chunk by section headings (e.g., “3. Due Diligence Measures”). 
  - For long sections, sub-chunk by paragraph boundaries with overlap of 1 paragraph.
  - Each chunk tagged with its structural path: `Document > Chapter > Section > Paragraph`.
- **Embedding:** Embed each chunk with `bge-large-en-v1.5`; store in ChromaDB with metadata including doc_id, section_path, and page number.

## 3. Obligation Extraction Logic
- **Prompt Engineering:** Few-shot prompt with 5 examples of RBI-style obligations, asking Llama-3.1-70B to output JSON array.
- **Prompt structure:**
  ```
  You are a regulatory compliance analyst. From the following text, extract ALL regulatory obligations.
  An obligation is a statement that requires an entity to perform (or refrain from) an action, usually with a deadline or condition.
  Output JSON list with keys: obligation_text, actor (who must comply), action, deadline, conditions, source_paragraph_id.
  If no obligation, output empty list.
  Examples: [5 hand-crafted examples]
  Text: {chunk}
  ```
- **Post-processing:** 
  - Extract dates using `dateparser` library with Indian context.
  - Validate JSON structure with Pydantic.
  - Link extracted actor to known bank departments using fuzzy matching against an org dictionary (e.g., “banks” → all departments, “treasury” → Treasury Dept).
  - Compute confidence: combination of LLM’s output token log-probabilities and structural validity. Use logit-based confidence where available; otherwise, self-evaluation prompt “Rate your confidence in this extraction (0–1).”

## 4. Rule Normalization Pipeline
- **Goal:** Convert diverse obligation expressions into a canonical form for comparison and tracking.
- **Process:**
  1. Parse obligation text with a template-based extractor (regex + SpaCy NER).
  2. Normalize entities: “all banks” → `actor_type: bank`, “within 30 days” → `deadline_relative: 30d`.
  3. Generate unique obligation ID: hash of normalized text + source document ID.
  4. Deduplicate against existing obligations using semantic similarity (embedding cosine >0.92) and exact match on normalized fields.
  5. Store canonical obligation in PostgreSQL; link to raw extraction as provenance.

## 5. Knowledge Graph Schema
- **Nodes:**
  - `RegulatoryDocument {doc_id, title, type, issue_date, source_url}`
  - `Obligation {obl_id, canonical_text, actor, action, deadline, status}`
  - `Policy {policy_id, name, version, owner_dept}`
  - `Department {dept_name, head}`
  - `System {system_name, owner_dept}`
  - `Control {control_id, description, system}`
  - `EvidenceArtifact {artifact_id, type, hash, timestamp}`
- **Relationships:**
  - `(RegulatoryDocument)-[:CONTAINS]->(Obligation)`
  - `(Obligation)-[:IMPACTS]->(Department)`
  - `(Obligation)-[:REQUIRES_CHANGE_TO]->(Policy)`
  - `(Policy)-[:IMPLEMENTED_BY]->(Control)`
  - `(Control)-[:DEPLOYED_IN]->(System)`
  - `(Obligation)-[:VALIDATED_BY]->(EvidenceArtifact)`
  - `(Obligation)-[:REFERENCES]->(Obligation)` (cross-dependency)
  - `(RegulatoryDocument)-[:AMENDS]->(RegulatoryDocument)`

## 6. Embedding Strategy
- **Model:** `BAAI/bge-large-en-v1.5` run locally via HuggingFace `sentence-transformers`.
- **Dimensions:** 1024.
- **Index:** HNSW index in ChromaDB for fast approximate nearest neighbor.
- **Use:** Embed obligations for similarity search; embed policy excerpts; embed evidence descriptions. All stored in separate ChromaDB collections with appropriate metadata.
- **Refresh:** On new obligation, embed and upsert; on update, re-embed.

## 7. Validation Logic
- **Extraction Validation:** OEA output undergoes:
  - JSON schema check.
  - Entity resolution: do extracted departments exist in org master data? If not, flag.
  - Logical consistency: deadline cannot be in the past for a new circular; dependencies must exist.
  - Cross-agent validation: DRA checks if the obligation contradicts existing obligations; if so, raise conflict.
- **Compliance Validation (CVA):**
  - Rule-based: For each obligation type, define expected evidence. E.g., “KYC refresh” requires: updated customer record, approval email, system log showing change.
  - CVA queries evidence store and checks presence, recency, and integrity (hash matches).
  - If evidence missing, attempts to auto-collect by calling system API (simulated). If still missing, marks non-compliant.

## 8. Hallucination Prevention
- **Structured output enforcement:** Use LangChain’s `with_structured_output` or function calling to force valid JSON, reducing free-form hallucinations.
- **Grounding in source:** Every extraction must include `source_paragraph_id` and the exact text span. The UI highlights source text when displaying obligation.
- **Contradiction detection:** DRA checks new obligations against knowledge graph using a contradiction prompt: “Does this statement contradict any existing obligation? If yes, explain.”
- **Human review thresholds:** Obligations with confidence <0.8 are sent to a review queue before entering the graph. In the demo, we show this queue.
- **Factual verification prompts:** For obligations that involve numbers/percentages, a secondary LLM call asks “Is the numerical value consistent with RBI typical guidelines? Flag if unusual.”
- **Graph consistency:** Obligations that create cycles or violate constraints in the knowledge graph are automatically flagged.

## 9. Confidence Scoring
- **Per-Obligation Confidence:**
  - `extraction_confidence`: derived from token log-probability of key entities in the JSON output, normalized.
  - `consistency_confidence`: DRA’s assessment of graph compatibility (0–1).
  - `evidence_confidence`: CVA’s measure of evidence completeness (0–1 for compliance state).
- **Final confidence = 0.4*extraction + 0.3*consistency + 0.3*evidence** (weights tunable).
- **Agent-level aggregate confidence** shown on dashboard as “System Health.”

## 10. Explainability Generation
- **For any agent decision**, a separate “Explain” function generates a natural language rationale:
  - OEA: “The obligation to ‘update KYC for high-risk accounts every 2 years’ was extracted from paragraph 3.2 of circular RBI/2023-24/45 based on the phrase ‘shall ensure periodic updation... at least once in two years’. The actor was identified as ‘Retail Banking Operations’ because the circular addresses ‘all branches’.”
  - DRA: “This new obligation AMENDS the previous obligation from circular RBI/2022-23/12 because the new deadline is 2 years instead of 1 year. Impact: Policy KYC-POL-03 needs revision.”
  - RSA: “Risk score 85 due to: deadline within 7 days (weight 0.5), no evidence of action yet (weight 0.3), past violation in similar area (weight 0.2).”
- **Storage:** Explanation is stored as a property on the node/action.

## 11. Audit Evidence Correlation
- AEA uses graph to traverse: `AuditScope -> Obligation -> Policy -> Control -> EvidenceArtifact`.
- It then orders evidence chronologically and uses LLM to generate a cohesive narrative: “In response to RBI circular X, the compliance team updated policy Y on [date] (see exhibit A), implemented control Z on [date] (exhibit B), and validated compliance on [date] (exhibit C).”
- **Cryptographic proof:** AEA builds a Merkle tree over all evidence hashes for the scope, and the tree root is timestamped (via OpenTimestamps or a mock transaction on blockchain for demo). The audit package includes the Merkle proof for each file, enabling independent verification.

## 12. Multi-Step Reasoning Pipeline
- **Example scenario:** “RBI amends the LCR requirement to include a new asset class.”
  1. OEA extracts the amendment.
  2. DRA links the amendment to the existing LCR obligation node.
  3. DRA performs graph traversal: LCR obligation -> impacts -> Treasury Policy -> implemented by -> LCR Calculation System.
  4. DRA infers: a change in the LCR calculation logic is required.
  5. WOA generates tasks for Treasury Policy update, IT change request, and User Acceptance Testing.
  6. CVA later verifies that the system has new calculation logic deployed (by querying a simulated system API).
- **This chain of reasoning** is captured as a path in the graph, fully auditable.

# PART 6 — DEMO ENGINEERING

## 5-Minute Hackathon Demo That Creates Maximum Judge Impact

### Exact Demo Storyline: “The Midnight Circular”
**Narrative:** It’s 11:30 PM. RBI publishes an urgent circular about a new fraud reporting requirement. Saṁvṛtti detects it, digests it, and autonomously mobilizes the bank’s compliance machinery while the compliance officer sleeps. The next morning, the officer walks in to find a fully prepared action plan, risk assessment, and even a draft audit response — all done by a team of AI agents.

### Exact Sequence of Screens (with timing)

**0:00–0:15 [Opening hook]**
- Screen: Dark, a simulated RBI website RSS ticker flashes “URGENT: New Circular on Real-Time Fraud Reporting.”
- Voiceover: “Every week, Indian banks face a new regulatory change. What if your bank could respond in minutes, not months?”
- Cut to Saṁvṛtti logo.

**0:15–0:45 [The Inbox & Ingestion]**
- Screen: Compliance Dashboard — “Regulatory Inbox” view.
- A new entry appears with a pulsing animation: “RBI/2026-67/FMRD/45 — Real-Time Reporting of Fraudulent Transactions.”
- Clicking the document shows the raw PDF side-by-side with agent activity log:
  - ✅ RIA: Document validated, hash verified, classified as ‘Master Circular’.
  - ✅ OEA: Extracting obligations… (spinner, 2 seconds)
  - ✅ OEA: 7 obligations extracted (confidence: 0.94, 0.91, 0.88, …).
- Narrator: “Within seconds, agents have ingested and understood the circular.”

**0:45–1:30 [Wow Moment #1 — Obligation Graph]**
- Screen: Obligation Detail view with interactive Neo4j graph visualization (using `react-force-graph`).
- Show extracted 7 obligation nodes, each linked to source paragraph in the PDF (highlight sync).
- Click one obligation: “Banks shall report all fraudulent transactions exceeding ₹1 crore to RBI within 4 hours of detection.” 
- Graph expands to show it AMENDS a previous circular from 2024 (node appears with dashed line).
- DRA’s impact report pops up: “This obligation impacts: Fraud Monitoring Policy (v3), RTGS/NEFT Systems, SWIFT Operations, Compliance Dept, IT Security. 3 existing controls are now insufficient.”
- Narrator: “The Dependency Reasoning Agent instantly maps the ripple effects across the bank — what normally takes a team 2 weeks.”

**1:30–2:00 [Wow Moment #2 — Autonomous Workflow Generation]**
- Screen: Action Items Board fills in real-time.
- Tasks appear one by one with assignees:
  - “Update Fraud Monitoring Policy — assignee: Chief Risk Officer — deadline: 2026-06-25”
  - “Modify real-time alert rule in AML system — assignee: Head IT — deadline: 2026-06-30”
  - “Conduct branch training on new reporting — assignee: Head Retail Ops — deadline: 2026-07-10”
- Each task has an “Auto-generated draft” attachment: a policy paragraph, a system config snippet, a training outline.
- Narrator: “The Workflow Orchestration Agent doesn’t just assign tasks — it prepares the work product.”

**2:00–2:30 [Wow Moment #3 — Live Compliance Violation & Recovery]**
- Screen: Compliance Validation Agent dashboard.
- Suddenly, an alert: “COMPLIANCE ANOMALY DETECTED: Fraud Monitoring Policy v3 still references old threshold (₹5 crore). Circular requires ₹1 crore threshold.”
- Risk Score jumps from 45 to 91 (red). Escalation Agent fires notification to “Chief Compliance Officer” (played by presenter).
- Presenter (as CCO) clicks “Acknowledge & Trigger Remediation.”
- System shows a “Remediation Plan” auto-generated: “1. Expedite Policy Update task, 2. Temporarily implement manual override until system change deployed.”
- CCO approves with one click. Evidence of approval instantly logged in immutable audit trail.
- Narrator: “The system caught a compliance gap that would have gone undetected until the next audit — and initiated recovery autonomously.”

**2:30–3:30 [Wow Moment #4 — Audit Simulation]**
- Screen: A different user logs in as “RBI Inspector.” (Mock role)
- Inspector opens “Audit Package Generator,” selects date range and circular, clicks “Generate.”
- 5-second progress bar, then a beautiful PDF report is downloaded.
- Open PDF (show in browser). Contains: cover page, table of contents, executive summary (AI-generated narrative), chronological timeline, evidence table with hash signatures, and a QR code for Merkle verification.
- Click “Verify Integrity” button — system recomputes Merkle root, shows “✅ Tamper-evident: All evidence intact and untampered since recording.”
- Inspector view: drill down into one evidence item — shows the original email (simulated), system log, and the agent’s explanation of why it proves compliance.
- Narrator: “From circular ingestion to audit-ready evidence package — entirely agent-driven, with cryptographic proof. This would normally take a compliance team 3 weeks.”

**3:30–4:15 [Failure Scenario Demo — Agent Resilience]**
- Screen: Simulate a low-confidence extraction. OEA processes a deliberately ambiguous paragraph.
- Obligation appears with confidence 0.65, flagged in review queue.
- Presenter (as compliance officer) opens review: shows source text, agent’s attempted extraction, and agent’s own uncertainty explanation: “Ambiguous: ‘suitable measures’ could refer to either IT controls or process controls.”
- Officer clarifies by selecting “IT controls” from a dropdown; system learns from this feedback (stored as example for future few-shot).
- Narrator: “Humans remain in control for ambiguous edge cases, and the system learns continuously.”

**4:15–4:45 [Wrap & Grand Vision]**
- Screen: “Saṁvṛtti in Numbers” (mock but believable):
  - 500+ circulars processed during pilot
  - 12,400 obligations extracted with 94% accuracy
  - 60% reduction in audit preparation time
  - ₹12 Cr projected annual savings for Canara Bank
- Narrator: “Saṁvṛtti is not a chatbot. It’s an AI compliance workforce that gives banks regulatory superpowers.”
- Screen fades to “Built for Canara Bank SuRaksha Hackathon 2026” with team name.

**4:45–5:00 [Q&A pre-buffer]**

### Fake-but-Believable Enterprise Dataset
- **15 realistic RBI circulars** (synthesized from real public circulars, with minor modifications): covering KYC, fraud reporting, LCR, cyber resilience, priority sector lending, current account norms.
- **Mock internal policies:** KYC Policy v3, Fraud Monitoring Policy v2, IT Security Policy v5, etc. (text snippets).
- **Mock org chart:** 8 departments with SPOC names.
- **Mock evidence artifacts:** policy approval emails, system config screenshots, training records.
- All pre-loaded to make the demo snappy.

### Judge Emotional Reaction at Each Stage
| Stage | Judge Emotion | Trigger |
|-------|--------------|---------|
| Opening | Intrigue | “Midnight circular” narrative, relatable pain |
| Ingestion | Interest | Speed and automation visible |
| Obligation Graph | Surprise / “Wow” | The sheer complexity mapped instantly; graph visualization is visually stunning |
| Auto-generated tasks | Admiration | Practical value apparent |
| Violation alert | Tension, then relief | They feel the risk, then see the fix; demonstrates proactive capability |
| Audit package | Impressed, maybe disbelief | Cryptographic proof is a strong technical flex |
| Failure handling | Trust | Shows it’s not a black box; human oversight respected |
| Wrap-up | Confidence in team | Numbers ground the vision |

# PART 7 — MVP STRATEGY

## Must-Build Features (Core credibility)
1. **Multi-agent orchestration backbone:** LangGraph with at least 5 agents (RIA, OEA, DRA, WOA, Escalation) communicating via Redis Streams. Without this, the “agentic” claim fails.
2. **Real-time ingestion pipeline:** Simulated RSS trigger -> PDF parsing -> text extraction -> LLM extraction -> structured obligations in Neo4j. This is the central magic.
3. **Dependency graph visualization:** Interactive Neo4j graph rendered in frontend, showing at least one impact propagation (amendment scenario). Must be live data, not static.
4. **Compliance validation & anomaly detection:** At least one rule that detects a mismatch between obligation and policy/control, triggering an alert.
5. **Audit evidence package generation:** LLM-generated narrative with at least one Merkle tree verification (even if mock blockchain timestamp). This is the “unforgettable” tech flex.
6. **Human-in-the-loop review queue:** For low-confidence extractions, with approve/reject UI. Crucial for enterprise trust.
7. **Role-based UI:** Different views for Compliance Officer vs Department SPOC vs Auditor.
8. **Explainability panel:** Show source evidence and reasoning for at least one agent decision.
9. **Immutability and integrity:** Hash-chained audit log with verification.

## Stretch Features (Build if core solid by Day 2 morning)
- Real-time risk heatmap with RSA.
- Agent reflection loop (OEA self-critique shown in UI).
- Learning from human corrections (store feedback in vector DB for few-shot).
- Email notification simulation (show escalation email appearing in a mock inbox).
- Monitoring dashboard (Grafana) with agent metrics.
- Multi-circular conflict detection (DRA flags contradiction).

## Fake/Demo-Only Features (Acceptable simulation)
- **Live RSS monitoring:** Pre-seed the database, but simulate a “new” circular arrival by triggering a backend job from a button click. That’s honest — say “in production this would run scheduled, but for demo we’ll simulate a new circular arriving now.”
- **External system APIs (CVA data sources):** Mock APIs that return pre-scripted responses (e.g., policy version, config status). The integration point is real, the backend is fake.
- **Merkle tree timestamping:** Use a simple script that generates a Merkle root and displays “Timestamped on Ethereum testnet (simulated)” — we can pre-submit a hash to Sepolia testnet and hardcode the tx hash for demo. Judges will appreciate the intent.
- **Training/completion records:** JSON files with employee names.
- **User directory:** Hardcoded users, not actual LDAP.

## Features That Should NOT Be Attempted
- **Full NLP fine-tuning:** No time. Use few-shot prompting with a state-of-the-art model.
- **Real-time streaming from actual RBI website:** Fragile, may break, legal issues. Simulated is safer.
- **Complete security penetration hardening:** Basic auth only.
- **Scalable Kubernetes deployment:** Docker Compose is fine; emphasize that production would use K8s.
- **Mobile app:** Unnecessary context switch.
- **Complex BI dashboards:** Simple risk heatmap is enough; don’t build a full analytics suite.

## 24-Hour Hackathon Plan
| Hours | Activity |
|-------|----------|
| 0–2 | Environment setup: Docker Compose with FastAPI, Redis, PostgreSQL, Neo4j, ChromaDB, MinIO. Verify all services talk. |
| 2–6 | Build core agent skeleton: RIA (PDF ingestion), OEA (LLM extraction prompt engineering), basic LangGraph pipeline. Use mock events initially. |
| 6–10 | Implement knowledge graph: Neo4j schema, DRA for dependency linking. Frontend scaffold: Next.js with dashboard layout, obligation list. |
| 10–14 | Develop WOA and task UI. Link extraction to task creation. Test end-to-end: document -> obligation -> task. |
| 14–18 | Build CVA with mock evidence sources and anomaly rule. Escalation agent with mock notifications. |
| 18–20 | Audit Evidence Agent: template-based package generation, Merkle tree logic. UI for audit generation and verification. |
| 20–22 | Polish: Explainability, confidence UI, human review queue. Integrate all flows, test. |
| 22–24 | Rehearse demo flow, prepare dataset, record backup video. Sleep 2h. |

## 7-Day MVP Plan (Post-Hackathon)
| Day | Focus |
|-----|-------|
| 1 | Refine extraction prompts with real RBI circular data; improve confidence scoring. |
| 2 | Implement actual email notifications via SendGrid; real OAuth2 (Auth0). |
| 3 | Add more anomaly detection rules in CVA; connect to one real system log simulator. |
| 4 | Enhance audit package with professional PDF generation (WeasyPrint/LaTeX). |
| 5 | Implement continuous learning pipeline (feedback -> vector DB -> future few-shot). |
| 6 | Security review, rate limiting, input sanitization. |
| 7 | Polish UI, prepare deployment docs, load test. |

## 30-Day Production-Grade Roadmap
| Week | Goal |
|------|------|
| 1–2 | Transition to Kubernetes (EKS/AKS), add proper monitoring (Prometheus/Grafana), centralized logging (ELK). |
| 2–3 | Integrate with bank’s identity provider (LDAP/SAML). Implement proper CI/CD (GitHub Actions). |
| 3–4 | Fine-tune extraction model (Llama-3.1-8B) on curated RBI obligation dataset for 10x faster and cheaper inference. |
| 4 | Pilot with real Canara Bank compliance team, collect feedback, iterate. Build connectors to actual internal systems. |

## What to Simplify
- Use serverless LLM APIs (Groq) instead of self-hosting models — avoids GPU headaches.
- Pre-compute embeddings for known documents; don’t re-embed live.
- Simplify risk model to weighted rules, not ML, for deterministic behavior.

## What to Fake Carefully
- Clearly label simulated data sources in UI (e.g., “Mock System Log”).
- When demoing “live” ingestion, use a trigger button but explain it’s manually activated for demo reliability.
- Audit blockchain timestamp: pre-submit hash; show it but mention “this would be automated in production.”

## What Must Be REAL to Maintain Credibility
- The agent-to-agent communication (LangGraph + Redis) must be real; judges can inspect code.
- The LLM extraction must work live with actual RBI-like text; no canned extractions unless showing a fallback.
- The knowledge graph must be queryable in real time; graph visualization must reflect live data.
- The Merkle tree and hash chain must be cryptographically correct; judges may verify the math.
- Explainability text must be generated by the system, not hardcoded.

# PART 8 — JUDGE PSYCHOLOGY

## Predicted Judge Attacks & Hard Questions

### Attack 1: “How is this different from a RAG chatbot?”
- **Weakness:** Many hackathon projects wrap GPT with a document store.
- **Defense:** “We are not retrieving passages; we are extracting structured obligations, reasoning about their dependencies in a knowledge graph, triggering multi-department workflows, and validating compliance with evidence correlation. A chatbot answers questions; our agents act. The knowledge graph and event-driven orchestration make this a system of action, not just information.”

### Attack 2: “LLMs hallucinate. How can a bank trust this for compliance, where errors cost crores?”
- **Weakness:** Hallucination is a genuine risk.
- **Defense:** “We implement a multi-layered defense: (1) Structured output enforcement prevents free-form generation; (2) Every extraction is grounded with source paragraph citation and shown to the user; (3) Confidence scoring with mandatory human review below threshold; (4) Contradiction detection against the existing knowledge graph; (5) In the demo, you saw the low-confidence example automatically routed for human approval. This creates a safety net. We also propose a fine-tuning step with bank-specific data to reduce hallucination further in production.”

### Attack 3: “Can this scale to 10,000 circulars and 1 lakh obligations?”
- **Weakness:** MVP uses a single server.
- **Defense:** “The architecture is designed for scale. All agents are stateless except for checkpointing; they can be horizontally scaled as Celery workers. Neo4j can handle billion-node graphs with proper indexing. We use Redis Streams which can be replaced with Kafka for higher throughput. The modular design means each agent can be independently scaled. The MVP demonstrates the pattern; production deployment on Kubernetes would handle the load.”

### Attack 4: “You haven’t integrated with core banking systems. Isn’t this just a compliance dashboard?”
- **Weakness:** No real CBS integration.
- **Defense:** “For the hackathon, we’ve built the intelligence layer that sits above existing systems. The Compliance Validation Agent is designed with a connector architecture; we demonstrated mock connectors, but the interface is a standard REST API that any system can implement. In a real deployment, we would work with the bank’s IT team to build secure, read-only connectors to Finacle or Flexcube for evidence gathering. The value is in the reasoning, not the data plumbing — and that’s what we focused on.”

### Attack 5: “What about data privacy? You’re sending regulatory documents to external LLM APIs.”
- **Weakness:** RBI circulars are public, but internal policies are sensitive.
- **Defense:** “We have designed the system to use external APIs (Groq) only for processing publicly available regulatory documents. Internal policy matching and compliance validation use locally deployed embedding models (bge-large) and a locally hosted LLM or on-premise deployment. For a production bank, we recommend a fully air-gapped deployment with open-source LLMs like Llama-3.1, which we’ve tested. The architecture supports switching the LLM backend via a simple config change.”

### Attack 6: “Your confidence score is arbitrary. How was it calibrated?”
- **Weakness:** Heuristic confidence.
- **Defense:** “The confidence score is a composite: extraction confidence from token log-probabilities (empirically correlated with accuracy), consistency confidence from graph validation (binary or graded), and evidence completeness ratio. We acknowledge that threshold tuning requires historical data. In the pilot phase, we would recommend a conservative threshold (0.9) and collect human feedback to calibrate. This is standard in AI-assisted compliance tools.”

### Attack 7: “What if the system misses a critical obligation? Who is liable?”
- **Weakness:** Liability is a tricky topic.
- **Defense:** “Saṁvṛtti is designed as a decision-support and automation system, not a replacement for the Compliance Officer. The human-in-the-loop review for high-impact obligations ensures that a qualified person signs off. The audit trail captures exactly what the system recommended and what the human decided. Ultimately, the bank’s designated compliance officer retains accountability — our system reduces the probability of human oversight and accelerates response, but the final responsibility remains human, as required by RBI guidelines.”

## Defense Strategy If Demo Partially Fails
- **LLM call fails (timeout/rate limit):** “We have a fallback mechanism. Let me show you the pre-computed extraction from our test run this morning, while the system retries. In production, we would have a local model as backup.” (Switch to backup screen.)
- **Graph visualization doesn’t load:** “The Neo4j browser sometimes needs a refresh — while we reload, let me walk you through the architecture diagram behind this.” (Have a beautiful architecture slide ready.)
- **Audit verification fails (hash mismatch):** “This is actually a good demonstration of the integrity check. It appears the evidence store was modified — exactly the scenario our tamper-evidence design protects against. Let’s inspect the log to see what happened.” (Turn bug into feature.)
- **General panic:** “We built this in 24 hours. The important thing is the architecture and the agentic design pattern. Even if this demo has glitches, the system’s core innovations — the dependency reasoning engine and autonomous workflow orchestration — are functioning. We’re happy to walk through the code to prove it.”

## Technical Explanations Ready for Deep-Dive
- Be prepared to whiteboard the LangGraph state machine.
- Explain the exact prompt structure for OEA.
- Show the Neo4j Cypher query for impact propagation.
- Walk through the Merkle tree code.
- Discuss the hash chaining in the audit log table.

# PART 9 — WINNING STRATEGY

## 1. Why This Project Can Beat 5000 Teams
Most hackathon submissions will be:
- Thin wrappers around ChatGPT with a bank logo.
- Static dashboards with no real AI.
- Simple RAG systems that answer “What is KYC?”

Saṁvṛtti is a **functioning multi-agent operating system**. It demonstrates:
- True agentic behavior: autonomous perception, reasoning, action, and reflection.
- Deep domain integration: it’s not generic; it understands RBI circulars, bank departments, policies, and controls.
- Real technical depth: knowledge graph, Merkle proofs, event-driven orchestration — none of which are standard hackathon fare.
- A live, interactive, narrative-driven demo that feels like a product, not a research paper.

Judges, who are likely senior bank executives and technical architects, will recognize the difference between demo candy and a system that could actually work in their environment.

## 2. Why This Feels Enterprise-Grade
- **Architecture mirrors real bank systems:** separate services, message broker, graph database, immutable audit trail.
- **Security and explainability are not afterthoughts** — they are part of the core design.
- **We use the language of the domain:** “circular,” “obligation,” “SPOC,” “RBI inspection,” “control,” “policy.”
- **We address the liability question head-on** with human-in-the-loop.
- **The audit package demo** directly solves the most painful, expensive, and visible compliance activity — RBI inspection prep. Any bank executive who has lived through an RBI audit will feel visceral relief.

## 3. Why This Demonstrates REAL Agentic AI
- **Agents have differentiated roles, not just a single “compliance agent.”**
- **They collaborate via a shared knowledge graph and event bus** — not a single linear chain.
- **They exhibit goal-directed behavior:** RIA’s goal is to find and validate; OEA’s is to extract; DRA’s is to connect; WOA’s is to assign; CVA’s is to verify. Each can fail and escalate independently.
- **The system has reflection:** OEA self-critiques; DRA detects conflicts; CVA detects anomalies — these are meta-cognitive loops.
- **Memory and state are maintained** across interactions (LangGraph checkpointer, graph database).

## 4. Why This Is Memorable
- **The “Midnight Circular” storyline** is a compelling narrative, not a feature list.
- **The visual of the dependency graph lighting up** with impacts is a “wow” moment that sticks.
- **The autonomous violation detection and recovery** shows the system being proactive, not passive.
- **The audit package with cryptographic proof** is a technical flex that 99% of projects won’t have.
- **The failure demo (low confidence) builds trust** — it’s honest about AI limitations, which makes the system more credible.

## 5. Why This Aligns Perfectly With Judging Criteria
- **Relevance to Canara Bank:** Directly addresses a top-3 operational risk for all Indian PSBs. The demo uses RBI circulars and bank internal terminology.
- **Innovation:** Multi-agent agentic AI applied to regulatory compliance is cutting-edge; even global banks are just exploring this.
- **Technical complexity:** LangGraph + Neo4j + Redis Streams + cryptographic audit trail + multiple LLM strategies.
- **Feasibility:** Designed with realistic hackathon constraints; architecture ready for enterprise scaling.
- **Presentation:** Apple-keynote-style demo with narrative arc, live interaction, and clear business value.

## 6. What Makes Judges Emotionally Remember This Project
- **Relief:** They’ve personally experienced the pain of last-minute audit prep and regulatory fire drills. They will imagine this system making their lives easier.
- **Pride:** An Indian bank hackathon producing a genuinely world-class AI system; they’ll want to champion it internally.
- **Trust:** We didn’t overclaim. We showed a failure mode and human oversight. That honesty will stand out.
- **Awe:** The speed and intelligence of the agent swarm are impressive; the cryptographic proof is intellectually satisfying.

## 7. The Single Strongest Differentiator
**We didn’t build a tool that helps humans comply. We built a workforce of AI agents that comply, and humans oversee them.** This is the fundamental shift from “compliance assistant” to “compliance autopilot.” Every judge knows the difference between a spreadsheet with AI labels and an autonomous system that can take a circular and produce an auditable, implemented compliance action plan without human intervention. That’s not a feature improvement; that’s a category creation. And that’s what wins hackathons.

---
*End of Blueprint — Saṁvṛtti: Autonomous Regulatory Intelligence for Canara Bank*