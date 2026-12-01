---
title: Google's Varun Mohan on how agents are changing software engineering
slug: 2026-12-01-google-s-varun-mohan-on-how-agents-are-changing-software-engineering
date: '2026-12-01T02:19:11Z'
summary: In a Google AI blog interview, Varun Mohan, who heads Google Antigravity
  at Google DeepMind, explains how the tool pairs several Gemini 4 models and parallel
  agents to handle long coding tasks.
tags:
- Google
- New models
- AI for business
why_it_matters: For companies adopting AI coding tools, the interview suggests that
  well-tested, well-documented codebases may get more out of agent-based workflows,
  though the claimed gains come from Google itself.
sources:
- name: Google AI blog
  url: https://blog.google/innovation-and-ai/technology/developers-tools/google-antigravity-varun-mohan/
  title: How agents are reshaping software engineering
ai_drafted: true
---

Google's AI blog has published a conversation with Varun Mohan, who leads Google Antigravity within Google DeepMind. He talks through recent launches of Gemini 4 Neon, Hydrogen and Carbon inside the product, plus new agent features named Orchestrator, /swarm and Remote Agents.

Mohan describes Neon as the go-to model for everyday work across large codebases. Carbon takes on the most demanding reasoning and checking, while Hydrogen offers quick execution with four adjustable levels of thinking.

Orchestrator moves work between Carbon and Hydrogen during one task. Carbon sketches the architecture and a plan, then gives coding, package updates and test runs to Hydrogen, returning to the job if Hydrogen runs into trouble. Google reports that on Terminal-Bench 4.0, Orchestrator gets close to Carbon's success rate while completing tasks 19% faster and using 24% less quota.

For bigger jobs, such as a migration touching dozens of files, /swarm runs a group of parallel agents in separate workspaces so their edits don't clash. Verifier agents run tests and challenge proposed changes. Remote Agents operate on cloud virtual machines, letting people follow progress from a browser and return to a pull request ready for review.

Mohan credits more than 100,000 Google staff, who use the tool daily, with shaping these features. He also argues that codebases should offer fast, reliable tests and clear context so agents can verify their own output. These are his opinions, and the performance figures are Google's own claims rather than independently checked results.
