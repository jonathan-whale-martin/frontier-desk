---
title: Google DeepMind unveils Gemini Live 1 and Gemini Live Duplex 1 for real-time
  voice and video talks
slug: 2026-12-16-google-deepmind-unveils-gemini-live-1-and-gemini-live-duplex-1-for-rea
date: '2026-12-16T21:08:22Z'
summary: 'Google DeepMind has released two audio and video conversation models: Gemini
  Live 1, aimed at production voice agents, and Gemini Live Duplex 1, a full-duplex
  model that can see, listen and speak simultaneously. Developers can test both in
  Google AI Studio.'
tags:
- New models
- Google
why_it_matters: Businesses building voice agents may find the caching discount and
  multilingual task-completion figures relevant, though these are the company's own
  benchmark results and should be checked against their own use cases.
sources:
- name: Google DeepMind
  url: https://deepmind.google/blog/introducing-gemini-live-duplex-1-and-gemini-live-1/
  title: Pushing the frontier of natural conversations with Gemini Live 1 and Gemini
    Live Duplex 1
ai_drafted: true
---

Google DeepMind has launched Gemini Live 1 and Gemini Live Duplex 1, two models designed for natural, real-time audio and video exchanges, according to the company's blog.

Both models build on an upgraded version of its Gemini 4 Live model, offering warmer, more expressive voices along with real-time video and screen comprehension.

Gemini Live 1 is built for production voice agents operating at scale. It works across more than 70 languages and over 2,000 voices. Its task completion rate on Tau-Bench 3.0 Voice rose to 88.0%, compared with 79.2% for the previous model. It can also narrate smoothly while carrying out multi-step tool calls.

Gemini Live Duplex 1 is the first full-duplex model from the company, meaning it can see, listen and talk at once. It is mainly tuned for English and supports over 2,000 voices. It can give short listening cues, such as "mm-hmm," and can interrupt when it has something to add. The company reports an average score of 88.4% on Full-Duplex-Bench v1.5.

On the Artificial Analysis Speech-to-Speech Index, Google DeepMind says Gemini Live Duplex 1 ranks first overall and Gemini Live 1 ranks third. Both models support implicit context caching, which gives a 95% discount on cached input tokens.

The company has also introduced LiveAV-Bench, a benchmark that tests real-time audio and video conversation together.

Developers can try both models in Google AI Studio and build with them through the Live Interactions API. Gemini Live 1 is also rolling out now in the Gemini app on mobile. Every audio stream from the models includes an imperceptible SynthID watermark.
