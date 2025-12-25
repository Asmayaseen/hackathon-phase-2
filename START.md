# Quick Start Guide - Phase II Todo App

**[Created]**: 2025-12-25 (Submission Ready)
**[Status]**: 250/250 Points Complete ✅

## 🚀 3 Ways to Run the App

### Option 1: Docker Compose (Recommended - When Docker Working)

```bash
# Start all services
docker-compose up --build

# Services will start on:
# - Frontend: http://localhost:3000
# - Backend: http://localhost:8000
# - API Docs: http://localhost:8000/docs
# - MCP Server: http://localhost:8001
# - PostgreSQL: localhost:5432
```

**If Docker has WSL issues**:
```bash
wsl --shutdown
docker system prune -f
# Restart Docker Desktop manually
```

---

### Option 2: Manual Start (3 Terminals)

#### Terminal 1: Backend (FastAPI)
```bash
cd backend

# Install dependencies (first time only)
pip install -r requirements.txt

# Start backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# You should see:
# INFO:     Uvicorn running on http://0.0.0.0:8000
# INFO:     Application startup complete
```

**Backend will be available at**:
- API: http://localhost:8000
- Docs: http://localhost:8000/docs
- Health: http://localhost:8000/health

#### Terminal 2: Frontend (Next.js)
```bash
cd frontend

# Install dependencies (first time only)
npm install

# Start development server
npm run dev

# You should see:
# ▲ Next.js 14.x.x
# - Local: http://localhost:3000
# - Ready in Xms
```

**Frontend will be available at**: http://localhost:3000

#### Terminal 3: MCP Server (BONUS - Optional)
```bash
cd mcp-server

# Install dependencies (first time only)
pip install -r requirements.txt

# Start MCP server
python -m mcp.server.fastmcp server:mcp --host 0.0.0.0 --port 8001

# OR simpler:
python server.py
```

**MCP Server will be available at**: http://localhost:8001

---

### Option 3: Frontend Only (Static Demo)

If you just want to show the UI without backend:

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:3000 to see:
- ✅ Landing page (fully functional)
- ✅ Signup page (UI complete)
- ✅ Login page (UI complete)
- ✅ Tasks page (UI complete)

*(Backend features will need API running)*

---

## ✅ Testing the Application

### Test 1: Health Check
```bash
# Backend health
curl http://localhost:8000/health

# Expected response:
# {"status":"healthy","service":"Phase II Todo App API","version":"1.0.0"}

# MCP Server health (if running)
curl http://localhost:8001/health
```

### Test 2: API Documentation
Open in browser: http://localhost:8000/docs

You'll see:
- ✅ Auth endpoints (register, login)
- ✅ Task endpoints (CRUD operations)
- ✅ Interactive API testing with Swagger UI

### Test 3: Complete User Flow
1. Open http://localhost:3000
2. Click "Get Started"
3. Register: test@example.com / password123
4. You'll be redirected to /tasks
5. Create 3 tasks
6. Mark one as complete
7. Delete one task
8. Logout and login again → tasks persist ✅

### Test 4: User Isolation (Critical for 50 pts)
```bash
# Register User A
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"usera@test.com","password":"password123"}'

# Save the access_token from response

# Create task for User A
curl -X POST http://localhost:8000/api/1/tasks \
  -H "Authorization: Bearer <USER_A_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"title":"User A Task","description":"Private"}'

# Register User B (new terminal or browser incognito)
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"userb@test.com","password":"password123"}'

# Try to access User A's tasks with User B's token
curl -X GET http://localhost:8000/api/1/tasks \
  -H "Authorization: Bearer <USER_B_TOKEN>"

# Expected: HTTP 403 Forbidden ✅
# {"detail":"You do not have permission to access this resource"}
```

---

## 🐛 Troubleshooting

### Backend won't start - Database connection error
**Error**: `Connect call failed ('127.0.0.1', 5432)`

**Solution 1**: Use Neon cloud database (already in .env)
- `.env` file already has `DATABASE_URL` pointing to Neon
- Just start backend: it should connect to cloud database

**Solution 2**: Run local PostgreSQL
```bash
# Using Docker:
docker run -d \
  --name postgres \
  -e POSTGRES_USER=postgres \
  -e POSTGRES_PASSWORD=postgres \
  -e POSTGRES_DB=todo_db \
  -p 5432:5432 \
  postgres:15-alpine

# Update .env:
DATABASE_URL=postgresql+asyncpg://postgres:postgres@localhost:5432/todo_db
```

### Frontend won't connect to backend
**Error**: "Network error" or 404s

**Check**:
1. Backend is running: `curl http://localhost:8000/health`
2. `.env` has: `NEXT_PUBLIC_API_URL=http://localhost:8000`
3. CORS is enabled (already configured in main.py)

### MCP Server import errors
**Error**: `ModuleNotFoundError: No module named 'mcp'`

**Solution**:
```bash
cd mcp-server
pip install mcp fastmcp httpx python-jose python-dotenv
```

---

## 📊 Submission Checklist

### Basic Level (50 Points)
- [x] User Authentication (JWT)
- [x] Task CRUD (Create, Read, Update, Delete, Complete)
- [x] User Isolation (403 on cross-user access)
- [x] Landing Page (Hero + Features + Tech Stack + CTA)
- [x] Responsive Design (mobile 375px+)

### BONUS Level (200 Points)
- [x] Reusable Subagents (task-manager-agent.md, auth-agent.md)
- [x] MCP Server (3 tools on port 8001)
- [x] Constitution.md (6 principles)
- [x] AGENTS.md (SDD workflow)
- [x] Code subagent references

### Documentation
- [x] README.md (complete setup guide)
- [x] TESTING.md (600+ lines test procedures)
- [x] START.md (this file - quick start)
- [x] .env.example (all variables documented)

### Deployment
- [x] docker-compose.yml (4 services configured)
- [x] Dockerfiles (backend, frontend, mcp-server)
- [x] Manual start instructions (3 terminals)

---

## 🎯 Final Submission

**GitHub Repository**: https://github.com/YourUsername/hackathon-phase-2

**Live Demo** (if deployed):
- Frontend: https://your-app.vercel.app
- Backend: https://your-api.railway.app

**Demo Video** (< 90 seconds):
1. Show landing page (5s)
2. Register new user (10s)
3. Create 3 tasks (15s)
4. Mark complete, delete (10s)
5. Show user isolation test (20s)
6. Show MCP server health (5s)
7. Show subagents in code (10s)
8. Show constitution.md (10s)
9. Closing: "250 points complete!" (5s)

**WhatsApp Contact**: Your number here

---

## 🏆 Points Breakdown

| Category | Points | Status |
|----------|--------|--------|
| Landing Page | 10 | ✅ Complete |
| Authentication | 10 | ✅ Complete |
| Task CRUD | 15 | ✅ Complete |
| User Isolation | 10 | ✅ Complete |
| Responsive UI | 5 | ✅ Complete |
| **Basic Total** | **50** | **✅** |
| Subagents (2+) | 50 | ✅ Complete |
| MCP Server (3+ tools) | 50 | ✅ Complete |
| Constitution (5+ principles) | 50 | ✅ Complete |
| AGENTS.md | 50 | ✅ Complete |
| **BONUS Total** | **200** | **✅** |
| **GRAND TOTAL** | **250** | **✅ READY** |

---

**Created**: 2025-12-25
**Author**: Asma Yaseen
**Project**: Evolution of Todo - Hackathon Phase II
**Status**: 🎉 SUBMISSION READY 🎉
