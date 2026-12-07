"""Azure Speech adapters for Hindi/Nepali speech recognition and synthesis."""

from pathlib import Path

from app.config import Settings
from app.errors import ConfigurationError, ProviderError


SPEECH_LOCALES = {"hi": "hi-IN", "ne": "ne-NP"}
SPEECH_VOICES = {
    "hi": "hi-IN-SwaraNeural",
    "ne": "ne-NP-HemkalaNeural",
}


class AzureSpeechProvider:
    def __init__(self, settings: Settings):
        self.settings = settings

    def _speech_config(self):
        if not self.settings.azure_speech_key or not self.settings.azure_speech_region:
            raise ConfigurationError(
                "Azure Speech is not configured. Set AZURE_SPEECH_KEY and AZURE_SPEECH_REGION."
            )

        try:
            import azure.cognitiveservices.speech as speechsdk
        except ImportError as exc:
            raise ConfigurationError(
                "Azure Speech SDK is missing. Install the engine requirements."
            ) from exc

        return speechsdk, speechsdk.SpeechConfig(
            subscription=self.settings.azure_speech_key,
            region=self.settings.azure_speech_region,
        )

    def transcribe_wav(self, wav_path: str | Path, source_language: str) -> str:
        if source_language not in SPEECH_LOCALES:
            raise ProviderError("Unsupported source language.")

        speechsdk, speech_config = self._speech_config()
        speech_config.speech_recognition_language = SPEECH_LOCALES[source_language]
        audio_config = speechsdk.audio.AudioConfig(filename=str(wav_path))
        recognizer = speechsdk.SpeechRecognizer(
            speech_config=speech_config,
            audio_config=audio_config,
        )

        try:
            result = recognizer.recognize_once()
        except Exception as exc:
            raise ProviderError("Speech recognition failed. Check the audio and Azure Speech resource.") from exc

        if result.reason == speechsdk.ResultReason.RecognizedSpeech and result.text.strip():
            return result.text.strip()

        if result.reason == speechsdk.ResultReason.NoMatch:
            raise ProviderError("No speech was recognised. Try a clearer recording.")

        if result.reason == speechsdk.ResultReason.Canceled:
            details = result.cancellation_details
            # Provider diagnostics are intentionally not returned to the client.
            raise ProviderError(
                "Speech recognition was cancelled. Check the Azure Speech region, key, and resource status."
            )

        raise ProviderError("Speech recognition did not return a transcript.")

    def synthesize_mp3(self, text: str, target_language: str) -> bytes:
        if target_language not in SPEECH_VOICES:
            raise ProviderError("Unsupported target language.")

        speechsdk, speech_config = self._speech_config()
        speech_config.speech_synthesis_voice_name = SPEECH_VOICES[target_language]
        speech_config.set_speech_synthesis_output_format(
            speechsdk.SpeechSynthesisOutputFormat.Audio16Khz32KBitRateMonoMp3
        )
        synthesizer = speechsdk.SpeechSynthesizer(
            speech_config=speech_config,
            audio_config=None,
        )

        try:
            result = synthesizer.speak_text_async(text).get()
        except Exception as exc:
            raise ProviderError("Speech synthesis failed. Check the Azure Speech resource.") from exc

        if result.reason == speechsdk.ResultReason.SynthesizingAudioCompleted and result.audio_data:
            return bytes(result.audio_data)

        raise ProviderError("Speech synthesis did not return audio.")
