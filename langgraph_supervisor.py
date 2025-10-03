from typing import Literal
from langchain_core.messages import HumanMessage
from langgraph.graph import StateGraph, MessagesState, START, END
from langgraph.types import Command


def create_supervisor(agents: list, model, prompt: str):
    """Create a supervisor agent that manages multiple worker agents."""

    # Get agent names
    agent_names = [agent.name for agent in agents]

    # Create system prompt for supervisor
    system_prompt = (
        f"{prompt}\n"
        f"Available workers: {', '.join(agent_names)}.\n"
        "Given the conversation, determine which worker should act next, "
        "or if we should FINISH.\n"
        "Select one of: {options}"
    )

    options = agent_names + ["FINISH"]

    # Supervisor function
    def supervisor_node(state: MessagesState):
        # Check if last message from agent contains FINAL ANSWER
        if state["messages"]:
            last_msg = state["messages"][-1]
            if hasattr(last_msg, 'content') and "[[[[FINAL ANSWER]]]]" in last_msg.content:
                return Command(goto=END)

        messages = [
            {"role": "system", "content": system_prompt.format(options=str(options))},
        ] + state["messages"]

        response = model.invoke(messages)

        # Determine next agent based on response
        next_agent = None
        content = response.content.lower()

        # Simple logic: look for agent names in response
        for agent_name in agent_names:
            if agent_name.lower() in content:
                next_agent = agent_name
                break

        # Default to FINISH if no agent found
        if next_agent is None:
            next_agent = "FINISH"

        # Return the next agent to call
        goto = END if next_agent == "FINISH" else next_agent
        return Command(update={"messages": [response]}, goto=goto)

    # Build the graph
    builder = StateGraph(MessagesState)

    # Add supervisor node
    builder.add_node("supervisor", supervisor_node)

    # Add agent nodes
    for agent in agents:
        builder.add_node(agent.name, agent)

    # Add edges from START to supervisor
    builder.add_edge(START, "supervisor")

    # Add edges from each agent back to supervisor
    for agent in agents:
        builder.add_edge(agent.name, "supervisor")

    return builder
