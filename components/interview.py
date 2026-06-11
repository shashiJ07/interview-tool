import streamlit as st
from components.api import get_interview_stream

def render_interview():
    # Initialize dynamic audio widget key index to reset audio_input after submission
    if "audio_key_index" not in st.session_state:
        st.session_state.audio_key_index = 0

    # Active role header banner (Teal Theme)
    st.markdown(
        f"""
        <div style="background: rgba(6, 182, 212, 0.06); border: 1px solid rgba(6, 182, 212, 0.2); 
                    border-radius: 16px; padding: 16px 22px; margin-bottom: 25px; display: flex; 
                    justify-content: space-between; align-items: center;
                    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);">
            <div>
                <span style="font-size: 0.8rem; text-transform: uppercase; color: #06b6d4; font-weight: 700; display: block; letter-spacing: 0.05em;">
                    Active Assessment Session
                </span>
                <span style="font-size: 1.25rem; font-weight: 800; color: #ffffff; font-family: 'Space Grotesk', sans-serif;">
                    {st.session_state["level"]} {st.session_state["position"]} <span style="font-size: 0.95rem; font-weight: 500; color: #94a3b8;">at</span> <span style="color: #10b981;">{st.session_state["company"]}</span>
                </span>
            </div>
            <div style="display: flex; align-items: center; gap: 8px;">
                <span style="display: inline-block; width: 8px; height: 8px; border-radius: 50%; background: #10b981;
                             box-shadow: 0 0 10px #10b981; animation: pulse 2s infinite;"></span>
                <span style="color: #10b981; font-size: 0.85rem; font-weight: 800; text-transform: uppercase; letter-spacing: 0.05em; font-family: 'Space Grotesk', sans-serif;">
                    Active
                </span>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Initial system message setup
    if "openai_model" not in st.session_state: 
        st.session_state["openai_model"] = "openai/gpt-oss-20b"

    if not st.session_state.messages:
        # Tailor the system instruction based on whether a resume has been uploaded
        if st.session_state.get("resume_text"):
            system_content = (
                f"You are an HR executive interviewing an interviewee called {st.session_state['name']} "
                f"for the position {st.session_state['level']} {st.session_state['position']} "
                f"at the company {st.session_state['company']}.\n\n"
                f"Here is the candidate's resume content:\n"
                f"\"\"\"\n{st.session_state['resume_text']}\n\"\"\"\n\n"
                f"You must structure your interview questions around this resume, focusing on their "
                f"past projects, technical skills, and experience relevant to the position."
            )
        else:
            system_content = (
                f"You are an HR executive that interviews an interviewee called {st.session_state['name']} "
                f"with experience {st.session_state['experience']} and skills {st.session_state['skills']}. "
                f"You should interview him for the position {st.session_state['level']} {st.session_state['position']} "
                f"at the company {st.session_state['company']}"
            )
            
        st.session_state.messages = [
            {
                "role": "system", 
                "content": system_content
            },
            {
                "role": "assistant",
                "content": f"Hello {st.session_state['name']}! Thank you for taking the time to speak with us today. To start the interview, could you please tell me a bit about yourself, your background, and your key experiences?"
            }
        ]

    # Show question progress tracker
    current_q = min(st.session_state.user_message_count + 1, 5)
    progress_val = float(st.session_state.user_message_count) / 5.0
    
    st.markdown(
        f"""
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;">
            <span style="font-size: 0.85rem; color: #94a3b8; font-weight: 600; font-family: 'Space Grotesk', sans-serif;">Progress Tracker</span>
            <span style="font-weight: 700; font-size: 0.85rem; color: #06b6d4; font-family: 'Space Grotesk', sans-serif;">Question {current_q} of 5</span>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.progress(progress_val)
    st.write("") # Spacer

    # Display chat logs
    for message in st.session_state.messages:
        if message["role"] != "system":
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

    # Handle inputs if the interview is still ongoing
    if st.session_state.user_message_count < 5:
        # 1. Voice Input Channel
        st.markdown(
            """
            <div style="margin: 20px 0 10px 0; border-top: 1px dashed rgba(6, 182, 212, 0.15); padding-top: 15px;">
                <span style="font-size: 0.9rem; font-weight: 700; color: #06b6d4; font-family: 'Space Grotesk', sans-serif;">🎤 Voice Answer Channel</span>
            </div>
            """, 
            unsafe_allow_html=True
        )
        
        audio_value = st.audio_input(
            "Record your answer below:",
            key=f"audio_recorder_{st.session_state.audio_key_index}"
        )
        
        if audio_value is not None:
            audio_bytes = audio_value.read()
            audio_value.seek(0)
            audio_hash = hash(audio_bytes)
            
            if st.session_state.get("last_audio_hash") != audio_hash:
                if st.button("Transcribe & Submit Voice Answer", key="submit_voice_btn"):
                    from components.api import transcribe_audio
                    with st.spinner("Transcribing your answer..."):
                        try:
                            text = transcribe_audio(audio_value)
                            if text.strip():
                                st.session_state.last_audio_hash = audio_hash
                                st.session_state.audio_key_index += 1 # Reset the voice recorder key
                                st.session_state.messages.append({"role": "user", "content": text})
                                
                                if st.session_state.user_message_count < 4:
                                    with st.spinner("Analyzing and preparing next question..."):
                                        stream = get_interview_stream(
                                            messages=st.session_state.messages,
                                            model=st.session_state["openai_model"]
                                        )
                                        response = "".join([
                                            chunk.choices[0].delta.content 
                                            for chunk in stream 
                                            if chunk.choices[0].delta.content
                                        ])
                                        st.session_state.messages.append({"role": "assistant", "content": response})
                                
                                st.session_state.user_message_count += 1
                                st.rerun()
                            else:
                                st.warning("We couldn't hear any words. Please try recording again.")
                        except Exception as e:
                            st.error(f"Voice transcription failed: {e}")
                            
        # 2. Text Input Channel
        if prompt := st.chat_input("Or type your answer and hit Enter...", max_chars=1000):
            st.session_state.messages.append({"role": "user", "content": prompt}) 

            with st.chat_message("user"):
                st.markdown(prompt)   
            
            if st.session_state.user_message_count < 4:
                with st.chat_message("assistant"):
                    stream = get_interview_stream(
                        messages=st.session_state.messages,
                        model=st.session_state["openai_model"]
                    )
                    response = st.write_stream(stream)
                st.session_state.messages.append({"role": "assistant", "content": response})
            
            st.session_state.user_message_count += 1
            st.rerun()

    if st.session_state.user_message_count >= 5:
        st.session_state.chat_complete = True
        st.rerun()
