---
title: Google adds mid-conversation instructions to Gemini API in preview
slug: 2026-12-04-google-adds-mid-conversation-instructions-to-gemini-api-in-preview
date: '2026-12-04T07:58:59Z'
summary: Google has launched a preview of mid-conversation system instruction and
  tool changes in the Gemini API, via the Interactions API. Developers can update
  rules and tools during a session without rewriting the prompt cache.
tags:
- Google
- New models
- AI for business
why_it_matters: Developers building long-running AI agents can change rules and available
  tools mid-session without rebuilding the cached conversation, though Google's guidance
  still calls for backend authorisation of every function call.
sources:
- name: Google AI blog
  url: https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates/
  title: Introducing mid-conversation instructions in the Gemini API
ai_drafted: true
---

Google has made mid-conversation system instruction and tool changes available in preview in the Gemini API through the Interactions API, according to a Google AI blog post dated 3 December 2026.

The feature lets developers send a new "system_input" step at any turn. Google says it carries the same authority as the top-level system instruction and takes precedence over user messages. Earlier turns stay cached, so the model does not need to reprocess the full conversation.

Previously, developers had two workarounds, according to Google. They could put new instructions in a user message, which carries less weight and can be imitated by users. Or they could rewrite the system instruction or tools, which invalidates the prompt cache and adds cost and latency.

Each system_input stays active for the rest of the session. When a newer instruction conflicts with an earlier one, Google says the model favours the most recent. Tool updates use "added_tools" and "removed_tools" fields, which work for function tools only. Google says MCP server tools are not currently supported.

Google also says mid-conversation system instructions carry no separate fee. The post advises developers to authorise every function call on their backend and to keep untrusted end-user content out of system_input steps.

The example code uses the model name "gemini-4-neon".
