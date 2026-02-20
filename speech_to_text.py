import sounddevice as sd
import json
from vosk import Model, KaldiRecognizer

MODEL_PATH = "vosk-model-small-hi-0.22"
SAMPLE_RATE = 16000

model = Model(MODEL_PATH)
recognizer = KaldiRecognizer(model, SAMPLE_RATE)

def callback(indata, frames, time, status):
    if recognizer.AcceptWaveform(indata):
        result = json.loads(recognizer.Result())
        print("You said:", result.get("text", ""))

with sd.RawInputStream(
        samplerate=SAMPLE_RATE,
        blocksize=8000,
        dtype='int16',
        channels=1,
        callback=callback):

    print("Speak in Hindi...")
    while True:
        pass
