import sounddevice as sd
import queue
import json
import os
from vosk import Model, KaldiRecognizer

# Configuration
MODEL_PATH = "vosk-model-small-hi-0.22"
MIC_DEVICE = 1 
SAMPLE_RATE = 16000 # Optimized for performance
audio_queue = queue.Queue()

# Initialize Vosk
model = Model(MODEL_PATH)
recognizer = KaldiRecognizer(model, SAMPLE_RATE)

def speak(text):
    # Uses espeak-ng for Hindi voice output
    os.system(f'espeak-ng -v hi "{text}"')

def process_command(text):
    # Essential text cleaning
    text = text.lower().strip()
    print(f"DEBUG: AI heard -> {text}")
    
    if "नमस्ते" in text:
        speak("नमस्ते, मैं आपकी क्या सहायता कर सकता हूँ?")
    elif "धन्यवाद" in text:
        speak("आपका स्वागत है")
    elif "समय" in text:
        speak("अभी समय बताने का फंक्शन सेटअप नहीं है")
    elif "बंद" in text:
        speak("अलविदा")
        exit()
    else:
        print("Command not recognized in logic.")

def callback(indata, frames, time, status):
    if status:
        print(status)
    audio_queue.put(bytes(indata))

# Main Execution
print("Assistant started. Speak in Hindi...")
with sd.RawInputStream(samplerate=SAMPLE_RATE, blocksize=24000, device=MIC_DEVICE, 
                       dtype='int16', channels=1, callback=callback):
    while True:
        data = audio_queue.get()
        if recognizer.AcceptWaveform(data):
            result = json.loads(recognizer.Result())
            text = result.get("text", "")
            if text:
                process_command(text)
