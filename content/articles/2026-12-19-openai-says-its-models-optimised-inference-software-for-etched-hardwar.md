---
title: OpenAI says its models optimised inference software for Etched hardware
slug: 2026-12-19-openai-says-its-models-optimised-inference-software-for-etched-hardwar
date: '2026-12-19T21:24:52Z'
summary: OpenAI said its models wrote and tuned inference software for Etched chips,
  an architecture absent from their training data, with gains on prefill and decode
  workloads.
tags:
- OpenAI
- New models
why_it_matters: The results suggest AI tools may shorten the time needed to optimise
  software for new AI chips, though these are early, company-reported figures.
sources:
- name: OpenAI
  url: https://openai.com/index/faster-inference-with-etched
  title: From better models to faster inference with Etched
ai_drafted: true
---

OpenAI said it worked with Etched to show its models can automatically develop and optimise inference software for a hardware architecture that was not in their training data.

Given documentation for Etched's programming model and architecture, OpenAI said its models produced a numerically accurate Gated MLA kernel for Kimi-K3 and optimised it to 97% of roofline in 28 hours. Roofline is an estimate of the performance ceiling given a chip's compute and memory-bandwidth limits.

The company also reported improvements to models that were already optimised by expert kernel engineers and AI agents. Starting from a Kimi-K3 implementation, its models increased prefill throughput per chip by 14.2% in 30 hours, with outputs scoring above 0.999 on cosine similarity against the original.

For DeepSeek-V3.1 671B, OpenAI said decode performance improved by 27% at concurrency C=1, 49% at C=16 and 116% at C=256. A Kimi KDA Decode kernel at concurrency 8 improved by 21.25% over the engineer-optimised baseline.

OpenAI described the results as early. It said it will continue working with Etched as the company scales its first-generation system into mass production. The source is a company blog post, and the figures are OpenAI's own measurements; no independent verification is included in the source.
