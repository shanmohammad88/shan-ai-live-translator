# SHAN AI Live Translator

An Android application concept for continuous, two-way Hindi ↔ Nepali speech translation during ordinary cellular phone calls.

## Product goal

A user answers a normal cellular call and taps **T / Translate** once. While translation is enabled:

- Nepali spoken by the remote caller is translated and spoken in Hindi to the local user.
- Hindi spoken by the local user is translated and spoken in Nepali to the remote caller.
- Translation continues automatically until disabled or the call ends.

Version 1.0 supports Hindi and Nepali only. The architecture should allow additional languages in later versions.

## Critical feasibility constraint

This product requires access to both directions of cellular-call audio:

1. Downlink: audio received from the remote caller.
2. Uplink: local microphone audio sent to the remote caller.
3. Audio routing: translated speech must be played to the local user and injected into the remote call audio stream in the opposite direction.

Ordinary third-party Android applications are generally restricted from capturing or injecting cellular-call audio through public APIs. A custom in-call screen or default-dialer role does not by itself grant these privileges.

**Do not assume the core cellular-call feature is possible on a stock phone.** The first engineering milestone is a technical feasibility investigation on the target device (initial test device: CMF Phone 1 running Android 16). Investigate supported Android APIs, device/OEM capabilities, and any system-privileged or carrier-supported integration paths before building the full product.

If stock Android blocks the required audio access, document the limitation and viable alternatives. Do not silently replace the product with VoIP; that would be a separate fallback requiring the user's approval.

## Development roadmap

### Milestone 0 — Cellular-call audio feasibility
- Record device model, Android version, build fingerprint, and available telephony capabilities.
- Review current Android restrictions and supported APIs.
- Determine whether both call-audio directions can be accessed and whether translated audio can be routed back into the call.
- Produce a written go/no-go report before investing in the full application.

### Milestone 1 — Android app foundation
- Kotlin, Android Studio, Gradle, and a maintainable app architecture.
- Basic app shell and settings.
- Hindi ↔ Nepali language configuration.
- No claim of cellular-call integration until verified.

### Milestone 2 — Translation engine prototype
- Streaming speech recognition for Hindi and Nepali.
- Context-aware translation.
- Natural speech synthesis.
- Low-latency, interruption-aware conversation handling.
- Optional subtitles.

### Milestone 3 — Call experience
- In-call Translate toggle, if supported by a verified telephony integration path.
- Continuous two-way translation while enabled.
- Preserve ordinary call controls.
- Clear status and error handling.

### Milestone 4 — Testing and release preparation
- Test real conversations, noise, accents, interruptions, latency, battery use, and network loss.
- Add privacy disclosures, consent, and secure handling of audio.
- Build and test release APKs.

## Engineering principles

- Prove the hardest technical assumption first.
- Keep Hindi and Nepali as the only V1.0 language pair.
- Design language support to be extensible for future versions.
- Never store call audio by default.
- Do not promise compatibility across Android devices until tested.
- Keep commits small and document what has actually been tested.

## Initial target device

- Device: CMF Phone 1
- Android version reported by user: Android 16

Device details should be verified from the actual test handset before implementation.
