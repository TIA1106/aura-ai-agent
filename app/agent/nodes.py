from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from app.agent.state import AgentState
from langchain_core.messages import SystemMessage
load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)

def chatbot_node(state: AgentState):
    messages = state["messages"]
    system_message = SystemMessage(
    content="You are AURA, a helpful personal AI assistant. Respond naturally and helpfully."
)

    response = llm.invoke([system_message] + messages)

    return {
    "messages": [response]
}