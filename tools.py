import math
from dotenv import load_dotenv
from langchain_tavily import TavilySearch
from langchain_core.tools import tool
from database import search_memory, save_memory
from rag import retrieve_from_rag



load_dotenv()

CURRENT_THREAD_ID = "default"

def set_current_thread_id(thread_id: str):
    global CURRENT_THREAD_ID
    CURRENT_THREAD_ID = thread_id

#Search Tool
web_search = TavilySearch(
    max_results = 3,
    topic="general",
    search_depth="advanced"
)

#Calculator tool
@tool
def calculator(expression: str) -> str:
    """
    useful from simple math calculations.
    Input should be a valid math expression.
    example: 2+2, math.sqrt(16), 10 * 5
    """

    try:
        allowed={
            "math": math,
            "abs": abs,
            "round": round,
            "min": min,
            "max": max,
            "sum": sum
        } 

        result = eval(expression, {"__builtins__": {}},allowed)
        return str(result)

    except Exception as e:
        return f"Calculation error: {str(e)}"


@tool
def remember_this(memory: str) -> str:
    """
    Save an important user prefrence or fact into long term memory
    Use this when the user asks you to remember something.
    """

    return save_memory(
        thread_id  =CURRENT_THREAD_ID,
        memory = memory
    )


@tool
def recall_memory(query: str) -> str:
    """
    Recall saved long-term memories about the user or this conversation.
    """

    return search_memory(
        thread_id=CURRENT_THREAD_ID,
        query=query
    )

@tool
def search_uploaded_document(query : str) -> str:
    """
    Search uploaded documents for relevant information.
    Use this when the user asks about uploaded PDFs, DOCX, TXT, notes, files, or documents.
    """
    return retrieve_from_rag(
        query=query,
        thread_id = CURRENT_THREAD_ID
    )


tools = [
    calculator,
    search_uploaded_document,
    remember_this,
    recall_memory,
    web_search
]
