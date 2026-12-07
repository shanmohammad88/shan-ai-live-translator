# Draft OEM technical enquiry — CMF Phone 1 cellular-call audio integration

**To:** business@nothing.tech  
**Subject:** Technical/OEM integration enquiry — CMF Phone 1 (A015), Nothing OS 4.1

Hello Nothing Business / Partnerships Team,

I am evaluating a Hindi ↔ Nepali live translation application for Android and would like to understand whether Nothing offers a supported OEM or system-integration route for real-time translation during ordinary SIM/carrier phone calls.

Target test device:
- Device: CMF Phone 1
- Model: A015
- Android: 16
- Nothing OS: 4.1
- Build: Tetris-B4.1-261028-1606

The required user experience is:
1. A user receives or makes a normal cellular call using the phone's SIM.
2. The user taps a Translate control during the call.
3. The remote caller's speech is captured for speech recognition and Hindi translation.
4. The local user's reply is captured, translated into Nepali, and played into the outgoing cellular-call audio path.
5. Translation runs continuously in both directions until disabled.

Could you please advise:

1. Does Nothing have an OEM partnership or developer programme for third-party applications requiring privileged cellular-call audio processing?
2. Is there a supported API or system-app integration for access to both incoming (downlink/RX) and outgoing (uplink/TX) cellular-call audio?
3. Is there a supported mechanism to inject generated speech into the outgoing cellular-call audio path?
4. Is this possible on retail CMF Phone 1 devices, or only through a custom firmware / preloaded privileged system application?
5. What technical, security, privacy, consent, regulatory, and commercial requirements would apply?
6. Is there a relevant engineering or partnerships contact with whom we could discuss a small proof of concept?

We understand that ordinary third-party Android applications are restricted from using privileged call-audio capture permissions. We are not seeking to bypass Android security controls; we are asking whether Nothing can provide a supported OEM-approved integration route.

Thank you for your guidance.

Regards,  
SHAN AI Live Translator Project
