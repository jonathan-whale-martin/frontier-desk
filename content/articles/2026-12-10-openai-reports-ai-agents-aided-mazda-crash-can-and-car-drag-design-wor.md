---
title: OpenAI reports AI agents aided Mazda crash-can and car-drag design work
slug: 2026-12-10-openai-reports-ai-agents-aided-mazda-crash-can-and-car-drag-design-wor
date: '2026-12-10T03:12:19Z'
summary: OpenAI said it worked with Mazda's aerodynamics and crash safety teams to
  test whether its Astra model could help with vehicle engineering, using simulations
  to search for better designs.
tags:
- OpenAI
- New models
why_it_matters: The work suggests AI agents may speed up simulation-based design in
  engineering, though the results are company-reported findings from research rather
  than production deployments.
sources:
- name: OpenAI
  url: https://openai.com/index/mazda-openai-automotive-design-astra
  title: How Mazda and OpenAI are rethinking automotive design with Astra
ai_drafted: true
---

OpenAI has published an account of its work with Mazda on using AI in automotive engineering, using a model it calls Astra.

On crash safety, OpenAI said Astra was asked to shape a crash can, the component behind the bumper that crumples to absorb energy. Working with Mazda's design guidelines, Astra reportedly explored shapes in Siemens NX and ran crash simulations. After dozens of iterations, OpenAI said the resulting design absorbed nearly twice as much energy as the starting rectangular blank in simulation, while weighing less and transmitting the same peak force.

On aerodynamics, Astra reshaped a panel at the nose of the car. OpenAI said it found a design with a 12.8% lower local pressure deficit than the production panel. However, Mazda's later whole-car simulations in STAR-CCM+ showed total drag increased, because airflow from the nose disturbed the wake at the rear. OpenAI said this prompted work using teams of AI agents to optimise a 2017 Mazda CX-5. According to OpenAI, one combined design was estimated to have 9.3% lower drag than the baseline in a longer OpenFOAM simulation.

OpenAI also said simulation time had become the main bottleneck. In tests on the open-source DrivAerML dataset, it said Astra's surrogate models predicted drag with an average error of 0.95% when trained on 400 cars. It said this was better than a dedicated NVIDIA DoMINO model, which it described as trained on the same dataset.

OpenAI described these results as early research and said open questions remain, including when agents should trust approximate predictions.
