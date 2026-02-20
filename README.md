# Offline-Hindi-Voice-Assistant-RaspberryPi-Set-to-Public
Bharat AI-SoC Student Challenge Project: Offline Hindi Voice Assistant running on Raspberry Pi with local speech processing
# 🎙 Offline Hindi Voice Assistant using Raspberry Pi

## 📌 Project Overview
This project implements a fully offline Hindi Voice Assistant running on Raspberry Pi.  
The system converts Hindi speech into text using Vosk (Speech-to-Text), processes commands using Python logic, and generates Hindi voice responses using eSpeak-NG (Text-to-Speech).

All processing is performed locally on the device without requiring an internet connection.

---

## 🎯 Objectives
- Enable offline Hindi speech recognition
- Process voice commands locally
- Generate Hindi voice responses
- Implement an efficient edge AI solution on Raspberry Pi

---

## 🛠 Hardware Requirements
- Raspberry Pi (3/4 recommended)
- USB Microphone
- Speaker or Headphones
- MicroSD Card (with Raspberry Pi OS)

---

## 💻 Software Stack
- Python 3
- Vosk (Offline Speech Recognition)
- Sounddevice (Audio Input Handling)
- eSpeak-NG (Offline Text-to-Speech)
- Raspberry Pi OS (Linux-based)

---

## 🧠 System Architecture

Microphone  
↓  
Vosk Speech-to-Text Engine  
↓  
Python Command Processing Logic  
↓  
eSpeak-NG Text-to-Speech  
↓  
Speaker Output  

---

## 📂 Project Structure
assistant.py
speech_to_text.py
requirements.txt
README.md
vosk-model-small-hi-0.22/
🗣 Sample Voice Commands

"नमस्ते"

"समय बताओ"

"बंद"

✨ Features

Fully offline operation (No internet required)

Hindi language support

Lightweight implementation

Real-time speech recognition

Edge AI processing on Raspberry Pi

📊 Results

The system successfully:

Captures Hindi speech input

Converts speech to text locally

Processes commands in Python

Responds using synthesized Hindi voice

Performance is optimized for low-resource hardware environments.

🔧 Optimization Techniques

Lightweight Vosk model for reduced memory usage

16kHz sampling for efficient processing

Queue-based audio handling for real-time recognition

Local processing without cloud dependency

🔮 Future Improvements

Add wake-word detection

Expand command library

Integrate real-time clock functionality

Add GUI dashboard

Improve speech accuracy with larger models
