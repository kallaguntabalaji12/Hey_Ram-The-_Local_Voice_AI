# Hey Ram – The Local Voice AI

An always-listening, voice-activated, multilingual desktop AI assistant for Windows. **Hey Ram** uses a lightweight hybrid architecture—listening offline for the wake word **"Hey Ram"** and using the Google Gemini API and Microsoft Edge neural voices for fast Indian-language understanding, real-time PC control, and natural voice responses.

## Project Status

- **Status:** Windows desktop voice-assistant prototype
- **Wake word:** Offline Vosk detection for "Hey Ram"
- **AI integration:** Google Gemini API
- **Current focus:** Reliability, privacy controls, testing, and cross-version compatibility

## Features

- **Offline Wake-Word Detection:** Runs locally with low CPU and disk usage using Vosk (`vosk-model-small-en-in-0.4`).
- **Multilingual Indian Language Support:** Understands and responds in Hindi, Marathi, Tamil, Telugu, Bengali, Gujarati, Kannada, Malayalam, Punjabi, Urdu, Indian English, and mixed-language speech (Hinglish).
- **Direct PC Control (Tool Calling):** Translates natural voice commands into local Python actions:
  - Play YouTube videos directly (`play_youtube_video`)
  - Open websites and Windows applications (`open_website`, `open_application`)
  - Close active browser tabs or entire applications (`close_browser_tab`, `close_application`)
  - Control media playback (`play_pause`, `next`, `previous`, `fullscreen`)
  - Adjust system volume (`up`, `down`, `mute`)
  - Save UTF-8 text notes to the Desktop (`save_note`)
  - Check local date and time (`get_current_time`)
- **Natural Voice Feedback:** Speaks responses aloud using `edge-tts` and `playsound3`.

## Project Structure

```text
hey-ram-voice-ai/
├── agent.py            # Main always-listening voice loop & Gemini integration
├── tools.py            # Local Windows automation functions
├── requirements.txt    # Python dependencies
├── .gitignore          # Excludes .venv, vosk-model, __pycache__, and .env
└── README.md           # Project overview and setup guide
```

## Prerequisites

- **Windows 10/11 (64-bit)**
- **Python 3.10+** (with *Add python.exe to PATH* enabled)
- A **Google AI Studio API Key** from [aistudio.google.com/apikey](https://aistudio.google.com/apikey)
- Working microphone and speakers

## Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/hey-ram-voice-ai.git
   cd hey-ram-voice-ai
   ```

2. **Create a virtual environment and install dependencies:**
   ```cmd
   python -m venv .venv
   .venv\Scripts\pip.exe install -r requirements.txt
   ```

3. **Download the offline wake-word model:**
   - Download `vosk-model-small-en-in-0.4` from [alphacephei.com/vosk/models](https://alphacephei.com/vosk/models).
   - Extract it into the project root and rename the extracted folder to `vosk-model`.

4. **Set your Gemini API key and run the agent:**
   ```cmd
   set GEMINI_API_KEY=your_actual_api_key_here
   .venv\Scripts\python.exe agent.py
   ```

## Example Voice Commands

Once the terminal displays `Ready! Say 'Hey Ram' to wake your agent.`, say **"Hey Ram"**, wait for `Listening to your command...`, and try:

- *"Play Kesariya song on YouTube"* / *"YouTube par Kesariya gaana chalao"*
- *"Pause the video"* / *"Volume badhao"* / *"Mute volume"*
- *"Close YouTube"* / *"Close this tab"*
- *"Open Calculator"* / *"Close Chrome"*
- *"Save a note called groceries saying buy milk and bread"*
- *"What time is it?"* / *"Abhi kitna baja hai?"*

Press **`Ctrl + C`** in the terminal to stop the agent.

## Customization

- **Change the TTS Voice:** Edit the `VOICE` variable in `agent.py` (e.g., `hi-IN-SwaraNeural`, `te-IN-ShrutiNeural`, `mr-IN-AarohiNeural`, `ta-IN-PallaviNeural`, `en-IN-NeerjaNeural`). Run `edge-tts --list-voices` to view all available voices.
- **Change the Wake Word:** Update `'["hey ram", "[unk]"]'` and the `"hey ram"` check in `agent.py`.
- **Add New Tools:** Add a new Python function with type hints and a clear docstring in `tools.py`, then import and register it in `TOOLS_LIST` inside `agent.py`.