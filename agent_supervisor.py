from langchain_core.output_parsers.openai_tools import JsonOutputToolsParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain_core.output_parsers import StrOutputParser
from langgraph_supervisor import create_supervisor
from agent_researcher import researcher_agent
from agent_coder import coder_agent


# model
llm = ChatOpenAI(model="gpt-4.1-mini", temperature=0)

supervisor_agent = create_supervisor(
    agents=[coder_agent, researcher_agent],
    model=llm,
    prompt=(
        "You manage a team. Assign work to them."
    )
)

