import streamlit as st
from components.style import inject_custom_css
from components.header import render_header
from components.setup import render_setup
from components.interview import render_interview
from components.feedback import render_feedback

# App configuration
st.set_page_config(page_title="interview-tool", page_icon="💬", layout="centered") 

# Inject global premium styles
inject_custom_css()

# Render custom styled header
render_header()

# Initialize session state variables to track setup and progress
if "setup_complete" not in st.session_state:
    st.session_state.setup_complete = False
if "user_message_count" not in st.session_state:
    st.session_state.user_message_count = 0
if "feedback_shown" not in st.session_state:
    st.session_state.feedback_shown = False
if "chat_complete" not in st.session_state:
    st.session_state.chat_complete = False
if "messages" not in st.session_state:
    st.session_state.messages = []

# Orchestrate application flow based on active state
if not st.session_state.setup_complete:
    render_setup()
elif not st.session_state.chat_complete:
    render_interview()
else:
    render_feedback()