# History Directory

**[Task]**: T093
**[Spec]**: specs/001-phase-ii-web-app/spec.md
**[Phase]**: Hackathon II Phase II - BONUS

## Purpose

This directory stores the development history for the Evolution of Todo project, including Prompt History Records (PHRs) and Architecture Decision Records (ADRs).

## Structure

```
history/
├── prompts/              # Prompt History Records (PHRs)
│   ├── constitution/     # PHRs for constitution creation/updates
│   ├── general/          # PHRs for general development tasks
│   └── 001-phase-ii-web-app/  # PHRs for Phase II feature work
└── adr/                  # Architecture Decision Records
```

## Prompt History Records (PHRs)

PHRs capture every AI agent development session:

**Format**: `<ID>-<title>.<stage>.prompt.md`

**Stages**:
- `constitution` → Constitution creation/updates
- `spec` → Specification generation
- `plan` → Implementation planning
- `tasks` → Task breakdown
- `red` → Test writing (TDD red phase)
- `green` → Implementation (TDD green phase)
- `refactor` → Code refactoring
- `explainer` → Documentation/explanation
- `misc` → Feature-specific miscellaneous
- `general` → General development tasks

**Routing**:
- Constitution work → `prompts/constitution/`
- Feature-specific work → `prompts/<feature-name>/`
- General work → `prompts/general/`

**Contents**:
- User input (verbatim)
- Agent response (summary)
- Files created/modified
- Tests run
- Commands executed
- Outcomes and learnings

## Architecture Decision Records (ADRs)

ADRs document significant architectural decisions:

**Format**: `<ID>-<decision-title>.md`

**Required for**:
- Framework choices (Next.js, FastAPI, SQLModel)
- Data model design (User, Task entities)
- API design patterns (RESTful conventions)
- Security patterns (JWT authentication)
- Scalability decisions (stateless architecture)

**ADR Template**:
```markdown
# ADR-XXX: Decision Title

## Status
Accepted | Proposed | Superseded by ADR-YYY

## Context
What is the issue we're trying to solve?

## Decision
What did we decide?

## Consequences
- Positive: ...
- Negative: ...
- Risks: ...
```

## Usage

### Creating PHRs

Automated via Claude Code after each development session:
```bash
.specify/scripts/bash/create-phr.sh --title "implement-task-crud" --stage "green" --feature "001-phase-ii-web-app"
```

### Creating ADRs

Manual creation for significant decisions:
```bash
.specify/scripts/bash/create-adr.sh --title "stateless-chat-architecture"
```

Or via Claude Code command:
```
/sp.adr stateless-chat-architecture
```

## Governance

- All PHRs MUST be created after development sessions
- ADRs required for decisions that:
  - Have long-term consequences
  - Involved evaluating multiple alternatives
  - Are cross-cutting concerns
- PHRs and ADRs stored in version control for traceability

## Related Files

- [Constitution](.specify/memory/constitution.md) - Project principles
- [AGENTS.md](AGENTS.md) - Cross-agent rules
- [CLAUDE.md](CLAUDE.md) - Claude Code guidance

---

**Version**: 1.0.0 | **Created**: 2025-12-25 | **Author**: Asma Yaseen
