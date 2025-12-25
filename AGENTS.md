# AGENTS.md

## Purpose

This project uses **Spec-Driven Development (SDD)** — a workflow where **no agent is allowed to write code until the specification is complete and approved**.
All AI agents (Claude, Copilot, Gemini, local LLMs, etc.) must follow the **Spec-Kit lifecycle**:

> **Specify → Plan → Tasks → Implement**

This prevents "vibe coding," ensures alignment across agents, and guarantees that every implementation step maps back to an explicit requirement.

---

## How Agents Must Work

Every agent in this project MUST obey these rules:

1. **Never generate code without a referenced Task ID.**
2. **Never modify architecture without updating `specs/<feature>/plan.md`.**
3. **Never propose features without updating `specs/<feature>/spec.md` (WHAT).**
4. **Never change approach without updating `.specify/memory/constitution.md` (Principles).**
5. **Every code file must contain a comment linking it to the Task and Spec sections.**

If an agent cannot find the required spec, it must **stop and request it**, not improvise.

---

## Spec-Kit Workflow (Source of Truth)

### 1. Constitution (WHY — Principles & Constraints)

File: `.specify/memory/constitution.md`
Defines the project's non-negotiables: architecture values, security rules, tech stack constraints, performance expectations, and patterns allowed.

Agents must check this before proposing solutions.

---

### 2. Specify (WHAT — Requirements, Journeys & Acceptance Criteria)

File: `specs/<feature>/spec.md`

Contains:

* User journeys
* Requirements
* Acceptance criteria
* Domain rules
* Business constraints

Agents must not infer missing requirements — they must request clarification or propose specification updates.

---

### 3. Plan (HOW — Architecture, Components, Interfaces)

File: `specs/<feature>/plan.md`

Includes:

* Component breakdown
* APIs & schema diagrams
* Service boundaries
* System responsibilities
* High-level sequencing

All architectural output MUST be generated from the Specify file.

---

### 4. Tasks (BREAKDOWN — Atomic, Testable Work Units)

File: `specs/<feature>/tasks.md`

Each Task must contain:

* Task ID
* Clear description
* Preconditions
* Expected outputs
* Artifacts to modify
* Links back to Specify + Plan sections

Agents **implement only what these tasks define**.

---

### 5. Implement (CODE — Write Only What the Tasks Authorize)

Agents now write code, but must:

* Reference Task IDs
* Follow the Plan exactly
* Not invent new features or flows
* Stop and request clarification if anything is underspecified

> The golden rule: **No task = No code.**

---

## Agent Behavior in This Project

### When generating code:

Agents must reference:

```
[Task]: T-001
[From]: specs/<feature>/spec.md §2.1, specs/<feature>/plan.md §3.4
```

### When proposing architecture:

Agents must reference:

```
Update required in specs/<feature>/plan.md → add component X
```

### When proposing new behavior or a new feature:

Agents must reference:

```
Requires update in specs/<feature>/spec.md (WHAT)
```

### When changing principles:

Agents must reference:

```
Modify .specify/memory/constitution.md → Principle #X
```

---

## Agent Failure Modes (What Agents MUST Avoid)

Agents are NOT allowed to:

* Freestyle code or architecture
* Generate missing requirements
* Create tasks on their own
* Alter stack choices without justification
* Add endpoints, fields, or flows that aren't in the spec
* Ignore acceptance criteria
* Produce "creative" implementations that violate the plan

If a conflict arises between spec files, the **Constitution > Specify > Plan > Tasks** hierarchy applies.

---

## Reusable Intelligence (Bonus Feature - 200 Points)

### Subagent System

This project implements **reusable subagents** for common operations:

**Location**: `agents/`

**Available Subagents**:
- `agents/task-manager-agent.md` - Handles ALL Task CRUD operations with user isolation
- `agents/auth-agent.md` - Handles JWT verification and user ownership validation

**Usage Rules**:
1. **When to invoke**: Check subagent's "When to use" section
2. **Integration**: Import subagent logic in backend services
3. **MCP Tools**: Subagents expose operations via MCP server tools
4. **Logging**: Every subagent usage MUST be logged with Task ID

**Example**:
```python
# File: backend/routes/tasks.py
# [Task]: T-015
# [Subagent]: agents/task-manager-agent.md
# [MCP Tool]: task_crud_operation

from agents.task_manager import TaskManagerAgent

@router.post("/api/{user_id}/tasks")
async def create_task(user_id: str, task: TaskCreate):
    # Subagent handles user isolation automatically
    return await TaskManagerAgent.create(user_id, task)
```

### MCP Server Agent Skills

**Location**: `mcp-server/tools/`

**Available Tools**:
- `task_crud_operation(user_id, operation, task_data)` - Task CRUD via MCP
- `verify_user_ownership(user_id, resource_id)` - Auth verification via MCP

**Integration**:
- MCP server runs on port 8001
- Backend routes use MCP tools for agent-aware operations
- OpenAI Agents SDK (Phase III) will consume these tools

---

## Phase II Specific Rules

### Technology Stack (NON-NEGOTIABLE)

**Frontend**:
- Next.js 16+ (App Router)
- TypeScript
- Tailwind CSS + shadcn/ui for modern UI
- Better Auth with JWT enabled

**Backend**:
- Python FastAPI
- SQLModel (ORM)
- Neon Serverless PostgreSQL
- JWT middleware for user isolation

**MCP Server**:
- Official MCP SDK (Python)
- Tools for Task CRUD operations
- Port 8001

### Monorepo Structure

```
hackathon-todo/
├── .specify/              # Spec-Kit Plus configuration
│   └── memory/
│       └── constitution.md
├── specs/                 # Feature specifications
│   └── phase-ii-web-app/
│       ├── spec.md
│       ├── plan.md
│       └── tasks.md
├── agents/                # Reusable subagents (BONUS)
│   ├── task-manager-agent.md
│   └── auth-agent.md
├── history/
│   ├── prompts/          # PHR records
│   └── adr/              # Architecture Decision Records
├── frontend/             # Next.js 16+ app
│   ├── CLAUDE.md
│   ├── app/
│   │   ├── page.tsx           # Landing page
│   │   ├── login/page.tsx     # Auth page
│   │   └── tasks/page.tsx     # Task CRUD UI
│   ├── components/
│   ├── lib/
│   │   └── api.ts            # JWT-enabled API client
│   └── package.json
├── backend/              # FastAPI app
│   ├── CLAUDE.md
│   ├── main.py
│   ├── models.py         # SQLModel models
│   ├── routes/
│   │   ├── tasks.py
│   │   └── auth.py
│   ├── middleware/
│   │   └── jwt.py        # JWT verification
│   └── db.py
├── mcp-server/           # MCP Agent Skills (BONUS)
│   ├── tools/
│   │   ├── task_crud.py
│   │   └── auth_verify.py
│   └── server.py
├── docker-compose.yml
├── AGENTS.md            # This file
├── CLAUDE.md            # Root guidance (references this file)
└── README.md
```

### Security Requirements (MANDATORY)

Every agent implementing Phase II features MUST:

1. **JWT Verification**: All API routes MUST verify JWT token
2. **User Isolation**: All database queries MUST filter by `user_id` from JWT
3. **No Secrets in Code**: Use environment variables (`BETTER_AUTH_SECRET`, `DATABASE_URL`)
4. **SQL Injection Prevention**: Use SQLModel parameterized queries ONLY
5. **Rate Limiting**: Auth endpoints MUST have rate limiting

### Code Comment Requirements

Every file MUST include:
```python
# [Task]: T-XXX
# [From]: specs/phase-ii-web-app/spec.md §Y.Z
# [Subagent]: agents/task-manager-agent.md (if applicable)
# [MCP Tool]: task_crud_operation (if applicable)
```

### Landing Page Requirements

The landing page (`frontend/app/page.tsx`) MUST include:

1. **Hero Section**: Project title, tagline, primary CTA
2. **Features Section**: Highlight 5 Basic Level features
3. **Tech Stack Section**: Show Next.js, FastAPI, Neon DB logos
4. **CTA Section**: "Get Started" and "View Demo" buttons
5. **Modern Design**: Tailwind CSS + shadcn/ui components
6. **Responsive**: Mobile-first design

---

## Developer–Agent Alignment

Humans and agents collaborate, but the **spec is the single source of truth**.
Before every session, agents should re-read:

1. `.specify/memory/constitution.md`
2. `specs/<current-feature>/spec.md`
3. `specs/<current-feature>/plan.md`
4. `specs/<current-feature>/tasks.md`
5. `AGENTS.md` (this file)

This ensures predictable, deterministic development.

---

## Compliance Validation

Before submitting ANY code, agents MUST verify:

- [ ] Task ID referenced in code comments
- [ ] Spec section referenced in code comments
- [ ] Constitution principles followed (check `.specify/memory/constitution.md`)
- [ ] Subagent used where applicable (logged in code)
- [ ] MCP tools used for agent-aware operations
- [ ] JWT user isolation implemented
- [ ] No hardcoded secrets
- [ ] Modern UI with Tailwind CSS
- [ ] PHR created for the session

---

## Testing Requirements (Phase II)

Judges will verify:

1. **Landing Page**: Modern UI, responsive, all sections present
2. **Authentication**: Login → JWT token stored → API calls include token
3. **User Isolation**: User A cannot see User B's tasks
4. **CRUD Operations**: Create, Read, Update, Delete, Mark Complete all work
5. **Subagent Logging**: Backend logs show "Using task-manager-agent.md T-XXX"
6. **MCP Server**: `curl localhost:8001/mcp/task_crud` returns valid response
7. **Database**: Neon DB connection works, data persists

---

## Bonus Points Checklist (200 Points)

- [ ] `agents/task-manager-agent.md` created and integrated
- [ ] `agents/auth-agent.md` created and integrated
- [ ] `mcp-server/` with 3+ tools implemented
- [ ] Backend routes use subagents (logged in code)
- [ ] Constitution followed (`.specify/memory/constitution.md`)
- [ ] AGENTS.md enforced (this file)
- [ ] Claude Code uses subagents (visible in PHRs)

---

**Version**: 1.0.0 | **Created**: 2025-12-25 | **Author**: Asma Yaseen | **Project**: Evolution of Todo - Hackathon Phase II
