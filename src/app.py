import streamlit as st
from fetching import get_emotion_prediction_spanish, get_emotion_prediction_english

st.set_page_config(page_title="Speech Emotion Recognition", layout="centered")

st.title("🤪 Speech Emotion Recognition")

value = st.selectbox("Select the language", options=["English", "Spanish"], index=0, key="language")

if value == "English":
    st.write("Model to use: **pollitoconpapass/wav2vec2-finetuned-emotions**")

    # Load audio file
    audio_file = st.file_uploader("Select an audio file", type=["wav"])

    if audio_file is not None:
        # Display audio player
        st.audio(audio_file, format="audio/wav")

        # Button to predict
        if st.button("Analyze Emotion"):
            with st.spinner("Processing the audio..."):
                emotion = get_emotion_prediction_english(audio_file)

            # Display result
            st.success(f"**Detected Emotion:** {emotion}")


if value == "Spanish": 
    st.write("Modelo a utilizar: **pollitoconpapass/spanish-emotions-wav2vec2**")

    # Cargar archivo de audio
    audio_file = st.file_uploader("Selecciona un archivo de audio", type=["wav"])

    if audio_file is not None:
        # Mostrar reproductor de audio
        st.audio(audio_file, format="audio/wav")

        # Botón para predecir
        if st.button("Analizar emoción"):
            with st.spinner("Procesando el audio..."):
                emotion = get_emotion_prediction_spanish(audio_file)

            # Mostrar resultado
            st.success(f"**Emoción detectada:** {emotion}")
