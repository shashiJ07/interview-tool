import streamlit as st

def complete_setup():
    st.session_state.setup_complete = True

def render_setup():
    # Initialize wizard step
    if "setup_step" not in st.session_state:
        st.session_state.setup_step = 1

    # Wizard progress timeline (Teal-Emerald theme)
    step1_bg = "linear-gradient(135deg, #06b6d4, #10b981)" if st.session_state.setup_step == 1 else "rgba(6, 182, 212, 0.1)"
    step1_border = "#06b6d4" if st.session_state.setup_step == 1 else "rgba(6, 182, 212, 0.3)"
    step1_text = "#ffffff" if st.session_state.setup_step == 1 else "#94a3b8"
    step1_shadow = "0 0 12px rgba(6, 182, 212, 0.3)" if st.session_state.setup_step == 1 else "none"

    step2_bg = "linear-gradient(135deg, #06b6d4, #10b981)" if st.session_state.setup_step == 2 else "rgba(6, 182, 212, 0.1)"
    step2_border = "#10b981" if st.session_state.setup_step == 2 else "rgba(6, 182, 212, 0.3)"
    step2_text = "#ffffff" if st.session_state.setup_step == 2 else "#94a3b8"
    step2_shadow = "0 0 12px rgba(16, 185, 129, 0.3)" if st.session_state.setup_step == 2 else "none"

    timeline_bar = "linear-gradient(90deg, #06b6d4, #10b981)" if st.session_state.setup_step == 2 else "rgba(255, 255, 255, 0.08)"

    st.markdown(
        f"""
        <div style="display: flex; justify-content: center; align-items: center; margin-bottom: 35px; gap: 15px;">
            <div style="display: flex; align-items: center; gap: 10px;">
                <div style="width: 32px; height: 32px; border-radius: 50%; display: flex; align-items: center; justify-content: center; 
                            font-size: 0.9rem; font-weight: 800; background: {step1_bg}; border: 1px solid {step1_border}; 
                            color: white; box-shadow: {step1_shadow}; font-family: 'Space Grotesk', sans-serif;">
                    1
                </div>
                <span style="font-size: 0.95rem; font-weight: 700; color: {step1_text}; font-family: 'Space Grotesk', sans-serif;">
                    Personal Profile
                </span>
            </div>
            <div style="width: 60px; height: 2px; background: {timeline_bar}; border-radius: 2px;"></div>
            <div style="display: flex; align-items: center; gap: 10px;">
                <div style="width: 32px; height: 32px; border-radius: 50%; display: flex; align-items: center; justify-content: center; 
                            font-size: 0.9rem; font-weight: 800; background: {step2_bg}; border: 1px solid {step2_border}; 
                            color: white; box-shadow: {step2_shadow}; font-family: 'Space Grotesk', sans-serif;">
                    2
                </div>
                <span style="font-size: 0.95rem; font-weight: 700; color: {step2_text}; font-family: 'Space Grotesk', sans-serif;">
                    Target Role
                </span>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.session_state.setup_step == 1:
        if "profile_source" not in st.session_state:
            st.session_state.profile_source = "Upload Resume (PDF / TXT)"

        st.radio(
            "How would you like to provide your profile?",
            options=["Upload Resume (PDF / TXT)", "Fill Form Manually"],
            key="profile_source",
            horizontal=True
        )

        if st.session_state.profile_source == "Upload Resume (PDF / TXT)":
            st.session_state["name"] = st.text_input(
                label="Full Name", 
                value=st.session_state.get("name", ""), 
                placeholder="e.g. Sarah Jenkins"
            )
            
            uploaded_file = st.file_uploader(
                "Upload your Resume (PDF or TXT)", 
                type=["pdf", "txt"]
            )
            
            if uploaded_file is not None:
                cache_key = f"{uploaded_file.name}_{uploaded_file.size}"
                if st.session_state.get("parsed_resume_key") != cache_key:
                    with st.spinner("Analyzing and parsing resume..."):
                        try:
                            if uploaded_file.name.endswith(".pdf"):
                                from pypdf import PdfReader
                                reader = PdfReader(uploaded_file)
                                text = ""
                                for page in reader.pages:
                                    t = page.extract_text()
                                    if t:
                                        text += t + "\n"
                                parsed_text = text.strip()
                            else:
                                parsed_text = str(uploaded_file.read(), "utf-8").strip()
                            
                            st.session_state.resume_text = parsed_text
                            st.session_state.parsed_resume_key = cache_key
                            st.success(f"Successfully loaded resume: {uploaded_file.name}")
                        except Exception as e:
                            st.error(f"Error parsing resume: {e}")
            else:
                # Clear parsed data if no file is present
                st.session_state.resume_text = None
                st.session_state.parsed_resume_key = None
        else:
            # Clear parsed keys when manually entering details
            st.session_state.resume_text = None
            st.session_state.parsed_resume_key = None
            
            st.session_state["name"] = st.text_input(
                label="Full Name", 
                value=st.session_state.get("name", ""), 
                placeholder="e.g. Sarah Jenkins"
            )

            st.session_state["experience"] = st.text_area(
                label="Professional Experience Summary", 
                value=st.session_state.get("experience", ""), 
                placeholder="Briefly state your history, past projects, or relevant coding work..."
            )

            st.session_state["skills"] = st.text_area(
                label="Technical & Core Skills", 
                value=st.session_state.get("skills", ""), 
                placeholder="e.g. Python, React, PyTorch, Docker, Communication..."
            )

        st.markdown('</div>', unsafe_allow_html=True)

        # Step 1 Button
        if st.button("Continue to Target Role"):
            if not st.session_state["name"].strip():
                st.warning("Please enter your name to proceed.")
            elif st.session_state.profile_source == "Upload Resume (PDF / TXT)" and not st.session_state.get("resume_text"):
                st.warning("Please upload a resume to proceed.")
            else:
                st.session_state.setup_step = 2
                st.rerun()

    elif st.session_state.setup_step == 2:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<h3 style="margin-top:0; color:#ffffff; font-size: 1.4rem;">Target Job Details</h3>', unsafe_allow_html=True)
        st.markdown('<p style="font-size:0.85rem; color:#94a3b8; margin-bottom: 20px;">Configure the role specifications. The AI executive will structure questions based on these targets.</p>', unsafe_allow_html=True)

        if "level" not in st.session_state:
            st.session_state["level"] = "Junior"
        if "position" not in st.session_state:
            st.session_state["position"] = "Data Scientist"
        if "company" not in st.session_state:
            st.session_state["company"] = "Amazon"

        levels = ["Junior", "Mid-level", "Senior"]
        try:
            level_index = levels.index(st.session_state["level"])
        except ValueError:
            level_index = 0

        col1, col2 = st.columns(2)
        with col1:
            st.session_state["level"] = st.radio(
                "Experience Seniority",
                options=levels,
                index=level_index
            )

        positions = ("Data Scientist", "Data Engineer", "ML Engineer", "BI Analyst", "Financial Analyst")
        try:
            pos_index = positions.index(st.session_state["position"])
        except ValueError:
            pos_index = 0

        with col2:
            st.session_state["position"] = st.selectbox(
                "Target Position",
                positions,
                index=pos_index
            )

        companies = ("Google", "TCS", "Infosys", "Amazon", "Bebo")
        try:
            comp_index = companies.index(st.session_state["company"])
        except ValueError:
            comp_index = 0

        st.session_state["company"] = st.selectbox(
            "Target Company",
            companies,
            index=comp_index
        )
        st.markdown('</div>', unsafe_allow_html=True)

        # Dynamic target visual card preview
        st.markdown(
            f"""
            <div class="preview-card">
                <div style="font-size: 0.8rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.08em; color: #06b6d4;">
                    TARGET PROFILE SUMMARY
                </div>
                <div style="font-size: 1.6rem; font-weight: 800; color: #ffffff; margin-top: 5px; font-family: 'Space Grotesk', sans-serif;">
                    {st.session_state["level"]} {st.session_state["position"]}
                </div>
                <div style="font-size: 1.1rem; color: #cbd5e1; margin-top: 2px; font-weight: 500;">
                    at <span style="color: #10b981; font-weight: 700;">{st.session_state["company"]}</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        # Step 2 Buttons
        btn_col1, btn_col2 = st.columns([1, 2])
        with btn_col1:
            if st.button("Back", type="secondary"):
                st.session_state.setup_step = 1
                st.rerun()
        with btn_col2:
            if st.button("Start Mock Interview", on_click=complete_setup):
                st.write("Initializing...")
