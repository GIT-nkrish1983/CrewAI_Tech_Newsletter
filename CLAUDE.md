# CLAUDE.md - CrewAI Travel Planner Project Rules

> Project-specific rules for Claude Code. This file is read automatically.

---

## Project Overview

**Project Name:** CrewAI Travel Planner
**Description:** A single-file Python CLI. The user types in a city, and one CrewAI Travel Planner
agent suggests exactly 3 places to visit there. See `INITIAL.md` for the full requirements.

**Tech Stack:**
- Python 3.10–3.13 (3.12 recommended for CrewAI)
- CrewAI (`Agent`, `Task`, `Crew`, `LLM`)
- OpenAI as the LLM (`LLM_MODEL`, default `gpt-4o`)

---

## Project Structure

```
AgenticDevelopment_CrewAI_Travel_planner/
├── travel_planner.py   # ALL code lives here
├── requirements.txt    # crewai, python-dotenv
├── .env                # local OPENAI_API_KEY (git-ignored, never commit)
├── .env.example        # committed template with a mock key
├── .gitignore          # ignores .env, venvs, caches
├── INITIAL.md          # requirements
└── CLAUDE.md           # these rules
```

---

## Hard Requirements

- ✅ All code stays in **one file**: `travel_planner.py`. Do not add modules, packages or test files.
- ✅ Ask for the city with `input()` when the script starts.
- ✅ Exactly **one Agent** (`role`, `goal`, `backstory` as real sentences, `verbose=True`).
- ✅ Exactly **one Task**: the description asks for exactly 3 places in `{city}`, and `expected_output` describes the answer's shape.
- ✅ One `Crew([agent], [task])`, run with `crew.kickoff(inputs={"city": city})`, and **`print()` the result**.
  (`print()` is required here; it is the script's output.)
- ✅ Read `OPENAI_API_KEY` from the environment.

---

## Forbidden

- ❌ Hard-coding API keys, or committing `.env` or any file that contains a key
- ❌ Splitting code across multiple files
- ❌ Adding extra agents, tasks or tools beyond the requirements

---

## Code Standards

- Type hints on functions; a docstring on `main()`
- A `main()` function guarded by `if __name__ == "__main__":`
- Exit with a clear message (`sys.exit("...")`) when the API key or the city is missing; no stack traces for user errors

---

## Commands

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows  (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt

# Put your real key in .env (OPENAI_API_KEY=sk-...), or set it in the shell:
$env:OPENAI_API_KEY = "sk-..."  # PowerShell (bash: export OPENAI_API_KEY="sk-...")
python travel_planner.py
```

---

## Commit Message Format

```
feat: add [feature]
fix: fix [bug]
docs: update [documentation]
```
