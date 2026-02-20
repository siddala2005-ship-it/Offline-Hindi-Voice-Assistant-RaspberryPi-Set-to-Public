import sounddevice as sd
import json
import queue
from vosk import Model, KaldiRecognizer

# Configuration
MODEL_PATH = "vosk-model-small-hi-0.22"
MIC_DEVICE = 1  # Ensure this matches your hardware ID
SAMPLE_RATE = 16000  # Lowered to 16kHz to stop overflow

# Initialize model and queue
print("Loading Hindi model...")
model = Model(MODEL_PATH)
recognizer = KaldiRecognizer(model, SAMPLE_RATE)
audio_queue = queue.Queue()

def audio_callback(indata, frames, time, status):
    if status:
        print(status)
    audio_queue.put(bytes(indata))

print("Model loaded successfully.")

# Main loop
with sd.RawInputStream(samplerate=SAMPLE_RATE, blocksize=16000, device=MIC_DEVICE, 
                       dtype='int16', channels=1, callback=audio_callback):
    print("Speak in Hindi... (press CTRL+C to stop)")
    while True:
        data = audio_queue.get()
        if recognizer.AcceptWaveform(data):
            result = json.loads(recognizer.Result())
            text = result.get("text", "")
            if text:
                print(f"You said: {text}")
