import os
from dotenv import load_dotenv

load_dotenv(override=True)  # the project's .env wins over machine-wide variables

import openlit

if os.getenv("OTEL_EXPORTER_OTLP_ENDPOINT"):
    openlit.init(disable_metrics=True, disable_events=True)

from crewai import LLM
llm = LLM(model=os.environ["MODEL"])  # use this llm in your agents


from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
from my_crew.tools.custom_tool import check_ticket_status


@CrewBase
class MyCrew:
    """MyCrew crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    @agent
    def support_engineer(self) -> Agent:
        return Agent(
            config=self.agents_config["support_engineer"],  # type: ignore[index]
            tools=[check_ticket_status],
            verbose=True,
        )

    @agent
    def escalation_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config["escalation_analyst"],  # type: ignore[index]
            verbose=True,
        )

    @task
    def investigate_ticket_task(self) -> Task:
        return Task(
            config=self.tasks_config["investigate_ticket_task"],  # type: ignore[index]
        )

    @task
    def draft_status_update_task(self) -> Task:
        return Task(
            config=self.tasks_config["draft_status_update_task"],  # type: ignore[index]
            output_file="report.md",
        )

    @crew
    def crew(self) -> Crew:
        """Creates the MyCrew crew"""
        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,    # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
        )
