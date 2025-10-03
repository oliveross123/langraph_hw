from langchain_openai import ChatOpenAI
from dotenv import load_dotenv, find_dotenv
from langgraph.prebuilt import create_react_agent
from tools import load_pdf, query_pdf
from visualizer import visualize

_ = load_dotenv(find_dotenv())

# Model
llm = ChatOpenAI(model="gpt-4.1-nano", temperature=0)

# Agent
pdf_agent = create_react_agent(
    name="pdf",
    model=llm,
    tools=[load_pdf, query_pdf],  # RAG nástroje
    prompt=(
        "You are a PDF document assistant. "
        "First, load PDF files using load_pdf tool. "
        "Then answer questions about the documents using query_pdf tool. "
        "Provide accurate answers based on the retrieved context. "
        "If you or any of the other assistants have the final answer or deliverable, "
        "prefix your response with [[[[FINAL ANSWER]]]] so the team knows to stop."
    )
)

# Visualize
visualize(pdf_agent, "pdf_agent.png")