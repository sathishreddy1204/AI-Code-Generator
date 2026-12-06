
import re
import json
import uuid
import sys
from pathlib import Path
import streamlit as st

# Add project root to Python path
ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR))

from backend.chatbot import get_ai_response

# Page configuration

# Custom CSS styling
st.markdown("""
<style>

/* Main application background */
.stApp {
    background-color: #0e1117;
    color: #ffffff;
}

/* Main content area */
.block-container {
    max-width: 1100px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Main title */
h1 {
    color: #8b9cff !important;
    font-weight: 700 !important;
}

/* Subtitle and captions */
.stCaption {
    color: #a0a8b8 !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #171c28;
    border-right: 1px solid #303849;
}

/* Sidebar headings */
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #8b9cff !important;
}

/* Buttons */
.stButton > button {
    background-color: #5865f2;
    color: white;
    border: none;
    border-radius: 8px;
    padding: 0.5rem 1rem;
    font-weight: 600;
    transition: 0.2s;
}

/* Button hover */
.stButton > button:hover {
    background-color: #4752c4;
    color: white;
    border: none;
}

/* Chat input */
[data-testid="stChatInput"] {
    border-radius: 12px;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background-color: #171c28;
    border: 1px solid #303849;
    border-radius: 12px;
    padding: 15px;
    margin-bottom: 12px;
}

/* Code blocks */
[data-testid="stCode"] {
    border: 1px solid #38445a;
    border-radius: 10px;
}

/* Download buttons */
.stDownloadButton > button {
    background-color: #198754;
    color: white;
    border-radius: 8px;
    border: none;
}

/* Divider */
hr {
    border-color: #303849;
}

</style>
""", unsafe_allow_html=True)



# Chat history storage
HISTORY_FILE = Path(__file__).resolve().parent.parent / "chat_history.json"


def load_chats():
    if HISTORY_FILE.exists():
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return {}

    return {}


def save_chats():
    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(st.session_state.chats, file, indent=4)


def create_new_chat():
    chat_id = uuid.uuid4().hex[:8]

    st.session_state.chats[chat_id] = {
        "title": "New Chat",
        "messages": []
    }

    st.session_state.active_chat = chat_id
    save_chats()


# Initialize session state
if "chats" not in st.session_state:
    st.session_state.chats = load_chats()

if "active_chat" not in st.session_state:
    if st.session_state.chats:
        st.session_state.active_chat = next(iter(st.session_state.chats))
    else:
        create_new_chat()


# Application title
st.title("🤖 AI Code Generator")
st.caption("Your AI coding assistant powered by Google Gemini")


# Display code blocks
def display_response(response, message_id):

    pattern = r"```([a-zA-Z0-9_+#.-]*)\n(.*?)```"
    matches = list(re.finditer(pattern, response, re.DOTALL))

    if not matches:
        st.markdown(response)
        return

    last_end = 0

    extensions = {
        "python": "py",
        "py": "py",
        "javascript": "js",
        "js": "js",
        "java": "java",
        "cpp": "cpp",
        "c": "c",
        "html": "html",
        "css": "css",
        "sql": "sql"
    }

    for block_id, match in enumerate(matches):

        text_before = response[last_end:match.start()]

        if text_before.strip():
            st.markdown(text_before)

        language = match.group(1).strip().lower()
        code = match.group(2).strip()

        st.code(
            code,
            language=language if language else None
        )

        extension = extensions.get(language, "txt")

        st.download_button(
            label="⬇️ Download Code",
            data=code,
            file_name=f"generated_code_{message_id}_{block_id}.{extension}",
            mime="text/plain",
            key=f"download_{message_id}_{block_id}"
        )

        last_end = match.end()

    remaining_text = response[last_end:]

    if remaining_text.strip():
        st.markdown(remaining_text)


# Sidebar
st.sidebar.title("⚙️ AI Code Assistant")

st.sidebar.write("Generate code, explain concepts, and debug errors.")

# Create new conversation
if st.sidebar.button("➕ New Chat", use_container_width=True):
    create_new_chat()
    st.rerun()


st.sidebar.divider()
st.sidebar.subheader("📚 Chat History")


# Display saved conversations
for chat_id, chat in list(st.session_state.chats.items()):

    if st.sidebar.button(
        chat["title"],
        key=f"chat_{chat_id}",
        use_container_width=True
    ):
        st.session_state.active_chat = chat_id
        st.rerun()


st.sidebar.divider()


# Delete current conversation
if st.sidebar.button("🗑️ Delete Current Chat", use_container_width=True):

    current_id = st.session_state.active_chat

    if current_id in st.session_state.chats:
        del st.session_state.chats[current_id]

    if st.session_state.chats:
        st.session_state.active_chat = next(iter(st.session_state.chats))
    else:
        create_new_chat()

    save_chats()
    st.rerun()


st.sidebar.caption("Powered by Google Gemini API")


# Get active conversation
active_chat = st.session_state.chats[
    st.session_state.active_chat
]

messages = active_chat["messages"]

# Download Chat History
if messages:
    chat_text = ""

    for message in messages:
        role = message["role"].capitalize()
        content = message["content"]

        chat_text += f"{role}:\n{content}\n\n"

    st.sidebar.download_button(
        label="📥 Download Chat History",
        data=chat_text,
        file_name="chat_history.txt",
        mime="text/plain",
        use_container_width=True
    )

# Clear Chat Messages
if messages:
    if st.sidebar.button("🗑️ Clear Current Chat", use_container_width=True):
        active_chat["messages"] = []
        active_chat["title"] = "New Chat"
        save_chats()
        st.rerun()

# Welcome screen for new conversations

if not messages:

    st.markdown(
        """
        <div style="text-align:center; padding:45px 10px;">
            <div style="font-size:65px;">🤖</div>
            <h2 style="color:#8b9cff;">
                Welcome to AI Code Generator!
            </h2>
            <p style="color:#a0a8b8; font-size:17px;">
                Your personal AI coding assistant.
                Generate code, understand concepts, and debug errors.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Example prompts
    st.markdown("### 💡 Try these example prompts")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("🐍 Generate a prime number program", use_container_width=True):
            st.session_state.selected_prompt = "Generate a Python program to check prime numbers."

        if st.button("📘 Explain Python OOP", use_container_width=True):
            st.session_state.selected_prompt = "Explain Python OOP concepts with examples."

    with col2:
        if st.button("🐞 Debug Python code", use_container_width=True):
            st.session_state.selected_prompt = "Help me debug my Python code."

        if st.button("🌐 Create a login page", use_container_width=True):
            st.session_state.selected_prompt = "Create a simple HTML and CSS login page."



# Display current conversation
for index, message in enumerate(messages):
    with st.chat_message(message["role"]):
        if message["role"] == "assistant":
            content = message["content"]

            if "429" in content or "RESOURCE_EXHAUSTED" in content:
                st.warning(
                    "⚠️ Gemini daily free-tier limit reached. "
                    "Please try again after your quota resets."
                )

            elif content.startswith("Error:") or content.startswith("⚠️"):
                st.error(content)

            else:
                display_response(content, index)

        else:
            st.markdown(message["content"])


# Chat input and example prompt handling

selected_prompt = st.session_state.pop("selected_prompt", None)

prompt = st.chat_input("Ask me to generate or explain code...")

if selected_prompt:
    prompt = selected_prompt

if prompt:

    # Save user message
    messages.append({
        "role": "user",
        "content": prompt
    })

    # Set conversation title
    if active_chat["title"] == "New Chat":
        active_chat["title"] = prompt[:35]

    save_chats()

    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner("🤖 Gemini is thinking..."):

            response = get_ai_response(messages)

            if "429" in response or "RESOURCE_EXHAUSTED" in response:
                st.warning(
                    "⚠️ Gemini daily free-tier limit reached. "
                    "Please try again after your quota resets."
                )

            elif response.startswith("Error:") or response.startswith("⚠️"):
                 st.error(response)

            else:
                display_response(response, len(messages))
            

    # Save assistant response
    messages.append({
        "role": "assistant",
        "content": response
    })

    save_chats()

    st.rerun()
