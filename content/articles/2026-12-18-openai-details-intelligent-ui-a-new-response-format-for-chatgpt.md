---
title: OpenAI details Intelligent UI, a new response format for ChatGPT
slug: 2026-12-18-openai-details-intelligent-ui-a-new-response-format-for-chatgpt
date: '2026-12-18T22:04:49Z'
summary: In a post, OpenAI explains how it built Intelligent UI, which lets ChatGPT
  present each answer in an interface made for that specific reply.
tags:
- OpenAI
- New models
why_it_matters: It signals that ChatGPT answers may increasingly come as custom interactive
  interfaces instead of plain text, which could affect businesses that build on ChatGPT
  or depend on how it presents information.
sources:
- name: OpenAI
  url: https://openai.com/index/how-we-built-intelligent-ui
  title: How we built Intelligent UI in ChatGPT
ai_drafted: true
---

OpenAI has published a post on how it developed Intelligent UI, a system that gives ChatGPT the ability to respond with an interface tailored to the question at hand.

The company says it has moved past Markdown, the text-led format that served as ChatGPT's default during its early years. Markdown only handles plain text and simple layout elements such as tables and headings.

Before settling on its current approach, OpenAI tried two routes. One let the model write inline HTML. That offered plenty of freedom, but OpenAI says HTML takes a long time to produce and, on phones, runs inside a WebView, which led to performance issues and occasional app crashes. The other relied on prebuilt answer cards. These were quick and polished, yet could not keep pace with the huge variety of requests users send.

The new format has the model assemble interfaces from a set of low-level components written in JSX, with interactive behaviour added via JavaScript. OpenAI notes that it leans on established standards, namely Markdown, JSX and JavaScript, so the model can draw on what it learned during training.

Delivering this required a new server-side compiler, a client runtime and renderers built for each platform, according to the post. OpenAI describes these changes as among the biggest overhauls to ChatGPT's response system since launch.

The excerpt does not include performance figures or a release date for the feature.
