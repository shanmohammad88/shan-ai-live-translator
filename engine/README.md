# SHAN AI Live Translator — Translation Engine Prototype

Prototype version: 0.1.0

This is the first independently testable part of SHAN AI Live Translator. It verifies the Hindi ↔ Nepali speech pipeline before any cellular-call integration is attempted.

## What is included

- Text translation in both directions: Hindi → Nepali and Nepali → Hindi.
- Browser microphone recording or WAV upload: speech recognition, text translation, and generated MP3 speech output.
- A small browser page at the root URL for manual testing.
- Provider adapters separated from the translation pipeline.
- Automated tests that use fake providers and do not require paid cloud credentials.

This prototype is **not** connected to a SIM call, Android call audio, Exotel, or any live call. The audio endpoint currently accepts short, uncompressed WAV recordings only; the browser converts microphone samples into that format. This is not a continuous streaming implementation.

## Provider selection

The first cloud implementation uses:

1. Azure AI Speech for speech recognition and speech synthesis.
2. Google Cloud Translation for Hindi/Nepali text translation.

Current documented language configuration:

- Speech recognition: Hindi (India), locale hi-IN; Nepali (Nepal), locale ne-NP.
- Speech synthesis: hi-IN-SwaraNeural for Hindi and ne-NP-HemkalaNeural for Nepali.
- Translation language codes: hi and ne.

The provider choice is an initial engineering baseline, not a final quality or pricing decision. We must test real voices, accents, noisy recordings, and latency before choosing a production vendor.

## Requirements

- Python 3.11 or newer.
- An Azure AI Speech resource with a key and region.
- A Google Cloud project with the Cloud Translation API enabled and an API key.
- Internet connectivity from the computer running the API.

Keep provider keys on the server. Never put them in the Android app, browser JavaScript, GitHub, or a public issue.

## Run on Windows

The easiest route is to double-click engine/start_windows.bat. The first run creates a local Python environment, installs dependencies, and creates engine/.env from the example file. Open engine/.env in Notepad and add your provider credentials, then double-click the launcher again.

Or use PowerShell manually. From the repository root:

    cd engine
    py -3.11 -m venv .venv
    .venv\Scripts\Activate.ps1
    python -m pip install --upgrade pip
    pip install -r requirements.txt
    Copy-Item .env.example .env

Open engine/.env and replace the three credential placeholders with your own values. Do not commit this file.

Start the prototype:

    uvicorn app.main:app --reload

Open http://127.0.0.1:8000 in Chrome or Edge and allow microphone access to record a sample. API documentation is available at http://127.0.0.1:8000/docs.

## Run tests

From the engine folder:

    pytest -q

Tests use fake provider adapters. Passing them validates the local pipeline and HTTP interface, but does not prove that external cloud credentials, real-world translation quality, or speech latency are working.

## Audio input format

For this first audio-upload test, use uncompressed WAV with:

- PCM encoding
- 16-bit samples
- Mono channel
- 16,000 Hz sample rate
- Maximum upload size: 10 MB

Use a short recording with one speaker and little background noise. The browser microphone control converts captured audio into the required WAV format. External WebM/Opus files are not accepted by this first version.

## API

### GET /health

Returns the application status and whether the two provider configurations are present. It never returns secret values.

### POST /api/translate/text

JSON body:

    {
      "text": "नमस्ते",
      "source_language": "ne"
    }

source_language must be hi or ne. The service determines the opposite target language and returns translated text and base64-encoded MP3 audio.

### POST /api/translate/audio

Multipart fields:

- audio: WAV file in the supported format
- source_language: hi or ne

The service returns the recognised transcript, translated text, generated MP3 audio, and total processing time.

## Next engineering steps

1. Run tests on every commit and verify Windows setup.
2. Configure real provider credentials and test both directions with short recordings.
3. Measure recognition accuracy, translation quality, and end-to-end speech latency.
4. Add streaming audio in small frames after the request/response pipeline is verified.
5. Only then design the telephony media adapter, subject to written Exotel/OEM feasibility confirmation.
