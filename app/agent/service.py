from app.agent.graph import app
from langchain_core.messages import HumanMessage


def chat_with_aura(user_id: str, message: str):

    if not user_id or not user_id.strip():
        raise ValueError("User ID cannot be empty")

    if not message or not message.strip():
        raise ValueError("Message cannot be empty")

    config = {
        "configurable": {
            "thread_id": user_id
        }
    }

    result = app.invoke(
        {
            "messages": [
                HumanMessage(content=message)
            ],
            "user_id": user_id
        },
        config=config
    )

    content = result["messages"][-1].content

    if isinstance(content, list):
        return "".join(
            block.get("text", "")
            for block in content
            if isinstance(block, dict)
        )

    return content