from langchain_community.chat_models import ChatZhipuAI
from langgraph.checkpoint.memory import MemorySaver
from langgraph.prebuilt import create_react_agent

from config import SYSTEM_PROMPT, settings
from tools import read_url, web_search, write_report

# LLM — GLM-4.7 from Z.AI Coding Plan
llm = ChatZhipuAI(
    model=settings.model_name,
    api_key=settings.zhipuai_api_key,
    api_base=settings.zhipuai_api_base,
)

# Tools available to the agent
tools = [web_search, read_url, write_report]

# Memory — preserves conversation context across turns within a session
memory = MemorySaver()

# Agent — ReAct agent with tool calling, memory, and iteration limit
agent = create_react_agent(
    model=llm,
    tools=tools,
    checkpointer=memory,
    prompt=SYSTEM_PROMPT,
)
