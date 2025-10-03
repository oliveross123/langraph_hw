from langchain_openai import ChatOpenAI
from dotenv import load_dotenv, find_dotenv
from langgraph.prebuilt import create_react_agent
from visualizer import visualize

_ = load_dotenv(find_dotenv())

llm = ChatOpenAI(model="gpt-4.1-nano", temperature=0.7)

chat_agent = create_react_agent(
    name="chat",
    model=llm,
    tools=[],  # Žádné nástroje - jen konverzace
    prompt=(
        "You are a helpful chat assistant. Answer user questions in a friendly and concise way. "
        "If you or any of the other assistants have the final answer or deliverable, "
        "prefix your response with [[[[FINAL ANSWER]]]] so the team knows to stop."
    )
)

# Visualize
visualize(chat_agent, "chat_agent.png")