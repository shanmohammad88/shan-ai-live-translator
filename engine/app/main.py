"""FastAPI endpoints and a simple browser UI for the translation prototype."""

import io
import wave
from pathlib import Path
from typing import Literal

from dotenv import load_dotenv
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from app.config import Settings
from app.errors import AudioValidationError, ConfigurationError, EngineError, ProviderError
from app.providers.azure_speech import AzureSpeechProvider
from app.providers.google_translate import GoogleTranslationProvider
from app.services.translation_engine import TranslationEngine


load_dotenv()
STATIC_DIR = Path(__file__).resolve().parent.parent / "static"
MAX_AUDIO_BYTES = 10 * 1024 * 1024


class TextTranslationRequest(BaseModel):
    text: str = Field(min_length=1, max_length=1000)
    source_language: Literal["hi", "ne"]


class TranslationResponse(BaseModel):
    source_language: str
    target_language: str
    source_language_name: str
    target_language_name: str
    source_text: str
    translated_text: str
    audio_mime_type: str
    audio_base64: str
    processing_time_ms: int


def build_engine() -> TranslationEngine:
    settings = Settings.from_environment()
    speech = AzureSpeechProvider(settings)
    translator = GoogleTranslationProvider(settings)
    return TranslationEngine(
        recognizer=speech,
        translator=translator,
        synthesizer=speech,
    )


def validate_pcm_wav(audio_bytes: bytes) -> None:
    try:
        with wave.open(io.BytesIO(audio_bytes), "rb") as wav_file:
            valid = (
                wav_file.getnchannels() == 1
                and wav_file.getsampwidth() == 2
                and wav_file.getframerate() == 16000
                and wav_file.getcomptype() == "NONE"
            )
    except (wave.Error, EOFError) as exc:
        raise AudioValidationError("Upload a valid uncompressed WAV file.") from exc

    if not valid:
        raise AudioValidationError(
            "Audio must be WAV, PCM 16-bit, mono, 16,000 Hz. Convert the recording to this format and retry."
        )


def create_app(engine: TranslationEngine | None = None) -> FastAPI:
    app = FastAPI(
        title="SHAN AI Live Translator — Engine Prototype",
        version="0.1.0",
        description="Hindi ↔ Nepali speech translation test API. Not connected to cellular calls.",
    )
    active_engine = engine

    def get_engine() -> TranslationEngine:
        nonlocal active_engine
        if active_engine is None:
            active_engine = build_engine()
        return active_engine

    @app.get("/", include_in_schema=False)
    def home():
        return FileResponse(STATIC_DIR / "index.html")

    @app.get("/health")
    def health():
        status = Settings.from_environment().public_status()
        return {
            "status": "ok",
            "service": "shan-ai-translation-engine",
            "version": "0.1.0",
            "providers": status,
        }

    @app.post("/api/translate/text", response_model=TranslationResponse)
    def translate_text(request: TextTranslationRequest):
        try:
            result = get_engine().translate_text(request.text, request.source_language)
            return result
        except ConfigurationError as exc:
            raise HTTPException(status_code=503, detail=str(exc)) from exc
        except (EngineError, ProviderError) as exc:
            raise HTTPException(status_code=502, detail=str(exc)) from exc

    @app.post("/api/translate/audio", response_model=TranslationResponse)
    def translate_audio(
        audio: UploadFile = File(...),
        source_language: Literal["hi", "ne"] = Form(...),
    ):
        try:
            if audio.content_type not in {"audio/wav", "audio/x-wav", "audio/wave", "application/octet-stream"}:
                raise AudioValidationError("Upload a WAV audio file.")
            audio_bytes = audio.file.read(MAX_AUDIO_BYTES + 1)
            if len(audio_bytes) > MAX_AUDIO_BYTES:
                raise AudioValidationError("Audio file is too large. Maximum size is 10 MB.")
            validate_pcm_wav(audio_bytes)
            result = get_engine().translate_wav(audio_bytes, source_language)
            return result
        except ConfigurationError as exc:
            raise HTTPException(status_code=503, detail=str(exc)) from exc
        except AudioValidationError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        except (EngineError, ProviderError) as exc:
            raise HTTPException(status_code=502, detail=str(exc)) from exc
        finally:
            audio.file.close()

    return app


app = create_app()
