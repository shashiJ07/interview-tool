import streamlit as st

def render_header():
    """Renders the top branding and header section for interview-tool."""
    st.markdown(
        """
        <div style="text-align: center; padding: 10px 0 20px 0;">
            <div style="display: inline-flex; align-items: center; justify-content: center; 
                        background: rgba(6, 182, 212, 0.08); border: 1px solid rgba(6, 182, 212, 0.2); 
                        border-radius: 30px; padding: 6px 16px; margin-bottom: 15px;
                        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);">
                <span style="font-size: 1rem; margin-right: 8px;">🚀</span>
                <span style="font-size: 0.75rem; font-weight: 800; color: #06b6d4; text-transform: uppercase; letter-spacing: 0.1em; font-family: 'Space Grotesk', sans-serif;">
                    AI Assessment Engine v2.0
                </span>
            </div>
            <h1 style="margin: 0; padding: 0; font-size: 3.2rem; line-height: 1.1; font-weight: 800; font-family: 'Space Grotesk', sans-serif;">
                <span class="gradient-text">interview-tool</span>
            </h1>
            <p style="color: #94a3b8; font-size: 1rem; margin-top: 10px; font-weight: 400; max-width: 520px; margin-left: auto; margin-right: auto; line-height: 1.5;">
                An intelligent mock interview environment designed to evaluate technical reasoning, behavioral answers, and job matching scores.
            </p>
            <div style="height: 1px; background: linear-gradient(90deg, transparent, rgba(6, 182, 212, 0.25), transparent); margin-top: 25px; margin-bottom: 5px;"></div>
        </div>
        """,
        unsafe_allow_html=True
    )
