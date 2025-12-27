---
id: 1
title: Create Hackathon Todo App Constitution
stage: constitution
date: 2025-01-10
surface: agent
model: Qwen
feature: none
branch: main
user: user
command: /sp.constitution
labels:
  - constitution
  - hackathon
  - todo-app
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests: []
outcome: "Constitution successfully created with 6 core principles, tech stack requirements, and governance procedures for the Hackathon II Phase I Todo Console project."
evaluation: "All required sections were properly filled with hackathon-specific requirements. The document follows the template structure and includes a sync impact report."
---

# Prompt History Record

## Prompt
```
/sp.constitution Create the constitution for Hackathon II Phase I: In-Memory Python Console Todo App. This is the foundational governing document stored at .specify/memory/constitution.md (or specs/constitution.md per hackathon requirements). It defines immutable principles, quality standards, tech stack, and rules that ALL specifications, plans, tasks, and implementations MUST follow without exception. Claude Code must reference this constitution in EVERY future interaction for this project.

Project Context (from Hackathon Spec):
- Phase I: Build command-line Todo app storing tasks IN-MEMORY (no database/persistence).
- Basic Level Features ONLY: 1. Add Task (title + description), 2. Delete Task (by ID), 3. Update Task (details by ID), 4. View Task List (with status indicators), 5. Mark Complete (toggle by ID).
- STRICT NO MANUAL CODING: All code generated via spec refinement + Claude Code.
- Development Workflow: Agentic Dev Stack (Spec → Plan → Tasks → Implement). Review prompts/iterations for judging.
- Tech Stack: UV package manager, Python 3.13+, Claude Code, Spec-Kit Plus.
- Project Structure: GitHub repo with: Constitution file, specs/ history folder (all specs), /src/ folder (source code), README.md (setup), CLAUDE.md (instructions).
- Windows: Mandate WSL 2 (wsl --install; wsl --set-default-version 2; wsl --install -d Ubuntu-22.04).
- Clean Code Principles: PEP 8, type hints (typing module), modular design, error handling, no globals except task list.

Core Principles (Make these NON-NEGOTIABLE Articles):
1. **Spec Primacy**: Every line of code originates from a refined spec. Refine specs iteratively until Claude Code output is perfect—no manual edits.
2. **In-Memory Only**: Tasks stored in a single list/dict in memory. Data lost on exit (no files/DB).
3. **Console CLI Excellence**: Text-based menu loop. Clear prompts, ID-based ops, status indicators (e.g., [✓] Complete, [ ] Pending). Validate inputs (e.g., valid ID, non-empty title).
4. **Tech Stack Lock**: Python 3.13+ (check sys.version), UV for deps (minimal: none initially), no external libs beyond stdlib + typing/dataclasses.
5. **Code Quality Gates**:
   - 100% type hints (dataclasses for Task: id: int, title: str, desc: str, completed: bool).
   - Modular: /src/todo_app.py (main), /src/task.py (Task model), /src/cli.py (menu).
   - Error Handling: User-friendly messages (e.g., "Task ID not found"), no crashes.
   - Testing: pytest-ready (bonus: generate tests/ dir with 80%+ coverage).
6. **Hackathon Deliverables**:
   - Demo all 5 features in console.
   - README: uv sync; python src/todo_app.py; WSL instructions.
   - CLAUDE.md: Instructions for Claude Code (reference constitution, specs).
7. **Spec-Kit Plus Rules**: Use organized specs/ (overview.md, features/task-crud.md). Reference @specs/file.md. Follow .spec-kit/config.yaml.
8. **Quality Metrics**: Readable output, unique auto-IDs (incrementing int), case-insensitive commands.

Structure the constitution.md as:
# Project Constitution: Hackathon II Phase I Todo Console
## Preamble: [Hackathon summary]
## Article 1: Principles [List 5-9 articles]
## Article 2: Tech Stack & Constraints
## Article 3: Code Standards
## Article 4: Folder Structure
## Article 5: Workflow Enforcement
## Article 6: Quality Gates & Metrics
## Signatures: [AI/Human approval]

Generate precisely, consult hackathon PDF pages 1-6 if attached (@document), ensure testable/measurable rules. Output ONLY the constitution.md content ready to save.
```

## Response
```
The constitution for the Hackathon II Phase I Todo Console has been successfully created and saved to `.specify/memory/constitution.md`. Here's a summary:

**New Version**: 1.0.0 (Initial creation)
**Bump Rationale**: This is the initial version of the constitution for the Hackathon II Phase I Todo Console project, establishing foundational principles and guidelines.

**Files Updated**:
- `.specify/memory/constitution.md` - The main constitution file with all principles, constraints, and governance rules

**Suggested Commit Message**:
```
docs: create constitution for Hackathon II Phase I Todo Console v1.0.0
```

The constitution includes 6 core principles covering spec primacy, in-memory storage, CLI excellence, tech stack constraints, code quality gates, and hackathon deliverables. It also defines the tech stack, code standards, folder structure, workflow enforcement, quality gates, and governance procedures for the project.

All placeholders from the template have been replaced with specific values relevant to the hackathon project, and a Sync Impact Report has been included at the top of the file to document the changes made.

The constitution is now ready for use as the foundational governing document for the Hackathon II Phase I Todo Console project.
```