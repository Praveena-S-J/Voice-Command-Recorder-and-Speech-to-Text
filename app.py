import streamlit as st
import sounddevice as sd
from scipy.io.wavfile import write
import speech_recognition as sr
import numpy as np

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Voice AI App", page_icon="🎤", layout="centered")

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.title("⚙️ Project Info")

    st.markdown("### 🎤 Voice AI System")
    st.write("Record your voice and convert it into text using Speech Recognition.")

    st.markdown("### 🧠 Networks Used")

    st.info("""
    This project uses:

    ✅ SpeechRecognition API (Google Web Speech API)

    🔥 Optional Deep Learning Upgrade:
    - CNN (Audio feature classification)
    - LSTM / GRU (sequence learning)
    - Wav2Vec2 (Transformer-based speech model)
    - MFCC feature extraction
    """)

    st.markdown("### 🚀 Features")
    st.write("""
    - Voice Recording
    - Speech to Text
    - Audio Playback
    - Styled Output UI
    """)

# ---------------- MAIN UI ----------------
st.title("🎤 Voice Command Recorder + Speech to Text")
st.write("Click record, speak, and get instant transcription ✨")

# ---------------- SETTINGS ----------------
fs = 44100
duration = st.slider("⏱️ Recording Duration (seconds)", 3, 10, 5)

file_name = "output.wav"

# ---------------- RECORD BUTTON ----------------
if st.button("🎙️ Start Recording"):

    st.info("Recording... Speak now 🎤")

    recording = sd.rec(
        int(duration * fs),
        samplerate=fs,
        channels=1,
        dtype=np.int16
    )
    sd.wait()

    write(file_name, fs, recording)
    st.success("Recording saved successfully!")

    # play audio
    st.audio(file_name)

    # ---------------- SPEECH TO TEXT ----------------
    recognizer = sr.Recognizer()

    try:
        with sr.AudioFile(file_name) as source:
            audio_data = recognizer.record(source)

        text = recognizer.recognize_google(audio_data)

        st.subheader("🧠 Transcription Result")

        st.markdown(
            f"""
            <div style="
                background: linear-gradient(90deg, #0f172a, #1e293b);
                padding: 25px;
                border-radius: 15px;
                font-size: 26px;
                color: #38bdf8;
                font-weight: 700;
                box-shadow: 0px 0px 20px #38bdf8;
            ">
                🎤 {text}
            </div>
            """,
            unsafe_allow_html=True
        )

    except sr.UnknownValueError:
        st.error("😕 Could not understand audio")

    except sr.RequestError:
        st.error("🌐 API error / check internet connection")