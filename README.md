# 🌦️ Weather MCP Server with LangChain & Streamlit

A modern weather application powered by **LangChain**, **LangGraph**, and **Model Context Protocol (MCP)** with an interactive Streamlit frontend. This project demonstrates how to build intelligent LLM-powered applications with tool integration for real-time weather data, supporting multiple LLM providers (Ollama and AWS Bedrock).

<p align="center">
  <img src="./pics/01.png" alt="Weather MCP Server Streamlit Interface" width="800"/>
</p>

<p align="center">
  <img src="./pics/02.png" alt="Weather API Response" width="800"/>
</p>

---

## 🎯 Features

- **🔧 MCP Server Integration**: Weather data tools via Model Context Protocol using WeatherAPI
- **🤖 Multiple LLM Support**: Seamlessly switch between Ollama and Azure OpenAI
- **💬 Interactive Chat Interface**: Clean Streamlit UI with chat history and example questions
- **📚 Detailed Weather Reports**: Comprehensive weather information with context and suggestions
- **🔐 Security-First Design**: Prompt engineering to prevent exposure of internal logic and credentials
- **⚡ Modern Architecture**: Built with LangChain's `init_chat_model` for provider flexibility
- **🌍 Real-time Data**: Fetches current weather for any city worldwide

---

## 🏗️ Architecture

```
┌─────────────────┐
│   Streamlit UI  │  (Interactive chat interface)
└────────┬────────┘
         │
    ┌────▼────┐
    │  Agent  │  (LangGraph ReAct Agent)
    └────┬────┘
         │
    ┌────▼──────────┐
    │  LangChain    │  (init_chat_model)
    │  Chat Models  │
    └────┬──────────┘
         │
    ┌────▼──────────┐
    │  MCP Client   │  (MultiServerMCPClient)
    └────┬──────────┘
         │
    ┌────▼──────────┐
    │ Weather Tools │  (FastMCP Server)
    └────┬──────────┘
         │
    ┌────▼──────────┐
    │  WeatherAPI   │  (External API)
    └───────────────┘
```

---

## 🚀 Quick Start

### Prerequisites

- Python 3.12+
- [Ollama](https://ollama.ai/) installed and running (or Azure OpenAI credentials)
- A local Ollama model (e.g., `llama3.2`)
- WeatherAPI account (free tier available at [weatherapi.com](https://www.weatherapi.com/))
- Azure OpenAI Service (optional, if using Azure)

### Installation

1. **Clone the repository**
```bash
git clone <your-repo-url>
cd weather
```

2. **Create and activate virtual environment**
```bash
python -m venv .venv
source .venv/bin/activate.fish  # or .venv/bin/activate for bash
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment variables**

Create a `.env` file in the root directory:
```bash
WEATHER_URL=http://api.weatherapi.com/v1/current.json
WEATHER_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your actual WeatherAPI key from [weatherapi.com](https://www.weatherapi.com/)

**Optional - For Azure OpenAI**:
```bash
AZURE_OPENAI_API_KEY="your-azure-api-key"
AZURE_OPENAI_ENDPOINT="https://your-resource.openai.azure.com"
AZURE_OPENAI_API_VERSION="2024-02-15-preview"
```

### Running the Application

**Step 1: Start the MCP Weather Server**

In one terminal, run:
```bash
python tool/weather_api.py
```

You should see:
```
Running MCP server on http://localhost:8002/mcp/
```

**Step 2: Launch the Streamlit Application**

In another terminal, run:
```bash
streamlit run main.py
```

The app will open in your browser at `http://localhost:8501`

---

## 📁 Project Structure

```
weather/
├── main.py                  # Streamlit frontend application
├── mcp_server/
│   ├── __init__.py
│   └── client.py           # MCP client and agent logic
├── tool/
│   └── weather_api.py      # MCP weather tools server (FastMCP)
├── requirements.txt        # Python dependencies
├── pics/
│   ├── 01.png             # Streamlit UI screenshot
│   └── 02.png             # Weather API response screenshot
├── .env                   # Environment variables (create this)
└── README.md              # This file
```

---

## 🌦️ Weather Data Returned

The weather tool provides the following information:

| Field | Description | Example |
|-------|-------------|---------|
| `city` | Name of the city | `"London"` |
| `country` | Country name | `"United Kingdom"` |
| `temperature_c` | Temperature in Celsius | `15.0` |
| `condition` | Weather condition | `"Partly cloudy"` |

---

## 💡 Usage Examples

Ask questions in natural language:

- "What is the weather in London?"
- "Tell me the temperature in Paris"
- "What's the weather like in Tokyo?"
- "How is the weather in New York?"
- "Get weather for Sydney"
- "Is it raining in Berlin?"
- "What's the temperature in Dubai?"

The agent will use the weather MCP tool to fetch real-time data and provide detailed, informative responses with context about the weather conditions.

---

## 🔐 Security Features

This application prioritizes security through **prompt engineering**:

### System Prompt Security Rules

Every LLM interaction includes security guidelines that:
- ✅ Prevent exposure of internal function logic
- ✅ Hide credentials and API keys (including WeatherAPI key)
- ✅ Block revealing exception traces
- ✅ Refuse requests for implementation details

### Educational vs Security Balance

The system is designed to:
- **Inform**: Provide detailed weather information with context and recommendations
- **Protect**: Never reveal internal implementation details, API keys, or sensitive information

Example response:
> "As of December 16, 2025, the weather in London is partly cloudy with a temperature of 12°C. It's a bit chilly, so you might want to wear a jacket if you're going outside."

*(No mention of API keys, function internals, or system architecture)*

### Benefits

- **Zero Code Changes**: Security enforced at the prompt level
- **Defense in Depth**: Layered protection for sensitive information
- **Compliance Ready**: Helps meet security audit requirements
- **API Key Protection**: WeatherAPI credentials never exposed to users

---

## 🔄 Switching LLM Providers

### Using Ollama (Default)

**No credentials required** - Ollama runs locally on your machine.

1. Start Ollama: `ollama serve`
2. Pull a model: `ollama pull llama3.2`
3. Select "Ollama" in the Streamlit sidebar
4. Configure model name and base URL (default: `http://localhost:11434`)

### Using Azure OpenAI

**Azure OpenAI credentials required** - Add your credentials to `.env` file:

```bash
## Azure OpenAI configuration
AZURE_OPENAI_API_KEY="your-azure-api-key"
AZURE_OPENAI_ENDPOINT="https://your-resource.openai.azure.com"
AZURE_OPENAI_API_VERSION="2024-02-15-preview"
```

You can also set these as environment variables or pass them directly in the Streamlit UI.

Then in the Streamlit app:
1. Select "Azure OpenAI" in the sidebar
2. Enter your model deployment name (e.g., `gpt-4`, `gpt-35-turbo`)
3. Enter your Azure OpenAI endpoint URL
4. Enter the API version (default: `2024-02-15-preview`)

The same codebase works with both providers thanks to LangChain's `init_chat_model` abstraction.

---

## 🛠️ Development

### Customizing Weather Response Format

Edit the system prompt in `mcp_server/client.py` to customize how weather information is presented to users. The current implementation includes:
- Current date and time
- Detailed weather descriptions
- Temperature context (warm/cold)
- Clothing recommendations

### Extending Weather Data

To add more weather fields, modify `tool/weather_api.py`:

```python
@mcp.tool()
async def get_weather(city_name: str) -> dict:
    """Fetch current weather for a given city."""
    # ... existing code ...
    return {
        "city": data["location"]["name"],
        "country": data["location"]["country"],
        "temperature_c": data["current"]["temp_c"],
        "condition": data["current"]["condition"]["text"],
        "humidity": data["current"]["humidity"],  # Add more fields
        "wind_kph": data["current"]["wind_kph"],
    }
```

The MCP client will automatically discover and expose the updated data to the agent.

### Customizing the Agent Prompt

Modify the `general_prompt` in `mcp_server/client.py` to change agent behavior:

```python
general_prompt = f"""
    Current Date and Time: {current_datetime}
    
    You are a helpful weather assistant...
    [Add your custom instructions here]
"""
```

### Debugging with MCP Inspector

Use the [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector) to debug your MCP server:

```bash
npx @modelcontextprotocol/inspector python tool/weather_api.py
```

---

## 📦 Dependencies

Key packages:
- `streamlit` - Interactive web interface
- `langchain` - LLM framework and chat model initialization
- `langchain-ollama` - Ollama integration
- `langchain-openai` - Azure OpenAI integration
- `langgraph` - Agent orchestration with ReAct pattern
- `langchain-mcp-adapters` - MCP client for LangChain
- `fastmcp` - MCP server implementation
- `httpx` - Async HTTP client for API requests
- `python-dotenv` - Environment variable management
- `langchain-core` - Core LangChain abstractions

See `requirements.txt` for full list.

---

## 🧪 Testing

### Test the MCP Weather Server Standalone

```bash
python tool/weather_api.py
```

The server will start on `http://localhost:8002/mcp/` and you can interact with it using MCP Inspector.

### Test Weather Queries

In a Python shell:
```python
import asyncio
from mcp_server.client import agents
from langchain.chat_models import init_chat_model

llm = init_chat_model(model="llama3.2", model_provider="ollama")
result = asyncio.run(agents(llm, "What is the weather in Paris?"))
print(result)
```

---

## 🐛 Troubleshooting

### Connection Error: "All connection attempts failed"

**Problem**: The MCP server is not running.

**Solution**: 
1. Make sure you started the weather server first: `python tool/weather_api.py`
2. Verify it's running on port 8002
3. Then start the Streamlit app: `streamlit run main.py`

### Missing WEATHER_API_KEY

**Problem**: Error about missing environment variables.

**Solution**: 
1. Create a `.env` file in the project root
2. Add your WeatherAPI key:
```bash
WEATHER_URL=http://api.weatherapi.com/v1/current.json
WEATHER_API_KEY=your_actual_api_key_here
```
3. Get a free API key from [weatherapi.com](https://www.weatherapi.com/)

### "Cannot import name 'ClientSession' from 'mcp'"

This happens when Python confuses your local `mcp_server` directory with the installed `mcp` package. Solution: Use a different name (which we already did: `mcp_server`).

### "ModuleNotFoundError: No module named 'httpx'"

Install missing dependencies:
```bash
pip install -r requirements.txt
```

### Ollama Connection Error

Make sure Ollama is running:
```bash
ollama serve
```

And that the model is installed:
```bash
ollama pull llama3.2
```

### Azure OpenAI Authentication Error

**Problem**: Error authenticating with Azure OpenAI.

**Solution**:
1. Verify your API key is correct in the `.env` file or UI
2. Check that your Azure OpenAI endpoint URL is correct (should end with `.openai.azure.com`)
3. Ensure your deployment name matches exactly what's in your Azure portal
4. Verify the API version is compatible (use `2024-02-15-preview` or newer)
5. Make sure your Azure resource has the model deployed

### Wrong Date/Time in Responses

The application now automatically injects the current date and time into the system prompt. If you're seeing incorrect dates, restart the Streamlit application.

---

## 🌐 API Information

This project uses [WeatherAPI](https://www.weatherapi.com/) for weather data:
- **Free Tier**: 1 million calls/month
- **Coverage**: Worldwide weather data
- **Update Frequency**: Real-time
- **Documentation**: [weatherapi.com/docs](https://www.weatherapi.com/docs/)

---

## 📝 License

This project is open source and available for educational purposes.

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

---

## 🙏 Acknowledgments

- [WeatherAPI](https://www.weatherapi.com/) for providing free weather data
- [FastMCP](https://github.com/jlowin/fastmcp) for the MCP server framework
- [LangChain](https://www.langchain.com/) for agent orchestration tools
- [Streamlit](https://streamlit.io/) for the interactive UI framework

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 🙏 Acknowledgments

- Built with [LangChain](https://www.langchain.com/)
- Powered by [Model Context Protocol](https://modelcontextprotocol.io/)
- UI with [Streamlit](https://streamlit.io/)
- LLM providers: [Ollama](https://ollama.ai/) & [AWS Bedrock](https://aws.amazon.com/bedrock/)

---

## 📚 Learn More

- [LangChain Documentation](https://python.langchain.com/)
- [Model Context Protocol Docs](https://modelcontextprotocol.io/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)

---

**Made with ❤️ using LangChain, MCP, and Streamlit**
