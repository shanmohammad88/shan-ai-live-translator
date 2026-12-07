# Translation engine implementation status

**Updated:** 7 December 2026  
**Prototype:** 0.1.0  
**Repository:** shanmohammad88/shan-ai-live-translator

## Implemented

- Provider-independent translation pipeline.
- Hindi to Nepali and Nepali to Hindi text flow.
- Microphone capture in the browser, WAV upload, speech recognition, text translation, and generated MP3 speech.
- Browser-side conversion to PCM 16-bit, mono, 16 kHz WAV.
- FastAPI health and translation endpoints.
- Azure Speech and Google Cloud Translation adapters.
- Environment-variable configuration for provider credentials.
- API does not return or expose provider keys.
- Windows one-click launcher script.
- Automated tests with fake providers.
- GitHub Actions workflow for the engine tests.

## Automated test result

The first CI run failed because pytest did not include the engine folder in its Python import path. Added engine/pytest.ini to fix test discovery.

The latest CI run completed successfully: **6 passed, 1 warning**.

Run: https://github.com/shanmohammad88/shan-ai-live-translator/actions/runs/47787085116

These tests use fake providers. They verify the local pipeline and API shape, not actual cloud translation, real speech quality, the Windows launcher, or network latency.

## Required before a real speech test

1. Create an Azure AI Speech resource and obtain its key and region.
2. Enable the Google Cloud Translation API in a Google Cloud project and obtain a server-side API key.
3. Double-click engine/start_windows.bat once to create the local environment and engine/.env.
4. Add the credentials to engine/.env locally.
5. Start the launcher and test short Hindi and Nepali samples in both directions.

Do not commit engine/.env or put provider keys into the Android app, browser code, GitHub, or chat messages.

## Known limitations

- No Android app has been added yet.
- No continuous microphone streaming is implemented yet; each recording is uploaded as one WAV file.
- Audio input currently accepts PCM 16-bit, mono, 16 kHz WAV files up to 10 MB.
- Translation and speech synthesis run as separate provider calls; real latency remains unmeasured.
- No cellular-call audio access, Exotel bridge, or call-leg audio injection is implemented.
- Uploaded audio is written temporarily for recognition and removed after the request completes. No server-side audio archive is created by this prototype.

## Next development gate

Configure the cloud providers and test one Hindi recording and one Nepali recording. Compare transcripts and spoken output with human review, then measure recognition, translation, synthesis, and total end-to-end time. Only after this is stable should we add streaming audio frames.
