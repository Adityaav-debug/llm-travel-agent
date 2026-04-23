import json
from llm import call_llm
from tools import get_weather, get_flight_status
from tool_schema import tools


def format_weather(data):
    if "error" in data:
        return json.dumps(data)
    return f"""
Weather Report:
- Temperature: {data.get('temperature')}°C
- Wind Speed: {data.get('windspeed')} km/h
- Time: {data.get('time')}
"""


def run_agent(user_input):
    messages = [
        {
            "role": "system",
            "content": """
You are a travel assistant.

When you receive tool results:
- DO NOT explain what you did
- DO NOT mention function names
- DO NOT say "I used a tool"

ONLY return a natural, helpful answer to the user.

Example:
User: What's the weather in Bangalore?
Tool result: {temperature: 35}

Correct response:
"The current temperature in Bangalore is 35°C."

Wrong response:
"I used get_weather to fetch data"
"""
        },
        {"role": "user", "content": user_input}
    ]

    response = call_llm(messages, tools)

    message = response.get("message", {})

    # Check if LLM wants to call a tool
    if "tool_calls" in message and message["tool_calls"]:
        tool_call = message["tool_calls"][0]

        function_name = tool_call["function"].get("name", "").strip()
        args = tool_call["function"]["arguments"]

        # ✅ Safe parse
        if isinstance(args, str):
            try:
                arguments = json.loads(args)
            except json.JSONDecodeError:
                arguments = {}
        else:
            arguments = args

        # 🔥 FIX 1: Normalize keys
        if "location" in arguments and "city" not in arguments:
            arguments["city"] = arguments["location"]

        # 🔥 FIX 2: Fallback function detection (more robust)
        if not function_name:
            if "city" in arguments or "location" in arguments:
                function_name = "get_weather"
            elif "flight_number" in arguments:
                function_name = "get_flight_status"

        print(f"\n[TOOL CALL] {function_name} → {arguments}")

        # 🚀 Execute safely
        if function_name == "get_weather":
            result = get_weather(arguments.get("city", arguments.get("location", "Bangalore")))

        elif function_name == "get_flight_status":
            result = get_flight_status(arguments.get("flight_number", ""))

        else:
            result = {"error": f"Unknown function: {function_name}"}

        print(f"[TOOL RESULT] {result}")

        # 🔁 Send result back to LLM for final answer
        messages.append({
            "role": "assistant",
            "tool_calls": message["tool_calls"]
        })

        # Pre-format content if it's weather data
        content = format_weather(result) if function_name == "get_weather" else json.dumps(result)

        messages.append({
            "role": "tool",
            "name": function_name,
            "content": content
        })

        final_response = call_llm(messages)
        return final_response["message"]["content"]

    return message.get("content", "No response")


if __name__ == "__main__":
    print("✈️  LLM Travel Agent (powered by Ollama)")
    print("Type 'quit' or 'exit' to stop.\n")

    while True:
        query = input("Ask: ").strip()

        if query.lower() in ("quit", "exit", "q"):
            print("Goodbye! Safe travels. 👋")
            break

        if not query:
            continue

        try:
            answer = run_agent(query)
            print(f"\nAI: {answer}\n")
        except Exception as e:
            print(f"\n[ERROR] {e}\n")
