"""
Streamlit Chat Interface for Exchange Rate Agent
A ChatGPT-like interface for querying currency exchange rates
"""

import streamlit as st
import os
from dotenv import load_dotenv
from datetime import datetime

# Load environment
load_dotenv()
os.environ['OPENAI_API_KEY'] = os.getenv('OPENROUTER_API_KEY', '')
os.environ['OPENAI_BASE_URL'] = 'https://openrouter.ai/api/v1'

# Import the agent
from main import agent

# Page configuration
st.set_page_config(
    page_title="Exchange Rate Agent",
    page_icon="💱",
    layout="centered",
    initial_sidebar_state="expanded"
)

# Custom CSS for ChatGPT-like styling
st.markdown("""
<style>
    /* Main container */
    .stApp {
        background-color: #343541;
        scroll-behavior: smooth;
    }
    
    /* Enable smooth scrolling */
    section.main {
        scroll-behavior: smooth;
        overflow-y: auto;
    }
    
    /* Chat messages */
    .user-message {
        background-color: #343541;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
        color: #ECECF1;
    }
    
    .assistant-message {
        background-color: #444654;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
        color: #ECECF1;
    }
    
    /* Input area */
    .stTextInput > div > div > input {
        background-color: #40414F;
        color: #ECECF1;
        border: 1px solid #565869;
    }
    
    /* Buttons */
    .stButton > button {
        background-color: #10A37F;
        color: white;
        border-radius: 0.375rem;
        border: none;
        padding: 0.5rem 1rem;
    }
    
    .stButton > button:hover {
        background-color: #1A7F64;
    }
    
    /* Sidebar */
    .css-1d391kg {
        background-color: #202123;
    }
    
    /* Hide streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Title */
    h1 {
        color: #ECECF1;
        text-align: center;
        padding: 1rem 0;
    }
    
    h2, h3 {
        color: #ECECF1;
    }
    
    /* Info boxes */
    .stAlert {
        background-color: #2A2B32;
        color: #ECECF1;
    }
    
    /* Sticky Header */
    .sticky-header {
        position: sticky;
        top: 0;
        z-index: 999;
        background-color: #343541;
        padding: 1rem 0 0.5rem 0;
        border-bottom: 1px solid #444654;
        margin-bottom: 1rem;
    }
    
    .sticky-header h1 {
        margin: 0;
        padding: 0.5rem 0;
    }
    
    .sticky-header p {
        color: #8E8EA0;
        text-align: center;
        margin: 0;
        padding: 0.25rem 0;
        font-size: 0.9rem;
    }
    
</style>
""", unsafe_allow_html=True)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "query_count" not in st.session_state:
    st.session_state.query_count = 0


# Sidebar
with st.sidebar:
    st.title("💱 Exchange Rate Agent")
    st.markdown("---")
    
    st.markdown("### 📊 About")
    st.markdown("""
    Professional currency analyst AI powered by:
    - **42 currencies** (1996-2025)
    - **233K+ records**
    - **GPT-4o-mini** via OpenRouter
    """)
    
    st.markdown("---")
    st.markdown("### ✨ Features")
    st.markdown("""
    ✅ Current & historical rates  
    ✅ Cross-currency analysis  
    ✅ Highest/lowest rates  
    ✅ Optimal exchange times  
    ✅ Trend analysis  
    ✅ Auto date calculation  
    """)
    
    st.markdown("---")
    st.markdown("### 💡 Example Queries")
    
    example_queries = [
        "What's the latest EUR rate?",
        "JPY rate yesterday?",
        "Highest GBP in 2024?",
        "When did 1 HKD buy most JPY?",
        "EUR/GBP rate on Jan 1, 2024?",
        "CNY/INR trend past 6 months?"
    ]
    
    for example in example_queries:
        if st.button(example, key=f"example_{example}", use_container_width=True):
            st.session_state.example_query = example
    
    st.markdown("---")
    
    # Statistics
    st.markdown("### 📈 Session Stats")
    st.metric("Queries Asked", st.session_state.query_count)
    st.metric("Messages", len(st.session_state.messages))
    
    st.markdown("---")
    
    # Clear chat button
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.query_count = 0
        st.rerun()

# Sticky Header
st.markdown("""
<div class="sticky-header">
    <h1>💱 Exchange Rate Agent</h1>
    <p>🤖 Ask me anything about currency exchange rates!</p>
</div>
""", unsafe_allow_html=True)

# Display chat messages
chat_container = st.container()

with chat_container:
    if len(st.session_state.messages) == 0:
        # Welcome message
        st.info("""
        👋 **Welcome to Exchange Rate Agent!**
        
        I can help you with:
        - Current and historical exchange rates
        - Cross-currency calculations (e.g., EUR/GBP, HKD/JPY)
        - Finding highest/lowest rates
        - Optimal exchange times
        - Trend analysis
        
        Try asking something like: *"What's the EUR rate yesterday?"*
        """)
    
    for message in st.session_state.messages:
        role = message["role"]
        content = message["content"]
        timestamp = message.get("timestamp", "")
        
        if role == "user":
            with st.chat_message("user", avatar="👤"):
                st.markdown(content)
                if timestamp:
                    st.caption(f"🕐 {timestamp}")
        else:
            with st.chat_message("assistant", avatar="💱"):
                st.markdown(content)
                if timestamp:
                    st.caption(f"🕐 {timestamp}")


# Handle example query click
if "example_query" in st.session_state:
    user_input = st.session_state.example_query
    del st.session_state.example_query
else:
    # Use native chat input (better for chat apps with auto-scroll)
    user_input = st.chat_input("Ask about exchange rates... (e.g., What's the EUR rate yesterday?)")

# Process user input
if user_input:
    # Get current timestamp
    timestamp = datetime.now().strftime("%H:%M:%S")
    
    # Add user message to chat
    st.session_state.messages.append({
        "role": "user",
        "content": user_input,
        "timestamp": timestamp
    })
    
    # Increment query count
    st.session_state.query_count += 1
    
    # Show loading indicator while processing
    with st.spinner("🤔 Analyzing your query..."):
        try:
            # Query the agent
            result = agent.run_sync(user_input)
            response = result.output
            
            # Get response timestamp
            response_timestamp = datetime.now().strftime("%H:%M:%S")
            
            # Add assistant response to chat
            st.session_state.messages.append({
                "role": "assistant",
                "content": response,
                "timestamp": response_timestamp
            })
            
        except Exception as e:
            error_message = f"❌ **Error:** {str(e)}"
            
            # Add error to chat history
            st.session_state.messages.append({
                "role": "assistant",
                "content": error_message,
                "timestamp": datetime.now().strftime("%H:%M:%S")
            })
    
    # Rerun to update the interface and show new messages
    st.rerun()

# Footer info
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: #8E8EA0; font-size: 0.8rem;'>
        💱 Exchange Rate Agent | Powered by GPT-4o-mini & DuckDB | 42 Currencies | 1996-2025
    </div>
    """,
    unsafe_allow_html=True
)

