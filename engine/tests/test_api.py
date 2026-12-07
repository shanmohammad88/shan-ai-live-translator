import io
import wave

from fastapi.testclient import TestClient

from app.main import create_app
from app.services.translation_engine import TranslationEngine


class FakeRecognizer:
    def transcribe_wav(self, wav_path, source_language):
        return "नमस्ते"


class FakeTranslator:
    def translate(self, text, source_language, target_language):
        return "Hello" if target_language == "hi" else "नमस्ते"


class FakeSynthesizer:
    def synthesize_mp3(self, text, target_language):
        return b"fake-audio"


def fake_engine():
    return TranslationEngine(FakeRecognizer(), FakeTranslator(), FakeSynthesizer())


def make_wav():
    buffer = io.BytesIO()
    with wave.open(buffer, "wb") as wav_file:
        wav_file.setnchannels(1)
        wav_file.setsampwidth(2)
        wav_file.setframerate(16000)
        wav_file.writeframes(b"\x00\x00" * 1600)
    return buffer.getvalue()


def test_text_endpoint_returns_translation():
    client = TestClient(create_app(fake_engine()))
    response = client.post(
        "/api/translate/text",
        json={"text": "नमस्ते", "source_language": "ne"},
    )
    assert response.status_code == 200
    assert response.json()["translated_text"] == "Hello"


def test_audio_endpoint_checks_wav_and_returns_translation():
    client = TestClient(create_app(fake_engine()))
    response = client.post(
        "/api/translate/audio",
        data={"source_language": "hi"},
        files={"audio": ("sample.wav", make_wav(), "audio/wav")},
    )
    assert response.status_code == 200
    assert response.json()["translated_text"] == "नमस्ते"


def test_audio_endpoint_rejects_wrong_content_type():
    client = TestClient(create_app(fake_engine()))
    response = client.post(
        "/api/translate/audio",
        data={"source_language": "hi"},
        files={"audio": ("sample.mp3", b"not-wav", "audio/mpeg")},
    )
    assert response.status_code == 400
