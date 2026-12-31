from langgraph.graph import START,END,StateGraph
from app.agent.state import AgentState
from app.agent.nodes import chatbot_node
from langgraph.checkpoint.sqlite import SqliteSaver
import sqlite3
graph= StateGraph(AgentState)
graph.add_node("chatbot", chatbot_node)

graph.add_edge(START, "chatbot")
graph.add_edge("chatbot", END)

conn = sqlite3.connect(
    "aura_memory.db",
    check_same_thread=False
)

checkpointer = SqliteSaver(conn)

app = graph.compile(checkpointer=checkpointer)