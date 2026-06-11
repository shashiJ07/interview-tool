# interview-tool 🚀

**interview-tool** is a premium, AI-driven assessment platform designed to simulate mock job interviews. Built with Streamlit, it evaluates candidate profiles, dynamically adapts interview questions based on uploaded resumes, accepts both text and spoken responses, and delivers a visual, high-contrast feedback scorecard.

---

## Key Features

*   **Obsidian-Indigo & Teal Theme**: A high-fidelity, premium dark-mode interface with glassmorphic cards, custom typography, and glowing focus states.
*   **Dual-Profile Input Wizard**: 
    *   *Resume Uploader*: Upload a resume (PDF/TXT) which is parsed on-the-fly via `pypdf` to contextualize and focus interview questions.
    *   *Manual Profiler*: Fallback form to manually input your experience and core skill metrics.
*   **Voice Answer Channel (Speech-to-Text)**: Answer questions directly through speaking. Spoken input is transcribed in real-time using Groq's high-speed `whisper-large-v3-turbo` model.
*   **Initial Greeting Auto-Trigger**: Automatically starts the interview with a standard HR icebreaker ("Tell me about yourself") to establish a natural dialogue.
*   **Performance Scorecard Dashboard**: At the end of the session, get a visual matching rating (e.g., *Excellent Match*, *Strong Competitor*) alongside detailed evaluation notes.

---

## Directory Structure

```
├── app.py                     # Main router & page orchestrator
├── components/
│   ├── api.py                 # Groq client instance, LLM streaming, & Whisper transcription
│   ├── style.py               # Obsidian-Teal styling rules & CSS overrides
│   ├── header.py              # Branding title & banner chip component
│   ├── setup.py               # Connected-dot setup wizard, file parser, & profile loader
│   ├── interview.py           # Chat log renderer & voice/text answer submission
│   └── feedback.py            # Score matching parser & scorecard panel
├── .streamlit/
│   ├── config.toml            # Forces Streamlit default theme config to dark mode
│   └── secrets.toml           # Groq API keys and configurations (Not versioned)
└── .gitignore                 # Excludes cache files and secrets
```

---

## Installation & Setup

### 1. Prerequisites
Ensure you have Python 3.10+ installed.

### 2. Clone the Repository & Install Dependencies
Clone the repository, initialize your environment, and install the required modules:
```bash
pip install streamlit openai pypdf streamlit-js_eval
```

### 3. Configure API Credentials
Create a `.streamlit/secrets.toml` file inside the root folder to connect to the Groq API:
```toml
GROQ_API_KEY = "your-groq-api-key-here"
GROQ_BASE_URL = "https://api.groq.com/openai/v1"
```

*Note: The `.streamlit/secrets.toml` file is ignored by `.gitignore` to prevent committing your API key to public repositories.*

### 4. Run the Application
Start the Streamlit application:
```bash
streamlit run app.py
```

---

## API Models in Use
*   **Interview & Assessment Engine**: `openai/gpt-oss-20b` (routed through Groq API endpoints)
*   **Voice Answer Transcription**: `whisper-large-v3-turbo`
