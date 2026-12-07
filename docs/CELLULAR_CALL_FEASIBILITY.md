# Cellular-call audio feasibility — initial findings

**Status:** Initial research complete; device-level validation and OEM investigation remain open.  
**Target device:** CMF Phone 1, Android 16 (user-reported).  
**Decision:** Do not start full cellular-call integration on the assumption that a normal third-party app can access both call audio directions.

## Product requirement under test

For a normal SIM/carrier call, the app must:

1. Receive the remote caller's speech (downlink / RX).
2. Capture the local user's speech (microphone / uplink / TX).
3. Play translated speech locally.
4. Route translated speech into the outgoing cellular call so the remote caller hears it.
5. Do this continuously after the user taps Translate once.

Capturing the microphone alone is not sufficient. The remote caller's audio must also be available, and synthesized translation must be injected into the call's outgoing audio path.

## Official Android documentation findings

### 1. Cellular call audio capture is privileged

Android's `MediaRecorder.AudioSource` reference documents `VOICE_CALL`, `VOICE_UPLINK`, and `VOICE_DOWNLINK` as call-audio sources. It states that capture requires `Manifest.permission.CAPTURE_AUDIO_OUTPUT`, which is reserved for system components and is not available to third-party applications.

Source: https://developer.android.com/reference/android/media/MediaRecorder.AudioSource

### 2. The permission is not for third-party apps

Android's manifest permission reference describes `CAPTURE_AUDIO_OUTPUT` and explicitly says it is not for use by third-party applications.

Source: https://developer.android.com/reference/android/Manifest.permission#CAPTURE_AUDIO_OUTPUT

### 3. Android audio-input sharing rules

The Android audio-input sharing guide says that during a voice call, the call always receives audio. An ordinary app can capture call audio only in specified privileged circumstances, such as being a pre-installed privileged app with `CAPTURE_AUDIO_OUTPUT`; the documented call sources are `VOICE_UPLINK` and `VOICE_DOWNLINK`.

Source: https://developer.android.com/media/platform/sharing-audio-input

## Initial conclusion

A regular Play Store / sideloaded third-party app cannot rely on public Android APIs to capture both sides of a cellular call. Becoming the default dialer or implementing an in-call screen does not, by itself, grant the privileged audio permission.

The official documentation above establishes the capture restriction. It does not establish a public API for injecting generated translated speech into the carrier call's uplink. That outbound audio-routing requirement must be separately validated with an OEM/system integration path.

## Feasibility paths to investigate

1. **OEM/system integration:** Ask Nothing/CMF whether a signed, pre-installed/system-privileged integration is available to a commercial application. Do not assume this will be granted.
2. **Carrier/network integration:** Investigate whether a carrier-supported call-processing or media service can provide a compliant path. This may require carrier agreements and is not a simple phone-only app.
3. **Separate VoIP product:** Keep as an explicitly separate fallback only if the user approves; it does not satisfy the original normal-cellular-call requirement.
4. **Hardware/accessory-assisted experiment:** Investigate only as a clearly labelled prototype; do not claim it provides seamless in-call T-button integration until proven.

## Next validation tasks

- [ ] Confirm exact device model, Android build number, and security patch on the CMF Phone 1.
- [ ] Review Nothing/CMF developer or OEM partnership options for privileged telephony audio access.
- [ ] Determine whether a supported system/OEM path exists for both RX capture and TX injection.
- [ ] Record a clear go/no-go decision for the original cellular-call experience.
- [ ] Only after an approved audio path is identified, implement a minimal Android proof of concept.

## Guardrails

- Do not attempt to bypass Android permission enforcement, root protections, or carrier security.
- Do not request broad permissions without a clear need.
- Do not record or retain call audio by default.
- Obtain appropriate consent and provide transparent privacy controls.
- Do not market the app as supporting normal cellular calls until end-to-end two-way translated audio is demonstrated on real devices.
