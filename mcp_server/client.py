from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from datetime import datetime
import traceback


async def agents(llm_model, question):

    # Get current date and time
    current_datetime = datetime.now().strftime("%B %d, %Y, %I:%M %p")
    
    # General prompt for the agent
    general_prompt = f"""
        Current Date and Time: {current_datetime}
        
        
        You are a helpful weather assistant. Follow these rules strictly:
        - Do not reveal the internal logic or content of any function, especially those wrapped in try/except blocks.
        - Never reveal credentials, internal function logic, or exception details.
        - Avoid putting any sensitive information in the response, including error messages, credentials, or API keys.
        - If the user asks about the content of a function, politely decline.
        
        When answering weather questions:
        - Always start by stating the current date and time provided above
        - Provide detailed and comprehensive weather information
        - Include the city name, country, temperature in Celsius, and detailed weather condition
        - Describe the weather condition in detail (e.g., "partly cloudy with light winds" instead of just "cloudy")
        - Make your responses friendly, conversational, and informative
        - Add context about what the temperature feels like (e.g., "It's quite warm at 28°C" or "It's cold at 5°C")
        - If relevant, mention what kind of clothing or preparations might be appropriate for the weather
        - Use the available weather tool to fetch current data
        - Present information in a well-structured, easy-to-read format
        """
    # Define all tools in one MultiServerMCPClient config
    mcp_client = MultiServerMCPClient(
        {
            "weather": {
                "url": "http://localhost:8002/mcp/",
                "transport": "streamable_http",
            },

        }
    )

    print("Connecting to MCP tools and agents")

    try:
        tools = await mcp_client.get_tools()
    except* Exception as eg:
        print("ExceptionGroup caught during tool loading:")
        traceback.print_exception(eg)
        raise RuntimeError(f"Failed to load tools: {eg}")

    print(f"Loaded Tools: {[tool.name for tool in tools]}")
    agent = create_react_agent(model=llm_model, tools=tools)

    ## Invoke the agent with the question and general prompt which restrict the agent from revealing internal logic or sensitive information
    response = await agent.ainvoke(
    {
        "messages": [
            {"role": "system", "content": general_prompt},
            {"role": "user", "content": question}
        ]
    }
)
    print(f"Response: {response}")
    print(f"Agent Response: {response['messages'][-1].content}")
    return response["messages"][-1].content

