#!/usr/bin/env python
# Telemetry (load_dotenv + openlit.init) runs in my_crew/__init__.py before
# my_crew.crew imports crewai, so it works for both local CLI and CrewAI Cloud.
from my_crew.crew import MyCrew


def run():
    inputs = {
        "topic": "How AI agents work in simple terms"
    }
    try:
        result = MyCrew().crew().kickoff(inputs=inputs)
        print("\n=== FINAL RESPONSE ===\n")
        print(result)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")


if __name__ == "__main__":
    run()
