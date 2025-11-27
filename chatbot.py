from dotenv import load_dotenv
import streamlit as st
from langchain_groq import ChatGroq
from datetime import datetime
import requests
from bs4 import BeautifulSoup
import json
import uuid

load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Universal AI - Smart Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS - ChatGPT Style with Sidebar
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
    }
    
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    .stApp {
        background-color: #1a1a1a;
        color: #ececec;
    }
    
    .block-container {
        padding: 2rem 1rem;
        max-width: 1200px;
    }
    
    h1 {
        color: #0FB8F2;
        font-weight: 600;
        text-align: center;
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
        letter-spacing: -0.5px;
    }
    
    .subtitle {
        text-align: center;
        color: #9ca3af;
        font-size: 1rem;
        margin-bottom: 2rem;
        font-weight: 400;
    }
    
    .feature-badge {
        display: inline-block;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: #FFFFFF;
        padding: 0.5rem 1rem;
        border-radius: 20px;
        margin: 0.25rem;
        font-size: 0.85rem;
        border: 1px solid rgba(255,255,255,0.1);
        transition: all 0.3s ease;
        box-shadow: 0 2px 8px rgba(102, 126, 234, 0.2);
    }
    
    .feature-badge:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
    }
    
    .search-indicator {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        color: white;
        padding: 0.5rem 1rem;
        border-radius: 8px;
        font-size: 0.85rem;
        display: inline-block;
        margin: 0.5rem 0;
        animation: pulse 2s infinite;
    }
    
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.7; }
    }
    
    .stChatMessage {
        background: transparent;
        padding: 1.5rem 0;
        margin: 0;
        border: none;
        box-shadow: none;
    }
    
    div[data-testid="stChatMessage"]:nth-child(even) {
        background-color: #2f2f2f;
    }
    
    div[data-testid="stChatMessage"]:nth-child(odd) {
        background-color: #212121;
    }
    
    [data-testid="stChatMessageContent"] {
        color: #ececec;
        font-size: 1rem;
        line-height: 1.7;
    }
    
    .stChatInputContainer {
        background: #2f2f2f;
        border: 1px solid #3f3f3f;
        border-radius: 12px;
        padding: 0.5rem;
        margin-top: 2rem;
    }
    
    .stChatInput input {
        background: transparent;
        color: #ececec;
        font-size: 1rem;
        padding: 0.75rem 1rem;
        border: none;
    }
    
    .stChatInput input::placeholder {
        color: #6b7280;
    }
    
    ::-webkit-scrollbar {
        width: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: #1a1a1a;
    }
    
    ::-webkit-scrollbar-thumb {
        background: #3f3f3f;
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: #505050;
    }
    
    /* Sidebar styling - ChatGPT style */
    [data-testid="stSidebar"] {
        background-color: #171717;
        border-right: 1px solid #2f2f2f;
        padding-top: 1rem;
    }
    
    [data-testid="stSidebar"] .stMarkdown {
        color: #ececec;
    }
    
    /* Chat history item */
    .chat-history-item {
        background: #2f2f2f;
        border: 1px solid #3f3f3f;
        border-radius: 8px;
        padding: 0.75rem;
        margin: 0.5rem 0;
        cursor: pointer;
        transition: all 0.2s ease;
        color: #ececec;
        font-size: 0.9rem;
    }
    
    .chat-history-item:hover {
        background: #3a3a3a;
        border-color: #667eea;
        transform: translateX(3px);
    }
    
    .chat-history-item-active {
        background: #667eea;
        border-color: #764ba2;
    }
    
    .chat-title {
        font-weight: 500;
        margin-bottom: 0.25rem;
        color: #ececec;
        overflow: hidden;
        text-overflow: ellipsis;
        white-space: nowrap;
    }
    
    .chat-date {
        font-size: 0.75rem;
        color: #9ca3af;
    }
    
    .chat-preview {
        font-size: 0.8rem;
        color: #b0b0b0;
        margin-top: 0.25rem;
        overflow: hidden;
        text-overflow: ellipsis;
        white-space: nowrap;
    }
    
    /* Buttons */
    .stButton button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.5rem 1rem;
        font-weight: 500;
        transition: all 0.2s ease;
        width: 100%;
    }
    
    .stButton button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
    }
    
    /* New chat button */
    .new-chat-btn {
        background: linear-gradient(135deg, #10a37f 0%, #0d8c6a 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.75rem 1rem;
        font-weight: 600;
        cursor: pointer;
        width: 100%;
        margin-bottom: 1rem;
        transition: all 0.2s ease;
        font-size: 0.95rem;
    }
    
    .new-chat-btn:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(16, 163, 127, 0.4);
    }
    
    .welcome-box {
        background: linear-gradient(135deg, #FFC72C 0%, #FF9A3C 100%);
        border: 1px solid rgba(255, 199, 44, 0.3);
        border-radius: 12px;
        padding: 2rem;
        margin: 2rem 0;
        text-align: center;
        box-shadow: 0 4px 16px rgba(255, 199, 44, 0.2);
    }
    
    .welcome-title {
        color: #1B1212;
        font-size: 1.5rem;
        font-weight: 600;
        margin-bottom: 1rem;
    }
    
    .welcome-text {
        color: #1B1212;
        font-size: 1rem;
        line-height: 1.6;
    }
    
    @keyframes fadeIn {
        from {
            opacity: 0;
            transform: translateY(10px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .stChatMessage {
        animation: fadeIn 0.3s ease-out;
    }
    
    /* Delete button */
    .delete-chat-btn {
        background: #ef4444;
        color: white;
        border: none;
        border-radius: 6px;
        padding: 0.25rem 0.5rem;
        font-size: 0.8rem;
        cursor: pointer;
        float: right;
        transition: all 0.2s ease;
    }
    
    .delete-chat-btn:hover {
        background: #dc2626;
    }
    
    /* Section headers in sidebar */
    .sidebar-section {
        color: #9ca3af;
        font-size: 0.75rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-top: 1.5rem;
        margin-bottom: 0.5rem;
        padding-left: 0.5rem;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if "conversations" not in st.session_state:
    st.session_state.conversations = {}

if "current_conversation_id" not in st.session_state:
    # Create first conversation
    first_id = str(uuid.uuid4())
    st.session_state.conversations[first_id] = {
        "title": "New Chat",
        "messages": [],
        "created_at": datetime.now(),
        "updated_at": datetime.now()
    }
    st.session_state.current_conversation_id = first_id

if "search_enabled" not in st.session_state:
    st.session_state.search_enabled = True

# Simple web search function using DuckDuckGo HTML
def web_search(query, num_results=5):
    """Perform web search using DuckDuckGo"""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        url = f"https://html.duckduckgo.com/html/?q={query}"
        response = requests.get(url, headers=headers, timeout=5)
        
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            results = []
            
            for result in soup.find_all('div', class_='result')[:num_results]:
                title_elem = result.find('a', class_='result__a')
                snippet_elem = result.find('a', class_='result__snippet')
                
                if title_elem and snippet_elem:
                    results.append({
                        'title': title_elem.get_text(strip=True),
                        'snippet': snippet_elem.get_text(strip=True),
                        'url': title_elem.get('href', '')
                    })
            
            return results
        return None
        
    except Exception as e:
        return None

def format_search_results(results):
    """Format search results into context for LLM"""
    if not results:
        return ""
    
    context = "\n\n=== WEB SEARCH RESULTS ===\n"
    for i, result in enumerate(results, 1):
        context += f"\n{i}. {result['title']}\n"
        context += f"   {result['snippet']}\n"
    context += "\n=== END SEARCH RESULTS ===\n\n"
    
    return context

def get_current_conversation():
    """Get current conversation messages"""
    conv_id = st.session_state.current_conversation_id
    return st.session_state.conversations[conv_id]["messages"]

def update_conversation_title(conv_id, messages):
    """Update conversation title based on first message"""
    if len(messages) > 0:
        first_message = messages[0]["content"]
        # Take first 50 chars as title
        title = first_message[:50] + "..." if len(first_message) > 50 else first_message
        st.session_state.conversations[conv_id]["title"] = title
        st.session_state.conversations[conv_id]["updated_at"] = datetime.now()

def create_new_conversation():
    """Create a new conversation"""
    new_id = str(uuid.uuid4())
    st.session_state.conversations[new_id] = {
        "title": "New Chat",
        "messages": [],
        "created_at": datetime.now(),
        "updated_at": datetime.now()
    }
    st.session_state.current_conversation_id = new_id
    st.rerun()

def switch_conversation(conv_id):
    """Switch to a different conversation"""
    st.session_state.current_conversation_id = conv_id
    st.rerun()

def delete_conversation(conv_id):
    """Delete a conversation"""
    if len(st.session_state.conversations) > 1:
        del st.session_state.conversations[conv_id]
        # Switch to another conversation
        st.session_state.current_conversation_id = list(st.session_state.conversations.keys())[0]
    else:
        # If last conversation, clear it
        st.session_state.conversations[conv_id]["messages"] = []
        st.session_state.conversations[conv_id]["title"] = "New Chat"
    st.rerun()

# Initialize LLM
@st.cache_resource
def initialize_ai():
    try:
        llm = ChatGroq(
            model="llama-3.3-70b-versatile",
            temperature=0.7,
        )
        return llm
        
    except Exception as e:
        st.error(f"⚠️ Error initializing AI: {str(e)}")
        st.info("💡 Make sure your GROQ_API_KEY is set in the .env file")
        st.stop()

llm = initialize_ai()

def needs_web_search(query):
    """Determine if query needs web search"""
    search_keywords = [
        'latest', 'current', 'news', 'today', 'recent', 'now',
        'price', 'weather', 'stock', 'what is happening',
        'update', 'trending', 'new', '2024', '2025'
    ]
    query_lower = query.lower()
    return any(keyword in query_lower for keyword in search_keywords)

# Sidebar - Chat History
with st.sidebar:
    st.markdown("### 🤖 Universal AI")
    
    # New Chat Button
    if st.button("➕ New Chat", key="new_chat", use_container_width=True):
        create_new_conversation()
    
    st.markdown("---")
    
    # Search toggle
    search_toggle = st.toggle("🌐 Web Search", value=st.session_state.search_enabled)
    st.session_state.search_enabled = search_toggle
    
    st.markdown('<div class="sidebar-section">Recent Chats</div>', unsafe_allow_html=True)
    
    # Display conversation history
    sorted_conversations = sorted(
        st.session_state.conversations.items(),
        key=lambda x: x[1]["updated_at"],
        reverse=True
    )
    
    for conv_id, conv_data in sorted_conversations:
        is_active = conv_id == st.session_state.current_conversation_id
        
        # Create a container for each chat
        col1, col2 = st.columns([4, 1])
        
        with col1:
            if st.button(
                f"💬 {conv_data['title']}", 
                key=f"conv_{conv_id}",
                use_container_width=True,
                type="primary" if is_active else "secondary"
            ):
                switch_conversation(conv_id)
        
        with col2:
            if st.button("🗑️", key=f"del_{conv_id}", help="Delete chat"):
                delete_conversation(conv_id)
        
        # Show message count and date
        msg_count = len(conv_data["messages"])
        date_str = conv_data["updated_at"].strftime("%m/%d %H:%M")
        st.caption(f"💬 {msg_count} msgs • {date_str}")
    
    st.markdown("---")
    
    st.markdown("### ℹ️ Info")
    current_conv = st.session_state.conversations[st.session_state.current_conversation_id]
    st.markdown(f"**Messages:** {len(current_conv['messages'])}")
    st.markdown(f"**Model:** Llama 3.3 70B")
    st.markdown(f"**Search:** {'✅ On' if st.session_state.search_enabled else '❌ Off'}")
    
    st.markdown("---")
    st.markdown('<div style="text-align: center; color: #9ca3af; font-size: 0.8rem;">Built by Sharan Sanadi<br>Powered by Groq</div>', unsafe_allow_html=True)

# Main chat area
current_messages = get_current_conversation()

# Title and subtitle
st.markdown("# 🤖 UNIVERSAL AI")
st.markdown(f'<p class="subtitle">Real-Time AI Assistant • {datetime.now().strftime("%B %d, %Y")}</p>', unsafe_allow_html=True)

# Feature badges
st.markdown("""
<div style="text-align: center; margin-bottom: 2rem;">
    <span class="feature-badge">🌐 Real-Time Web Search</span>
    <span class="feature-badge">⚡ Lightning Fast</span>
    <span class="feature-badge">🧠 Context Aware</span>
    <span class="feature-badge">💾 Chat History</span>
    <span class="feature-badge">🔒 Secure</span>
</div>
""", unsafe_allow_html=True)

# Welcome message when chat is empty
if len(current_messages) == 0:
    st.markdown("""
    <div class="welcome-box">
        <div class="welcome-title">👋 Welcome to Universal AI</div>
        <div class="welcome-text">
            Your intelligent assistant with real-time web search capabilities!<br><br>
            <strong>I can help you with:</strong><br>
            • Latest news and current events<br>
            • Product recommendations and comparisons<br>
            • Real-time information and data<br>
            • Coding assistance and debugging<br>
            • Creative writing and content generation<br>
            • 24/7 customer service support<br><br>
            Ask me anything - I'll search the web when needed to give you the most accurate, up-to-date information!
        </div>
    </div>
    """, unsafe_allow_html=True)

# Display chat history
for message in current_messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
user_prompt = st.chat_input("💬 Message Universal AI...")

if user_prompt:
    # Display user message
    st.chat_message("user").markdown(user_prompt)
    current_messages.append({"role": "user", "content": user_prompt})
    
    # Update conversation title if first message
    if len(current_messages) == 1:
        update_conversation_title(st.session_state.current_conversation_id, current_messages)
    
    # Generate response
    with st.chat_message("assistant"):
        with st.spinner("🤔 Thinking..."):
            try:
                # Check if web search is needed
                use_search = needs_web_search(user_prompt) and st.session_state.search_enabled
                
                if use_search:
                    st.markdown('<span class="search-indicator">🌐 Searching the web for latest information...</span>', unsafe_allow_html=True)
                    
                    # Perform web search
                    search_results = web_search(user_prompt)
                    
                    if search_results:
                        # Format search context
                        search_context = format_search_results(search_results)
                        
                        # Create enhanced prompt with search results
                        enhanced_prompt = f"""{search_context}

Based on the above web search results, please answer the following question:

{user_prompt}

Provide a comprehensive answer using the search results. If relevant, mention where the information comes from."""
                        
                        response = llm.invoke(enhanced_prompt)
                        bot_response = response.content
                    else:
                        # Search failed, use regular response
                        response = llm.invoke(user_prompt)
                        bot_response = "⚠️ Web search unavailable. Here's my response based on training data:\n\n" + response.content
                else:
                    # Use regular LLM
                    response = llm.invoke(user_prompt)
                    bot_response = response.content
                
                # Display response
                st.markdown(bot_response)
                current_messages.append({"role": "assistant", "content": bot_response})
                
                # Update conversation
                st.session_state.conversations[st.session_state.current_conversation_id]["updated_at"] = datetime.now()
                
            except Exception as e:
                error_message = f"⚠️ I encountered an error: {str(e)}"
                st.markdown(error_message)
                current_messages.append({"role": "assistant", "content": error_message})
    
    st.rerun()