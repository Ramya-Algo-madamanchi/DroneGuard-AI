
from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from src.memory import get_events


@tool
def count_truck_entries() -> int:
    """Count distinct truck entry events in the drone database."""

    events = get_events()

    return sum(
        1 for event in events
        if event["object_type"] == "truck"
        and event["activity"] == "entering"
    )


# Initialize LLM
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

# Bind tools
llm_with_tools = llm.bind_tools(
    [count_truck_entries]
)

# Request tool selection
response = llm_with_tools.invoke(
    "Use the available tool to find how many "
    "times trucks entered the property."
)

print("Model response:", response.content)
print("Tool calls:", response.tool_calls)

# Execute selected tool
for call in response.tool_calls:

    if call["name"] == "count_truck_entries":

        result = count_truck_entries.invoke(
            call["args"]
        )

        print("Tool result:", result)

# Independent tool execution test
print("\nDirect tool execution test:")
print(count_truck_entries.invoke({}))
