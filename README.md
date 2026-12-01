# Tech Newsletter

Two CrewAI agents work in sequence to write today's tech news digest:

1. **Tech News Researcher** searches the web with `SerperDevTool` and picks today's top 3 technical stories.
2. **Tech Newsletter Writer** writes an exactly 5-line newsletter: a header, one line per story, and a closing "Why it matters:" line.

```
Researcher (SerperDevTool) ──► Writer ──► Markdown newsletter printed to the terminal
            Process.sequential
```

## Setup

Requires Python 3.10–3.13 (3.12 recommended).

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows  (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and fill in your real keys. `.env` is git-ignored, so never commit it.

```env
OPENAI_API_KEY=sk-...
SERPER_API_KEY=...        # free key at https://serper.dev
# LLM_MODEL=gpt-4o        # optional
```

## Run

```bash
python tech_newsletter.py
```

## Example output shape

```
Tech Newsletter - December 02, 2026
1. <story 1 summary> (<source>)
2. <story 2 summary> (<source>)
3. <story 3 summary> (<source>)
Why it matters: <closing comment>
```

## Files

| File | Purpose |
|------|---------|
| `tech_newsletter.py` | All code: agents, tasks, crew |
| `requirements.txt` | `crewai`, `crewai-tools`, `python-dotenv` |
| `.env.example` | Template for API keys |
| `INITIAL.md` | Requirements |
| `CLAUDE.md` | Project rules for Claude Code |
| `PRPs/tech-newsletter-prp.md` | Implementation plan |
