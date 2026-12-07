import base64

from app.services.translation_engine import TranslationEngine


class FakeRecognizer:
    def transcribe_wav(self, wav_path, source_language):
        return "नमस्ते, आप कैसे हैं?" if source_language == "ne" else "नमस्ते, आप कैसे हैं?"


class FakeTranslator:
    def translate(self, text, source_language, target_language):
        return "Hello, how are you?" if target_language == "hi" else "नमस्ते, तपाईंलाई कस्तो छ?"


class FakeSynthesizer:
    def synthesize_mp3(self, text, target_language):
        return b"fake-mp3-audio"


def make_engine():
    return TranslationEngine(
        recognizer=FakeRecognizer(),
        translator=FakeTranslator(),
        synthesizer=FakeSynthesizer(),
    )


def test_hindi_text_translates_to_nepali_and_returns_audio():
    result = make_engine().translate_text("नमस्ते", "hi")
    assert result["source_language"] == "hi"
    assert result["target_language"] == "ne"
    assert result["translated_text"] == "नमस्ते, तपाईंलाई कस्तो छ?"
    assert base64.b64decode(result["audio_base64"]) == b"fake-mp3-audio"


def test_nepali_text_translates_to_hindi():
    result = make_engine().translate_text("नमस्ते", "ne")
    assert result["source_language"] == "ne"
    assert result["target_language"] == "hi"
    assert result["translated_text"] == "Hello, how are you?"


def test_whitespace_text_is_rejected():
    import pytest
    from app.errors import EngineError

    with pytest.raises(EngineError):
        make_engine().translate_text("   ", "hi")
