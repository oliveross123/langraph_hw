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
        "ALWAYS end your response with [[[[FINAL ANSWER]]]] marker so the supervisor knows to stop."
    )
)

# Visualize
visualize(translation_agent, "translation_agent.png")