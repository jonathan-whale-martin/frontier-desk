---
title: Google DeepMind adds safeguards to stop Gemini being used to break cryptography
slug: 2026-12-27-google-deepmind-adds-safeguards-to-stop-gemini-being-used-to-break-cry
date: '2026-12-27T22:21:55Z'
summary: Google DeepMind said it has started rolling out safeguards on its latest
  Gemini models to prevent their use for breaking widely used cryptographic schemes.
tags:
- Google
- Security
- New models
why_it_matters: Users of Gemini for security or research work may occasionally hit
  refusals on cryptography-related requests, though DeepMind says defensive and educational
  uses should continue.
sources:
- name: Google DeepMind
  url: https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/
  title: Dedicated cryptanalysis safeguards for Gemini
ai_drafted: true
---

Google DeepMind has started rolling out safeguards on its latest Gemini models, which it names as Carbon and Neon, to stop the models being used to break widely used cryptographic schemes.

The company said the guardrails also target attempts to weaken the hardness assumptions underlying cryptography, or to narrow the gap between computational complexity classes in ways that affect cryptography.

DeepMind said it will update its Generative AI Prohibited Use Policy to state explicitly that using its models to reduce the security of widely used cryptography is prohibited.

The move follows a 2 December advisory from the US National Security Agency, the Cybersecurity and Infrastructure Security Agency, and the Office of the National Cyber Director, which urged an accelerated migration to post-quantum encryption. DeepMind said it joined seven other AI labs and internet companies in pledging support for that transition.

According to DeepMind, the safeguards are meant to affect only a limited number of very specific requests. Defenders can still use Gemini to move their code to post-quantum cryptography, use cryptographic libraries, and carry out routine security work. Educational study of cryptography and cryptanalysis algorithms remains supported, as does generating and checking mathematical proofs.

DeepMind acknowledged that the guardrails may sometimes refuse legitimate dual-use requests, and said it is refining them to reduce false positives.

The source is a DeepMind blog post dated 27 December 2026. The post does not give further detail on how the safeguards work.
