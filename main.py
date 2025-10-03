from dotenv import load_dotenv, find_dotenv
import json
from visualizer import visualize
from agent_supervisor import supervisor_agent
from langchain_core.messages import AIMessage, HumanMessage

_ = load_dotenv(find_dotenv())  # read local .env file


# ---------------------------
# Define the graph
# ---------------------------
# Compile and run
graph = supervisor_agent.compile()

# Visualize the graph
visualize(graph, "graph.png")

# ---------------------------
# Run the graph
# ---------------------------
result = graph.invoke({
    "messages": [
        HumanMessage(
                content="Give me investment advice for MSFT stock and save it into a file. "
                "Then use yfinance to download MSFT historical data from 2024-01-01 to today, "
                "draw a graph of the close price and save it into msft_close_price.png file."
            )
    ]
})

for m in result["messages"]:
    print("=== EVENT ===")
    m.pretty_print()
    print("=============")
