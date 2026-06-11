import streamlit as st

def inject_custom_css():
    """Injects a premium Teal-Cyan-Emerald themed stylesheet for interview-tool."""
    css = """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');
    
    /* 1. Global Page Styles & Background */
    html, body, [class*="css"], .stMarkdown {
        font-family: 'Plus Jakarta Sans', -apple-system, sans-serif;
    }
    
    .stApp {
        background-color: #080b13;
        background-image: 
            radial-gradient(at 0% 0%, rgba(6, 182, 212, 0.1) 0, transparent 50%),
            radial-gradient(at 100% 100%, rgba(16, 185, 129, 0.08) 0, transparent 50%);
        background-attachment: fixed;
        color: #e2e8f0;
    }
    
    /* Hide Default Streamlit Header */
    [data-testid="stHeader"] {
        background: transparent;
    }
    
    /* 2. Title Typography & Accent Text */
    h1, h2, h3 {
        font-family: 'Space Grotesk', sans-serif !important;
        letter-spacing: -0.03em !important;
    }
    
    .gradient-text {
        background: linear-gradient(135deg, #00f2fe 0%, #4facfe 50%, #10b981 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
    }
    
    /* 3. Cards & Modules */
    .glass-card {
        background: rgba(11, 16, 30, 0.75);
        border: 1px solid rgba(6, 182, 212, 0.15);
        border-radius: 16px;
        padding: 26px;
        margin-bottom: 22px;
        box-shadow: 0 10px 30px 0 rgba(0, 0, 0, 0.35);
        transition: border-color 0.3s ease, box-shadow 0.3s ease;
    }
    .glass-card:hover {
        border-color: rgba(6, 182, 212, 0.35);
        box-shadow: 0 12px 36px 0 rgba(6, 182, 212, 0.15);
    }
    
    .glow-card {
        background: rgba(11, 16, 30, 0.85);
        border: 1px solid rgba(16, 185, 129, 0.3);
        border-radius: 16px;
        padding: 26px;
        margin-bottom: 22px;
        box-shadow: 0 0 18px 0 rgba(16, 185, 129, 0.12);
    }
    
    .preview-card {
        background: linear-gradient(135deg, rgba(6, 182, 212, 0.08) 0%, rgba(16, 185, 129, 0.08) 100%);
        border: 1px solid rgba(6, 182, 212, 0.25);
        border-radius: 14px;
        padding: 18px;
        margin-top: 10px;
        margin-bottom: 22px;
        text-align: center;
        box-shadow: inset 0 0 10px rgba(6, 182, 212, 0.05);
    }
    
    /* 4. Inputs Labels */
    .stTextInput label, .stTextArea label, .stSelectbox label, .stRadio label {
        font-family: 'Space Grotesk', sans-serif !important;
        font-size: 0.95rem !important;
        font-weight: 600 !important;
        color: #06b6d4 !important;
        letter-spacing: 0.02em;
        margin-bottom: 6px !important;
    }
    
    /* 5. Inputs Fields customization */
    div.stTextInput > div > div > input, 
    div.stTextArea > div > div > textarea {
        background-color: #060911 !important;
        border: 1px solid rgba(6, 182, 212, 0.2) !important;
        border-radius: 8px !important;
        color: #f1f5f9 !important;
        padding: 10px 14px !important;
        font-size: 0.95rem !important;
        transition: all 0.2s ease !important;
    }
    div.stTextInput > div > div > input:focus, 
    div.stTextArea > div > div > textarea:focus {
        border-color: #10b981 !important;
        box-shadow: 0 0 8px rgba(16, 185, 129, 0.25) !important;
    }
    
    div[data-baseweb="select"] > div {
        background-color: #060911 !important;
        border: 1px solid rgba(6, 182, 212, 0.2) !important;
        border-radius: 8px !important;
        font-size: 0.95rem !important;
    }
    div[data-baseweb="select"] > div:focus-within {
        border-color: #10b981 !important;
        box-shadow: 0 0 8px rgba(16, 185, 129, 0.25) !important;
    }
    
    /* 6. Button Accents */
    div.stButton > button {
        background: linear-gradient(135deg, #06b6d4 0%, #0891b2 50%, #10b981 100%);
        color: #ffffff !important;
        border: none !important;
        padding: 12px 26px !important;
        font-family: 'Space Grotesk', sans-serif !important;
        font-weight: 700 !important;
        font-size: 0.95rem !important;
        letter-spacing: 0.04em !important;
        border-radius: 10px !important;
        box-shadow: 0 6px 16px 0 rgba(6, 182, 212, 0.25) !important;
        transition: all 0.25s cubic-bezier(0.16, 1, 0.3, 1) !important;
        width: 100%;
        text-transform: uppercase;
    }
    div.stButton > button:hover {
        transform: translateY(-1px);
        box-shadow: 0 10px 22px 0 rgba(16, 185, 129, 0.35) !important;
        background: linear-gradient(135deg, #0891b2 0%, #06b6d4 50%, #059669 100%) !important;
    }
    div.stButton > button:active {
        transform: translateY(0);
    }
    
    div.stButton > button[kind="secondary"] {
        background: rgba(15, 23, 42, 0.7) !important;
        border: 1px solid rgba(6, 182, 212, 0.2) !important;
        color: #94a3b8 !important;
        box-shadow: none !important;
    }
    div.stButton > button[kind="secondary"]:hover {
        background: rgba(30, 41, 59, 0.85) !important;
        border-color: rgba(6, 182, 212, 0.4) !important;
        color: #f1f5f9 !important;
    }
    
    /* 7. Chat Bubbles & Text Visibility Fixes */
    [data-testid="chatAvatarIcon-user"] {
        background-color: #06b6d4 !important;
        box-shadow: 0 0 8px rgba(6, 182, 212, 0.4);
    }
    [data-testid="chatAvatarIcon-assistant"] {
        background-color: #10b981 !important;
        box-shadow: 0 0 8px rgba(16, 185, 129, 0.4);
    }
    
    /* Style chat message container as a glass card */
    [data-testid="stChatMessage"] {
        background-color: rgba(11, 16, 30, 0.65) !important;
        border: 1px solid rgba(6, 182, 212, 0.15) !important;
        border-radius: 12px !important;
        padding: 18px !important;
        margin-bottom: 16px !important;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.25) !important;
    }
    [data-testid="stChatMessage"]:hover {
        border-color: rgba(6, 182, 212, 0.3) !important;
    }
    
    /* Strictly force markdown text inside chat messages to be white and readable */
    [data-testid="stChatMessage"] .stMarkdown p,
    [data-testid="stChatMessage"] .stMarkdown li,
    [data-testid="stChatMessage"] .stMarkdown span,
    [data-testid="stChatMessage"] .stMarkdown div,
    [data-testid="stChatMessage"] .stMarkdown ol,
    [data-testid="stChatMessage"] .stMarkdown ul {
        color: #f1f5f9 !important;
        font-size: 0.98rem !important;
        line-height: 1.6 !important;
    }
    
    /* 8. Chat Input & Bottom Bar Skinning (Fixes the white background bar) */
    [data-testid="stBottomBlockContainer"],
    div[data-testid="stBottom"] {
        background-color: #080b13 !important;
        border-top: 1px solid rgba(6, 182, 212, 0.12) !important;
        padding-top: 15px !important;
    }
    
    [data-testid="stChatInput"] {
        background-color: transparent !important;
        border: none !important;
    }
    
    [data-testid="stChatInput"] textarea {
        background-color: #060911 !important;
        border: 1px solid rgba(6, 182, 212, 0.25) !important;
        color: #f1f5f9 !important;
        border-radius: 10px !important;
        box-shadow: 0 2px 10px rgba(0, 0, 0, 0.2) !important;
    }
    
    [data-testid="stChatInput"] textarea:focus {
        border-color: #10b981 !important;
        box-shadow: 0 0 10px rgba(16, 185, 129, 0.3) !important;
    }
    
    /* 9. Progress Bars */
    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #06b6d4 0%, #10b981 100%) !important;
        border-radius: 10px;
        box-shadow: 0 0 6px rgba(6, 182, 212, 0.2);
    }
    
    /* 10. Overall Scores */
    .score-badge {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 3.5rem;
        font-weight: 800;
        text-align: center;
        background: linear-gradient(135deg, #f43f5e 0%, #e11d48 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 15px 0;
        filter: drop-shadow(0 0 10px rgba(225, 29, 72, 0.15));
    }
    .score-badge-high {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 3.5rem;
        font-weight: 800;
        text-align: center;
        background: linear-gradient(135deg, #10b981 0%, #059669 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 15px 0;
        filter: drop-shadow(0 0 10px rgba(5, 150, 105, 0.15));
    }
    .score-badge-mid {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 3.5rem;
        font-weight: 800;
        text-align: center;
        background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 15px 0;
        filter: drop-shadow(0 0 10px rgba(217, 119, 6, 0.15));
    }
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)
