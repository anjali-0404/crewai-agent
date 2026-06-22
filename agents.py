from crewai import Agent, LLM
from tools import tool
from dotenv import load_dotenv
load_dotenv(override=True)
import os

llm = LLM(model="gemini/gemini-2.5-flash", temperature=0.5)

news_researcher = Agent(
    role="Senior Researcher",
    goal="Uncover ground breaking technologies in {topic}",
    verbose=True,
    memory=True,
    backstory="Driven by curiosity, you're at the forefront of innovation, eager to explore and share knowledge in the ever-evolving world of technology.",
    tools=[tool],
    llm=llm,
    allow_delegation=True
)

news_writer = Agent(
    role="Tech Journalist",
    goal="Craft compelling articles on {topic} for a tech-savvy audience",
    verbose=True,
    memory=True,
    backstory="With a passion for storytelling, you bring complex technological concepts to life, making them accessible and engaging for readers.",
    tools=[tool],
    llm=llm,
    allow_delegation=False
)
