A simple command-line AI agent built using OpenAI's function calling capability.
This agent can hold conversations, maintain memory, and intelligently use tools like a weather API.

🚀 Features
🧠 Conversational Memory — Maintains chat history for context-aware responses
🛠️ Tool Calling — Automatically calls functions when needed (e.g., weather)
🎭 Custom Personality — Acts as Mohit's personal AI assistant
⚡ Real-time Weather Data — Fetches live weather using wttr.in
💬 CLI Interface — Simple and interactive terminal experience

🏗️ How It Works

This project uses a loop-based agent architecture:

User input is added to conversation history
Model decides whether to:
Respond directly
Call a tool (function)
If a tool is called:
Python executes the function
Result is sent back to the model
Model generates the final response


⚙️ Setup
1. Clone the repository
git clone https://github.com/your-username/mohit-ai-agent.git
cd mohit-ai-agent
2. Install dependencies
pip install openai requests python-dotenv
3. Set up environment variables

Create a .env file:

OPENAI_API_KEY=your_api_key_here
▶️ Run the Agent
python main.py
💡 Example Usage
Response Please 😊 › What's the weather in Delhi?

⚡ Calling get_weather({'city': 'Delhi'})...

🌤️ Weather in Delhi: 32°C, Partly cloudy

🤖 It's currently 32°C in Delhi with partly cloudy conditions.
