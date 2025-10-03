from dotenv import load_dotenv, find_dotenv
from visualizer import visualize
from agent_supervisor import supervisor_agent
from langchain_core.messages import HumanMessage
from memory import memory

_ = load_dotenv(find_dotenv())

# Compile with memory
graph = supervisor_agent.compile(checkpointer=memory)
visualize(graph, "graph.png")

# Thread ID pro ukládání konverzace
thread_id = "conversation_1"

print("=== AI Agent System (Streaming Mode) ===")
print("Napište 'quit' nebo 'exit' pro ukončení\n")

while True:
    # Vstup od uživatele
    user_input = input("\nYou: ")

    if user_input.lower() in ['quit', 'exit', 'konec']:
        print("Ukončuji...")
        break

    # Získej aktuální stav (počet zpráv před novým dotazem)
    config = {
        "configurable": {"thread_id": thread_id},
        "recursion_limit": 50  # Zvýšit limit pro složité úkoly
    }
    current_state = graph.get_state(config)
    initial_message_count = len(current_state.values.get("messages", []))

    print("\nAgent: ", end="", flush=True)

    current_agent = None
    last_displayed_count = initial_message_count  # Track kolik zpráv jsme zobrazili

    for event in graph.stream(
        {"messages": [HumanMessage(content=user_input)]},
        config=config,
        stream_mode="values"
    ):
        messages = event.get("messages", [])

        # Zobraz jen zprávy, které jsme ještě neviděli
        for i in range(last_displayed_count, len(messages)):
            msg = messages[i]

            # Přeskoč supervisor zprávy
            if hasattr(msg, 'name') and msg.name == "supervisor":
                continue

            # Zobraz název agenta při změně
            if hasattr(msg, 'name') and msg.name:
                agent_name = msg.name
                if agent_name != current_agent:
                    current_agent = agent_name
                    print(f"\n[{agent_name}] ", end="", flush=True)

            # Zobraz obsah zprávy
            if hasattr(msg, 'content') and msg.content:
                print(msg.content, end=" ", flush=True)

        # Aktualizuj počítadlo
        last_displayed_count = len(messages)

    print()  # Nový řádek na konci
print("\n=== Konec odpovědi agenta ===\n")