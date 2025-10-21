import requests

SPA_API_URL = "https://pollitoconpapass-api-speech-emotion-recognition-spanish.hf.space"
ENG_API_URL = "https://pollitoconpapass-api-speech-emotion-recognition-english.hf.space"

def get_emotion_prediction_spanish(audio_file):
    try:
        files = {"file": (audio_file.name, audio_file, "audio/wav")}
        response = requests.post(f"{SPA_API_URL}/predict", files=files)

        if response.status_code == 200:
            return response.json()["emotion"]
        else:
            return f"Error: {response.status_code} - {response.text}"

    except Exception as e:
        return f"Error en la petición: {str(e)}"


def get_emotion_prediction_english(audio_file):
    try:
        files = {"file": (audio_file.name, audio_file, "audio/wav")}
        response = requests.post(f"{ENG_API_URL}/predict", files=files)

        if response.status_code == 200:
            return response.json()["emotion"]
        else:
            return f"Error: {response.status_code} - {response.text}"

    except Exception as e:
        return f"Error en la petición: {str(e)}"