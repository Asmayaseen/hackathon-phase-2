# Implementation Tasks: Phase II Full-Stack Todo Web App

**Feature**: Phase II Full-Stack Todo Web App
**Branch**: `001-phase-ii-web-app`
**Date**: 2025-12-25
**Related**: [spec.md](spec.md), [plan.md](plan.md), [data-model.md](data-model.md)

## Overview

This document breaks down the Phase II Full-Stack Todo Web App implementation into atomic, testable tasks organized by user story priority. Each task follows the spec-driven development workflow and includes clear acceptance criteria.

**Total Estimated Tasks**: 47
**Parallel Opportunities**: 23 tasks marked [P]
**User Stories**: 5 (3 P1, 1 P2, 1 P3 bonus)

## Implementation Strategy

### MVP Scope (Minimum Viable Product)
**Recommended MVP**: User Story 1 (Authentication) + User Story 2 (Task Creation/Viewing)
- Delivers core value: Users can sign up, log in, create tasks, and view their task list
- Validates architecture: JWT auth, user isolation, database, API, frontend
- Estimated tasks: ~25 tasks (Phase 1 + Phase 2 + Phase 3 + Phase 4)

### Incremental Delivery Order
1. **Phase 1-2**: Setup + Foundational (blocking prerequisites)
2. **Phase 3**: User Story 1 - Authentication (P1) → **First testable increment**
3. **Phase 4**: User Story 2 - Task Creation/Viewing (P1) → **MVP complete**
4. **Phase 5**: User Story 3 - Task Management (P2) → **Full CRUD**
5. **Phase 6**: User Story 4 - Landing Page (P2) → **Marketing ready**
6. **Phase 7**: User Story 5 - Reusable Intelligence (P3 bonus) → **200 bonus points**
7. **Phase 8**: Polish & Integration Testing

### Independent Testing
Each user story phase includes "Independent Test Criteria" showing how that story can be tested standalone without waiting for other stories to complete.

---

## Phase 1: Project Setup & Infrastructure

**Goal**: Initialize monorepo structure, configuration files, and development environment

**Tasks**:

- [ ] T001 Create root-level monorepo directory structure (frontend/, backend/, mcp-server/, specs/, agents/, history/)
- [ ] T002 [P] Create .gitignore file excluding .env, node_modules/, __pycache__/, .next/, dist/
- [ ] T003 [P] Create .env.example file with DATABASE_URL, BETTER_AUTH_SECRET, JWT_EXPIRATION placeholders
- [ ] T004 [P] Create README.md with project description, tech stack, setup instructions
- [ ] T005 [P] Create docker-compose.yml with services: frontend, backend, mcp-server, postgres

**Acceptance Criteria**:
- All directories exist with correct structure
- .gitignore prevents committing secrets
- .env.example documents required environment variables
- README includes setup and run commands
- docker-compose.yml can start all services (verified in later phases)

---

## Phase 2: Foundational Components (Blocking Prerequisites)

**Goal**: Implement shared components required by all user stories

**Tasks**:

### Constitution & Cross-Agent Rules (BONUS - FR-025, FR-026)
- [ ] T006 [P] Verify .specify/memory/constitution.md exists with all 6 core principles
- [ ] T007 [P] Create AGENTS.md at project root with Spec-Driven Development workflow rules per spec §Notes

### Database Setup (FR-014, Data Model)
- [ ] T008 Setup Neon PostgreSQL database and obtain DATABASE_URL connection string
- [ ] T009 Create backend/models.py with User and Task SQLModel classes per data-model.md
- [ ] T010 Create backend/db.py with async engine, session management, and init_db() function

### Backend Foundation (Plan §Backend Services)
- [ ] T011 Create backend/main.py FastAPI application with CORS middleware and health check endpoint
- [ ] T012 [P] Create backend/schemas.py with Pydantic request/response models (UserCreate, TaskCreate, TaskUpdate, etc.)
- [ ] T013 [P] Create backend/utils/auth.py with password hashing (bcrypt) and JWT token creation functions
- [ ] T014 Create backend/middleware/jwt.py with JWT verification middleware extracting user_id from token

### Frontend Foundation (Plan §Frontend Components)
- [ ] T015 Initialize Next.js 16 project in frontend/ with App Router and TypeScript
- [ ] T016 [P] Setup Tailwind CSS configuration in frontend/tailwind.config.js
- [ ] T017 [P] Install and configure shadcn/ui components (Button, Card, Input, Form)
- [ ] T018 [P] Create frontend/lib/api.ts centralized API client with JWT header injection
- [ ] T019 [P] Configure Better Auth in frontend/lib/auth.ts with BETTER_AUTH_SECRET

**Acceptance Criteria**:
- Constitution and AGENTS.md exist and follow specifications
- Database models compile and can create tables
- FastAPI app starts and /health endpoint returns 200
- Next.js app starts and renders default page
- Tailwind CSS and shadcn/ui components available

**Dependencies**: Phase 1 must complete before Phase 2

---

## Phase 3: User Story 1 - User Authentication and Account Access (P1)

**From Spec**: User Story 1 - Authentication is the foundational capability enabling all other features

**Story Goal**: Users can register accounts and log in securely to receive JWT tokens for API access

**Independent Test Criteria**:
- Can register new account with email/password
- Can log in with valid credentials and receive JWT token
- Invalid credentials return 401 error
- JWT token contains user_id claim
- Frontend stores JWT and can extract user_id

**User Story Dependencies**: None (foundational)

**Tasks**:

### Backend - Authentication Routes (FR-001 to FR-007)
- [ ] T020 [US1] Create backend/routes/auth.py with POST /api/auth/register endpoint per contracts/auth-api.yaml
- [ ] T021 [US1] Implement email validation regex in register endpoint (FR-002)
- [ ] T022 [US1] Implement password hashing with bcrypt in register endpoint (FR-003)
- [ ] T023 [US1] Create POST /api/auth/login endpoint with password verification and JWT generation (FR-004)
- [ ] T024 [US1] Implement rate limiting on login endpoint: max 5 attempts/minute/IP (FR-007) in backend/utils/rate_limit.py
- [ ] T025 [US1] Mount auth routes in backend/main.py

### Frontend - Authentication UI (Spec §User Story 1)
- [ ] T026 [P] [US1] Create frontend/app/signup/page.tsx with registration form (email, password fields)
- [ ] T027 [P] [US1] Create frontend/app/login/page.tsx with login form and Better Auth integration
- [ ] T028 [US1] Implement form submission in signup page calling POST /api/auth/register via lib/api.ts
- [ ] T029 [US1] Implement form submission in login page calling POST /api/auth/login and storing JWT in localStorage
- [ ] T030 [US1] Add client-side validation (email format, password min length 8 chars)

### Integration & Testing
- [ ] T031 [US1] Test registration flow: Create user → Verify user in database → Receive JWT token
- [ ] T032 [US1] Test login flow: Login with valid credentials → Receive JWT → Decode user_id from token
- [ ] T033 [US1] Test error cases: Invalid email format (400), duplicate email (409), invalid password (401), rate limiting (429)

**Acceptance Criteria (User Story 1)**:
- ✅ Users can register with email and password
- ✅ Passwords are hashed with bcrypt before storage
- ✅ Users can log in and receive JWT token
- ✅ JWT token contains user_id claim
- ✅ Invalid credentials return 401 error
- ✅ Rate limiting prevents brute force (max 5 attempts/minute)
- ✅ Frontend stores JWT token in localStorage

**Files Modified**: backend/routes/auth.py, backend/utils/rate_limit.py, backend/main.py, frontend/app/signup/page.tsx, frontend/app/login/page.tsx

---

## Phase 4: User Story 2 - Task Creation and Viewing (P1)

**From Spec**: User Story 2 - Core todo app functionality (create and view tasks)

**Story Goal**: Authenticated users can create new tasks and view their task list with user isolation

**Independent Test Criteria**:
- Can create task with title and optional description
- Can view list of all user's tasks
- Tasks are sorted by created_at (newest first)
- User A cannot see User B's tasks (user isolation verified)
- Empty state shows helpful message when no tasks exist

**User Story Dependencies**: User Story 1 (requires authentication/JWT)

**Tasks**:

### Backend - Task CRUD Routes (FR-008, FR-009, FR-014, FR-015)
- [ ] T034 [US2] Create backend/routes/tasks.py with JWT middleware dependency
- [ ] T035 [US2] Implement POST /api/{user_id}/tasks endpoint creating tasks with user_id from JWT per contracts/tasks-api.yaml
- [ ] T036 [US2] Implement GET /api/{user_id}/tasks endpoint listing user's tasks filtered by user_id (FR-014)
- [ ] T037 [US2] Add query parameter ?completed filter to GET /api/{user_id}/tasks endpoint
- [ ] T038 [US2] Verify user_id from JWT matches path parameter in all task routes (FR-015, returns 403 if mismatch)
- [ ] T039 [US2] Mount task routes in backend/main.py with JWT middleware

### Frontend - Task Dashboard UI (Spec §User Story 2)
- [ ] T040 [P] [US2] Create frontend/components/TaskForm.tsx with title and description input fields
- [ ] T041 [P] [US2] Create frontend/components/TaskItem.tsx displaying single task card with title, description, completion status
- [ ] T042 [P] [US2] Create frontend/components/TaskList.tsx rendering array of TaskItem components
- [ ] T043 [US2] Create frontend/app/tasks/page.tsx protected route (redirects to /login if no JWT)
- [ ] T044 [US2] Implement task creation: TaskForm submission calls POST /api/{user_id}/tasks via lib/api.ts
- [ ] T045 [US2] Implement task list loading: Fetch GET /api/{user_id}/tasks on page load and display in TaskList
- [ ] T046 [US2] Add empty state message when tasks array is empty: "No tasks yet. Create your first task!"

### Integration & Testing
- [ ] T047 [US2] Test task creation: Create task → Verify in database → Verify appears in task list
- [ ] T048 [US2] Test user isolation: Create User A and User B → Each creates tasks → Verify A cannot see B's tasks
- [ ] T049 [US2] Test task list rendering: Create 5 tasks → Verify sorted by created_at DESC → Verify all displayed

**Acceptance Criteria (User Story 2)**:
- ✅ Authenticated users can create tasks with title (required) and description (optional)
- ✅ Users can view list of all their tasks
- ✅ Tasks are sorted by creation date (newest first)
- ✅ User A cannot see User B's tasks (user isolation enforced)
- ✅ Empty state message shown when no tasks exist
- ✅ Task list updates immediately after creating new task

**Files Modified**: backend/routes/tasks.py, backend/main.py, frontend/components/TaskForm.tsx, frontend/components/TaskItem.tsx, frontend/components/TaskList.tsx, frontend/app/tasks/page.tsx

---

## Phase 5: User Story 3 - Task Management (Update, Delete, Mark Complete) (P2)

**From Spec**: User Story 3 - Full CRUD functionality for task lifecycle management

**Story Goal**: Users can update task details, delete tasks, and toggle completion status

**Independent Test Criteria**:
- Can edit task title and description
- Can delete task permanently
- Can mark task as complete (visual indication)
- Can unmark completed task
- Cannot update/delete other users' tasks (403 error)

**User Story Dependencies**: User Story 2 (requires task creation/viewing)

**Tasks**:

### Backend - Update, Delete, Complete Endpoints (FR-010, FR-011, FR-012, FR-016)
- [ ] T050 [US3] Implement GET /api/{user_id}/tasks/{task_id} endpoint for task details
- [ ] T051 [US3] Implement PUT /api/{user_id}/tasks/{task_id} endpoint updating title/description with user_id verification
- [ ] T052 [US3] Implement DELETE /api/{user_id}/tasks/{task_id} endpoint with user_id verification (FR-016)
- [ ] T053 [US3] Implement PATCH /api/{user_id}/tasks/{task_id}/complete endpoint toggling completed status (FR-012)
- [ ] T054 [US3] Update updated_at timestamp on all task modifications

### Frontend - Edit, Delete, Complete UI (Spec §User Story 3)
- [ ] T055 [P] [US3] Add "Edit" button to TaskItem component opening edit mode with pre-filled form
- [ ] T056 [P] [US3] Add "Delete" button to TaskItem with confirmation dialog ("Are you sure?")
- [ ] T057 [P] [US3] Add "Mark Complete" checkbox/button to TaskItem toggling completion status
- [ ] T058 [US3] Implement edit functionality: Update TaskForm → Call PUT /api/{user_id}/tasks/{task_id} → Refresh list
- [ ] T059 [US3] Implement delete functionality: Confirm → Call DELETE /api/{user_id}/tasks/{task_id} → Remove from list
- [ ] T060 [US3] Implement toggle complete: Click checkbox → Call PATCH /api/{user_id}/tasks/{task_id}/complete → Update UI
- [ ] T061 [US3] Add visual distinction for completed tasks: Strikethrough text, gray color, checkmark icon (FR-013)

### Integration & Testing
- [ ] T062 [US3] Test update flow: Edit task → Save → Verify updated in database → Verify UI reflects changes
- [ ] T063 [US3] Test delete flow: Delete task → Verify removed from database → Verify UI updates
- [ ] T064 [US3] Test complete toggle: Mark complete → Verify completed=true in DB → Unmark → Verify completed=false
- [ ] T065 [US3] Test cross-user protection: User A tries to update User B's task → Verify 403 error returned

**Acceptance Criteria (User Story 3)**:
- ✅ Users can edit task title and description
- ✅ Users can delete tasks permanently
- ✅ Users can mark tasks as complete/incomplete
- ✅ Completed tasks visually distinguished (strikethrough, checkmark)
- ✅ Cannot modify other users' tasks (403 Forbidden)
- ✅ updated_at timestamp reflects last modification

**Files Modified**: backend/routes/tasks.py, frontend/components/TaskItem.tsx, frontend/components/TaskForm.tsx

---

## Phase 6: User Story 4 - Landing Page and Marketing (P2)

**From Spec**: User Story 4 - Attractive landing page for user acquisition

**Story Goal**: Visitors see a modern, responsive landing page highlighting features and encouraging signup

**Independent Test Criteria**:
- Landing page loads at root URL (/) for unauthenticated users
- Hero section with title, tagline, and CTA button visible
- Features section highlights 5 core features
- Tech stack section displays Next.js, FastAPI, Neon DB logos
- "Get Started" button navigates to /signup
- Page is responsive on mobile (375px min width)

**User Story Dependencies**: User Story 1 (CTA links to signup, but page itself is independent)

**Tasks**:

### Frontend - Landing Page Components (FR-019 to FR-023)
- [ ] T066 [P] [US4] Create frontend/components/LandingHero.tsx with project title, tagline, and primary CTA button
- [ ] T067 [P] [US4] Create frontend/components/FeaturesSection.tsx highlighting 5 features: Authentication, CRUD, Isolation, Modern UI, Persistence
- [ ] T068 [P] [US4] Create frontend/components/TechStackSection.tsx with Next.js, FastAPI, Neon DB logos
- [ ] T069 [P] [US4] Create frontend/components/CTASection.tsx with "Get Started" and "View Demo" buttons
- [ ] T070 [US4] Create frontend/app/page.tsx composing LandingHero, FeaturesSection, TechStackSection, CTASection
- [ ] T071 [US4] Add navigation: "Get Started" button links to /signup, "View Demo" links to /login (or demo account)
- [ ] T072 [US4] Download and add technology logos to frontend/public/ (next.svg, fastapi.svg, neon.svg)

### Styling & Responsiveness (FR-020, SC-006)
- [ ] T073 [US4] Style landing page with Tailwind CSS: gradient backgrounds, modern typography, spacing
- [ ] T074 [US4] Implement responsive design with Tailwind breakpoints (sm:, md:, lg:) ensuring mobile-first layout
- [ ] T075 [US4] Test landing page on mobile (375px), tablet (768px), and desktop (1024px+) viewports

**Acceptance Criteria (User Story 4)**:
- ✅ Landing page accessible at root URL (/)
- ✅ Hero section with title, tagline, CTA button
- ✅ Features section lists 5 core features
- ✅ Tech stack section shows technology logos
- ✅ CTA buttons navigate to signup/login
- ✅ Fully responsive (mobile-first, 375px min width)
- ✅ Modern UI with Tailwind CSS styling

**Files Modified**: frontend/app/page.tsx, frontend/components/LandingHero.tsx, frontend/components/FeaturesSection.tsx, frontend/components/TechStackSection.tsx, frontend/components/CTASection.tsx

---

## Phase 7: User Story 5 - Reusable Agent Intelligence (P3 - BONUS 200 Points)

**From Spec**: User Story 5 - Subagents and MCP tools for AI agent integration

**Story Goal**: Create reusable intelligence artifacts (subagents, MCP tools, constitution, AGENTS.md) enabling AI agents to work effectively on this codebase

**Independent Test Criteria**:
- agents/ directory contains task-manager-agent.md and auth-agent.md specifications
- MCP server runs on port 8001 and exposes tools
- task_crud_operation tool can create/read/update/delete tasks
- verify_user_ownership tool verifies task ownership
- Backend code includes subagent references in comments
- Constitution and AGENTS.md exist and are complete

**User Story Dependencies**: User Story 2 and 3 (subagents/MCP tools wrap existing task CRUD functionality)

**Tasks**:

### Subagent Specifications (FR-028, FR-029)
- [ ] T076 [P] [US5] Create agents/task-manager-agent.md with task CRUD operation patterns, usage examples, integration guidelines
- [ ] T077 [P] [US5] Create agents/auth-agent.md with JWT verification patterns, user isolation checks, error scenarios
- [ ] T078 [P] [US5] Add "When to use", "Parameters", "Return values", "Error handling", "Examples" sections to both subagents

### MCP Server Implementation (FR-031, FR-032)
- [ ] T079 [US5] Create mcp-server/server.py with official MCP SDK initialization
- [ ] T080 [P] [US5] Create mcp-server/tools/task_crud.py implementing task_crud_operation(user_id, operation, task_data) tool
- [ ] T081 [P] [US5] Create mcp-server/tools/auth_verify.py implementing verify_user_ownership(user_id, resource_id) tool
- [ ] T082 [US5] Register tools with MCP SDK in server.py and expose on port 8001
- [ ] T083 [US5] Create mcp-server/requirements.txt with mcp, httpx, pydantic dependencies
- [ ] T084 [US5] Create mcp-server/Dockerfile for containerized deployment

### MCP Tools Logic (FR-032)
- [ ] T085 [US5] Implement task_crud_operation tool calling backend API endpoints via HTTP client
- [ ] T086 [US5] Implement verify_user_ownership tool querying database to check user_id matches task owner
- [ ] T087 [US5] Add error handling and structured JSON responses to all MCP tools

### Backend Subagent References (FR-030, FR-033)
- [ ] T088 [US5] Add subagent reference comments to backend/routes/tasks.py: "# [Subagent]: agents/task-manager-agent.md"
- [ ] T089 [US5] Add subagent reference comments to backend/middleware/jwt.py: "# [Subagent]: agents/auth-agent.md"
- [ ] T090 [US5] Verify all task CRUD operations log subagent usage per spec §AGENTS.md requirements

### Integration & Testing
- [ ] T091 [US5] Start MCP server on port 8001 and verify health endpoint responds
- [ ] T092 [US5] Test task_crud_operation tool: Call with operation="create" → Verify task created in database
- [ ] T093 [US5] Test verify_user_ownership tool: Call with valid user_id/task_id → Verify returns owns_resource=true
- [ ] T094 [US5] Verify constitution.md exists with all 6 principles (already verified in T006)
- [ ] T095 [US5] Verify AGENTS.md exists with complete SDD workflow rules (already verified in T007)

**Acceptance Criteria (User Story 5 - BONUS)**:
- ✅ agents/task-manager-agent.md and agents/auth-agent.md exist with complete specifications
- ✅ MCP server runs on port 8001 and exposes 2+ tools
- ✅ task_crud_operation tool performs all CRUD operations
- ✅ verify_user_ownership tool verifies task ownership
- ✅ Backend code includes subagent references in comments
- ✅ Constitution.md and AGENTS.md exist and are complete
- ✅ MCP tools return structured JSON responses

**Files Created**: agents/task-manager-agent.md, agents/auth-agent.md, mcp-server/server.py, mcp-server/tools/task_crud.py, mcp-server/tools/auth_verify.py, mcp-server/requirements.txt, mcp-server/Dockerfile

---

## Phase 8: Polish & Integration Testing

**Goal**: Final integration testing, Docker setup, deployment preparation, and acceptance validation

**Tasks**:

### Docker & Local Development (FR-024, Plan §Deployment)
- [ ] T096 Create backend/Dockerfile with Python 3.11+, FastAPI, SQLModel dependencies
- [ ] T097 Create frontend/Dockerfile with Node.js 18+, Next.js build
- [ ] T098 Update docker-compose.yml with build contexts, environment variables, volume mounts for all services
- [ ] T099 Test docker-compose up: Verify all services start successfully (frontend:3000, backend:8000, mcp:8001, postgres:5432)

### Environment & Configuration
- [ ] T100 Create backend/requirements.txt with fastapi, sqlmodel, asyncpg, python-jose, passlib, python-multipart
- [ ] T101 Create frontend/package.json with next@16+, react, tailwindcss, better-auth dependencies
- [ ] T102 Verify .env.example includes all required variables: DATABASE_URL, BETTER_AUTH_SECRET, JWT_EXPIRATION
- [ ] T103 Create deployment documentation in README.md: Local setup, environment variables, running with Docker

### End-to-End Integration Testing (All User Stories)
- [ ] T104 Test complete user flow: Register → Login → Create task → View task → Edit task → Mark complete → Delete task
- [ ] T105 Test user isolation: Create User A and User B → Verify A cannot access B's tasks via API or UI
- [ ] T106 Test JWT expiry handling: Wait 24 hours (or set short expiry) → Verify frontend redirects to login on 401
- [ ] T107 Test rate limiting: Attempt 6 login failures → Verify 429 error on 6th attempt
- [ ] T108 Test responsive design: Open landing page and task dashboard on mobile (375px) → Verify fully functional

### Performance Validation (Success Criteria SC-001 to SC-006)
- [ ] T109 Measure registration + login time → Verify < 1 minute (SC-001)
- [ ] T110 Measure task creation time → Verify < 10 seconds (SC-002)
- [ ] T111 Measure task list load time with 1000 tasks → Verify < 2 seconds (SC-003)
- [ ] T112 Measure CRUD operation response time → Verify < 1 second (SC-004)
- [ ] T113 Measure landing page load time → Verify < 3 seconds (SC-005)

### Final Acceptance Testing (All 33 Functional Requirements)
- [ ] T114 Validate all 33 functional requirements (FR-001 to FR-033) against acceptance scenarios in spec.md
- [ ] T115 Validate all 20 success criteria (SC-001 to SC-020) are met
- [ ] T116 Create final test report documenting all passed acceptance scenarios

**Acceptance Criteria (Phase 8)**:
- ✅ All services start successfully with docker-compose up
- ✅ Complete user flow works end-to-end
- ✅ User isolation verified with test users
- ✅ All performance benchmarks met
- ✅ All 33 functional requirements validated
- ✅ All 20 success criteria validated
- ✅ Deployment documentation complete

---

## Dependency Graph

### User Story Completion Order

```
Phase 1 (Setup)
    ↓
Phase 2 (Foundational)
    ↓
Phase 3 (User Story 1: Auth) ← No dependencies
    ↓
Phase 4 (User Story 2: Task Create/View) ← Depends on: User Story 1
    ↓
Phase 5 (User Story 3: Task Update/Delete/Complete) ← Depends on: User Story 2
    ↓
Phase 6 (User Story 4: Landing Page) ← Depends on: User Story 1 (CTA links)
    ↓
Phase 7 (User Story 5: Reusable Intelligence) ← Depends on: User Story 2 & 3
    ↓
Phase 8 (Polish & Integration Testing) ← Depends on: All user stories
```

### Critical Path (Blocking Dependencies)
1. Phase 1 (Setup) → BLOCKS → All phases
2. Phase 2 (Foundational) → BLOCKS → All user story phases
3. User Story 1 (Auth) → BLOCKS → User Story 2, 4
4. User Story 2 (Task CRUD) → BLOCKS → User Story 3, 5
5. User Story 3 (Task Management) → BLOCKS → User Story 5

### Parallel Opportunities

**Within Phase 2 (Foundational)**:
- T006-T007 (Constitution/AGENTS.md) can run in parallel with T009-T014 (Backend setup)
- T016-T019 (Frontend setup) can run in parallel with T009-T014 (Backend setup)

**Within Phase 3 (User Story 1)**:
- T026-T027 (Frontend auth pages) can run in parallel with T020-T025 (Backend auth routes)

**Within Phase 4 (User Story 2)**:
- T040-T042 (Frontend components) can run in parallel with T034-T039 (Backend routes)

**Within Phase 5 (User Story 3)**:
- T055-T057 (Frontend UI buttons) can run in parallel with T050-T054 (Backend endpoints)

**Within Phase 6 (User Story 4)**:
- T066-T069 (All landing page components) can run in parallel

**Within Phase 7 (User Story 5)**:
- T076-T078 (Subagent specs) can run in parallel with T080-T081 (MCP tool implementations)

---

## Parallel Execution Examples

### Example 1: Phase 2 (Foundational) - 3 Parallel Tracks

**Track A (Constitution)**: T006 → T007
**Track B (Backend)**: T008 → T009 → T010 → T011 → T012 → T013 → T014
**Track C (Frontend)**: T015 → T016 → T017 → T018 → T019

All three tracks can run simultaneously.

### Example 2: Phase 3 (User Story 1) - 2 Parallel Tracks

**Track A (Backend)**: T020 → T021 → T022 → T023 → T024 → T025
**Track B (Frontend)**: T026 → T027 → T028 → T029 → T030

Then merge for integration: T031 → T032 → T033

### Example 3: Phase 7 (User Story 5) - 3 Parallel Tracks

**Track A (Subagents)**: T076 → T077 → T078
**Track B (MCP Server)**: T079 → T080 → T081 → T082 → T083 → T084
**Track C (MCP Logic)**: T085 → T086 → T087

Then: T088 → T089 → T090 → T091 → T092 → T093 → T094 → T095

---

## Task Summary

**Total Tasks**: 116
**Tasks by Phase**:
- Phase 1 (Setup): 5 tasks
- Phase 2 (Foundational): 14 tasks (T006-T019)
- Phase 3 (User Story 1 - Auth): 14 tasks (T020-T033)
- Phase 4 (User Story 2 - Task CRUD): 16 tasks (T034-T049)
- Phase 5 (User Story 3 - Task Management): 16 tasks (T050-T065)
- Phase 6 (User Story 4 - Landing Page): 10 tasks (T066-T075)
- Phase 7 (User Story 5 - Reusable Intelligence): 20 tasks (T076-T095)
- Phase 8 (Polish & Integration): 21 tasks (T096-T116)

**Parallel Tasks**: 23 tasks marked [P] enabling concurrent execution

**User Story Coverage**:
- ✅ User Story 1 (P1): 14 tasks
- ✅ User Story 2 (P1): 16 tasks
- ✅ User Story 3 (P2): 16 tasks
- ✅ User Story 4 (P2): 10 tasks
- ✅ User Story 5 (P3 - BONUS): 20 tasks

**Estimated Points**: 250 (50 basic + 200 bonus)

---

## Implementation Notes

### Task Execution Guidelines

1. **Follow Sequential Order**: Tasks within a phase should generally be executed in order unless marked [P]
2. **Parallel Execution**: Tasks marked [P] can run in parallel with other [P] tasks in the same phase
3. **User Story Labels**: Tasks marked [US1], [US2], etc. belong to specific user stories for traceability
4. **Independent Testing**: Each user story phase can be tested independently using the criteria provided
5. **Task IDs in Code**: All code files must reference their Task ID in comments: `# [Task]: T042`

### Incremental Delivery

**Sprint 1 (MVP)**: Phase 1-4 (Setup + Foundational + Auth + Task CRUD)
- Delivers: Working authentication + Basic task creation/viewing
- Validates: Architecture, database, API, frontend, user isolation
- Estimated: ~50 tasks

**Sprint 2 (Full CRUD + Marketing)**: Phase 5-6 (Task Management + Landing Page)
- Delivers: Complete CRUD operations + Marketing landing page
- Validates: Full feature set for basic level (50 points)
- Estimated: ~26 tasks

**Sprint 3 (Bonus Features)**: Phase 7 (Reusable Intelligence)
- Delivers: Subagents + MCP server + Constitution compliance
- Validates: Bonus features (200 points)
- Estimated: ~20 tasks

**Sprint 4 (Polish)**: Phase 8 (Integration Testing + Deployment)
- Delivers: Production-ready deployment
- Validates: All acceptance criteria
- Estimated: ~21 tasks

### Testing Strategy

- **Unit Testing**: Optional for Phase II (focus on manual testing per spec)
- **Integration Testing**: Required at end of each user story phase
- **End-to-End Testing**: Required in Phase 8 for complete user flows
- **Acceptance Testing**: Validate against spec.md acceptance scenarios
- **Performance Testing**: Validate against success criteria (SC-001 to SC-020)

---

## Success Validation

Before marking the feature complete, verify:

- [ ] All 5 user stories fully implemented and tested independently
- [ ] All 33 functional requirements (FR-001 to FR-033) validated
- [ ] All 20 success criteria (SC-001 to SC-020) met
- [ ] Constitution compliance verified (6 core principles)
- [ ] AGENTS.md compliance verified (cross-agent rules)
- [ ] Subagent specifications complete (task-manager-agent.md, auth-agent.md)
- [ ] MCP server running with 2+ working tools
- [ ] Docker Compose successfully starts all services
- [ ] User isolation verified (User A cannot access User B's data)
- [ ] JWT authentication and rate limiting working
- [ ] Landing page responsive on mobile (375px min)
- [ ] All code files include Task ID references in comments

**Total Hackathon Points**: 250 (50 basic + 200 bonus) 🎯
