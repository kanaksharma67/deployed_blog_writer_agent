from dotenv import load_dotenv
import os

load_dotenv()

from crewai import LLM, Agent, Task, Crew

CREW_MODEL = os.getenv("CREW_MODEL", "gemini/gemini-2.0-flash")
CREW_TEMPERATURE = float(os.getenv("CREW_TEMPERATURE", "0.1"))


def build_crew_for_topic(topic: str) -> Crew:
    llm = LLM(model=CREW_MODEL, temperature=CREW_TEMPERATURE, api_key=os.getenv("GEMINI_API_KEY"))

    researcher_agent = Agent(
        role="Researcher Specialist",
        goal="Research Interesting facts about the topic : {topic}",
        backstory="You are an expert at finding relevant and factual data.",
        verbose=True,
        llm=llm,
    )

    writer_agent = Agent(
        role="Creative Writer",
        goal="Write a short blog summary using the research",
        backstory="You are skilled at writing an amazing and perfect blog based on given research and topic",
        llm=llm,
        verbose=True,
    )

    task1 = Task(
        description="Find 3-5 interesting and recent facts about the {topic}",
        expected_output="A bullet list of 3-5 facts",
        agent=researcher_agent,
    )

    task2 = Task(
        description="Write a 100-word blog post summary about {topic} using the facts from the research",
        expected_output="a blog post summary",
        agent=writer_agent,
        context=[task1],
    )

    crew = Crew(
        agents=[researcher_agent, writer_agent],
        tasks=[task1, task2],
        llm=llm,
    )
    return crew


def run_crew_sync(topic: str) -> str:
    crew = build_crew_for_topic(topic)
    result = crew.kickoff(inputs={"topic": topic})
    return result
