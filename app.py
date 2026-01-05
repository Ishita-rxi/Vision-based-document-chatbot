import streamlit as st
import requests
import os
import base64
from dotenv import load_dotenv

load_dotenv()
ENV_API_KEY = os.getenv("KEY")

st.sidebar.header("🔑 API Configuration")

user_api_key = st.sidebar.text_input(
    "Enter your OpenRouter API Key",
    type="password",
    help="Your API key is used only for this session"
)

API_KEY = user_api_key if user_api_key else ENV_API_KEY

if not API_KEY:
    st.sidebar.warning("Please enter your API key to continue.")
    st.stop()
else:
    st.sidebar.success("API key loaded successfully ✅")
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL_NAME = "openai/gpt-4o-mini"

def encode_image(file):
    return base64.b64encode(file.read()).decode("utf-8")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "document_image" not in st.session_state:
    st.session_state.document_image = None

if "document_mime" not in st.session_state:
    st.session_state.document_mime = None

st.title("📄 Vision-Based Document Chatbot")

if st.button("🔄 Reset Chat"):
    st.session_state.chat_history = []
    st.session_state.document_image = None
    st.session_state.document_mime = None
    st.experimental_rerun()

uploaded_image = st.file_uploader(
    "Upload a document image (PNG / JPG)",
    type=["png", "jpg", "jpeg"]
)

if uploaded_image and st.session_state.document_image is None:
    st.session_state.document_image = encode_image(uploaded_image)
    st.session_state.document_mime = uploaded_image.type
    st.image(uploaded_image, caption="Uploaded Document", use_column_width=True)

for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

user_input = st.chat_input("Ask something about the document...")

if user_input:
    if st.session_state.document_image is None:
        st.warning("⚠️ Please upload a document image first.")
        st.stop()

    with st.chat_message("user"):
        st.write(user_input)

    messages = []

    messages.append({
        "role": "system",
        "content": [{
            "type": "text",
            "text": (
                "You are a document analysis assistant. "
                "Use the uploaded document image and the entire chat history "
                "to answer accurately and consistently."
            )
        }]
    })

    for msg in st.session_state.chat_history:
        messages.append({
            "role": msg["role"],
            "content": [{
                "type": "text",
                "text": msg["content"]
            }]
        })

    messages.append({
        "role": "user",
        "content": [
            {"type": "text", "text": user_input},
            {
                "type": "image_url",
                "image_url": {
                    "url": f"data:{st.session_state.document_mime};base64,{st.session_state.document_image}"
                }
            }
        ]
    })

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "http://localhost:8501",
        "X-Title": "Vision Document Chatbot"
    }

    payload = {
        "model": MODEL_NAME,
        "messages": messages,
        "max_tokens": 700
    }

    with st.spinner("Thinking..."):
        response = requests.post(
            OPENROUTER_URL,
            headers=headers,
            json=payload
        )

    if response.status_code != 200:
        st.error(f"❌ API Error {response.status_code}: {response.text}")
        st.stop()

    try:
        result = response.json()
        bot_reply = result["choices"][0]["message"]["content"]
    except Exception as e:
        st.error(f"❌ Failed to parse response: {e}")
        st.stop()
        
    st.session_state.chat_history.append(
        {"role": "user", "content": user_input}
    )
    st.session_state.chat_history.append(
        {"role": "assistant", "content": bot_reply}
    )

    with st.chat_message("assistant"):
        st.write(bot_reply)
