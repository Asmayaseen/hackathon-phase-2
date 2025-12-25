# Phase II Full-Stack Todo Web App

<!-- [Task]: T004, T103 -->
<!-- [Spec]: specs/001-phase-ii-web-app/spec.md -->
<!-- [Phase]: Hackathon II Phase II - Polish -->

**Hackathon**: Evolution of Todo - Phase II
**Author**: Asma Yaseen
**Date**: 2025-12-25
**Points**: 250 (50 basic + 200 bonus)

## Tech Stack

- **Frontend**: Next.js 16 (App Router), TypeScript, Tailwind CSS, Better Auth
- **Backend**: FastAPI, Python 3.11+, SQLModel, asyncpg
- **Database**: Neon Serverless PostgreSQL
- **MCP Server**: Official MCP Python SDK
- **Authentication**: JWT tokens with Better Auth
- **Deployment**: Docker, Docker Compose

## Features

### Basic Level (50 Points)
- ✅ User authentication (register/login with JWT)
- ✅ Task CRUD operations (Create, Read, Update, Delete, Mark Complete)
- ✅ User isolation (users see only their tasks)
- ✅ Modern responsive UI (Tailwind CSS + shadcn/ui)
- ✅ Landing page with hero, features, tech stack sections

### Bonus Level (+200 Points)
- ✅ Reusable subagent specifications (task-manager-agent.md, auth-agent.md)
- ✅ MCP server with AI agent tools (task_crud_operation, verify_user_ownership)
- ✅ Constitution.md (project principles)
- ✅ AGENTS.md (cross-agent collaboration rules)

## Quick Start

### Prerequisites

- Node.js 18+
- Python 3.11+
- Docker Desktop
- Neon PostgreSQL account (free tier)

### Local Setup

1. **Clone repository**:
```bash
git clone <your-repo-url>
cd hackathon-phase-2
```

2. **Environment variables**:
```bash
cp .env.example .env
# Edit .env and add your DATABASE_URL and BETTER_AUTH_SECRET
```

3. **Install dependencies**:

**Frontend**:
```bash
cd frontend
npm install
```

**Backend**:
```bash
cd backend
pip install -r requirements.txt
```

**MCP Server**:
```bash
cd mcp-server
pip install -r requirements.txt
```

4. **Run with Docker Compose** (recommended):

**Method 1: Docker Compose (Easiest)**
```bash
# Start all services (frontend, backend, mcp-server, postgres)
docker-compose up --build

# Or run in detached mode
docker-compose up -d

# View logs
docker-compose logs -f

# Stop all services
docker-compose down

# Stop and remove volumes (reset database)
docker-compose down -v
```

**Service URLs after docker-compose up**:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs
- MCP Server: http://localhost:8001
- PostgreSQL: localhost:5432

**OR Method 2: Run services individually**:

**Backend**:
```bash
cd backend
uvicorn main:app --reload --port 8000
```

**Frontend**:
```bash
cd frontend
npm run dev
```

**MCP Server**:
```bash
cd mcp-server
python server.py
```

5. **Access the application**:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs
- MCP Server: http://localhost:8001

## Project Structure

```
hackathon-phase-2/
├── .specify/              # Spec-Kit Plus configuration
│   └── memory/
│       └── constitution.md
├── specs/                 # Feature specifications
│   └── 001-phase-ii-web-app/
│       ├── spec.md
│       ├── plan.md
│       ├── tasks.md
│       └── data-model.md
├── history/
│   └── prompts/          # PHR records
├── agents/               # Reusable subagents (BONUS)
│   ├── task-manager-agent.md
│   └── auth-agent.md
├── frontend/             # Next.js application
├── backend/              # FastAPI application
├── mcp-server/           # MCP tools server (BONUS)
├── docker-compose.yml
├── AGENTS.md            # Cross-agent rules (BONUS)
└── README.md
```

## Development Workflow

This project follows **Spec-Driven Development (SDD)**:

1. **Specify** → Define WHAT (requirements, user stories)
2. **Plan** → Define HOW (architecture, components)
3. **Tasks** → Break into atomic work units
4. **Implement** → Write code with task references

Every code file includes task references:
```python
# [Task]: T-042
# [Spec]: specs/001-phase-ii-web-app/spec.md
# [Phase]: Hackathon II Phase II
```

## Testing

### Manual Testing
1. Register new account at /signup
2. Login with credentials
3. Create tasks at /tasks
4. Edit, delete, mark tasks as complete
5. Verify user A cannot see user B's tasks

### API Testing
```bash
# Register
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"password123"}'

# Login
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"password123"}'

# Create task (replace TOKEN with JWT from login)
curl -X POST http://localhost:8000/api/123/tasks \
  -H "Authorization: Bearer TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title":"My first task","description":"Test description"}'
```

## Deployment

### Docker Production Build
```bash
docker-compose -f docker-compose.prod.yml up --build
```

### Environment Variables (Production)
- `DATABASE_URL`: Neon PostgreSQL connection string
- `BETTER_AUTH_SECRET`: 32+ character secret key
- `JWT_EXPIRATION`: Token expiry in seconds (86400 = 24 hours)

## Hackathon Submission

- **GitHub Repository**: <your-repo-url>
- **Live Demo (Frontend)**: <vercel-url>
- **Backend API**: <render/railway-url>
- **Demo Video**: <youtube-link> (< 90 seconds)
- **WhatsApp**: <your-number>

## Judging Criteria

### Basic Level (50 points)
- Landing page with modern UI ✅
- User authentication (JWT) ✅
- Task CRUD with user isolation ✅
- Responsive design ✅
- Working deployment ✅

### Bonus Level (+200 points)
- Reusable subagent specifications ✅
- MCP server with 3+ tools ✅
- Constitution.md (5+ principles) ✅
- AGENTS.md (SDD workflow) ✅
- Code references to subagents ✅

## License

MIT License - Asma Yaseen © 2025
