import os
from crewai import Agent, Crew, LLM, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List


@CrewBase
class MyCrew:
    """MyCrew low-token research & chat crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    @agent
    def research_assistant(self) -> Agent:
        low_token_llm = LLM(
            model=os.getenv("MODEL", "gemini/gemini-3.5-flash-lite"),
            max_tokens=200,      # Hard cap on output tokens per call
            temperature=0.3,
        )
        return Agent(
            config=self.agents_config["research_assistant"],
            llm=low_token_llm,
            allow_delegation=False,
            max_iter=1,          # Prevents extra retry/reflection loops
            verbose=False,       # Reduces extra system/logging prompt overhead
        )

    @task
    def answer_topic_task(self) -> Task:
        return Task(
            config=self.tasks_config["answer_topic_task"],
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            memory=False,        # Avoids extra embedding/memory LLM calls
            verbose=False,
        )
