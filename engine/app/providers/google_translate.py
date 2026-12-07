"""Google Cloud Translation Basic API adapter."""

import requests

from app.config import Settings
from app.errors import ConfigurationError, ProviderError


class GoogleTranslationProvider:
    def __init__(self, settings: Settings):
        self.settings = settings

    def translate(self, text: str, source_language: str, target_language: str) -> str:
        if not self.settings.google_translate_api_key:
            raise ConfigurationError(
                "Google Cloud Translation is not configured. Set GOOGLE_TRANSLATE_API_KEY."
            )

        payload = {
            "q": text,
            "source": source_language,
            "target": target_language,
            "format": "text",
        }

        try:
            response = requests.post(
                self.settings.google_translate_endpoint,
                params={"key": self.settings.google_translate_api_key},
                json=payload,
                timeout=20,
            )
            response.raise_for_status()
            data = response.json()
            translated = data["data"]["translations"][0]["translatedText"]
        except (requests.RequestException, ValueError, KeyError, IndexError, TypeError) as exc:
            raise ProviderError(
                "Text translation failed. Check the Google Cloud Translation API, key restrictions, and billing status."
            ) from exc

        if not isinstance(translated, str) or not translated.strip():
            raise ProviderError("The translation provider returned an empty result.")

        return translated.strip()
