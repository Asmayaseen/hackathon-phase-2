# Evolution of Todo Constitution

<!--
Sync Impact Report - Version 1.0.0
─────────────────────────────────────────────────────────────────────────
Version Change: [NEW CONSTITUTION] → 1.0.0
Change Type: MAJOR (Initial constitution creation)
Date: 2025-12-25

Principles Defined:
✅ I. Spec-Driven Development Mandate
✅ II. Cloud-Native Architecture First
✅ III. Technology Stack Compliance
✅ IV. Security and Authentication
✅ V. Performance and Scalability
✅ VI. Code Quality and Testing Standards

Additional Sections Added:
✅ Technology Stack Constraints
✅ Development Workflow
✅ Patterns and Anti-Patterns
✅ Non-Functional Requirements
✅ Deployment Policies
✅ Governance

Templates Requiring Updates:
✅ .specify/templates/plan-template.md - Aligned with cloud-native and MCP patterns
✅ .specify/templates/spec-template.md - Aligned with stateless architecture requirements
✅ .specify/templates/tasks-template.md - Aligned with spec-driven workflow

Follow-up TODOs: None - All placeholders filled.
─────────────────────────────────────────────────────────────────────────
-->

## Core Principles

### I. Spec-Driven Development Mandate (NON-NEGOTIABLE)

**NO manual coding is permitted.** All code MUST be generated from complete, approved specifications following the mandatory workflow:

1. **Specify** → Define WHAT (requirements, acceptance criteria, user journeys)
2. **Plan** → Define HOW (architecture, components, interfaces)
3. **Tasks** → Define atomic, testable work units with acceptance criteria
4. **Implement** → Generate code via Claude Code from validated tasks

**Rules:**
- Every code change MUST map back to a validated task ID
- Every task MUST reference its parent spec and plan sections
- No feature implementation may begin without a complete specification
- All specifications MUST be stored in `/specs/<feature>/` with history preserved
- Prompt History Records (PHRs) MUST be created for every development session

**Rationale:** Spec-driven development ensures traceability, prevents scope creep, enables AI-native workflows, and creates reusable intelligence for future projects.

### II. Cloud-Native Architecture First

All design decisions MUST optimize for cloud-native deployment from Phase I onwards:

- **Stateless servers** → No in-memory sessions; all state persisted to database
- **Horizontal scalability** → Any server instance can handle any request
- **Event-driven architecture** → Decouple services via Kafka/Dapr pub/sub
- **Database as source of truth** → State survives server restarts
- **Microservices with loose coupling** → Services communicate via Dapr building blocks
- **Containerized from day one** → Docker containers, Helm charts, Kubernetes manifests

**Rationale:** Designing for cloud-native from the start prevents costly rewrites and ensures the application scales to production requirements.

### III. Technology Stack Compliance

The technology stack is **strictly defined per phase** and MUST NOT be substituted:

**Phase I (Console App):**
- Python 3.13+
- UV package manager
- In-memory storage (lists/dictionaries)
- Clean code principles

**Phase II (Web Application):**
- Frontend: Next.js 16+ (App Router), TypeScript, Tailwind CSS
- Backend: Python FastAPI, SQLModel ORM
- Database: Neon Serverless PostgreSQL
- Authentication: Better Auth with JWT tokens

**Phase III (AI Chatbot):**
- UI: OpenAI ChatKit
- AI Framework: OpenAI Agents SDK
- MCP Server: Official MCP SDK (Python)
- Architecture: Stateless chat endpoint with database-backed conversation state

**Phase IV (Local Kubernetes):**
- Containerization: Docker, Docker Desktop, Gordon AI agent
- Orchestration: Minikube, Kubernetes, Helm Charts
- AIOps: kubectl-ai, kagent

**Phase V (Cloud Deployment):**
- Event Streaming: Kafka (Strimzi/Redpanda) or equivalent Dapr pub/sub
- Distributed Runtime: Dapr (Pub/Sub, State, Service Invocation, Jobs API, Secrets)
- Cloud Platform: Azure AKS / Google GKE / Oracle OKE
- CI/CD: GitHub Actions

**Rationale:** Standardized stack ensures consistent learning outcomes, prevents bikeshedding, and aligns with hackathon evaluation criteria.

### IV. Security and Authentication

All phases from Phase II onwards MUST implement these security requirements:

- **JWT-based authentication** via Better Auth (frontend) and FastAPI middleware (backend)
- **User isolation** → Each user sees ONLY their own data; all queries filtered by `user_id`
- **Shared secret** → `BETTER_AUTH_SECRET` environment variable used by both frontend and backend
- **Token validation** → Every API request MUST include valid JWT in `Authorization: Bearer <token>` header
- **Token expiry** → Tokens auto-expire (e.g., 7 days); backend MUST verify expiry
- **No secrets in code** → All credentials via environment variables (`.env` files, Kubernetes secrets, Dapr secret stores)
- **API security** → 401 Unauthorized for missing/invalid tokens; 403 Forbidden for unauthorized resource access

**Rationale:** Security-by-design prevents data leaks, ensures compliance, and builds trust in multi-user systems.

### V. Performance and Scalability

All implementations MUST meet these performance standards:

- **Async/await patterns** → All I/O operations (database, HTTP, Kafka) MUST be non-blocking
- **Database connection pooling** → Reuse connections; configure max pool size
- **Stateless request handling** → No server-side state; enables horizontal pod autoscaling
- **Event streaming efficiency** → Kafka consumer groups for load distribution
- **Resource limits** → Kubernetes deployments MUST define CPU/memory requests and limits
- **Conversation state optimization** → Fetch only recent message history (e.g., last 20 messages)

**Benchmarks:**
- API response time: <500ms p95 for task CRUD operations
- Chatbot response: <2s p95 for AI responses (excluding OpenAI API latency)
- Database queries: <100ms p95 for indexed lookups

**Rationale:** Performance requirements ensure the system remains responsive under load and cost-effective in production.

### VI. Code Quality and Testing Standards

All code MUST adhere to these quality standards:

**Python (Backend, MCP Server):**
- Follow PEP 8 style guide
- Type hints required for all function signatures
- Pydantic models for request/response validation
- FastAPI dependency injection patterns
- Error handling: HTTPException with appropriate status codes

**TypeScript (Frontend):**
- Use Server Components by default; Client Components only when needed (interactivity)
- Tailwind CSS for styling (no inline styles)
- Centralized API client (`/lib/api.ts`)
- Component composition over prop drilling

**Testing Requirements:**
- **Phase I:** Manual testing with sample inputs (demo required)
- **Phase II:** API integration tests for all endpoints
- **Phase III:** End-to-end chatbot conversation tests (natural language → tool invocation → database update)
- **Phase IV-V:** Kubernetes health checks, readiness probes, smoke tests post-deployment

**Anti-Patterns (Forbidden):**
- Over-engineering: Do NOT add features beyond specification
- Premature optimization: Implement the simplest solution first
- Tight coupling: Services MUST NOT directly import each other's code
- Hardcoded values: Configuration MUST be externalized
- Synchronous blocking: All I/O MUST be async

**Rationale:** Code quality standards ensure maintainability, enable collaboration, and prevent technical debt.

## Technology Stack Constraints

### Monorepo Organization

```
hackathon-todo/
├── .specify/              # Spec-Kit Plus configuration
├── specs/                 # Feature specifications (history preserved)
├── history/
│   ├── prompts/          # PHR records (constitution, features, general)
│   └── adr/              # Architecture Decision Records
├── frontend/             # Next.js 16+ app
│   ├── CLAUDE.md        # Frontend-specific guidance
│   ├── app/             # Next.js App Router pages
│   ├── components/      # Reusable UI components
│   └── lib/             # API client, utilities
├── backend/              # FastAPI + MCP server
│   ├── CLAUDE.md        # Backend-specific guidance
│   ├── main.py          # FastAPI entry point
│   ├── models.py        # SQLModel database models
│   ├── routes/          # API route handlers
│   ├── mcp_server/      # MCP tools implementation
│   └── db.py            # Database connection
├── k8s/                  # Kubernetes manifests
│   ├── helm/            # Helm charts
│   └── dapr/            # Dapr component configurations
├── docker-compose.yml    # Local development orchestration
├── CLAUDE.md            # Root project guidance
└── README.md
```

### Database Schema Standards

All database models MUST use SQLModel and include:
- Primary key: `id` (auto-increment integer or UUID)
- Foreign keys: Properly indexed with ON DELETE CASCADE where appropriate
- Timestamps: `created_at` and `updated_at` (auto-managed)
- User isolation: `user_id` foreign key on all user-owned entities
- Indexes: On frequently queried columns (`user_id`, `completed`, `status`)

## Development Workflow

### Mandatory Spec-Driven Loop

1. **Write Constitution** → Define project principles (this document)
2. **Create Spec** (`/sp.specify`) → Capture WHAT needs to be built
   - User journeys
   - Acceptance criteria
   - Domain constraints
3. **Generate Plan** (`/sp.plan`) → Design HOW to build it
   - Component breakdown
   - API contracts
   - Data models
   - Sequence diagrams
4. **Break into Tasks** (`/sp.tasks`) → Create atomic work units
   - Task ID, description, acceptance criteria
   - Links to spec sections
   - Expected artifacts
5. **Implement** (`/sp.implement`) → Generate code via Claude Code
   - Reference task IDs in code comments
   - Validate against acceptance criteria
   - Create PHR for the session
6. **Review and Test** → Validate implementation
   - Run tests (if defined)
   - Manual demo of features
   - Update spec/plan if gaps discovered

### Prompt History Records (PHRs)

Every development session MUST produce a PHR:
- **Constitution changes** → `history/prompts/constitution/`
- **Feature work** → `history/prompts/<feature-name>/`
- **General tasks** → `history/prompts/general/`

PHRs capture:
- User input (verbatim)
- Agent response
- Files created/modified
- Tests run
- Outcomes and learnings

### Architecture Decision Records (ADRs)

When significant architectural decisions are made (typically during `/sp.plan`), an ADR MUST be created if ALL of these are true:
- **Impact:** Long-term consequences (framework choice, data model, API design, security pattern)
- **Alternatives:** Multiple viable options were considered
- **Scope:** Cross-cutting concern that influences system design

ADRs stored in `history/adr/` with sequential numbering.

## Patterns and Anti-Patterns

### Required Patterns

**Phase II-III: RESTful API Design**
```
GET    /api/{user_id}/tasks          → List all tasks
POST   /api/{user_id}/tasks          → Create task
GET    /api/{user_id}/tasks/{id}     → Get task details
PUT    /api/{user_id}/tasks/{id}     → Update task
DELETE /api/{user_id}/tasks/{id}     → Delete task
PATCH  /api/{user_id}/tasks/{id}/complete → Toggle completion
```

**Phase III: MCP Server Tools**
- `add_task(user_id, title, description)`
- `list_tasks(user_id, status)`
- `update_task(user_id, task_id, title, description)`
- `complete_task(user_id, task_id)`
- `delete_task(user_id, task_id)`

Each tool MUST:
- Accept `user_id` as first parameter (user isolation)
- Return structured responses with `task_id`, `status`, `title`
- Handle errors gracefully with descriptive messages

**Phase III: Stateless Chat Endpoint**
```python
@app.post("/api/{user_id}/chat")
async def chat_endpoint(user_id: str, request: ChatRequest):
    # 1. Fetch conversation history from database
    # 2. Build message array (history + new message)
    # 3. Store user message in database
    # 4. Run OpenAI agent with MCP tools
    # 5. Store assistant response in database
    # 6. Return response (server holds NO state)
```

**Phase V: Event-Driven Architecture**
- Task CRUD operations publish to `task-events` Kafka topic
- Notification service consumes from `reminders` topic
- Recurring task service consumes from `task-events` topic
- WebSocket service consumes from `task-updates` topic for real-time sync

**Phase V: Dapr Building Blocks**
- **Pub/Sub:** Kafka abstraction (publish via HTTP to Dapr sidecar)
- **State Management:** Conversation state (alternative to direct DB calls)
- **Service Invocation:** Frontend → Backend with built-in retries
- **Jobs API:** Scheduled reminders (exact timing, not polling)
- **Secrets:** Kubernetes secrets or cloud secret stores

### Forbidden Patterns

- **Manual code writing** without specifications
- **Stateful servers** with in-memory sessions
- **Direct service-to-service calls** (use Dapr service invocation in Phase V)
- **Hardcoded configuration** (use environment variables)
- **Synchronous blocking I/O** (always async/await)
- **Direct Kafka client code** in Phase V (use Dapr Pub/Sub)
- **Secrets in code or version control**
- **Over-engineering** (implement only what's specified)

## Non-Functional Requirements

### Resilience

- **Conversation state persists** across server restarts (database-backed)
- **Graceful degradation** if external services fail (OpenAI API timeout handling)
- **Retry logic** for transient failures (Dapr provides this in Phase V)
- **Circuit breakers** for external dependencies

### Scalability

- **Horizontal scaling** via Kubernetes replica sets
- **Database connection pooling** to handle concurrent requests
- **Kafka consumer groups** for parallel event processing
- **Stateless design** enables load balancing across pods

### Observability

- **Structured logging** (JSON format for Kubernetes)
- **Request tracing** with correlation IDs
- **Health check endpoints** (`/health`, `/ready`)
- **Metrics endpoints** for Prometheus (optional in Phase V)

### Audit and Compliance

- **All task operations** published to Kafka `task-events` topic (audit trail)
- **User actions logged** with timestamps and `user_id`
- **Conversation history** retained in database (messages table)

## Deployment Policies

### Local Development (Phase I-III)

- Use `docker-compose.yml` for local services (database, Kafka if needed)
- Frontend: `npm run dev` on port 3000
- Backend: `uvicorn main:app --reload` on port 8000
- Environment variables in `.env` files (NOT committed to git)

### Local Kubernetes (Phase IV)

- **Minikube** for local cluster
- **Helm charts** for deployment (`helm install todo ./k8s/helm/todo`)
- **kubectl-ai** and **kagent** for AI-assisted operations
- **Docker Desktop** with Gordon AI agent for Docker operations
- **LoadBalancer services** exposed via `minikube tunnel`

### Cloud Deployment (Phase V)

- **Platform:** Azure AKS, Google GKE, or Oracle OKE
- **CI/CD:** GitHub Actions with deployment workflows
- **Secrets:** Kubernetes secrets or Dapr secret stores
- **Kafka:** Strimzi operator (self-hosted) or Redpanda Cloud (managed)
- **Dapr:** Installed via `dapr init -k`
- **Monitoring:** Kubernetes logs, Dapr dashboards

### Deployment Checklist

Before deploying any phase:
- [ ] All specs complete and approved
- [ ] Tasks implemented and validated
- [ ] Environment variables documented in README
- [ ] Database migrations tested
- [ ] Health check endpoints working
- [ ] Demo video recorded (<90 seconds)
- [ ] GitHub repository public with clear README
- [ ] Deployment instructions verified

## Governance

### Amendment Process

1. **Proposal:** Identify gap or conflict in constitution via issue or ADR
2. **Discussion:** Review with stakeholders (team, judges, mentors)
3. **Versioning:** Determine MAJOR/MINOR/PATCH bump
4. **Update:** Modify constitution and dependent templates
5. **Sync Impact Report:** Document changes in HTML comment at top of file
6. **Commit:** `docs: amend constitution to vX.Y.Z (reason)`

### Version Policy

- **MAJOR (X.0.0):** Backward-incompatible principle removals or redefinitions
- **MINOR (X.Y.0):** New principles added or materially expanded guidance
- **PATCH (X.Y.Z):** Clarifications, wording fixes, non-semantic refinements

### Compliance

- All PRs/commits MUST comply with this constitution
- Spec-driven workflow is NON-NEGOTIABLE
- Technology stack deviations require documented justification and approval
- Claude Code (via `CLAUDE.md` and `AGENTS.md`) enforces these rules

### Conflict Resolution

Priority order when conflicts arise:
1. **Constitution** (this document)
2. **Specification** (`.specify/specs/<feature>/spec.md`)
3. **Plan** (`.specify/specs/<feature>/plan.md`)
4. **Tasks** (`.specify/specs/<feature>/tasks.md`)
5. **Implementation code**

If constitution conflicts with hackathon requirements, hackathon requirements take precedence (update constitution accordingly).

### Review and Evolution

- Constitution reviewed after each phase completion
- Learnings from PHRs incorporated into principles
- ADRs created for major architectural decisions
- Templates updated to reflect new patterns

**Version**: 1.0.0 | **Ratified**: 2025-12-25 | **Last Amended**: 2025-12-25 | **Author**: Asma Yaseen
