---
title: Google DeepMind unveils CANOS-PST and CANOS-Switch to relieve grid congestion
slug: 2026-12-11-google-deepmind-unveils-canos-pst-and-canos-switch-to-relieve-grid-con
date: '2026-12-11T15:15:15Z'
summary: Google DeepMind has introduced two machine learning models that aim to help
  grid operators reroute power around bottlenecks in milliseconds. In its own simulations,
  the models matched or came close to slower traditional optimisers.
tags:
- Google
why_it_matters: For businesses and people following AI in energy, these are research
  models tested in simulation only, and they are not yet in use by grid operators.
sources:
- name: Google DeepMind
  url: https://deepmind.google/blog/canos-pst-and-canos-switch-easing-power-grid-congestion/
  title: Easing power grid congestion
ai_drafted: true
---

Google DeepMind has introduced two machine learning models, CANOS-PST and CANOS-Switch, designed to help grid operators relieve power congestion much faster than traditional tools.

Congestion occurs when power lines carry more than their limit, forcing operators to adjust power plant output, which is costly. The company cited U.S. grid congestion costs above $17 billion in 2025 and estimated European congestion management at €8.9 billion in 2024.

The two models work on different hardware. CANOS-PST sets phase-shifting transformers to steer power flow. CANOS-Switch opens or closes switches within substations to change how the grid is connected. Both take a snapshot of the grid and predict physically valid control settings.

In simulations based on realistic networks, DeepMind said CANOS-PST cut total line overloads by 31% on a network with over a thousand substations, matching a traditional optimiser but 2–3 orders of magnitude faster. On a network with 15 switches, CANOS-Switch cut overloads by 21%, compared with 10% for a fast approximate solver and 20% for a slower, accurate optimiser.

DeepMind said the models are not yet ready for control rooms. They must first be evaluated by domain experts through offline testing and comparison with live operations. The models control PSTs and switches separately, and real control rooms coordinate multiple equipment types together, which the company describes as a next step.

The results are from simulations and synthetic datasets, not live grid deployments.
