# Cloud/carrier telephony investigation — SHAN AI Live Translator

**Date:** 7 December 2026  
**Product:** Hindi ↔ Nepali live translation during ordinary telephone-number calls  
**Priority:** Investigate cloud/carrier integration before changing to a standalone VoIP product.

## User decision

The user approved investigating a cloud/carrier-based approach first if Nothing cannot provide OEM cellular-call audio integration.

## Core architecture

A cloud/carrier approach can process ordinary telephone-network calls only when the call is routed through a supported telecom gateway or SIP trunk. It cannot silently intercept arbitrary calls that arrive directly on the user's existing SIM.

Possible call flow:
1. Caller dials a supported service number, or an existing number is forwarded/ported where the operator and regulations permit.
2. Carrier/cloud telephony routes the call to the SHAN AI media service.
3. The service bridges the remote caller and the user's phone as two call legs.
4. The server receives each participant's audio separately, performs speech recognition and contextual Hindi/Nepali translation, synthesizes speech, and sends translated audio to the opposite leg.
5. User may control translation from an app/web control surface; a normal in-call T button on the native SIM call is not guaranteed in this architecture.

## Research findings

### India — Exotel

Exotel's official documentation describes:
- Virtual SIP trunking with inbound PSTN to SIP and outbound SIP to PSTN call flows.
- Indian PSTN access through Exotel's UL VNO/SIP trunking offering, including onboarding, KYC/CAF, DID mapping and IP whitelisting.
- Voicebot Applet bidirectional WebSocket streaming: Exotel streams caller audio to a WebSocket endpoint and accepts audio back for playback to the caller.
- Exotel's Voicebot media relay does not itself provide speech recognition or text-to-speech; the application must implement those.

References:
- https://docs.exotel.com/dynamic-sip-trunking/flow-and-api-configuration-guide-for-voice-ai-and-contact-centre-platforms
- https://docs.exotel.com/dynamic-sip-trunking
- https://support.exotel.com/support/solutions/articles/3000108630-working-with-the-stream-and-voicebot-applet
- https://developer.exotel.com/docs/agentstream/connect-voice-ai

**Important limitation:** A single Voicebot stream is documented for caller ↔ bot interaction. It does not by itself prove that Exotel supports a human-to-human bridged call with two independently accessible participant streams and translated audio routed to the opposite human. This must be explicitly confirmed with Exotel.

### Kuwait — Ooredoo Business

Ooredoo Kuwait publicly advertises SIP Trunk / SIP-T business voice services with scalable channels and IP voice connectivity:
- https://www.ooredoo.com.kw/portal/en/b2bOffConnSIPTrunkServices
- https://www.ooredoo.com.kw/portal/en/siptbusiness

This is evidence of a business SIP trunk product, not proof of API-enabled media streaming, two-leg call control, local number provisioning for this product, or permission to run a third-party consumer translation service. Ask Ooredoo Business for technical confirmation.

CITRA is Kuwait's telecom regulator; service and number use must be validated against applicable local requirements:
- https://www.citra.gov.kw/

## Critical technical questions for providers

1. Can we receive both inbound and outbound calls through a DID or existing number with supported call forwarding/porting?
2. Can the platform bridge a remote caller and a human recipient's normal mobile number as two call legs?
3. Can we obtain separate real-time media streams for both legs (not only a bot's caller-side stream)?
4. Can we inject generated speech into each opposite leg independently while preserving the original human-to-human conversation?
5. Can we mute/duck original speech during translated playback, support interruptions/barge-in, and avoid feedback loops?
6. Are inbound/outbound PSTN routes, caller ID, local numbers, KYC, call recording/consent, data residency, and commercial use permitted for this use case?
7. What are the per-minute rates, channel fees, setup costs, minimum commitment, and supported codecs/latency?

## Initial technical assessment

**Promising components exist; complete product feasibility is not yet confirmed.**

- Exotel is a candidate for an India pilot because its public docs describe India PSTN SIP connectivity and bidirectional media streaming.
- Ooredoo Business is a candidate for a Kuwait pilot because it advertises SIP trunking, but API/media-stream support remains unknown.
- The product should use a two-leg media bridge with separate audio per participant. Do not assume a generic Voicebot API provides this exact human-to-human translation mode.
- The original direct-SIM native in-call T button is not preserved automatically. A cloud-routed call may require a service number, call forwarding, or another provider-approved routing method and an app control surface.

## Recommended next milestone

Do not commit to a provider or incur costs yet. Send technical feasibility questions to Exotel and Ooredoo Business. Request written confirmation and a sandbox/trial before building the telephony adapter.

## User decision still needed

Choose the first country for the pilot:
- India (Exotel / Indian PSTN)
- Kuwait (Ooredoo Business / Kuwait SIP trunk)

Country choice determines the carrier, number routing, legal review, and test call setup.
