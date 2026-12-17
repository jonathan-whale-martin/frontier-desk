---
title: Anthropic and Arm widen Model Hardware Standard so AI agents can run devices
slug: 2026-12-16-anthropic-and-arm-widen-model-hardware-standard-so-ai-agents-can-run-d
date: '2026-12-16T21:08:22Z'
summary: Anthropic says Arm is helping extend the Model Hardware Standard (MHS), still
  in research preview, to large device fleets and low-power hardware. Infineon, Universal
  Robots, AWS and Oracle are among the partners building integrations.
tags:
- Anthropic
why_it_matters: Companies using AI agents with physical equipment could eventually
  connect devices from different manufacturers through one shared standard, although
  MHS is still in research preview.
sources:
- name: Anthropic
  url: https://www.anthropic.com/news/model-hardware-standard-arm
  title: Advancing the Model Hardware Standard with Arm
ai_drafted: true
problems:
- 16 words in a row match a source word-for-word. Rewrite before publishing.
- 'Unsupported claim: MHS is a specification designed to let AI agents operate physical
  hardware without risk. (Source says it allows agents to safely operate devices;
  ''without risk'' overstates this.)'
---

Over the past year, Anthropic and HHMI Janelia Research Campus have worked with Arm to extend the Model Hardware Standard (MHS) to more kinds of equipment, ranging from sensors to robots, according to Anthropic.

MHS is a specification designed to let AI agents operate physical hardware without risk. It is currently in research preview. Through one interface, agents can control several types of device, and each device has its own safety limits.

Anthropic says Arm has moved MHS beyond single devices to large fleets, meaning authorised agents can locate and operate many machines across a network. One example given is a factory floor where an agent directs robots and cameras made by different manufacturers. MHS can also run on the chip inside a temperature sensor, letting an agent collect readings without a separate computer passing them along.

Anthropic lists several partner projects:

- Infineon is making its chips work with MHS. NXP Semiconductors is looking at building the standard into the AI software it supplies to device makers.
- Universal Robots, which makes collaborative robot arms for factories, has used MHS so AI agents can program its robots, with each robot's safety limits still applied. It is working to offer MHS within the software its customers use to run their robots.
- AWS is adding MHS support to Strands Agents, its open-source toolkit for building AI agents. Oracle is exploring how MHS could let agents on its cloud platform coordinate robots in data centres and automated labs.

Anthropic says it is preparing, alongside Arm and HHMI Janelia, to release the standard as open source. It gave no timetable and said it will share more soon.
