---
title: Mozilla says GPT-6 Cyber uncovered 146 Firefox bugs in about three weeks
slug: 2026-12-12-mozilla-says-gpt-6-cyber-uncovered-146-firefox-bugs-in-about-three-wee
date: '2026-12-12T09:41:27Z'
summary: Mozilla ran OpenAI's GPT-6 Cyber inside an agentic workflow that turned up
  146 Firefox bugs over roughly three weeks of testing, 17 of them high-severity,
  according to a customer story OpenAI published.
tags:
- OpenAI
- New models
why_it_matters: It offers a concrete example of AI models being used to find and check
  security flaws in a large, mature codebase, with human engineers still reviewing
  and approving every fix. The figures, however, come from the vendor-linked case
  study and are unverified.
sources:
- name: OpenAI
  url: https://openai.com/business/customer-stories/mozilla-firefox-security
  title: How Mozilla used GPT-6 Cyber to find 146 Firefox bugs
ai_drafted: true
---

Mozilla used OpenAI's GPT-6 Cyber to hunt for new weaknesses in Firefox, per a customer case study OpenAI released. Over about three weeks of testing against current Firefox code, the browser maker reported 146 bugs, 17 of which were rated high-severity.

The setup relies on an agent-driven pipeline. Each target gets its own agent inside a separate virtual machine, which can read Firefox's source and run Mozilla's fuzzing tools. That agent forms theories about possible flaws and checks them. Any finding has to clear a deterministic test, such as generating a test case that crashes the browser. A second agent then reviews whether the finding holds up, including whether the first agent tampered with the code to force the crash, and scores its severity against Mozilla's threat model.

Confirmed findings pass to Mozilla's engineering review. Browser engineers examine the evidence, produce the final fix, and a second engineer signs off before anything is merged. The system also drafts suggested patches, but engineers verify that a patch tackles the root cause rather than just the crash that was demonstrated.

Mozilla also runs variant scans, which look for code patterns resembling known security bugs. In one such run, 198 targets drawn from high-severity bugs fixed in 2023 led to 14 new bugs, three of them high-severity. According to OpenAI's write-up, variant scans made up most of the bugs found in September.

Mozilla has said that across its security programme it is now finding roughly eight times as many bugs as it did in 2025, and fixing about as many. Those numbers are Mozilla's, as relayed by OpenAI, and we have not verified them independently.
