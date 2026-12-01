# CLAUDE.md - Tech Newsletter Project Rules

> Project-specific rules for Claude Code. This file is read automatically.

---

## Project Overview

**Project Name:** Tech Newsletter
**Description:** A single-file Python CLI. Two CrewAI agents run sequentially: a Researcher finds
today's top 3 tech news stories using `SerperDevTool`, and a Writer produces an exactly 5-line
newsletter (header, 3 story lines, closing "Why it matters:" line). See `INITIAL.md` for the full requirements.

**Tech Stack:**
- Python 3.10–3.13 (3.12 recommended for CrewAI)
- CrewAI (`Agent`, `Task`, `Crew`, `Process`, `LLM`) + `crewai-tools` (`SerperDevTool`)
- OpenAI as the LLM (`LLM_MODEL`, default `gpt-4o`)
- Serper.dev for Google search results

---

## Project Structure

```
CrewAI_Tech Newsletter/
├── tech_newsletter.py  # ALL code lives here
├── requirements.txt    # crewai, crewai-tools, python-dotenv
├── .env                # local OPENAI_API_KEY + SERPER_API_KEY (git-ignored, never commit)
├── .env.example        # committed template with mock keys
├── .gitignore          # ignores .env, venvs, caches
├── INITIAL.md          # requirements
└── CLAUDE.md           # these rules
```

---

## Hard Requirements

- ✅ All code stays in **one file**: `tech_newsletter.py`. Do not add modules, packages or test files.
- ✅ Exactly **two Agents**: Researcher (`tools=[SerperDevTool()]`) and Writer (no tools). Each has `role`, `goal`, `backstory` as real sentences and `verbose=True`.
- ✅ Exactly **two Tasks**: research (top 3 stories for `{date}`) and writing (`context=[research_task]`, output is exactly 5 lines: header, 3 story lines, closing line starting "Why it matters:").
- ✅ One `Crew(agents=[...], tasks=[...], process=Process.sequential)`, run with
  `crew.kickoff(inputs={"date": today})`, and **`print()` the result** (`print()` is the script's output).
- ✅ Load `OPENAI_API_KEY` and `SERPER_API_KEY` from `.env` via `load_dotenv()`.

---

## Forbidden

- ❌ Hard-coding API keys, or committing `.env` or any file that contains a key
- ❌ Splitting code across multiple files
- ❌ Adding agents, tasks or tools beyond the requirements
- ❌ `Process.hierarchical` or parallel/async tasks; the flow must be sequential

---

## Code Standards

- Type hints on functions; a docstring on `main()`
- A `main()` function guarded by `if __name__ == "__main__":`
- Exit with a clear message (`sys.exit("...")`) when either API key is missing or still the mock value; no stack traces for user errors

---

## Commands

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows  (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt

# Copy .env.example to .env and put in real keys:
#   OPENAI_API_KEY=sk-...
#   SERPER_API_KEY=...          (free key at https://serper.dev)
python tech_newsletter.py
```

---

## Commit Message Format

```
feat: add [feature]
fix: fix [bug]
docs: update [documentation]
```
