import streamlit as st
from io import BytesIO

# ---- MOCK FUNCTIONS for IBM Watson API ----
# Replace these with real IBM Watson API calls

def rewrite_text_with_tone(text: str, tone: str) -> str:
    """
    Rewrite text to given tone using IBM Watsonx Granite LLM.
    This is a mock function. Replace with actual API call.
    """
    if tone == "Neutral":
        return text
    elif tone == "Suspenseful":
        return f"🔪 In the shadows, {text}"
    elif tone == "Inspiring":
        return f"✨ Believe this: {text}"
    else:
        return text


def text_to_speech(text: str, voice: str) -> bytes:
    """
    Convert text to speech audio bytes with IBM Watson TTS.
    This is a mock function. Replace with actual API call.
    """
    # For demo, return a tiny silent mp3 to avoid errors
    return b"\xFF\xFB\x90\x64\x00\x00\x00\x00\x00\x00\x00\x00"


# ---- Streamlit UI ----

st.set_page_config(page_title="EchoVerse - AI Audiobook Creator", layout="wide")

st.title("🎧 EchoVerse - Generative AI Audiobook Creator")

# Input method selection
input_method = st.radio("Choose Input Method", ["Paste Text", "Upload .txt File"])

original_text = ""

if input_method == "Paste Text":
    original_text = st.text_area("Enter your text here", height=200)
else:
    uploaded_file = st.file_uploader("Upload a .txt file", type=["txt"])
    if uploaded_file:
        original_text = uploaded_file.read().decode("utf-8")
        st.text_area("Original Text", value=original_text, height=200)

if original_text.strip():
    # Tone selection
    tone = st.selectbox("Select Tone", ["Neutral", "Suspenseful", "Inspiring"])

    if st.button("Rewrite Text"):
        with st.spinner("Rewriting text using Watsonx Granite LLM..."):
            rewritten_text = rewrite_text_with_tone(original_text, tone)
        st.success("Text rewritten!")

        # Side-by-side text comparison
        st.subheader("Original Text vs Tone-Adapted Text")
        col1, col2 = st.columns(2)
        col1.markdown("**Original Text**")
        col1.write(original_text)
        col2.markdown(f"**{tone} Tone Text**")
        col2.write(rewritten_text)

        # Voice selection for TTS
        voice = st.selectbox("Select Narration Voice", ["Lisa", "Michael", "Allison"])

        if st.button("Generate Audio Narration"):
            with st.spinner("Generating audio with Watson Text-to-Speech..."):
                audio_bytes = text_to_speech(rewritten_text, voice)
            st.success("Audio narration generated!")

            # Audio player
            st.audio(audio_bytes, format="audio/mp3")

            # Download button
            st.download_button(
                label="Download Audio (.mp3)",
                data=audio_bytes,
                file_name="echoverse_narration.mp3",
                mime="audio/mp3",
            )
else:
    st.info("Please input text either by pasting or uploading a .txt file.")
