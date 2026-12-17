---
title: Google releases EmbeddingGemma for Biomedicine, an open medical embedding model
slug: 2026-12-17-google-releases-embeddinggemma-for-biomedicine-an-open-medical-embeddi
date: '2026-12-17T22:10:05Z'
summary: Google has released EmbeddingGemma for Biomedicine, an open, lightweight
  multimodal embedding model aimed at health AI developers. It maps medical images,
  clinical text and single-cell gene expression data into a shared embedding space.
tags:
- Google
- New models
why_it_matters: Developers building health AI tools can now download an open model
  designed to keep sensitive medical data on local or private infrastructure.
sources:
- name: Google AI blog
  url: https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/
  title: Introducing EmbeddingGemma for Biomedicine
ai_drafted: true
---

Google has released EmbeddingGemma for Biomedicine, an open, lightweight multimodal embedding model for health AI developers, according to a Google AI blog post.

The model maps medical images, clinical text and single-cell gene expression profiles into a shared embedding space. Developers can use it for search, classification, clustering and retrieval-augmented generation (RAG). It is designed to run on local workstations, hospital servers, offline devices or in the cloud, so patient data can stay inside an organisation's own infrastructure.

Google said the model has a 768-dimensional shared space, with 270 million parameters for text only or 440 million for text and images. It has an 8,192-token context window and compressed on-device versions starting under 200 MB, via LiteRT-LM.

Google said the model outperforms baselines on 32 of 33 primary biomedical benchmarks in its model card. These figures are company-reported and have not been independently verified in the sources provided.

When paired with MedGemma 2, Google said the model improved results across 10 clinical and multimodal RAG benchmarks. Crane AI Labs in Uganda is reportedly using it for offline, on-device search of clinical guidelines and referral notes.

The model is available on Hugging Face, the Gemini platform and Kaggle under the HAI-DEF Terms of Use. Google also published four interactive demos, which it describes as illustrative and not approved products.
