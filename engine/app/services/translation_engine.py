"""Provider-independent orchestration for two-way Hindi/Nepali translation."""

import base64
import os
import tempfile
from dataclasses import dataclass
from pathlib import Path
from time import perf_counter
from typing import Protocol

from app.errors import EngineError


LANGUAGE_NAMES = {"hi": "Hindi", "ne": "Nepali"}


class SpeechRecognizer(Protocol):
    def transcribe_wav(self, wav_path: str | Path, source_language: str) -> str: ...


class TextTranslator(Protocol):
    def translate(self, text: str, source_language: str, target_language: str) -> str: ...


class SpeechSynthesizer(Protocol):
    def synthesize_mp3(self, text: str, target_language: str) -> bytes: ...


@dataclass
class TranslationEngine:
    recognizer: SpeechRecognizer
    translator: TextTranslator
    synthesizer: SpeechSynthesizer

    @staticmethod
    def target_for(source_language: str) -> str:
        if source_language not in LANGUAGE_NAMES:
            raise EngineError("Choose Hindi or Nepali as the source language.")
        return "ne" if source_language == "hi" else "hi"

    def _build_result(
        self,
        source_text: str,
        source_language: str,
        target_language: str,
        started_at: float,
    ) -> dict:
        translated_text = self.translator.translate(
            source_text,
            source_language,
            target_language,
        )
        audio_bytes = self.synthesizer.synthesize_mp3(
            translated_text,
            target_language,
        )
        if not audio_bytes:
            raise EngineError("The speech service returned an empty audio file.")

        return {
            "source_language": source_language,
            "target_language": target_language,
            "source_language_name": LANGUAGE_NAMES[source_language],
            "target_language_name": LANGUAGE_NAMES[target_language],
            "source_text": source_text,
            "translated_text": translated_text,
            "audio_mime_type": "audio/mpeg",
            "audio_base64": base64.b64encode(audio_bytes).decode("ascii"),
            "processing_time_ms": round((perf_counter() - started_at) * 1000),
        }

    def translate_text(self, text: str, source_language: str) -> dict:
        cleaned_text = text.strip()
        if not cleaned_text:
            raise EngineError("Enter some text to translate.")
        if len(cleaned_text) > 1000:
            raise EngineError("Text is too long. The prototype limit is 1,000 characters.")

        target_language = self.target_for(source_language)
        return self._build_result(
            cleaned_text,
            source_language,
            target_language,
            perf_counter(),
        )

    def translate_wav(self, audio_bytes: bytes, source_language: str) -> dict:
        if not audio_bytes:
            raise EngineError("The uploaded WAV file is empty.")

        target_language = self.target_for(source_language)
        started_at = perf_counter()

        temporary_path = None
        try:
            with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as temporary_file:
                temporary_file.write(audio_bytes)
                temporary_path = temporary_file.name

            transcript = self.recognizer.transcribe_wav(temporary_path, source_language)
            if not transcript.strip():
                raise EngineError("No speech was recognised. Try a clearer recording.")

            return self._build_result(
                transcript.strip(),
                source_language,
                target_language,
                started_at,
            )
        finally:
            if temporary_path and os.path.exists(temporary_path):
                os.remove(temporary_path)
