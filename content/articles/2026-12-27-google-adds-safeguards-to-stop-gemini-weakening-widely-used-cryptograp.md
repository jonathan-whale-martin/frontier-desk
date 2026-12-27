---
title: Google adds safeguards to stop Gemini weakening widely used cryptography
slug: 2026-12-27-google-adds-safeguards-to-stop-gemini-weakening-widely-used-cryptograp
date: '2026-12-27T22:21:55Z'
summary: Google is revising its generative AI policy and its newest Gemini models
  to block uses that would undermine widely used cryptography, amid worries about
  threats to online encryption.
tags:
- Google
- Security
- New models
why_it_matters: Developers and security teams relying on Gemini may hit refusals on
  some cryptography-related tasks, though routine post-quantum migration and secure
  coding work should remain possible.
sources:
- name: TechCrunch AI
  url: https://techcrunch.com/2026/12/27/google-says-its-adding-guardrails-to-prevent-gemini-from-weakening-cryptography/
  title: Google says it’s adding guardrails to prevent Gemini from weakening cryptography
ai_drafted: true
---

Google has announced new guardrails meant to stop its latest Gemini AI models being turned against cryptographic systems in common use, according to a TechCrunch AI report.

The company said the measures came out of "extensive discussions with defenders and engagement with the U.S. government". Its generative AI policy now spells out that using its models to lower the security of widely used cryptography is off-limits.

Google is also changing its newest Gemini models, beginning with Carbon and Neon, so they cannot be used to undermine the mathematical assumptions behind cryptography or to shrink the gap between complexity classes in ways that affect it.

According to Google, the restrictions should touch only a narrow set of very specific requests. Users should still be able to migrate code to post-quantum cryptography and to build security features using cryptographic libraries.

Google conceded that Gemini may sometimes refuse requests it should accept, and said it will keep tuning its safeguards to cut down on these false positives.

The move comes after a period of unease over encryption. Research from Anthropic and OpenAI flagged flaws in parts of the cryptography that secures the internet, though both said these were not an immediate danger to the public. That news reportedly triggered a sell-off in bitcoin and other cryptocurrencies. Separately, the NSA and other government agencies urged tech firms to work with officials on upgrading digital infrastructure, and a group including Amazon, Apple, Google, Microsoft and OpenAI said it was working to speed up the shift to post-quantum cryptography.
