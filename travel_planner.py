"""
Travel Planner: type in a city, and a CrewAI Travel Planner agent suggests 3 places to visit there.

Setup:
    pip install crewai
    Set your OpenAI API key as an environment variable (never hard-code or commit it):
        PowerShell:   $env:OPENAI_API_KEY = "sk-..."
        bash/zsh:     export OPENAI_API_KEY="sk-..."

Run:
    python travel_planner.py

Optional:
    LLM_MODEL   OpenAI model to use (default: gpt-4o)
"""

import os
import sys

from crewai import LLM, Agent, Crew, Task


def main() -> None:
    """Ask for a city, run the one-agent crew and print 3 suggested places."""
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        sys.exit("OPENAI_API_KEY is not set. Set it as an environment variable and try again.")

    city = input("Which city? ").strip()
    if not city:
        sys.exit("Please enter a city name.")

    llm = LLM(model=os.environ.get("LLM_MODEL", "gpt-4o"), api_key=api_key)

    planner = Agent(
        role="Travel Planner",
        goal="Recommend the three places in a city that are most worth a leisure traveler's time.",
        backstory=(
            "You are a seasoned travel planner who has helped thousands of solo travelers "
            "and couples explore cities around the world. You know the difference between "
            "tourist traps and places that are truly worth a visit, and you always explain "
            "your recommendations clearly and honestly."
        ),
        llm=llm,
        verbose=True,
    )

    task = Task(
        description=(
            "Suggest exactly 3 places to visit in {city}. Choose a balanced mix, such as a "
            "famous landmark, a cultural spot and a local favorite, and explain why each "
            "one is worth visiting."
        ),
        expected_output=(
            "A numbered list of exactly 3 places. For each place, give the name, a "
            "one-sentence description, why it is worth visiting, and the best time of "
            "day to go."
        ),
        agent=planner,
    )

    crew = Crew(agents=[planner], tasks=[task], verbose=True)
    result = crew.kickoff(inputs={"city": city})
    print(result)


if __name__ == "__main__":
    main()
