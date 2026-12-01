# INITIAL.md - Tech Newsletter

> A Researcher agent finds today's top 3 tech news stories with Serper web search, and a Writer agent turns them into an exactly 5-line newsletter ending with why it matters.

---

## PRODUCT

**Name:** Tech Newsletter

**Description:** A command-line Python script built on CrewAI. Two agents work **sequentially**:
1. **Tech News Researcher**: searches the web with `SerperDevTool` and picks the top 3 technical news stories published today.
2. **Newsletter Writer**: takes the researcher's findings and writes an exactly 5-line newsletter: line 1 is the header, lines 2-4 are the 3 stories (one line each), line 5 is a closing "Why it matters:" comment.

The script prints the finished newsletter to the terminal.

**Target user:** Developers and tech enthusiasts who want a quick daily tech digest.

**Type:** Command-line script (single file)

---

## TECH STACK

| Layer | Choice |
|-------|--------|
| Language | Python 3.10–3.13 (use 3.12 if CrewAI fails to install on a newer version) |
| AI framework | CrewAI (`Agent`, `Task`, `Crew`, `Process`, `LLM`) |
| Search tool | `SerperDevTool` from `crewai_tools` |
| LLM | OpenAI, via `crewai.LLM` (model from `LLM_MODEL`, default `gpt-4o`) |
| Secrets | `OPENAI_API_KEY` and `SERPER_API_KEY`, loaded from `.env` with `python-dotenv` |

---

## REQUIREMENTS

1. Keep all code in a single file named `tech_newsletter.py`.
2. Load `OPENAI_API_KEY` and `SERPER_API_KEY` from a `.env` file (`load_dotenv()`). Never hard-code or commit them.
3. Create **two Agents** (`role`, `goal`, `backstory` written as real sentences, `verbose=True`):
   - Researcher, with `tools=[SerperDevTool()]`
   - Writer, with no tools
4. Create **two Tasks**:
   - Research task: find the top 3 technical news stories for today's date.
   - Writing task: uses the research task as `context`, and writes the 5-line newsletter.
5. Build a **Crew** with both agents and tasks and `process=Process.sequential`, run it with
   `crew.kickoff(inputs={"date": today})` and `print()` the result.

---

## DESIGN

| Part | Researcher | Writer |
|------|------------|--------|
| Role | Tech News Researcher | Tech Newsletter Writer |
| Goal | Find the 3 most important technical news stories published on `{date}`. | Turn the researcher's findings into a clear, scannable newsletter. |
| Backstory | A tech journalist who scans dozens of sources daily and can tell real technical news from hype and press releases. | An editor who writes concise newsletters for busy engineers, with no fluff and every bullet earning its place. |
| Tools | `SerperDevTool()` | none |

| Task | Description | Expected output |
|------|-------------|-----------------|
| Research | Search the web for today's (`{date}`) top technical news (AI, software, hardware, security, cloud). Pick the 3 most significant stories. | A list of 3 stories, each with headline, source name, URL and a short factual summary. |
| Writing | Using the research, write an exactly 5-line newsletter. | Line 1 `Tech Newsletter - {date}`; lines 2-4 `N. <story summary> (<source>)`; line 5 `Why it matters: <closing comment>`. Nothing else. |

Run: `crew.kickoff(inputs={"date": date.today().strftime("%B %d, %Y")})`, then `print(result)`.

---

## ACCEPTANCE CRITERIA

- [ ] `python tech_newsletter.py` runs with no user input needed
- [ ] The researcher's Serper search calls and reasoning are shown in the terminal (`verbose=True`)
- [ ] Tasks run in order: research first, then writing (`Process.sequential`)
- [ ] Output is exactly 5 lines: header, 3 story lines (each naming its source), closing line
- [ ] Line 5 starts with "Why it matters:"
- [ ] If `OPENAI_API_KEY` or `SERPER_API_KEY` is missing or still the mock value, the script exits with a clear message (no stack trace)
- [ ] No API key appears anywhere in the code or the git history; `.env` is git-ignored

---

# READY?

```bash
/generate-prp INITIAL.md
```
