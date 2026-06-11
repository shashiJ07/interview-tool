import streamlit as st
import re
from streamlit_js_eval import streamlit_js_eval
from components.api import generate_feedback

def show_feedback():
    st.session_state.feedback_shown = True

def extract_score_and_feedback(text):
    """Parses out the score (1-10) and leaves the feedback description clean."""
    score = None
    feedback_text = text
    
    # Matches 'Overal Score: X', 'Overall Score: X', etc.
    match = re.search(r'(?:Overal|Overall)\s*Score\s*:\s*(\d+(?:\.\d+)?)', text, re.IGNORECASE)
    if match:
        try:
            score = float(match.group(1))
            feedback_text = re.sub(r'^(?:Overal|Overall)\s*Score\s*:\s*\d+(?:\.\d+)?\s*\n*', '', text, flags=re.IGNORECASE).strip()
        except ValueError:
            pass
            
    # Clean up markdown header for Feedback if model outputs it
    feedback_text = re.sub(r'^Feedback\s*:\s*', '', feedback_text, flags=re.IGNORECASE).strip()
    return score, feedback_text

def render_feedback():
    # Initial stage: Get Feedback prompt button
    if st.session_state.chat_complete and not st.session_state.feedback_shown:
        st.markdown('<div class="glass-card" style="text-align: center;">', unsafe_allow_html=True)
        st.markdown('<h3 style="margin-top:0; color:#ffffff; font-size:1.5rem; font-family:\'Space Grotesk\',sans-serif;">Session Completed 🎓</h3>', unsafe_allow_html=True)
        st.markdown('<p style="font-size:0.95rem; color:#94a3b8; line-height:1.6; margin-bottom: 25px;">You have successfully finished all mock questions. The evaluation engine is ready to compile your scoring and detailed performance report.</p>', unsafe_allow_html=True)
        if st.button("Generate Performance Report", on_click=show_feedback):
            st.write("Compiling...")
        st.markdown('</div>', unsafe_allow_html=True)

    # Show feedback screen once triggered
    if st.session_state.feedback_shown:
        
        # Prepare the conversation history text (skipping system message)
        conversation_history = "\n".join([
            f"{msg['role']}: {msg['content']}" 
            for msg in st.session_state.messages 
            if msg['role'] != 'system'
        ])
        
        if "feedback_content" not in st.session_state:
            with st.spinner("Analyzing responses and preparing scorecard..."):
                try:
                    st.session_state.feedback_content = generate_feedback(conversation_history)
                except Exception as e:
                    st.session_state.feedback_content = f"Error generating feedback: {e}"

        # Parse and present the data
        score, clean_feedback = extract_score_and_feedback(st.session_state.feedback_content)

        # Renders the visual score panel
        if score is not None:
            st.markdown('<div class="glow-card">', unsafe_allow_html=True)
            
            # Select class and progress color based on performance
            badge_class = "score-badge"
            rating_label = "Needs Improvement"
            label_color = "#f43f5e"
            
            if score >= 8.0:
                badge_class = "score-badge-high"
                rating_label = "Excellent Match"
                label_color = "#10b981"
            elif score >= 5.0:
                badge_class = "score-badge-mid"
                rating_label = "Strong Competitor"
                label_color = "#f59e0b"
                
            st.markdown(
                f"""
                <div style="text-align: center;">
                    <span style="font-size: 0.85rem; text-transform: uppercase; color: #94a3b8; font-weight: 700; display: block; letter-spacing: 0.1em; font-family: 'Space Grotesk', sans-serif;">
                        OVERALL MATCH RATING
                    </span>
                    <div class="{badge_class}" style="margin: 10px 0 5px 0;">{score:.1f} / 10.0</div>
                    <span style="color: {label_color}; font-size: 1.1rem; font-weight: 800; text-transform: uppercase; letter-spacing: 0.05em; font-family: 'Space Grotesk', sans-serif; display: block; margin-bottom: 20px;">
                        {rating_label}
                    </span>
                </div>
                """,
                unsafe_allow_html=True
            )
            st.progress(score / 10.0)
            st.markdown('</div>', unsafe_allow_html=True)
        
        # Renders feedback details
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<h3 style="margin-top:0; color:#ffffff; font-family:\'Space Grotesk\',sans-serif; font-size:1.4rem;">Performance Scorecard</h3>', unsafe_allow_html=True)
        st.markdown('<div style="height: 1px; background: rgba(255,255,255,0.08); margin-bottom: 20px;"></div>', unsafe_allow_html=True)
        st.write(clean_feedback)
        st.markdown('</div>', unsafe_allow_html=True)

        # Button to restart
        st.write("")
        if st.button("Start New Assessment", type="primary"):
            streamlit_js_eval(js_expressions="parent.window.location.reload()")
