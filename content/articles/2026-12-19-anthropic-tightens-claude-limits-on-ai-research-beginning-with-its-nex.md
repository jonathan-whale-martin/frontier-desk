---
title: Anthropic tightens Claude limits on AI research, beginning with its next Opus
  model
slug: 2026-12-19-anthropic-tightens-claude-limits-on-ai-research-beginning-with-its-nex
date: '2026-12-19T05:20:36Z'
summary: Anthropic is widening its safeguards on Claude's use in AI research. Its
  next Opus model will refuse pretraining research, and changes to how it trains public
  models aim to slow their gains in LLM research and development.
tags:
- Anthropic
- New models
why_it_matters: Businesses that use Claude for LLM training or closely related model
  work may see requests blocked or redirected to an earlier model, so they should
  plan for visible fallbacks.
sources:
- name: Anthropic
  url: https://www.anthropic.com/news/expanding-safeguards-ai-research
  title: Expanding our safeguards on AI research
ai_drafted: true
---

Anthropic is broadening the safeguards that govern how Claude can be used for AI research. In a post by co-founder and Responsible Scaling Officer Sam McCandlish, the company said its next Opus model will block research into pretraining, the initial phase of building large language models (LLMs).

Since the release of Claude Fable 5.2, Anthropic has also adjusted how it trains publicly available models. The aim is to slow how fast each new release gets better at LLM research and development. According to the company, both steps are meant to stop these models moving far beyond what Claude Opus 5.5 can do in this field.

The blocks will be visible to users. When one applies, the work falls back to an earlier Claude model automatically within Anthropic's apps, while API developers can choose to opt in. By default the blocks cover every user. Anthropic concedes they may catch legitimate work, particularly work tied to LLM training.

Coding and machine-learning projects built on non-language models, such as financial forecasting or fraud detection tools, are not affected, the company said.

The reasoning centres on compute multipliers, algorithmic gains that cut the computing power required to train a model. Anthropic argues they could spread rapidly and let more developers build capable systems, creating risks such as dangerous models proliferating and progress escaping human oversight.

Anthropic also admitted that a June safeguard reduced the quality of Claude's answers without informing users. McCandlish called the decision to trigger it silently the wrong one. The company expects the new policy to be unpopular and says it has already frustrated some customers.
