import streamlit as st
from PIL import Image

from utils.ai_clients import get_gemini_client, get_huggingface_client
from utils.chat import generate_response
from utils.styles import load_custom_css


st.set_page_config(
    page_title="Gem AI Workspace",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(load_custom_css(), unsafe_allow_html=True)

st.markdown(
    """
    <div class="brand-container">
        <div class="brand-title">✨ Gem AI</div>
        <div class="brand-subtitle">
            Multimodal AI Workspace with Automatic Fallback
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

try:
    gemini_client = get_gemini_client()
    hf_client = get_huggingface_client()
except Exception as e:
    st.error(f"AI backend setup failed: {e}")
    st.stop()

if "messages" not in st.session_state:
    st.session_state.messages = []

st.sidebar.markdown("### ⚙️ Workspace Settings")
coding_mode = st.sidebar.toggle("Advanced Engineering Prompts", value=True)

if st.sidebar.button("Clear Chat Memory 🗑️", use_container_width=True):
    st.session_state.messages = []
    st.rerun()

if not st.session_state.messages:
    st.markdown(
        """
        <div style='text-align:center; margin-top:8vh; margin-bottom:3rem;'>
            <h2 style='color:#065f46; font-weight:700; font-size:2.2rem;'>
                How can I assist your workflow today?
            </h2>
            <p style='color:#475569; font-size:1.05rem;'>
                Ask coding questions, upload images, or analyze architecture diagrams.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if message.get("image"):
            st.image(message["image"], width=450)

uploaded_file = st.file_uploader(
    "📎 Attach Image / Code Schema Asset",
    type=["jpg", "jpeg", "png", "webp"],
)

if uploaded_file:
    st.toast("Image attached successfully. Now enter your prompt below.", icon="📎")

if prompt := st.chat_input("Message Gem AI Terminal..."):
    image_context = None

    if uploaded_file:
        image_context = Image.open(uploaded_file)

    with st.chat_message("user"):
        st.markdown(prompt)

        if image_context:
            st.image(image_context, width=450)

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt,
            "image": image_context,
        }
    )

    with st.chat_message("assistant"):
        with st.spinner("Generating response..."):
            assistant_response = generate_response(
                prompt=prompt,
                image=image_context,
                coding_mode=coding_mode,
                gemini_client=gemini_client,
                hf_client=hf_client,
            )

            st.markdown(assistant_response)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": assistant_response,
        }
    )