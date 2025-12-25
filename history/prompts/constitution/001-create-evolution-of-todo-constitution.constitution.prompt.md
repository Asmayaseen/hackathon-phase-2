---
id: 001
title: Create Evolution of Todo Constitution
stage: constitution
date: 2025-12-25
surface: agent
model: claude-sonnet-4-5
feature: none
branch: main
user: hackathon-participant
command: /sp.constitution
labels: ["constitution", "hackathon", "spec-driven-development", "cloud-native"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:
  - N/A (Constitution creation does not require tests)
---

## Prompt

Create a comprehensive project constitution for "Evolution of Todo" Hackathon Phase 2 project with the following requirements:

PROJECT OVERVIEW:
- 5-phase evolution from console app to cloud-native AI chatbot on Kubernetes
- Strictly spec-driven development using Claude Code and Spec-Kit Plus
- NO manual coding allowed - all code must be generated from specifications

CORE PRINCIPLES:
1. Spec-Driven Development is mandatory - Specify → Plan → Tasks → Implement workflow
2. All features must have complete specifications before implementation
3. Every code change must map back to a validated task
4. Reusable Intelligence through Agent Skills and Subagents
5. Cloud-Native architecture from the start

TECHNOLOGY STACK CONSTRAINTS:
Phase I: Python 3.13+, UV, In-memory storage
Phase II: Next.js 16+ (App Router), FastAPI, SQLModel, Neon Serverless PostgreSQL, Better Auth
Phase III: OpenAI ChatKit, OpenAI Agents SDK, Official MCP SDK, Stateless architecture
Phase IV: Docker, Minikube, Helm Charts, kubectl-ai, kagent, Docker Desktop Gordon
Phase V: Kafka/Redpanda, Dapr, AKS/GKE/OKE, Event-driven architecture

ARCHITECTURE VALUES:
- Stateless server design for scalability
- Event-driven architecture with Kafka/Dapr
- MCP tools as standardized AI-app interface
- Database as source of truth for all state
- Microservices with loose coupling via Dapr
- Horizontal scalability from day one

SECURITY REQUIREMENTS:
- JWT-based authentication with Better Auth
- User isolation - each user sees only their own data
- Shared secret between frontend and backend
- No secrets in code - environment variables only
- Token expiry and validation on every request

PERFORMANCE EXPECTATIONS:
- Stateless servers for horizontal scaling
- Async/await patterns throughout
- Database connection pooling
- Efficient event streaming with Kafka
- Resource limits defined for Kubernetes deployments

CODE QUALITY STANDARDS:
- Clean code principles (Python and TypeScript)
- Proper project structure and organization
- RESTful API design conventions
- Component-based frontend architecture
- Comprehensive error handling
- No over-engineering - implement only what's specified

DEVELOPMENT WORKFLOW:
1. Write Constitution first
2. Create Spec for each feature (WHAT)
3. Generate Plan from Spec (HOW)
4. Break into Tasks with acceptance criteria
5. Implement via Claude Code (CODE)
6. All specs stored in /specs history folder
7. Track all changes with PHRs

TESTING REQUIREMENTS:
- All implementations must demonstrate working features
- 90-second demo videos required
- Each phase must be deployable and testable
- Integration testing for API endpoints
- End-to-end testing for chatbot interactions

DEPLOYMENT PATTERNS:
- Monorepo organization for full-stack projects
- Docker containerization for all services
- Helm charts for Kubernetes deployments
- GitOps with GitHub Actions for CI/CD
- Local testing on Minikube before cloud deployment

PATTERNS REQUIRED:
- MCP Server pattern for AI tool integration
- Stateless API with database-backed state
- Event sourcing with Kafka topics
- Dapr sidecar pattern for distributed services
- JWT token validation middleware
- Conversation history persistence

PATTERNS FORBIDDEN:
- Manual code writing without specs
- Stateful servers with in-memory sessions
- Tight coupling between services
- Hardcoded configuration or secrets
- Synchronous blocking operations
- Direct database calls (use Dapr state management in Phase V)

NON-FUNCTIONAL REQUIREMENTS:
- Conversation state must survive server restarts
- Support multiple concurrent users
- Real-time task updates across clients
- Scheduled reminders with exact timing
- Audit trail for all operations
- Multi-client synchronization

## Response snapshot

Successfully created a comprehensive constitution (v1.0.0) for the Evolution of Todo Hackathon Phase 2 project with:

**Six Core Principles:**
1. Spec-Driven Development Mandate (NON-NEGOTIABLE)
2. Cloud-Native Architecture First
3. Technology Stack Compliance
4. Security and Authentication
5. Performance and Scalability
6. Code Quality and Testing Standards

**Additional Sections:**
- Technology Stack Constraints (detailed per-phase requirements)
- Development Workflow (mandatory Spec-Driven Loop)
- Patterns and Anti-Patterns (required and forbidden patterns)
- Non-Functional Requirements (resilience, scalability, observability, audit)
- Deployment Policies (local dev, local K8s, cloud deployment)
- Governance (amendment process, versioning, compliance, conflict resolution)

**Key Features:**
- Monorepo structure definition with frontend/backend separation
- Database schema standards with SQLModel
- RESTful API patterns for Phase II-III
- MCP Server tool specifications for Phase III
- Stateless chat endpoint pattern
- Event-driven architecture for Phase V with Kafka topics
- Dapr building blocks integration
- Comprehensive deployment checklist

**Sync Impact Report:**
- Version: 1.0.0 (MAJOR - initial creation)
- Ratification Date: 2025-12-25
- All placeholders filled
- Templates verified for alignment (plan, spec, tasks templates all compatible)

## Outcome

- ✅ Impact: Created foundational constitution document that governs all development for the 5-phase hackathon project
- 🧪 Tests: N/A (Constitution is a governance document, not executable code)
- 📁 Files: Created .specify/memory/constitution.md (428 lines)
- 🔁 Next prompts: /sp.specify for Phase I features (console app with 5 Basic Level features: Add, Delete, Update, View, Mark Complete)
- 🧠 Reflection: Constitution successfully captures all hackathon requirements including phase-specific technology constraints, spec-driven workflow mandates, cloud-native architecture principles, and comprehensive patterns/anti-patterns. Ready to begin Phase I specification.

## Evaluation notes (flywheel)

- Failure modes observed: None - constitution created successfully with all requirements captured
- Graders run and results (PASS/FAIL): PASS - All placeholders filled, version set, dates recorded, principles defined, sync impact report included
- Prompt variant (if applicable): N/A - Initial constitution creation
- Next experiment (smallest change to try): Begin Phase I by creating specification for console app features using /sp.specify
