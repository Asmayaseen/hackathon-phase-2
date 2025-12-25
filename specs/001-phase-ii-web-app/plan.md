# Implementation Plan: Phase II Full-Stack Todo Web App

**Branch**: `001-phase-ii-web-app` | **Date**: 2025-12-25 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `specs/001-phase-ii-web-app/spec.md`

**Note**: This plan defines the HOW for implementing the Phase II Full-Stack Todo Web App with Reusable Intelligence (subagents and MCP tools) for the hackathon.

## Summary

Build a production-quality full-stack todo web application with Next.js 16 frontend, FastAPI backend, Neon PostgreSQL database, and Better Auth JWT authentication. Implement complete task CRUD operations with strict user isolation, modern landing page, and bonus reusable intelligence features (subagents, MCP server tools, constitution, AGENTS.md) to achieve 250 total hackathon points (50 basic + 200 bonus).

Primary technical approach:
- Monorepo structure with frontend/, backend/, mcp-server/, specs/, agents/, history/ directories
- JWT-based authentication with Better Auth (frontend) and FastAPI middleware (backend)
- SQLModel ORM for database operations with user_id filtering on all queries
- MCP server exposing task CRUD and auth verification tools for AI agent consumption
- Subagent specifications providing reusable intelligence for common operations

## Technical Context

**Language/Version**:
- Frontend: TypeScript 5.x with Next.js 16 (App Router)
- Backend: Python 3.11+ with FastAPI
- MCP Server: Python 3.11+ with official MCP SDK

**Primary Dependencies**:
- Frontend: Next.js 16+, Better Auth, Tailwind CSS, shadcn/ui, TypeScript
- Backend: FastAPI, SQLModel, asyncpg, python-jose (JWT), passlib (bcrypt), python-multipart
- Database: Neon Serverless PostgreSQL (cloud-hosted)
- MCP: Official MCP Python SDK (`mcp`)

**Storage**:
- Neon Serverless PostgreSQL with SQLModel ORM
- Tables: users (id, email, hashed_password, created_at), tasks (id, user_id, title, description, completed, created_at, updated_at)
- Indexes: user_id (tasks), email (users - unique), completed (tasks)

**Testing**:
- Phase II focus: Manual testing via web UI and API testing via curl/Postman
- Acceptance testing: Each user story validated against acceptance scenarios in spec
- Integration testing: Verify JWT flow, user isolation, CRUD operations end-to-end

**Target Platform**:
- Development: Windows/Linux/macOS with Docker Desktop
- Deployment: Containerized (Docker) with docker-compose for local orchestration
- Cloud: Neon DB (cloud), future Kubernetes deployment (Phase IV-V)

**Project Type**:
- Web application (monorepo with separate frontend and backend projects)
- MCP server as auxiliary service for AI agent integration

**Performance Goals**:
- API response time: <1 second for all CRUD operations (SC-004)
- Page load time: <3 seconds for landing page (SC-005)
- Task list rendering: <2 seconds for up to 1000 tasks (SC-003)
- Authentication flow: <1 minute for registration + login (SC-001)

**Constraints**:
- JWT tokens expire after 24 hours (configurable)
- User isolation: Zero cross-user data leaks (SC-008)
- No hardcoded secrets (SC-017)
- Mobile-responsive: 375px minimum width (SC-006)
- Rate limiting: Max 5 login attempts per minute per IP (FR-007)

**Scale/Scope**:
- Users: Unlimited (multi-tenant with user isolation)
- Tasks per user: Up to 10,000 supported (SC-003)
- Concurrent users: System handles 1000+ concurrent users (assumed cloud scalability)
- Codebase: ~5000-8000 lines across frontend, backend, MCP server

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### ✅ PASS: Spec-Driven Development Mandate (Principle I)
- ✅ Complete specification exists at `specs/001-phase-ii-web-app/spec.md`
- ✅ All 33 functional requirements (FR-001 to FR-033) defined with acceptance criteria
- ✅ This plan maps to spec sections (WHAT → HOW)
- ✅ Tasks will be generated via `/sp.tasks` with Task IDs before implementation
- ✅ PHRs will be created for all development sessions

**Compliance**: This plan follows the mandatory Specify → Plan → Tasks → Implement workflow.

### ✅ PASS: Cloud-Native Architecture First (Principle II)
- ✅ Stateless servers: No in-memory sessions; JWT tokens for authentication
- ✅ Database as source of truth: All user and task data persisted to Neon PostgreSQL
- ✅ Horizontal scalability: Stateless backend enables multiple FastAPI instances
- ✅ Containerized from day one: Docker containers defined for frontend, backend, MCP server
- ✅ Event-driven potential: Architecture supports future Kafka integration (Phase V)

**Compliance**: Backend is fully stateless with JWT-based auth and database-backed state.

### ✅ PASS: Technology Stack Compliance (Principle III)
- ✅ Frontend: Next.js 16+ (App Router), TypeScript, Tailwind CSS ✓
- ✅ Backend: Python FastAPI, SQLModel ORM ✓
- ✅ Database: Neon Serverless PostgreSQL ✓
- ✅ Authentication: Better Auth with JWT tokens ✓
- ✅ MCP: Official MCP SDK (Python) ✓

**Compliance**: All technology choices match Phase II requirements exactly.

### ✅ PASS: Security and Authentication (Principle IV)
- ✅ JWT-based authentication via Better Auth (frontend) and FastAPI middleware (backend)
- ✅ User isolation: All queries filtered by `user_id` from JWT payload (FR-014, FR-015)
- ✅ Shared secret: `BETTER_AUTH_SECRET` environment variable used by both frontend and backend
- ✅ Token validation: FastAPI middleware verifies JWT on all protected routes (FR-005, FR-006)
- ✅ No secrets in code: All credentials via environment variables (FR-018)
- ✅ API security: 401 for invalid tokens, 403 for unauthorized access (FR-006, FR-016)

**Compliance**: Security-by-design with JWT verification, user isolation, and environment-based secrets.

### ✅ PASS: Performance and Scalability (Principle V)
- ✅ Async/await patterns: All FastAPI routes use `async def` for non-blocking I/O
- ✅ Database connection pooling: SQLModel/asyncpg provides connection pooling
- ✅ Stateless request handling: No server-side session state; JWT contains user identity
- ✅ Resource efficiency: SQLModel queries optimized with indexes on user_id, completed

**Compliance**: Async FastAPI with connection pooling and stateless architecture.

### ✅ PASS: Code Quality and Testing Standards (Principle VI)
- ✅ Python: PEP 8, type hints, Pydantic models for validation, HTTPException error handling
- ✅ TypeScript: Server Components default, Tailwind CSS, centralized API client
- ✅ Testing: Manual testing for Phase II (FR acceptance scenarios validated)
- ✅ Anti-patterns forbidden: No over-engineering, no hardcoded values, no tight coupling

**Compliance**: Code standards align with constitution requirements.

### Summary: **ALL GATES PASSED** ✅

No violations detected. Proceeding to Phase 0 research.

## Project Structure

### Documentation (this feature)

```text
specs/001-phase-ii-web-app/
├── spec.md                    # WHAT: Requirements and user stories (completed)
├── plan.md                    # HOW: This file (architecture and design)
├── research.md                # Phase 0: Technology research and decisions
├── data-model.md              # Phase 1: Database schema and entities
├── quickstart.md              # Phase 1: Developer setup and local dev guide
├── contracts/                 # Phase 1: API contracts (OpenAPI specs)
│   ├── auth-api.yaml
│   ├── tasks-api.yaml
│   └── mcp-tools-api.yaml
├── checklists/
│   └── requirements.md        # Spec validation checklist (completed)
└── tasks.md                   # Phase 2: Atomic tasks with Task IDs (/sp.tasks)
```

### Source Code (repository root)

```text
hackathon-phase-2/
├── .specify/                  # Spec-Kit Plus configuration
│   ├── memory/
│   │   └── constitution.md    # Project principles (v1.0.0)
│   ├── templates/
│   └── scripts/
├── specs/                     # Feature specifications
│   └── 001-phase-ii-web-app/  # This feature
├── history/
│   ├── prompts/              # PHR records
│   │   ├── constitution/
│   │   ├── 001-phase-ii-web-app/
│   │   └── general/
│   └── adr/                  # Architecture Decision Records
├── agents/                    # Reusable subagent specifications (BONUS)
│   ├── task-manager-agent.md # Task CRUD operations subagent
│   └── auth-agent.md         # JWT verification subagent
├── frontend/                  # Next.js 16 application
│   ├── CLAUDE.md             # Frontend-specific guidance
│   ├── app/
│   │   ├── page.tsx          # Landing page (root)
│   │   ├── login/
│   │   │   └── page.tsx      # Login/Registration page
│   │   ├── signup/
│   │   │   └── page.tsx      # Registration page
│   │   └── tasks/
│   │       └── page.tsx      # Task dashboard (CRUD UI)
│   ├── components/
│   │   ├── ui/               # shadcn/ui components
│   │   ├── LandingHero.tsx
│   │   ├── FeaturesSection.tsx
│   │   ├── TechStackSection.tsx
│   │   ├── TaskList.tsx
│   │   ├── TaskForm.tsx
│   │   └── TaskItem.tsx
│   ├── lib/
│   │   ├── api.ts            # Centralized API client with JWT headers
│   │   ├── auth.ts           # Better Auth configuration
│   │   └── utils.ts          # Utility functions
│   ├── public/               # Static assets (logos, images)
│   ├── .env.local            # Frontend environment variables (not committed)
│   ├── next.config.js
│   ├── tailwind.config.js
│   └── package.json
├── backend/                   # FastAPI application
│   ├── CLAUDE.md             # Backend-specific guidance
│   ├── main.py               # FastAPI app entry point
│   ├── models.py             # SQLModel database models (User, Task)
│   ├── db.py                 # Database connection and session management
│   ├── routes/
│   │   ├── auth.py           # Authentication routes (register, login)
│   │   └── tasks.py          # Task CRUD routes
│   ├── middleware/
│   │   └── jwt.py            # JWT verification middleware
│   ├── schemas.py            # Pydantic request/response schemas
│   ├── utils/
│   │   ├── auth.py           # Password hashing, JWT creation
│   │   └── rate_limit.py     # Rate limiting logic
│   ├── .env                  # Backend environment variables (not committed)
│   ├── requirements.txt      # Python dependencies
│   └── Dockerfile
├── mcp-server/                # MCP tools server (BONUS)
│   ├── server.py             # MCP server entry point
│   ├── tools/
│   │   ├── task_crud.py      # task_crud_operation tool
│   │   └── auth_verify.py    # verify_user_ownership tool
│   ├── .env                  # MCP server environment variables
│   ├── requirements.txt
│   └── Dockerfile
├── docker-compose.yml         # Local development orchestration
├── .env.example              # Environment variables template
├── AGENTS.md                 # Cross-agent collaboration rules (BONUS)
├── CLAUDE.md                 # Root project guidance (references AGENTS.md)
└── README.md                 # Project documentation
```

**Structure Decision**:
- **Web application monorepo** with separate frontend/, backend/, and mcp-server/ directories
- Frontend uses Next.js App Router with TypeScript
- Backend uses FastAPI with SQLModel ORM
- MCP server is a standalone Python service exposing tools for AI agents
- Shared specs/ directory contains all feature specifications
- agents/ directory contains reusable subagent specifications (markdown docs)
- history/ tracks PHRs and ADRs for traceability

## Complexity Tracking

**No violations detected.** This section is empty as all Constitution Check gates passed without requiring justification for complexity.

---

# Phase 0: Research and Technology Decisions

## Research Tasks

All technical context items are already specified in the constitution and spec. No "NEEDS CLARIFICATION" markers exist in the Technical Context section. This section documents the key technology decisions and their rationale.

### 1. Authentication Flow: Better Auth + JWT

**Decision**: Use Better Auth on frontend for user management, JWT tokens for backend authentication

**Rationale**:
- Better Auth provides React hooks for login/signup UX
- JWT tokens enable stateless backend (cloud-native requirement)
- Shared `BETTER_AUTH_SECRET` allows backend to independently verify tokens without Better Auth dependency
- Tokens contain `user_id` claim for user isolation

**Alternatives considered**:
- NextAuth: More complex, tied to Next.js server-side rendering
- Firebase Auth: Third-party dependency, cost concerns
- Custom auth: Reinventing the wheel, security risks

**Implementation approach**:
- Frontend: Better Auth React provider wraps app, stores JWT in localStorage/cookies
- Backend: FastAPI middleware extracts JWT from `Authorization: Bearer <token>` header, verifies signature with `BETTER_AUTH_SECRET`, decodes `user_id` claim
- Token expiry: 24 hours (configurable via `JWT_EXPIRATION` env variable)

### 2. Database: Neon Serverless PostgreSQL + SQLModel ORM

**Decision**: Use Neon Serverless PostgreSQL with SQLModel ORM for database operations

**Rationale**:
- Neon is cloud-native, auto-scaling, with generous free tier (hackathon-friendly)
- SQLModel combines Pydantic validation with SQLAlchemy ORM (type-safe, async-compatible)
- Connection pooling via asyncpg driver (performance requirement)
- PostgreSQL supports advanced features (indexes, foreign keys, cascading deletes)

**Alternatives considered**:
- SQLite: Not cloud-scalable, lacks user isolation features
- MongoDB: NoSQL adds complexity, spec requires relational data (user→tasks)
- Supabase: Adds unnecessary client-side complexity

**Implementation approach**:
- Define `User` and `Task` SQLModel models with relationships
- Use async SQLAlchemy sessions for database operations
- Connection string from `DATABASE_URL` environment variable
- Migrations: SQLModel auto-creates tables on startup (simple approach for Phase II)

### 3. Frontend UI: Tailwind CSS + shadcn/ui

**Decision**: Use Tailwind CSS for styling and shadcn/ui for pre-built components

**Rationale**:
- Tailwind enables rapid, utility-first styling (mobile-responsive by default)
- shadcn/ui provides accessible, customizable components (buttons, forms, cards)
- Modern UI requirement (SC-019) with minimal custom CSS
- Dark mode support built-in (out of scope for Phase II, but future-ready)

**Alternatives considered**:
- Material-UI: Heavier, opinionated design language
- Custom CSS: Time-consuming, inconsistent
- Bootstrap: Less modern, verbose class names

**Implementation approach**:
- Install Tailwind CSS and configure with `tailwind.config.js`
- Install shadcn/ui CLI and add components as needed (Button, Card, Input, Form)
- Use Tailwind responsive utilities (`sm:`, `md:`, `lg:`) for mobile-first design

### 4. MCP Server: Official MCP SDK (Python)

**Decision**: Use official MCP Python SDK to expose task CRUD and auth tools

**Rationale**:
- MCP (Model Context Protocol) is the standard for AI agent tool integration
- Official SDK handles protocol, server lifecycle, tool registration
- Tools can be consumed by Claude Code, future OpenAI Agents SDK (Phase III)
- Bonus feature requirement (FR-031, FR-032)

**Alternatives considered**:
- Custom REST API: Doesn't follow MCP protocol, less discoverable by agents
- OpenAI Function Calling format: Not standardized for non-OpenAI agents

**Implementation approach**:
- Create MCP server with tools: `task_crud_operation(user_id, operation, task_data)`, `verify_user_ownership(user_id, resource_id)`
- Tools call backend FastAPI endpoints internally (HTTP client or shared database access)
- MCP server runs on port 8001 (separate from FastAPI on port 8000)
- Tools return structured JSON responses with task details

### 5. Monorepo Setup: Docker Compose for Local Development

**Decision**: Use Docker Compose to orchestrate frontend, backend, MCP server, and database locally

**Rationale**:
- Single `docker-compose up` command starts all services
- Consistent environment across developers
- Isolates services (frontend:3000, backend:8000, mcp-server:8001, postgres:5432)
- Mimics cloud deployment architecture (Phase IV-V)

**Alternatives considered**:
- Manual service startup: Error-prone, requires documentation
- Kubernetes locally (Minikube): Overkill for Phase II, added complexity

**Implementation approach**:
- Define `docker-compose.yml` with services: frontend, backend, mcp-server, postgres
- Use `.env` file for shared environment variables (`DATABASE_URL`, `BETTER_AUTH_SECRET`, `JWT_EXPIRATION`)
- Volume mounts for hot-reloading during development
- Health checks to ensure services start in correct order

---

# Phase 1: Design and Contracts

## Data Model

See `data-model.md` for detailed entity definitions, relationships, and validation rules.

**Summary**:
- **User** entity: `id`, `email` (unique), `hashed_password`, `created_at`
- **Task** entity: `id`, `user_id` (FK to User), `title`, `description`, `completed`, `created_at`, `updated_at`
- Indexes: `user_id` (tasks), `email` (users), `completed` (tasks)
- Cascade delete: Deleting user deletes all their tasks

## API Contracts

See `contracts/` directory for OpenAPI/Swagger specifications.

**Summary**:

### Authentication API (`contracts/auth-api.yaml`)
- `POST /api/auth/register` - Create new user account
- `POST /api/auth/login` - Authenticate and receive JWT token

### Tasks API (`contracts/tasks-api.yaml`)
- `GET /api/{user_id}/tasks` - List all tasks for user
- `POST /api/{user_id}/tasks` - Create new task
- `GET /api/{user_id}/tasks/{task_id}` - Get task details
- `PUT /api/{user_id}/tasks/{task_id}` - Update task
- `DELETE /api/{user_id}/tasks/{task_id}` - Delete task
- `PATCH /api/{user_id}/tasks/{task_id}/complete` - Toggle completion status

### MCP Tools API (`contracts/mcp-tools-api.yaml`)
- `task_crud_operation(user_id, operation, task_data)` - Execute CRUD operation
- `verify_user_ownership(user_id, resource_id)` - Verify user owns resource

## Component Architecture

### Frontend Components

**Pages**:
- `app/page.tsx` - Landing page with hero, features, tech stack, CTA sections
- `app/login/page.tsx` - Login/registration form with Better Auth integration
- `app/signup/page.tsx` - Registration form (email, password validation)
- `app/tasks/page.tsx` - Task dashboard with CRUD UI (protected route)

**Components**:
- `LandingHero` - Hero section with title, tagline, CTA button
- `FeaturesSection` - Highlights 5 core features (Auth, CRUD, Isolation, UI, Persistence)
- `TechStackSection` - Displays Next.js, FastAPI, Neon DB logos
- `TaskList` - Renders list of tasks with filtering (all/completed/incomplete)
- `TaskForm` - Create/edit task form with title and description fields
- `TaskItem` - Single task card with edit, delete, toggle complete actions

**Services**:
- `lib/api.ts` - Axios/fetch wrapper with JWT header injection
- `lib/auth.ts` - Better Auth configuration and hooks

### Backend Services

**Routes**:
- `routes/auth.py` - Registration and login endpoints
  - Password hashing with bcrypt
  - JWT token generation with `user_id` claim
  - Rate limiting on login attempts

- `routes/tasks.py` - Task CRUD endpoints
  - All routes protected by JWT middleware
  - All queries filtered by `user_id` from JWT
  - Returns 403 if user tries to access other user's tasks

**Middleware**:
- `middleware/jwt.py` - JWT verification
  - Extracts token from `Authorization: Bearer <token>` header
  - Verifies signature with `BETTER_AUTH_SECRET`
  - Decodes `user_id` claim and attaches to request context
  - Returns 401 if token invalid/expired

**Models**:
- `models.py` - SQLModel definitions
  - `User(SQLModel, table=True)` with email, hashed_password
  - `Task(SQLModel, table=True)` with user_id FK, title, description, completed

### MCP Server Tools

**Tools**:
- `tools/task_crud.py` - `task_crud_operation` tool
  - Parameters: `user_id`, `operation` (create/read/update/delete/complete), `task_data`
  - Calls backend FastAPI endpoints or direct database access
  - Returns structured response with task details

- `tools/auth_verify.py` - `verify_user_ownership` tool
  - Parameters: `user_id`, `resource_id` (task_id)
  - Queries database to verify user owns resource
  - Returns boolean result

**MCP Server Setup**:
- Register tools with MCP SDK
- Run on port 8001 (separate from backend)
- Expose tools via MCP protocol for AI agent consumption

## Sequence Diagrams

### User Registration and Login Flow

```
User -> Frontend (Login Page): Enter email, password
Frontend -> Better Auth: auth.register(email, password)
Better Auth -> Backend API: POST /api/auth/register {email, password}
Backend API -> Database: INSERT INTO users (email, hashed_password)
Database -> Backend API: User created (user_id)
Backend API -> Backend API: Generate JWT token with user_id claim
Backend API -> Frontend: Return JWT token
Frontend -> Frontend: Store JWT in localStorage
Frontend -> Frontend: Redirect to /tasks
```

### Task Creation Flow (with JWT)

```
User -> Frontend (Tasks Page): Click "Create Task", enter title/description
Frontend -> lib/api.ts: createTask(title, description)
lib/api.ts -> lib/api.ts: Get JWT from localStorage
lib/api.ts -> Backend API: POST /api/{user_id}/tasks {title, description}
                            Headers: Authorization: Bearer <JWT>
Backend API -> Middleware (JWT): Verify JWT signature
Middleware -> Middleware: Decode user_id from JWT
Middleware -> Backend API: Attach user_id to request context
Backend API -> Database: INSERT INTO tasks (user_id, title, description, completed=false)
Database -> Backend API: Task created (task_id)
Backend API -> Frontend: Return task object {id, title, description, completed}
Frontend -> Frontend: Update task list UI
```

### MCP Tool Invocation Flow (AI Agent)

```
AI Agent (Claude Code) -> MCP Server: Invoke task_crud_operation(user_id, "create", {title, description})
MCP Server -> Backend API: POST /api/{user_id}/tasks {title, description}
Backend API -> Database: INSERT INTO tasks (user_id, title, description)
Database -> Backend API: Task created
Backend API -> MCP Server: Return task object
MCP Server -> AI Agent: Return tool result with task details
AI Agent -> User: "I created a task titled '{title}' for you"
```

## Deployment Architecture

### Local Development (Phase II)

```
Developer Machine
├── Docker Desktop
│   ├── Container: frontend (Next.js on port 3000)
│   ├── Container: backend (FastAPI on port 8000)
│   ├── Container: mcp-server (MCP on port 8001)
│   └── Container: postgres (PostgreSQL on port 5432)
└── .env files (DATABASE_URL, BETTER_AUTH_SECRET, JWT_EXPIRATION)
```

**Startup**:
1. Copy `.env.example` to `.env` and fill in `DATABASE_URL`, `BETTER_AUTH_SECRET`
2. Run `docker-compose up` to start all services
3. Frontend accessible at `http://localhost:3000`
4. Backend API docs at `http://localhost:8000/docs`
5. MCP server at `http://localhost:8001` (for AI agents)

### Cloud Deployment (Future - Phase V)

```
Cloud Platform (Azure AKS / GKE / OKE)
├── Kubernetes Cluster
│   ├── Deployment: frontend (Next.js pods)
│   ├── Deployment: backend (FastAPI pods)
│   ├── Deployment: mcp-server (MCP pods)
│   └── Service: LoadBalancer (exposes frontend/backend)
├── Managed Database: Neon PostgreSQL (cloud-hosted)
└── Secrets: Kubernetes secrets or Dapr secret store
```

## Security Architecture

### JWT Flow

1. **Registration**: User registers → Backend hashes password with bcrypt → Stores in database
2. **Login**: User logs in → Backend verifies password → Generates JWT with `user_id` claim → Returns token
3. **Token Storage**: Frontend stores JWT in localStorage (or httpOnly cookie for XSS protection)
4. **API Requests**: Frontend includes JWT in `Authorization: Bearer <token>` header
5. **Token Verification**: Backend middleware verifies JWT signature with `BETTER_AUTH_SECRET` → Decodes `user_id` → Attaches to request
6. **User Isolation**: All database queries filter by `user_id` from JWT

### Rate Limiting

- Login endpoint: Max 5 attempts per minute per IP (FR-007)
- Implementation: In-memory counter per IP (simple for Phase II), resets after 1 minute
- Response: 429 Too Many Requests if exceeded

### Environment Variables

**Frontend (`.env.local`)**:
- `NEXT_PUBLIC_API_URL` - Backend API URL (http://localhost:8000 for dev)
- `BETTER_AUTH_SECRET` - Shared secret for JWT verification

**Backend (`.env`)**:
- `DATABASE_URL` - Neon PostgreSQL connection string
- `BETTER_AUTH_SECRET` - Shared secret for JWT signing/verification
- `JWT_EXPIRATION` - Token expiry in seconds (default: 86400 = 24 hours)

**MCP Server (`.env`)**:
- `DATABASE_URL` - Neon PostgreSQL connection string (if tools access DB directly)
- `BACKEND_API_URL` - Backend API URL (if tools call backend via HTTP)

## Reusable Intelligence (Bonus Features)

### Subagent Specifications

**agents/task-manager-agent.md**:
- Purpose: Reusable intelligence for task CRUD operations
- Contains: Common patterns, usage examples, integration guidelines
- Used by: AI agents (Claude Code), developers implementing task features
- Structure: When to use, Parameters, Return values, Error handling, Examples

**agents/auth-agent.md**:
- Purpose: Reusable intelligence for JWT verification and user ownership validation
- Contains: JWT verification patterns, user isolation checks, error scenarios
- Used by: AI agents, developers implementing authentication/authorization
- Structure: When to use, JWT structure, Verification steps, Common errors

### MCP Tools

**task_crud_operation**:
```python
def task_crud_operation(user_id: str, operation: str, task_data: dict) -> dict:
    """
    Execute task CRUD operation with user isolation.

    Args:
        user_id: User ID from JWT token
        operation: "create" | "read" | "update" | "delete" | "complete"
        task_data: Task details (title, description, task_id, etc.)

    Returns:
        {
            "success": true,
            "task": {...},
            "message": "Task created successfully"
        }
    """
```

**verify_user_ownership**:
```python
def verify_user_ownership(user_id: str, resource_id: str) -> dict:
    """
    Verify user owns the specified resource (task).

    Args:
        user_id: User ID from JWT token
        resource_id: Task ID to verify ownership

    Returns:
        {
            "owns_resource": true | false,
            "user_id": "...",
            "resource_id": "..."
        }
    """
```

### Constitution and Cross-Agent Rules

**constitution.md** (already exists):
- Non-negotiable principles for architecture, security, code standards
- Referenced by all AI agents before making decisions
- Enforces spec-driven workflow, cloud-native patterns, tech stack compliance

**AGENTS.md** (to be created):
- Cross-agent collaboration rules
- Spec-Driven Development workflow enforcement
- Code comment standards (Task IDs, Subagent references)
- Agent failure modes to avoid (vibe coding, ignoring specs, etc.)

## Risk Analysis

### Technical Risks

| Risk | Impact | Likelihood | Mitigation |
|------|--------|------------|------------|
| Neon DB connection failures | High | Low | Retry logic, health checks, connection pooling |
| JWT token expiry during user session | Medium | Medium | Refresh token mechanism (out of scope for Phase II, graceful redirect to login) |
| Rate limiting bypass (IP spoofing) | Medium | Low | Use X-Forwarded-For header validation, consider third-party rate limiting service |
| CORS issues between frontend/backend | Low | Medium | Configure CORS middleware in FastAPI with allowed origins |
| MCP server tool errors | Low | Low | Comprehensive error handling, tool testing with sample inputs |

### Security Risks

| Risk | Impact | Likelihood | Mitigation |
|------|--------|------------|------------|
| JWT secret leak | Critical | Low | Store in environment variables, never commit to git, rotate regularly |
| SQL injection via user inputs | High | Low | Use SQLModel parameterized queries (automatic protection) |
| Cross-user data access | Critical | Low | Enforce user_id filtering on all queries, integration tests verify isolation |
| XSS attacks via task titles | Medium | Low | Sanitize user inputs, use React's default XSS protection |
| Brute force login attempts | Medium | Medium | Rate limiting (FR-007), consider CAPTCHA for repeated failures |

### Implementation Risks

| Risk | Impact | Likelihood | Mitigation |
|------|--------|------------|------------|
| Scope creep (adding features beyond spec) | High | Medium | Strict adherence to FR-001 through FR-033, reject unspecified features |
| Incomplete user isolation testing | High | Low | Create test users A and B, verify A cannot see B's tasks |
| Missing environment variables in deployment | Medium | Medium | .env.example template, deployment checklist, validation on startup |
| Docker Compose networking issues | Low | Low | Use service names for inter-container communication, test locally |

## Next Steps

1. **Generate detailed artifacts**:
   - `research.md` - Document all technology decisions (this content extracted)
   - `data-model.md` - Full database schema with SQLModel code examples
   - `contracts/` - OpenAPI YAML files for each API
   - `quickstart.md` - Step-by-step local development setup guide

2. **Run `/sp.tasks`** to break this plan into atomic, testable tasks with Task IDs

3. **Implement tasks sequentially**:
   - T-001: Setup project structure (monorepo, directories, .gitignore)
   - T-002: Create constitution.md and AGENTS.md files
   - T-003: Create subagent specifications (task-manager-agent.md, auth-agent.md)
   - T-004: Setup Neon database and SQLModel models
   - T-005: Implement backend auth routes (register, login, JWT)
   - T-006: Implement backend task CRUD routes with user isolation
   - T-007: Implement JWT middleware
   - T-008: Setup Next.js frontend with Better Auth
   - T-009: Build landing page (hero, features, tech stack, CTA)
   - T-010: Build login/signup pages
   - T-011: Build task dashboard with CRUD UI
   - T-012: Implement MCP server with task_crud_operation tool
   - T-013: Implement verify_user_ownership MCP tool
   - T-014: Setup Docker Compose for local development
   - T-015: Integration testing (verify JWT flow, user isolation, CRUD operations)
   - T-016: Deploy to Neon DB and verify cloud connection
   - T-017: Final acceptance testing against spec (all user stories)

4. **Create PHR** for this planning session

## Success Criteria (from Spec)

This plan addresses all 20 success criteria:
- **SC-001 to SC-006**: User experience and performance (addressed in architecture)
- **SC-007 to SC-010**: Security and data isolation (JWT, user_id filtering, rate limiting)
- **SC-011 to SC-015**: Bonus features (subagents, MCP tools, constitution, AGENTS.md)
- **SC-016 to SC-020**: Code quality and architecture (monorepo, task references, no secrets, SQLModel, Tailwind)

**Total Points**: 250 (50 basic + 200 bonus) 🎯
