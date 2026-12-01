"""
Tech Newsletter: two CrewAI agents work in sequence to produce today's tech news digest.

  1. Tech News Researcher - searches the web with SerperDevTool and picks today's top 3 technical stories.
  2. Tech Newsletter Writer - writes an exactly 5-line newsletter: a header, one line per story,
     and a closing "Why it matters:" line.

Setup:
    pip install -r requirements.txt
    Copy .env.example to .env (git-ignored, never commit it) and put in your real keys:
        OPENAI_API_KEY=sk-...
        SERPER_API_KEY=...        (free key at https://serper.dev)

Run:
    python tech_newsletter.py

Optional:
    LLM_MODEL   OpenAI model to use (default: gpt-4o)
"""

import os
import sys
from datetime import date

from dotenv import load_dotenv

# Each required key and the prefix of its placeholder value in .env.example.
REQUIRED_KEYS: dict[str, str] = {
    "OPENAI_API_KEY": "sk-mock",
    "SERPER_API_KEY": "mock-serper",
}


def check_keys() -> None:
    """Exit with a clear message if a required API key is missing or still the mock value."""
    for name, mock_prefix in REQUIRED_KEYS.items():
        value = os.environ.get(name, "").strip()
        if not value:
            sys.exit(f"{name} is not set. Add it to .env or set it as an environment variable.")
        if value.startswith(mock_prefix):
            sys.exit(f"{name} is still the mock value. Replace it in .env with your real key.")


def to_five_lines(text: str) -> str:
    """
    Clean the writer's output and check it is exactly the 5-line newsletter.

    Blank lines and Markdown code fences are removed. Then the text must be exactly 5 lines:
    a 'Tech Newsletter' header, three lines numbered 1. 2. 3., and a 'Why it matters:' line.

    Returns:
        The cleaned 5-line newsletter.

    Raises:
        ValueError: if the cleaned text does not match the 5-line format.
    """
    lines = [
        line.strip()
        for line in text.strip().splitlines()
        if line.strip() and not line.strip().startswith("```")
    ]
    if len(lines) != 5:
        raise ValueError(f"expected exactly 5 lines, got {len(lines)}")
    if not lines[0].lstrip("# ").startswith("Tech Newsletter"):
        raise ValueError("line 1 must be the 'Tech Newsletter' header")
    for number, line in enumerate(lines[1:4], start=1):
        if not line.startswith(f"{number}."):
            raise ValueError(f"line {number + 1} must start with '{number}.'")
    if not lines[4].startswith("Why it matters:"):
        raise ValueError("line 5 must start with 'Why it matters:'")
    return "\n".join(lines)


def main() -> None:
    """Load API keys, run the Researcher -> Writer crew sequentially and print the newsletter."""
    load_dotenv()  # copies values from .env into the environment (real env vars win)
    check_keys()

    # Imported after the key check so a missing key fails fast with a clear message.
    from crewai import LLM, Agent, Crew, Process, Task
    from crewai_tools import SerperDevTool

    llm = LLM(
        model=os.environ.get("LLM_MODEL", "gpt-4o"),
        api_key=os.environ["OPENAI_API_KEY"],
    )

    researcher = Agent(
        role="Tech News Researcher",
        goal="Find the 3 most important technical news stories published on {date}.",
        backstory=(
            "You are a tech journalist who scans dozens of sources every day. You can tell "
            "real technical news from hype and press releases, and you always check that a "
            "story is recent and comes from a reputable outlet."
        ),
        tools=[SerperDevTool()],
        llm=llm,
        verbose=False,
    )

    writer = Agent(
        role="Tech Newsletter Writer",
        goal="Turn the researcher's findings into a clear, scannable tech newsletter.",
        backstory=(
            "You are an editor who writes concise newsletters for busy engineers. "
            "You cut the fluff and make only precise technical points as identified in the web"
            
        ),
        llm=llm,
        verbose=False,
    )

    research_task = Task(
        description=(
            "Search the web for technical news published on {date}, covering areas such as "
            "AI, software, hardware, security and cloud. Prefer reputable tech outlets. "
            "Pick the 3 most significant stories, and skip opinion pieces, ads and "
            "duplicate coverage of the same story."
        ),
        expected_output=(
            "Exactly 3 stories. For each story give the headline, source name, URL, "
            "publish date and a 2-3 sentence factual summary. These are research notes "
            "for the writer, not the final newsletter."
        ),
        agent=researcher,
    )

    writing_task = Task(
        description=(
            "Using only the researcher's findings, write a tech newsletter that is EXACTLY 5 "
            "lines long, following this layout:\n"
            "Line 1: the header 'Tech Newsletter - {date}'\n"
            "Line 2: '1. <one-sentence summary of story 1> (<source name>)'\n"
            "Line 3: '2. <one-sentence summary of story 2> (<source name>)'\n"
            "Line 4: '3. <one-sentence summary of story 3> (<source name>)'\n"
            "Line 5: 'Why it matters: <one sentence on why these stories matter to developers "
            "and the tech industry>'\n"
            "Rules: output exactly 5 lines, one item per line. No blank lines, no extra "
            "headings, no intro or sign-off text, no Markdown code fences, and do not wrap "
            "any item onto a second line."
        ),
        expected_output=(
            "Exactly 5 lines and nothing else:\n"
            "Tech Newsletter - {date}\n"
            "1. <story 1 summary> (<source>)\n"
            "2. <story 2 summary> (<source>)\n"
            "3. <story 3 summary> (<source>)\n"
            "Why it matters: <closing comment>"
        ),
        agent=writer,
        context=[research_task],
    )

    crew = Crew(
        agents=[researcher, writer],
        tasks=[research_task, writing_task],
        process=Process.sequential,
        verbose=True,
    )

    today = date.today().strftime("%B %d, %Y")
    result = crew.kickoff(inputs={"date": today})

    try:
        newsletter = to_five_lines(result.raw)
    except ValueError as error:
        sys.exit(
            f"The writer's output was not in the 5-line format ({error}). "
            f"Run the script again.\n\nWriter output:\n{result.raw}"
        )
    print(newsletter)


if __name__ == "__main__":
    main()
