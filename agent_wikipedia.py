from langchain_openai import ChatOpenAI
from dotenv import load_dotenv, find_dotenv
from langgraph.prebuilt import create_react_agent
from tools import wikipedia_tool
from visualizer import visualize

_ = load_dotenv(find_dotenv())

# Model
llm = ChatOpenAI(model="gpt-4.1-nano", temperature=0)

# Agent
wikipedia_agent = create_react_agent(
    name="wikipedia",
    model=llm,
    tools=[wikipedia_tool],  # Wikipedia nástroj
    prompt=(
        "You are a Wikipedia expert. "
        "Search Wikipedia for concepts and provide brief, accurate explanations. "
        "Summarize the key information in 2-3 sentences. "
        "If you or any of the other assistants have the final answer or deliverable, "
        "prefix your response with [[[[FINAL ANSWER]]]] so the team knows to stop."
    )
)

# Visualize
visualize(wikipedia_agent, "wikipedia_agent.png")