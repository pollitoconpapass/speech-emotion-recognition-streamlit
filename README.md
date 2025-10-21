# Speech Emotion Recognition (Frontend)

Frontend implementation of Speech Emotion Recognition models in English and Spanish.

## Models used
- [pollitoconpapass/wav2vec2-finetuned-emotions](https://huggingface.co/pollitoconpapass/wav2vec2-finetuned-emotions)
- [pollitoconpapass/spanish-emotions-wav2vec2](https://huggingface.co/pollitoconpapass/spanish-emotions-wav2vec2)

## Kaggle Notebooks (Fine-tuning process)
- [English Model](https://www.kaggle.com/code/josequispezav/speech-emotion-recognition-wav2vec2)
- [Spanish Model](https://www.kaggle.com/code/josequispezav/spanish-finetuning-for-wav2vec2)

## Run application
1. Create a virtual environment
    ```sh
    python -m venv venv
    source venv/bin/activate
    ```

2. Install the dependencies
    ```sh
    pip install -r requirements.txt
    ```

3. Run the application
    ```sh
    cd src
    streamlit run app.py
    ```

## Aditional Commands
```sh
conda create -n emotion-venv python=3.12
conda activate emotion-venv
```