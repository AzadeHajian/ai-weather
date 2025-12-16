import streamlit as st
import asyncio
from mcp_server.client import agents
from langchain.chat_models import init_chat_model


# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []


def main():
    st.title("🌦️ Weather MCP Server Client")
    st.markdown("Ask me about the weather in any city using the MCP server!")
    
    # Sidebar for configuration
    with st.sidebar:
        st.header("Configuration")
        
        # LLM Model selection
        llm_provider = st.selectbox(
            "Select LLM Provider",
            ["Ollama", "Azure OpenAI"]
        )
        
        if llm_provider == "Ollama":
            model_name = st.text_input("Ollama Model", value="llama3.2")
            base_url = st.text_input("Ollama Base URL", value="http://localhost:11434")
        elif llm_provider == "Azure OpenAI":
            model_name = st.text_input("Azure Model Name", value="gpt-4")
            azure_endpoint = st.text_input("Azure Endpoint", value="https://your-resource.openai.azure.com")
            api_version = st.text_input("API Version", value="2024-02-15-preview")
        
        st.divider()
        
        # Clear chat button
        if st.button("Clear Chat History"):
            st.session_state.messages = []
            st.rerun()
    
    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Chat input
    if prompt := st.chat_input("Ask about weather (e.g., 'What is the weather in London?')"):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Display assistant response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    # Initialize LLM using init_chat_model
                    if llm_provider == "Ollama":
                        llm_model = init_chat_model(
                            model=model_name,
                            model_provider="ollama",
                            base_url=base_url
                        )
                    elif llm_provider == "Azure OpenAI":
                        llm_model = init_chat_model(
                            model=model_name,
                            model_provider="azure_openai",
                            azure_endpoint=azure_endpoint,
                            api_version=api_version
                        )
                    
                    # Call the agent
                    response = asyncio.run(agents(llm_model, prompt))
                    
                    # Display and save response
                    st.markdown(response)
                    st.session_state.messages.append({"role": "assistant", "content": response})
                    
                except Exception as e:
                    error_msg = f"Error: {str(e)}"
                    st.error(error_msg)
                    st.session_state.messages.append({"role": "assistant", "content": error_msg})
    
    # Examples in sidebar
    with st.sidebar:
        st.divider()
        st.header("Example Questions")
        examples = [
            "What is the weather in London?",
            "Tell me the temperature in Paris",
            "What's the weather like in Tokyo?",
            "How is the weather in New York?",
            "Get weather for Sydney"
        ]
        
        for example in examples:
            if st.button(example, key=example):
                st.session_state.messages.append({"role": "user", "content": example})
                st.rerun()


if __name__ == "__main__":
    main()
