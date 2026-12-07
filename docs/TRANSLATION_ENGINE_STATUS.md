# Translation engine implementation status

**Updated:** 7 December 2026  
**Prototype:** 0.1.0  
**Repository:** shanmohammad88/shan-ai-live-translator

## Implemented

- Provider-independent translation pipeline.
- Hindi to Nepali and Nepali to Hindi text flow.
- WAV speech input → Azure speech recognition → Google text translation → Azure speech synthesis.
- Browser test page for text and WAV input.
- FastAPI health and translation endpoints.
- Environment-variable configuration for provider credentials.
- API does not return or expose provider keys.
- Automated tests with fake providers.
- GitHub Actions workflow for the engine tests.

## Automated test result

The first CI run failed because pytest did not include the engine folder in its Python import path. Added engine/pytest.ini to fix test discovery.

The second CI run completed successfully: **6 passed, 1 warning**.

Run: https://github.com/shanmohammad88/shan-ai-live-translator/actions/runs/47786393871

These tests use fake providers. They verify the local pipeline and API shape, not actual cloud translation, real speech quality, or network latency.

## Required before a real speech test

1. Create an Azure AI Speech resource and obtain its key and region.
2. Enable the Google Cloud Translation API in a Google Cloud project and obtain a server-side API key.
3. Copy engine/.env.example to engine/.env and add the credentials locally.
4. Start the API and test short Hindi and Nepali samples in both directions.

Do not commit engine/.env or put provider keys into the Android app or browser code.

## Known limitations

- No Android app has been added yet.
- No continuous microphone streaming is implemented yet.
- Audio input currently accepts PCM 16-bit, mono, 16 kHz WAV files up to 10 MB.
- Translation and speech synthesis run as separate provider calls; real latency remains unmeasured.
- No cellular-call audio access, Exotel bridge, or call-leg audio injection is implemented.
- No private conversation recordings are stored by the application; uploaded audio is written temporarily for recognition and removed when the request completes.

## Next development gate

Run real credentialed tests on one Hindi recording and one Nepali recording. Compare transcripts and spoken output with human review, then measure recognition, translation, synthesis, and total end-to-end time. Only after this is stable should we add streaming audio frames.
