# INITIAL.md - CrewAI Travel Planner

> The user types in a city, and a Travel Planner agent suggests 3 places to visit there.

---

## PRODUCT

**Name:** CrewAI Travel Planner

**Description:** A command-line Python script. When it starts, it asks the user for a city with
`input()`. A single CrewAI agent (the Travel Planner) then suggests exactly 3 places to visit in that
city, and the script prints the result.

**Target user:** Solo travelers and couples planning leisure trips.

**Type:** Command-line script (single file)

---

## TECH STACK

| Layer | Choice |
|-------|--------|
| Language | Python 3.10–3.13 (use 3.12 if CrewAI fails to install on a newer version) |
| AI framework | CrewAI (`pip install crewai`) |
| LLM | OpenAI, via `crewai.LLM` (model from `LLM_MODEL`, default `gpt-4o`) |
| Secrets | `OPENAI_API_KEY` environment variable |

---

## REQUIREMENTS

1. Keep all code in a single file named `travel_planner.py`.
2. Ask the user for a city with `input()` when the script starts.
3. Create **one Agent** with `role`, `goal` and `backstory` written as real sentences, plus `verbose=True`.
4. Create **one Task** whose `description` asks for exactly 3 places in that city, with an
   `expected_output` that describes the shape of the answer.
5. Build a **Crew** from that agent and task, run it with `crew.kickoff()` and `print()` the result.
6. Read the API key from an environment variable. Never hard-code it or commit it.

---

## DESIGN

| Part | Value |
|------|-------|
| Agent role | Travel Planner |
| Agent goal | Recommend the three places in a city that are most worth a leisure traveler's time. |
| Agent backstory | A seasoned travel planner who has helped thousands of solo travelers and couples, knows tourist traps from places truly worth visiting, and explains recommendations clearly. |
| Task description | Suggest exactly 3 places to visit in `{city}`: a balanced mix (landmark, cultural spot, local favorite), with reasons. |
| Expected output | A numbered list of exactly 3 places, each with the name, a one-sentence description, why it is worth visiting and the best time of day to go. |
| Run | `crew.kickoff(inputs={"city": city})`, then `print(result)` |

---

## ACCEPTANCE CRITERIA

- [ ] `python travel_planner.py` prompts `Which city?`
- [ ] Entering a city prints a numbered list of exactly 3 places, each with the fields above
- [ ] Agent reasoning is shown in the terminal (`verbose=True`)
- [ ] If `OPENAI_API_KEY` is missing, the script exits with a clear message (no stack trace)
- [ ] If the city is empty, the script exits with a clear message
- [ ] No API key appears anywhere in the code or the git history; `.env` is git-ignored
