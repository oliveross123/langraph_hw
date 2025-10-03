from langchain_openai import ChatOpenAI
from dotenv import load_dotenv, find_dotenv
from tools import python_repl
from langgraph.prebuilt import create_react_agent
from visualizer import visualize


_ = load_dotenv(find_dotenv())  # read local .env file

# model
llm = ChatOpenAI(model="gpt-4.1-nano", temperature=0)

# agent
coder_agent = create_react_agent(
    name="coder",
    model=llm,  
    tools=[python_repl],  
    prompt="You are a coder, you can write any code, prefered language is Python. When using matplotlib, ALWAYS add 'import matplotlib; matplotlib.use(\"Agg\")' BEFORE importing pyplot to avoid threading issues. If you or any of the other assistants have the final answer or deliverable, prefix your response with [[[[FINAL ANSWER]]]] so the team knows to stop."  
)

# Visualize the agent graph
visualize(coder_agent, "coder_agent.png")