from langgraph.graph import START,END,StateGraph
from app.agent.state import AgentState
from app.agent.nodes import (
    chatbot_node,
    intent_detector_node,
    router_node,
    reminder_node,
    list_reminders_node,
    delete_reminder_node,
    update_reminder_node,
    memory_extraction_node,
    list_memories_node,
    delete_memory_node
)
from langgraph.checkpoint.sqlite import SqliteSaver
import sqlite3
graph= StateGraph(AgentState)
graph.add_node("chatbot", chatbot_node)
graph.add_node("intent_detector", intent_detector_node)
graph.add_node("update_reminder", update_reminder_node)
graph.add_node("reminder", reminder_node)
graph.add_node("delete_memory", delete_memory_node)
graph.add_node("memory_extraction", memory_extraction_node)
graph.add_node("list_memories", list_memories_node)
graph.add_node("delete_reminder", delete_reminder_node)
graph.add_node("list_reminders", list_reminders_node)
graph.add_edge(START, "intent_detector")
graph.add_conditional_edges(
    "intent_detector",
    router_node,
    {
        "chatbot": "chatbot",
        "reminder": "reminder",
        "list_reminders": "list_reminders",
        "research": "chatbot",
        "document": "chatbot",
        "update_reminder": "update_reminder",
        "list_memories": "list_memories",
        "delete_reminder": "delete_reminder",
        "delete_memory": "delete_memory"
    }
)
graph.add_edge("chatbot", "memory_extraction")
graph.add_edge("memory_extraction", END)
graph.add_edge("delete_reminder", END)
graph.add_edge("update_reminder", END)
graph.add_edge("reminder", END)
graph.add_edge("list_reminders", END)
graph.add_edge("list_memories", END)
graph.add_edge("delete_memory", END)
conn = sqlite3.connect(
    "aura_memory.db",
    check_same_thread=False
)

checkpointer = SqliteSaver(conn)

app = graph.compile(checkpointer=checkpointer)