# CMF Phone 1 / Nothing OS — OEM integration research

**Research date:** 7 December 2026  
**Target handset:** CMF Phone 1, model A015  
**OS reported by user:** Android 16  
**Exact build:** Not yet provided by user

## Confirmed Android platform constraint

Android's official documentation says:

- `CAPTURE_AUDIO_OUTPUT` is not for third-party applications.
- Capturing `VOICE_UPLINK` or `VOICE_DOWNLINK` requires that privileged permission.
- During an active voice call, an ordinary app does not receive the call audio. Android documents call-audio capture for a privileged, pre-installed app holding `CAPTURE_AUDIO_OUTPUT`.

Official references:
- https://developer.android.com/reference/android/Manifest.permission#CAPTURE_AUDIO_OUTPUT
- https://developer.android.com/media/platform/sharing-audio-input
- https://developer.android.com/reference/android/media/MediaRecorder.AudioSource

This prevents a normal sideloaded/Play Store app from implementing the required two-way cellular-call audio path using public APIs alone.

## CMF Phone 1 software identification

The user's screenshot confirms:
- Model number A015
- Android version 16

Nothing Community has an official firmware changelog thread for the CMF Phone 1's Nothing OS 4.0 / Android 16 release:
- https://nothing.community/d/50171

Nothing Community also has an official changelog thread for CMF Phone 1 Nothing OS 4.1 / Android 16:
- https://nothing.community/d/56304

The screenshot does not show the installed Nothing OS build string. The exact build remains to be collected from Settings > About phone > Software info (or the Software version page, depending on the menu layout).

## OEM escalation route

Nothing's official business enquiry page lists **business@nothing.tech** for business, collaboration, or sales enquiries:
- https://intl.nothing.tech/pages/business-enquiry

No public documentation was found establishing that Nothing offers third-party developers a supported way to obtain privileged telephony audio permissions or system-app status on retail CMF Phone 1 devices.

Therefore:
- Contacting Nothing is a possible escalation route, not evidence that access will be granted.
- A normal app cannot grant itself `CAPTURE_AUDIO_OUTPUT`.
- Default dialer status alone does not establish privileged audio access.
- Even if RX/TX capture were granted, outbound synthesized-audio injection into the carrier call must be confirmed separately.

## Questions for Nothing

1. Does Nothing offer an OEM partnership or system-privileged integration programme for a third-party application requiring real-time cellular-call audio processing?
2. Can a signed/preloaded system application on CMF Phone 1 access cellular call RX and TX audio using supported APIs?
3. Is there a supported interface to inject generated audio into the outgoing cellular call uplink?
4. Is such integration possible on retail A015 devices, or only on custom firmware / engineering builds?
5. What security, privacy, consent, regulatory, and commercial requirements apply?

## Current feasibility assessment

**Status: NOT PROVEN / HIGH RISK.**

Android public APIs do not provide the required ordinary-app call-audio capture access. An OEM/system integration or carrier-side solution would be needed for the original seamless cellular-call product, and no such access has yet been confirmed for this handset.

Do not begin the full in-call translation implementation until both call RX capture and TX injection have a supported path.

## Next actions

- [ ] User provides exact Nothing OS build string.
- [ ] Prepare and send an OEM technical enquiry to Nothing business contact.
- [ ] Obtain written confirmation of supported RX capture and TX injection options, if any.
- [ ] If Nothing cannot support it, evaluate carrier/network integration separately.
- [ ] Discuss any VoIP alternative with the user before changing the product requirement.
