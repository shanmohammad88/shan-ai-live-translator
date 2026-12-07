# India pilot — Exotel two-leg media feasibility

**Date:** 7 December 2026  
**Project:** SHAN AI Live Translator  
**Scope:** Ordinary Indian PSTN/mobile calls routed through Exotel, with Hindi ↔ Nepali translated speech in both directions.

## Executive result

Exotel's public documentation confirms useful building blocks:
- Programmable Connect can connect an inbound caller to a destination phone number as a second call leg.
- Programmable Connect documents dual-channel call recording.
- Voicebot Applet supports bidirectional WebSocket audio with audio returned by the application played to the caller.
- Exotel documents SIP trunk connectivity for India using SIP signalling and RTP media.

**The required live translation capability is not yet proven.** Public docs do not establish that Exotel exposes separate, simultaneous live media from both human participants and lets the application inject audio independently into the opposite human's leg while preserving the bridged conversation.

Do not begin production telephony development or pay for a commercial plan until Exotel answers the questions in this report and provides a test environment.

## Evidence from Exotel documentation

### 1. Programmable Connect: human-to-human call bridge

Exotel's Programmable Connect dynamic URL documentation describes:
- An inbound call with a first leg and a dialled destination as the second leg.
- Destination numbers supplied in E.164 format.
- Configurable outgoing phone number, subject to Exotel account and telecom-circle restrictions.
- Optional dual-channel recording using `"recording channels": "dual"`.
- A configurable maximum conversation duration.

This establishes a documented human call-connect/bridge workflow. It does not establish live media access or live audio injection.

Reference: https://docs.exotel.com/voice-apis/programmable-connect-working-with-connect-applet-dynamic-url

### 2. Voicebot Applet: bidirectional audio to a bot

Exotel's Stream/Voicebot documentation states that:
- A Voicebot Applet connects to a customer WebSocket endpoint.
- Exotel sends caller media to the endpoint.
- The endpoint can return media which Exotel plays to the caller.
- Messages include Connected, Start, Media, DTMF, Stop, and (for bidirectional streams) Mark and Clear.
- Audio payloads are raw/slin 16-bit, 8 kHz, mono PCM in base64; the same format is expected for audio sent back.
- The applet supports configurable 8, 16, and 24 kHz sample rates.
- Bidirectional streaming applet availability may need to be enabled for an account.

Reference: https://support.exotel.com/support/solutions/articles/3000108630-working-with-the-stream-and-voicebot-applet

**Limitation:** This is described as caller-to-bot and bot-to-caller media. It is not evidence of two independently streamed human call legs.

### 3. SIP trunk: potential custom media route

Exotel's Dynamic SIP Trunking network/firewall documentation describes:
- SIP signalling for call control.
- RTP/SRTP media over UDP.
- Domestic India SIP edge endpoints and inbound signalling.
- India media IP pools and RTP port ranges.

Reference: https://docs.exotel.com/dynamic-sip-trunking/network-and-firewall-configuration

**Limitation:** SIP/RTP connectivity is a building block, not confirmation that Exotel will provide the required two-leg PSTN bridge, media anchoring, and per-leg injection permissions for this product.

## Required provider confirmation — blocking questions

Exotel must answer these in writing:

1. Can Exotel connect two ordinary Indian PSTN/mobile participants in one bridged call using Programmable Connect, with the application controlling the call?
2. During that live call, can Exotel stream participant A's live inbound audio separately from participant B's live inbound audio, simultaneously, in real time?
3. Does Exotel provide distinct stream identifiers or leg identifiers for each participant, with clear mapping to A and B?
4. Can our server send generated audio only to participant A, without sending it to B, and separately send generated audio only to participant B?
5. Can original speech be muted, ducked, or otherwise controlled independently on each leg during translated playback?
6. Does this require two Voicebot Applets, a special multi-leg media API, SIP trunking with our own B2BUA/media server, or a custom enterprise integration?
7. If SIP trunking is recommended, can Exotel anchor both PSTN legs through our SIP server and permit bidirectional RTP for each leg? Are there restrictions on media re-origination, transcoding, bridging, or audio injection?
8. Can the call remain connected while media streams are attached/detached and translation is toggled during the call?
9. Which call-control APIs and events are available for answer, bridge, hangup, transfer, DTMF, and failure recovery?
10. Are Indian mobile numbers supported as destinations for this use case? What caller-ID, circle, KYC/CAF, number allocation, and forwarding restrictions apply?
11. Is a developer sandbox or low-cost trial available with two Indian test numbers and test access to the required media features?
12. What are setup charges, DID rental, inbound/outbound per-minute rates, channel charges, minimum commitment, and any media-streaming/recording charges?
13. What consent, announcement, recording, retention, data-location, and security requirements apply when real-time speech is processed by our server?
14. Is this permitted as a third-party consumer-facing live translation service, or is the offering restricted to enterprise contact-centre/voicebot use cases?

## Acceptance test for the pilot

Do not mark the provider as feasible until all of these pass in a provider-approved test environment:

- A calls the Exotel number; Exotel dials B's ordinary mobile number and bridges the two.
- The server receives separate live audio streams for A and B at the same time.
- A speaks Hindi; B hears Nepali generated audio, and A does not hear an unwanted duplicate.
- B speaks Nepali; A hears Hindi generated audio, and B does not hear an unwanted duplicate.
- Translation can be toggled on/off without dropping the call.
- Interruptions, silence, overlapping speech, DTMF, packet loss, reconnects, and hangup are handled safely.
- Measure end-to-end translation latency, intelligibility, audio clipping, echo, and dropped audio over a representative set of calls.
- Verify consent/announcement, call-detail records, retention, and approved data processing.

Suggested initial engineering targets (our targets, not Exotel guarantees):
- Median end-to-end translated speech latency: 1.5 seconds or less.
- 95th percentile latency: 2.5 seconds or less.
- No cross-leg leakage of the original speaker's audio caused by our media routing.
- Graceful fallback to the original call if translation service fails.

## Current decision

**Status: Conditional / unverified.** Exotel is a credible India pilot candidate because call bridging, bot streaming, and SIP trunk components are documented. The exact dual-human-leg live media and independent translated-audio injection requirement remains a blocking unknown.

Next action: send the technical questions to Exotel's solution engineering team and request a written architecture recommendation plus a test account. No paid commitment yet.
