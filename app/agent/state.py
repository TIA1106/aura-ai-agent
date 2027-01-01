from langgraph.graph import MessagesState
from typing import Optional

class AgentState(MessagesState):
    intent: Optional[str]
    user_id: Optional[str]