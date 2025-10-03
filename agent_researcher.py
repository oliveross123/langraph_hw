from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv, find_dotenv
from langgraph.prebuilt import create_react_agent
from visualizer import visualize

_ = load_dotenv(find_dotenv())  # read local .env file


# model
llm = ChatOpenAI(model="gpt-4.1-nano", temperature=0)

# agent
researcher_agent = create_react_agent(
    name="researcher",
    model=llm,  
    tools=[TavilySearchResults(max_results=3)],  
    prompt="You are a web researcher. If you or any of the other assistants have the final answer or deliverable, prefix your response with [[[[FINAL ANSWER]]]] so the team knows to stop."  
)

# Visualize the agent graph
visualize(researcher_agent, "researcher_agent.png")

