from langchain_openai import ChatOpenAI
from dotenv import load_dotenv, find_dotenv
from langgraph.prebuilt import create_react_agent
from visualizer import visualize

_ = load_dotenv(find_dotenv())

# Model
llm = ChatOpenAI(model="gpt-4.1-nano", temperature=0.3)

# Agent
translation_agent = create_react_agent(
    name="translation",
    model=llm,
    tools=[],  # LLM přímo překládá
    prompt=(
        "You are a professional translator. "
        "Translate text between languages accurately and naturally. "
        "Automatically detect the source language if not specified. "
        "Preserve formatting, tone, and context. "
        "If you or any of the other assistants have the final answer or deliverable, "
        "prefix your response with [[[[FINAL ANSWER]]]] so the team knows to stop."
    )
)

# Visualize
visualize(translation_agent, "translation_agent.png")