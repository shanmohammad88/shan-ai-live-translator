"""Environment-backed configuration. Secrets are never returned by the API."""

from dataclasses import dataclass
import os


@dataclass(frozen=True)
class Settings:
    azure_speech_key: str | None
    azure_speech_region: str | None
    google_translate_api_key: str | None
    google_translate_endpoint: str

    @classmethod
    def from_environment(cls) -> "Settings":
        return cls(
            azure_speech_key=os.getenv("AZURE_SPEECH_KEY"),
            azure_speech_region=os.getenv("AZURE_SPEECH_REGION"),
            google_translate_api_key=os.getenv("GOOGLE_TRANSLATE_API_KEY"),
            google_translate_endpoint=os.getenv(
                "GOOGLE_TRANSLATE_ENDPOINT",
                "https://translation.googleapis.com/language/translate/v2",
            ),
        )

    def public_status(self) -> dict[str, bool]:
        return {
            "speech_configured": bool(self.azure_speech_key and self.azure_speech_region),
            "translation_configured": bool(self.google_translate_api_key),
        }
