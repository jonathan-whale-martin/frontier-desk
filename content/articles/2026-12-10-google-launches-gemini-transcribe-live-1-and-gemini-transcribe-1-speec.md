---
title: Google launches Gemini Transcribe Live 1 and Gemini Transcribe 1 speech models
slug: 2026-12-10-google-launches-gemini-transcribe-live-1-and-gemini-transcribe-1-speec
date: '2026-12-10T22:55:07Z'
summary: Google DeepMind has announced two new Gemini audio transcription models,
  one built for real-time streaming and phone calls, the other for batch transcription
  of long recordings.
tags:
- Google
- New models
why_it_matters: Businesses building voice agents, call-centre tools or transcription
  pipelines now have access to newer Gemini speech models through the API and Google
  AI Studio.
sources:
- name: Google DeepMind
  url: https://deepmind.google/blog/accurate-robust-transcription-for-real-world-audio/
  title: Accurate, robust transcription for real-world audio
ai_drafted: true
---

Google DeepMind has announced Gemini Transcribe Live 1 and Gemini Transcribe 1, which it describes as its first Gemini Audio models using a new naming system. Both models support custom vocabularies of up to 1,000 terms.

Gemini Transcribe Live 1 is aimed at real-time streaming, voice agents and live phone calls, including 8kHz telephony. It supports 88 languages. Gemini Transcribe 1 is aimed at batch transcription of audio up to 8 hours long, with word-level timestamps. It supports 93 languages and can separate up to 8 speakers on recordings under 15 minutes.

Google said both models show accuracy gains over its previous transcription models. On Voice Arena, Gemini Transcribe Live 1 ranks first for streaming on word error rate and entity accuracy, and third for pre-recorded audio. On Artificial Analysis, Google reports a 2.6% streaming word error rate for Gemini Transcribe Live 1 and 2.2% non-streaming for Gemini Transcribe 1. These are Google's own benchmark claims, and the sources do not include independent verification beyond the named leaderboards.

Google also said Gemini Transcribe 1 processes pre-recorded audio around 30% faster than Gemini 3.5 Transcribe.

The models are available now via the Gemini API and Google AI Studio for developers, and are generally available in Gemini for business for enterprises. Google said they are also available in the Gemini app and on YouTube for automatic captions, with rollout on Chrome and Google Antigravity under way. Real-time voice platforms including Pipecat, Agora, LiveKit and Stream are reportedly integrating Gemini Transcribe Live 1.
