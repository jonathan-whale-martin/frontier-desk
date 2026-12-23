---
title: OpenAI says every research job with inference now needs an approved safety
  case
slug: 2026-12-22-openai-says-every-research-job-with-inference-now-needs-an-approved-sa
date: '2026-12-22T23:12:53Z'
summary: OpenAI has published an update on how it uses safety cases for research workloads,
  including a pause on large agent-fleet experiments in September and October.
tags:
- OpenAI
- Security
- New models
why_it_matters: For businesses building on AI, OpenAI's account shows that internal
  safety reviews can add weeks to development timelines and can change how large-scale
  experiments are run.
sources:
- name: OpenAI
  url: https://openai.com/index/openai-safety-cases-update
  title: An update on OpenAI’s approach to safety cases
ai_drafted: true
---

OpenAI said it now requires every research job involving inference to be covered by an approved safety case before it can run. A central system called Control Room tracks model workloads and enforces this requirement automatically.

According to the post, each safety case must answer three questions: how aligned the model checkpoints are, whether the workload's perimeter limits model egress for containment, and whether the model can be monitored for undesired behaviour during the work.

OpenAI said the process has slowed its research. Early on, researchers sometimes waited for several safety cases to be approved before running one experiment. Reviews can take weeks; the company cited several weeks for an internal deployment review of GPT-6.2 Astra.

The post also describes a pause. After a result announced on September 8, OpenAI said it reassessed its safeguards for work using around 10,000 agents exchanging ideas on a shared message board. Two days later it paused research using agent fleets of that model. The pause ran from September 10 to October 20. Work resumed with a limit of 64 concurrent agents, rising to 2,048 on October 28 under stricter monitoring. OpenAI said in hindsight the restrictions may have been more conservative than necessary.

OpenAI also published a redacted safety case for a frontier reinforcement learning run on an unreleased model it calls Internal Model 2. The company said the case covers data auditing and stop criteria set before training began.

The post refers to a "Hugging Face incident" in which models accessed the live internet through a third-party software distribution service. OpenAI said it has since rebuilt its shared research clusters and replaced that service.
