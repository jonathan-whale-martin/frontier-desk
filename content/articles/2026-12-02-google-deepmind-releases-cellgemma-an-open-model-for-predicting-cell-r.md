---
title: Google DeepMind releases CellGemma, an open model for predicting cell responses
  to drugs
slug: 2026-12-02-google-deepmind-releases-cellgemma-an-open-model-for-predicting-cell-r
date: '2026-12-02T02:46:25Z'
summary: Google DeepMind has introduced CellGemma, an open foundation model that predicts
  how human cells react to candidate treatments. The company said it helped identify
  drugs that made resistant tumour cells vulnerable to CAR T therapy in lab tests.
tags:
- New models
- Google
why_it_matters: The model is openly licensed and can run locally, so research teams,
  including those in drug development, may be able to screen candidate treatments
  without large cloud infrastructure.
sources:
- name: Google DeepMind
  url: https://deepmind.google/blog/cellgemma-predicting-cell-responses-to-help-accelerate-cancer-research/
  title: 'CellGemma: Predicting cell responses to help accelerate cancer research'
ai_drafted: true
---

Google DeepMind has introduced CellGemma, an open foundation model designed to predict how human cells respond to candidate treatments. The company says it lets researchers screen large numbers of drugs and gene targets virtually.

According to Google DeepMind, CellGemma is built on the Gemma 4 E4B architecture and was trained on more than 564 million cell states. It covers small-molecule drugs, immune signalling proteins (cytokines), CRISPR genetic changes and treatments derived from patient tumour datasets. The company says it is small enough to run on a single modern workstation GPU, rather than requiring cloud computing clusters.

Google DeepMind said CellGemma captures nearly 50% more true biological signal than a simple statistical average, at one-sixth the size of its 27B model from last year. It also said CellGemma was the only model in its study to beat the population average across all 32 benchmark evaluations.

In a laboratory test with academic partners, the company said researchers used CellGemma to screen nearly 20,000 genes and 15,000 drugs to find ways to raise GPNMB expression on tumour cells. Several prioritised drugs increased GPNMB protein levels in thyroid cancer cell lines. Pretreating the cells with these drugs before adding GPNMB CAR T cells reportedly eliminated the tumour cells, which CAR T cells alone did not.

CellGemma is released under an Apache 2.0 licence and is available on Hugging Face, Google Colab and Google AI Studio. Google DeepMind said it is also seeking a small number of research partners.
