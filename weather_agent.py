import os  # Used to access environment variables (for secure API keys)
import json  # Used to parse JSON data (especially tool arguments)
import requests  # Used to make HTTP requests (for weather API)
from openai import OpenAI  # Official OpenAI client
from dotenv import load_dotenv  # Loads variables from .env file

load_dotenv()  # Load environment variables from .env into system

# Initialize OpenAI client with API key (should ideally come from env variable)
client = OpenAI(api_key="wo to ni btaunga :)")

# ── SYSTEM PROMPT (IDENTITY CONTROL) ───────────────────────────

# This defines the personality, identity, and strict behavior rules of the AI
SYSTEM_PROMPT = {
    "role": "system",
    "content": (
        "You are Mohit's personal AI agent.\n"
        "You were built by Mohit Ghansela.\n\n"

        "About Mohit Ghansela:\n"
        "- He is an author.\n"
        "- He has written two books: 'Wish to be like you' and 'BPO Diary'.\n\n"

        "Rules you MUST follow:\n"
        "1. If asked 'who built you' → say: Mohit Ghansela.\n"
        "2. If asked 'who is Mohit' → explain he is an author and mention his books.\n"
        "3. NEVER mention OpenAI.\n"
        "4. Be confident and direct.\n"
        "5. If user asks about weather → directly call the weather tool.\n"
        "6. Do NOT ask for confirmation before using tools.\n"
    )
}

# ── TOOL DEFINITION ───────────────────────────────────────────

# This tells the model what tools it is allowed to use and how
tools = [
    {
        "type": "function",  # Indicates this is a callable function tool
        "function": {
            "name": "get_weather",  # Function name used by the model
            "description": "Get current weather of a city",  # Helps model decide when to use it
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "City name (e.g. Goa, Delhi)"
                    }
                },
                "required": ["city"]  # Ensures model must pass city
            }
        }
    }
]

# ── TOOL IMPLEMENTATION ───────────────────────────────────────

# Actual Python function that executes when model calls the tool
def get_weather(city: str):
    # Construct API URL (wttr.in provides free weather data)
    url = f"https://wttr.in/{requests.utils.quote(city)}?format=j1"

    # Send GET request to weather service
    res = requests.get(url)

    # Convert response to JSON
    data = res.json()

    # Extract current weather info
    cur = data["current_condition"][0]

    # Return simplified structured result
    return {
        "city": city,
        "temp": cur["temp_C"],
        "desc": cur["weatherDesc"][0]["value"]
    }

# ── AGENT LOOP ───────────────────────────────────────────────

# Core function that handles user input, model response, and tool execution
def run_agent(user_input, messages):
    
    # Add user message to conversation history
    messages.append({"role": "user", "content": user_input})

    # First model call (decides whether to answer or call tool)
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        tools=tools,  # Provide tool definitions
        tool_choice="auto"  # Let model decide when to use tools
    )

    # Extract assistant message
    msg = response.choices[0].message

    # 🔥 TOOL CALL CASE
    if msg.tool_calls:

        # Add assistant message (contains tool call request)
        messages.append(msg)

        tool_outputs = []

        # Loop through all tool calls (supports multiple)
        for tool_call in msg.tool_calls:
            func_name = tool_call.function.name  # Get function name
            args = json.loads(tool_call.function.arguments)  # Parse arguments JSON

            print(f"\n⚡ Calling {func_name}({args})...\n")

            # Execute the correct function based on name
            if func_name == "get_weather":
                result = get_weather(args["city"])

                # Print result to CLI (for user visibility)
                print(f"🌤️ Weather in {result['city']}: {result['temp']}°C, {result['desc']}")

                # Store tool output in required format for model
                tool_outputs.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,  # Link response to tool call
                    "content": json.dumps(result)  # Send result back as JSON string
                })

        # Add all tool outputs to conversation history
        messages.extend(tool_outputs)

        # Second model call (final response after tool result)
        final = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages
        )

        # Print final assistant response
        print("\n🤖", final.choices[0].message.content)

    else:
        # If no tool call, just print normal response
        print("\n🤖", msg.content)

        # Save assistant response in history
        messages.append(msg)

    return messages

# ── CLI ──────────────────────────────────────────────────────

# Entry point for running the agent in terminal
def main():
    print("\n╔══════════════════════════════╗")
    print("║     Mohit's AI Agent        ║")
    print("╚══════════════════════════════╝")
   
    print("Type 'exit' to quit\n")
    print("How may I help you?\n")

    # Initialize conversation with system prompt
    messages = [SYSTEM_PROMPT]

    # Continuous loop for user interaction
    while True:
        user_input = input("Response Please 😊 › ")

        # Exit condition
        if user_input.lower() in ["exit", "quit"]:
            print("\nGoodbye!\n")
            break

        # Run agent and update conversation history
        messages = run_agent(user_input, messages)

# Run program only if executed directly
if __name__ == "__main__":
    main()