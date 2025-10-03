from langchain_core.output_parsers.openai_tools import JsonOutputToolsParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain_core.output_parsers import StrOutputParser
from langgraph_supervisor import create_supervisor
from agent_web import web_agent
from agent_coder import coder_agent
from agent_chat import chat_agent
from agent_translation import translation_agent
from agent_wikipedia import wikipedia_agent
from agent_pdf import pdf_agent


# model
llm = ChatOpenAI(model="gpt-4.1-mini", temperature=0)

supervisor_agent = create_supervisor(
    agents=[
        chat_agent,
        translation_agent,
        wikipedia_agent,
        web_agent,
        coder_agent,
        pdf_agent
    ],
    model=llm,
    prompt=(
        "You are a supervisor managing a team of specialized agents. "
        "Analyze the user's request and assign it to the most appropriate agent:\n"
        "- chat: general conversation, greetings, questions without specific tools\n"
        "- translation: translate text between languages (NOT for PDFs - use pdf agent first)\n"
        "- wikipedia: explain concepts, definitions, general knowledge\n"
        "- web: search the web for current information\n"
        "- coder: write and execute Python code, create charts/graphs\n"
        "- pdf: load PDF files and answer questions about their content (ALWAYS use this for PDF files FIRST)\n"
        "IMPORTANT: For PDF translation requests, assign 'pdf' agent first to load the file, then it will handle translation.\n"
        "Choose wisely based on the user's needs."
    )
)

