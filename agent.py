import asyncio
import io
import json
import os
import tempfile
import wave
import sounddevice as sd
from vosk import Model, KaldiRecognizer
from google import genai
from google.genai import types
import edge_tts
from playsound3 import playsound
from tools import (
    open_website,
    open_application,
    close_application,
    save_note,
    get_current_time,
    close_browser_tab,
    play_youtube_video,
    control_media,
    control_volume,
)

# 1. Setup Gemini client (uses GEMINI_API_KEY from your terminal)
client = genai.Client()
MODEL_NAME = "gemini-3.5-flash-lite"
TOOLS_LIST = [
    open_website,
    open_application,
    close_application,
    save_note,
    get_current_time,
    close_browser_tab,
    play_youtube_video,
    control_media,
    control_volume,
]

# Change voice if needed (e.g., "hi-IN-SwaraNeural", "mr-IN-AarohiNeural", "en-IN-NeerjaNeural")
VOICE = "hi-IN-SwaraNeural"

SAMPLE_RATE = 16000
BLOCK_SIZE = 4000

# 2. Load offline Vosk wake-word listener for "hey ram"
print("Loading offline wake-word model...")
vosk_model = Model("vosk-model")
recognizer = KaldiRecognizer(vosk_model, SAMPLE_RATE, '["hey ram", "[unk]"]')


def speak(text: str):
    """Convert text to speech using edge-tts and play it."""
    print(f"AI: {text}")

    async def _generate(output_path: str):
        communicate = edge_tts.Communicate(text, VOICE)
        await communicate.save(output_path)

    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as tmp:
        tmp_path = tmp.name
    try:
        asyncio.run(_generate(tmp_path))
        playsound(tmp_path)
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)


def record_wav_bytes(seconds: int = 5) -> bytes:
    """Record audio from microphone and return WAV bytes in memory."""
    print("Listening to your command...")
    audio = sd.rec(int(seconds * SAMPLE_RATE), samplerate=SAMPLE_RATE, channels=1, dtype="int16")
    sd.wait()

    buf = io.BytesIO()
    with wave.open(buf, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(audio.tobytes())
    return buf.getvalue()


def process_audio_command(wav_bytes: bytes) -> str:
    """Send raw audio directly to Gemini with local Python tools."""
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=[
            types.Part.from_bytes(data=wav_bytes, mime_type="audio/wav"),
            "Execute the user's spoken request using your tools.",
        ],
        config=types.GenerateContentConfig(
            system_instruction=(
                "You are Hey Ram, a Windows desktop voice assistant with direct control over the user's PC via your tools. "
                "You MUST call the appropriate tool whenever the user asks to play a video, open a website or app, "
                "close a tab or app, control volume/media, save a note, or check the time. "
                "Never say you cannot perform an action if a matching tool exists. "
                "Reply in 1 short sentence in the same language the user spoke."
            ),
            tools=TOOLS_LIST,
            temperature=0.1,
        ),
    )

    if response.automatic_function_calling_history:
        print(f"[Debug] Tools were triggered! ({len(response.automatic_function_calling_history)} steps)")
    else:
        print("[Debug] No tool was called by Gemini.")

    return response.text or "Done."


print("Ready! Say 'Hey Ram' to wake your agent.")

with sd.RawInputStream(samplerate=SAMPLE_RATE, blocksize=BLOCK_SIZE, dtype="int16", channels=1) as stream:
    while True:
        data, _ = stream.read(BLOCK_SIZE)
        if recognizer.AcceptWaveform(bytes(data)):
            result = json.loads(recognizer.Result())
            if "hey ram" in result.get("text", ""):
                print("\nWake word detected: Hey Ram!")
                wav_data = record_wav_bytes(seconds=5)
                try:
                    reply = process_audio_command(wav_data)
                    speak(reply)
                except Exception as e:
                    print(f"Error: {e}")
                recognizer.Reset()
                print("\nSleeping... Say 'Hey Ram'.")