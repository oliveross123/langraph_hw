from dotenv import load_dotenv, find_dotenv
import json
from visualizer import visualize
from agent_supervisor import supervisor_agent
from langchain_core.messages import AIMessage, HumanMessage
from memory import memory

_ = load_dotenv(find_dotenv())  # read local .env file


# ---------------------------
# Define the graph
# ---------------------------
# Compile with memory checkpointer
graph = supervisor_agent.compile(checkpointer=memory)

# Visualize the graph
visualize(graph, "graph.png")

# ---------------------------
# Run the graph
# ---------------------------
result = graph.invoke(
    {
        "messages": [
            HumanMessage(
                content="Co to je borelioza a jak se léčí?"
            )
        ]
    },
    config={"configurable": {"thread_id": "1"}}  # Thread ID pro ukládání konverzací
)

for m in result["messages"]:
    print("=== EVENT ===")
    m.pretty_print()
    print("=============")
