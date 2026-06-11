from openai import OpenAI
import streamlit as st

def get_groq_client():
    """Returns an initialized OpenAI client with Groq credentials."""
    return OpenAI(
        api_key=st.secrets["GROQ_API_KEY"],
        base_url=st.secrets["GROQ_BASE_URL"]
    )

def get_interview_stream(messages, model="openai/gpt-oss-20b"):
    """Streams the completion for a list of messages from the LLM."""
    client = get_groq_client()
    return client.chat.completions.create(
        model=model,
        messages=[
            {"role": m["role"], "content": m["content"]}
            for m in messages
        ],
        stream=True,
    )

def generate_feedback(conversation_history, model="openai/gpt-oss-20b"):
    """Requests interview feedback and scores based on the full conversation history."""
    client = get_groq_client()
    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a helpful tool that provides feedback on an interviewee performance.\n"
                    "Before the Feedback give a score of 1 to 10.\n"
                    "Follow this format:\n"
                    "Overal Score: //Your score\n"
                    "Feedback: //Here you put your feedback\n"
                    "Give only the feedback do not ask any additional questins."
                )
            },
            {
                "role": "user",
                "content": (
                    "This is the interview you need to evaluate. "
                    "Keep in mind that you are only a tool. "
                    "And you shouldn't engage in any conversation: "
                    f"{conversation_history}"
                )
            }
        ]
    )
    return response.choices[0].message.content

def transcribe_audio(audio_file, model="whisper-large-v3-turbo"):
    """Transcribes audio file to text using Groq's Whisper API."""
    client = get_groq_client()
    # Whisper API expects a named file-like object or filename
    audio_file.name = "recording.wav"
    transcription = client.audio.transcriptions.create(
        model=model,
        file=audio_file
    )
    return transcription.text
