import sounddevice as sd
import queue
import json
import os
from vosk import Model, KaldiRecognizer

# ---------------- Configuration ----------------
MODEL_PATH = "vosk-model-small-hi-0.22"
SAMPLE_RATE = 16000
MIC_DEVICE = None  # Keep None for default device

# ---------------- Load Model ----------------
model = Model(MODEL_PATH)
recognizer = KaldiRecognizer(model, SAMPLE_RATE)

audio_queue = queue.Queue()

# ---------------- Text to Speech ----------------
def speak(text):
    print("Assistant:", text)
    os.system(f'espeak-ng -v hi "{text}"')

# ---------------- Command Logic ----------------
def process_command(text):
    if "समय" in text:
        speak("अभी समय बताने की सुविधा उपलब्ध नहीं है")
    elif "नमस्ते" in text:
        speak("नमस्ते, मैं आपकी मदद के लिए यहाँ हूँ")
    elif "बंद" in text:
        speak("धन्यवाद, अलविदा")
        exit()
    else:
        speak("मैं समझ नहीं पाई")

# ---------------- Audio Callback ----------------
def callback(indata, frames, time, status):
    audio_queue.put(bytes(indata))

# ---------------- Main ----------------
speak("हिंदी सहायक शुरू हो गया है")

with sd.RawInputStream(
        samplerate=SAMPLE_RATE,
        blocksize=8000,
        dtype='int16',
        channels=1,
        device=MIC_DEVICE,
        callback=callback):

    while True:
        data = audio_queue.get()
        if recognizer.AcceptWaveform(data):
            result = json.loads(recognizer.Result())
            text = result.get("text", "")
            if text:
                print("Command:", text)
                process_command(text)
