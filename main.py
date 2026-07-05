from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from langchain_tavily import TavilySearch
from langchain.agents import create_agent
from langchain_core.messages import ToolMessage,HumanMessage


load_dotenv()

# LLM
llm = ChatOllama(model="qwen3:8b ")

# Tool
search_tool = TavilySearch()

# Agent
agent = create_agent(
    model=llm,
    tools=[search_tool], # The agent rewrites the tool input based on the conversation context.
    system_prompt="""
    You are a helpful assistant.

    Use the Tavily search tool only when necessary.
    If you already know the answer, answer directly.
    Give short and direct answers unless user sepcifically ask to eloberate.
    Use search for current events, recent information, or anything you are uncertain about.
    """
)

def get_answer(question, chat_history):

    response = agent.invoke(
        {
            "messages": [
                *chat_history,
                HumanMessage(content=question)
            ]
        }
    )

    answer = response["messages"][-1].content

    used_search = any(
        isinstance(msg, ToolMessage)
        for msg in response["messages"]
    )

    source = "🌐 Web Search" if used_search else "🧠 Model Knowledge"

    return answer, source