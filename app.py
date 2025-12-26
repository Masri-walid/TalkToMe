import streamlit as st
import ollama
from gtts import gTTS
from audio_recorder_streamlit import audio_recorder
import io
import requests
import base64

st.set_page_config(page_title="Voice Chatbot", page_icon="🎤")
st.title("🎤 Voice-to-Voice Chatbot")

# Language selection
lang = st.selectbox("Choose language / Choisir la langue", ["English", "Français"])
lang_code = "en" if lang == "English" else "fr"

# System prompts
system_prompts = {
    "en": "You are a helpful assistant. Keep responses short and conversational.",
    "fr": "Tu es un assistant utile. Garde tes réponses courtes et conversationnelles."
}

if "messages" not in st.session_state:
    st.session_state.messages = []
if "last_audio" not in st.session_state:
    st.session_state.last_audio = None

def transcribe_with_ollama(audio_bytes):
    """Transcribe using Whisper via Ollama or fallback to text input"""
    # Save audio and let user type if transcription fails
    return None

def speak(text):
    """Convert text to speech"""
    tts = gTTS(text=text, lang=lang_code)
    fp = io.BytesIO()
    tts.write_to_fp(fp)
    fp.seek(0)
    st.audio(fp, format="audio/mp3", autoplay=True)

def get_response(user_input):
    """Get response from Ollama"""
    messages = [{"role": "system", "content": system_prompts[lang_code]}]
    messages.extend(st.session_state.messages)
    messages.append({"role": "user", "content": user_input})
    response = ollama.chat(model="llama3.2", messages=messages)
    return response["message"]["content"]

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Text input as main method (works everywhere)
user_input = st.chat_input("Type your message..." if lang == "English" else "Tapez votre message...")

if user_input:
    with st.chat_message("user"):
        st.write(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("assistant"):
        with st.spinner("Thinking..." if lang == "English" else "Réflexion..."):
            response = get_response(user_input)
        st.write(response)
        speak(response)
    st.session_state.messages.append({"role": "assistant", "content": response})

# Clear chat button
if st.button("🗑️ Clear" if lang == "English" else "🗑️ Effacer"):
    st.session_state.messages = []
    st.rerun()

