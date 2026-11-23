import whisper
import sounddevice as sd
import pyttsx3
import numpy as np

def speak(text):
    print(f"Assistant: {text}")
    try:
        # Re-initializing per call ensures the speech engine event loop flushes and speaks reliably on Windows
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
        engine.stop()
    except Exception as e:
        print(f"Speech error: {e}")

# Load local Whisper model (downloads once, then runs fully offline)
print("Loading local Whisper model...")
model = whisper.load_model("base")

fs = 16000  # Sample rate
seconds = 5  # Duration of each recording snippet

print("\nReady! Speak anything in any language (Ctrl+C to stop).")

try:
    while True:
        print("\nListening for 5 seconds...")
        # Record audio from mic
        audio_data = sd.rec(int(seconds * fs), samplerate=fs, channels=1, dtype=np.float32)
        sd.wait() # Wait until recording is finished
        
        print("Processing, detecting language, and transcribing locally...")
        
        # Pass audio to Whisper with automatic language detection
        result = model.transcribe(audio_data.flatten())
        
        detected_language = result.get("language", "unknown")
        spoken_text = result["text"].strip()
        
        if spoken_text:
            print(f"[{detected_language.upper()}] You said: {spoken_text}")
            speak(spoken_text) # Speaks it out loud reliably now
            
except KeyboardInterrupt:
    print("\nStopped.")