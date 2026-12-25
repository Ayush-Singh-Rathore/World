from agent import get_agent
from langchain_core.messages import SystemMessage, HumanMessage
from database import init_db

init_db()

agent = get_agent("openai/gpt-oss-120b")

config = {
    "configurable":{
        "thread_id": "test_thread_id_2"
    }
}

for message_chunk, metadata in agent.stream(
    {'messages': [HumanMessage(content="Hi, What is my name")]},
    config = config,
    stream_mode = 'messages'):

    if message_chunk.content:
        print(message_chunk.content, end="",flush=True)