
from app.agent.graph import app
from langchain_core.messages import HumanMessage

# Separate conversation IDs
config1 = {
    "configurable": {
        "thread_id": "user_1"
    }
}

config2 = {
    "configurable": {
        "thread_id": "user_2"
    }
}

# USER 1: Tia
print("\n--- USER 1: TIA ---")

result1 = app.invoke(
    {"messages": [HumanMessage(content="Hi, my name is Tia.")]},
    config=config1
)
print("First:", result1["messages"][-1].content)

result2 = app.invoke(
    {"messages": [HumanMessage(content="What is my name?")]},
    config=config1
)
print("Second:", result2["messages"][-1].content)


# USER 2: Alex
print("\n--- USER 2: ALEX ---")

result3 = app.invoke(
    {"messages": [HumanMessage(content="Hi, my name is Alex.")]},
    config=config2
)
print("First:", result3["messages"][-1].content)

result4 = app.invoke(
    {"messages": [HumanMessage(content="What is my name?")]},
    config=config2
)
print("Second:", result4["messages"][-1].content)

print("\n--- MEMORY PERSISTENCE TEST ---")

result = app.invoke(
    {"messages": [HumanMessage(content="What is my name?")]},
    config=config1
)

print("AURA:", result["messages"][-1].content)