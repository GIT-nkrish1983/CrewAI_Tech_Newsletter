# PRP: Tech Newsletter

> Implementation blueprint for a single-file, two-agent CrewAI script.

---

## METADATA

| Field | Value |
|-------|-------|
| **Product** | Tech Newsletter |
| **Type** | Command-line script (single file) |
| **Version** | 1.0 |
| **Created** | 2026-12-01 |
| **Complexity** | Low |

---

## PRODUCT OVERVIEW

**Description:** A Researcher agent uses `SerperDevTool` to find today's top 3 technical news
stories. A Writer agent then turns them into a Markdown newsletter: 5 bullet points per story,
with the 5th bullet explaining why the news matters. The agents run sequentially.

**Value:** A fresh, scannable daily tech digest in one command, with source links.

**MVP Scope:**
- [ ] Load `OPENAI_API_KEY` and `SERPER_API_KEY` from `.env`, with clear errors when missing or mock
- [ ] Researcher agent + research task (Serper search, top 3 stories for today)
- [ ] Writer agent + writing task (5 bullets per story, bullet 5 = "Why it matters:")
- [ ] Sequential crew, result printed to the terminal

**Out of scope:** web UI, database, auth, payments, email delivery, scheduling, tests, extra files.

---

## TECH STACK

| Layer | Technology |
|-------|------------|
| Language | Python 3.10–3.13 (3.12 recommended) |
| Agents | `crewai`: `Agent`, `Task`, `Crew`, `Process`, `LLM` |
| Search | `crewai_tools.SerperDevTool` (reads `SERPER_API_KEY` from the environment) |
| LLM | OpenAI via `LLM(model=os.environ.get("LLM_MODEL", "gpt-4o"), api_key=...)` |
| Secrets | `python-dotenv` → `load_dotenv()` |

---

## FILE PLAN

| File | Action | Notes |
|------|--------|-------|
| `tech_newsletter.py` | **Create** | All code |
| `requirements.txt` | Done | `crewai`, `crewai-tools`, `python-dotenv` |
| `.env.example` | Done | Mock `OPENAI_API_KEY`, `SERPER_API_KEY` |
| `.gitignore` | Keep | Already ignores `.env` |
| `README.md` | **Update** | Replace Travel Planner content with this project's setup/run |
| `travel_planner.py` | **Delete** | Leftover from the copied template (confirm with user) |

---

## IMPLEMENTATION: `tech_newsletter.py`

### 1. Module docstring
Purpose, setup (`pip install -r requirements.txt`, copy `.env.example` → `.env`), run command, optional `LLM_MODEL`.

### 2. Imports
```python
import os
import sys
from datetime import date

from crewai import LLM, Agent, Crew, Process, Task
from crewai_tools import SerperDevTool
from dotenv import load_dotenv
```

### 3. Key checks (inside `main()`, after `load_dotenv()`)
```python
REQUIRED_KEYS = {"OPENAI_API_KEY": "sk-mock", "SERPER_API_KEY": "mock-serper"}
# for each: missing → sys.exit("<KEY> is not set. Add it to .env ...")
#           startswith(mock prefix) → sys.exit("<KEY> is still the mock value ...")
```

### 4. Agents

| Field | Researcher | Writer |
|-------|------------|--------|
| `role` | Tech News Researcher | Tech Newsletter Writer |
| `goal` | Find the 3 most important technical news stories published on {date}. | Turn the researcher's findings into a clear, scannable tech newsletter. |
| `backstory` | Tech journalist who scans dozens of sources daily and separates real technical news from hype and press releases. | Editor who writes concise newsletters for busy engineers; no fluff, every bullet earns its place. |
| `tools` | `[SerperDevTool()]` | — |
| `llm`, `verbose` | shared `llm`, `True` | shared `llm`, `True` |

### 5. Tasks

**research_task** (`agent=researcher`)
- description: Search the web for technical news published on {date} (AI, software, hardware, security, cloud). Prefer reputable tech outlets. Pick the 3 most significant stories; skip opinion pieces, ads, and duplicates of the same story.
- expected_output: Exactly 3 stories, each with headline, source name, URL, publish date and a 3–4 sentence factual summary.

**writing_task** (`agent=writer`, `context=[research_task]`)
- description: Using only the researcher's findings, write a newsletter. For each story write exactly 5 bullet points: bullets 1–4 cover what happened and key technical details; bullet 5 starts with "Why it matters:" and explains the impact for developers or the industry.
- expected_output: Markdown titled `# Tech Newsletter — {date}`, three `## <headline>` sections each followed by a source link line and exactly 5 `- ` bullets, the last beginning "Why it matters:".

### 6. Crew and run
```python
crew = Crew(
    agents=[researcher, writer],
    tasks=[research_task, writing_task],
    process=Process.sequential,
    verbose=True,
)
today = date.today().strftime("%B %d, %Y")
result = crew.kickoff(inputs={"date": today})
print(result)
```

### 7. Entry point
`main() -> None` with docstring, guarded by `if __name__ == "__main__":`.

---

## EXECUTION PLAN

This is a single file, so it is built by one agent in sequence. The multi-agent SaaS phases
(database, frontend, devops) do not apply.

| Step | Work | Gate |
|------|------|------|
| 1 | Write `tech_newsletter.py` per the plan above | `python -m py_compile tech_newsletter.py` |
| 2 | Install deps in a venv | `pip install -r requirements.txt` then `python -c "from crewai_tools import SerperDevTool"` |
| 3 | Key-check behavior | With no `.env` / mock keys: script exits with a clear message, no traceback |
| 4 | Real run (needs user's real keys in `.env`) | Output has 3 stories × 5 bullets, each 5th bullet "Why it matters:" |
| 5 | Review | No keys in code or git; `git status` shows `.env` untracked/ignored |
| 6 | Cleanup | Update `README.md`; remove `travel_planner.py` after user confirms |

---

## ACCEPTANCE CRITERIA

- [ ] `python tech_newsletter.py` runs with no user input
- [ ] Serper tool calls and agent reasoning visible (`verbose=True`)
- [ ] Research runs before writing (`Process.sequential`, `context=[research_task]`)
- [ ] Exactly 3 stories, each with a source link and exactly 5 bullets
- [ ] 5th bullet of each story starts with "Why it matters:"
- [ ] Missing or mock `OPENAI_API_KEY` / `SERPER_API_KEY` → clear exit message, no stack trace
- [ ] No API key in code or git history; `.env` is git-ignored

---

## RISKS

| Risk | Mitigation |
|------|------------|
| Serper returns older articles for "today" | Put `{date}` in the query guidance; ask for publish dates and prefer same-day items |
| Writer drifts from 5 bullets | Strict wording in description and expected_output |
| `crewai-tools` install fails on Python 3.13+ | Use Python 3.12 venv |
| Windows console can't print the em dash/emoji | Keep output plain; set `PYTHONIOENCODING=utf-8` if needed |

---

## ENVIRONMENT VARIABLES

```env
OPENAI_API_KEY=sk-...
SERPER_API_KEY=...
# LLM_MODEL=gpt-4o
```

---

## NEXT STEP

```
/execute-prp PRPs/tech-newsletter-prp.md
```
