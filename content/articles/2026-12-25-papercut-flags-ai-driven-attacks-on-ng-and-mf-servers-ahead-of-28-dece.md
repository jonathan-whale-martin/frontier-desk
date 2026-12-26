---
title: PaperCut flags AI-driven attacks on NG and MF servers ahead of 28 December
  patches
slug: 2026-12-25-papercut-flags-ai-driven-attacks-on-ng-and-mf-servers-ahead-of-28-dece
date: '2026-12-25T06:12:26Z'
summary: PaperCut says criminals are using AI to chain together flaws in internet-facing
  NG and MF servers. Fixes are due on 28 December, and the firm is advising customers
  to take affected servers offline until they are patched.
tags:
- Security
- AI search
why_it_matters: Organisations running PaperCut NG or MF should check their exposure
  now, restrict internet access to those servers, and be prepared to install the 28
  December updates quickly, since attackers may reverse engineer fixes within 24 to
  48 hours.
sources:
- name: BleepingComputer
  url: https://www.bleepingcomputer.com/news/security/papercut-ng-mf-servers-targeted-in-ai-assisted-zero-day-attacks/
  title: PaperCut NG, MF servers targeted in AI-assisted zero-day attacks
ai_drafted: true
---

PaperCut has warned that intruders are using artificial intelligence to chain together weaknesses in internet-facing NG and MF servers, according to a security notice issued on 24 December and covered by BleepingComputer.

The firm said it knows of targeted attacks on servers and that multi-step intrusions produced with AI are now being built and deployed. It had received confidential reports about the flaws from security intelligence firms and from Anthropic, and has already written patches for the flaws being abused.

Versions 26.0.8 and 25.0.15 of PaperCut NG and MF are scheduled for release on 28 December at 23:00 UTC. The company says versions 26.0.7 and 25.0.14 are affected. It has not yet published the full range of affected versions, technical specifics or identifiers for the flaws. Because fixes will not be backported to version 24 or older, customers on those releases must move to a newer branch.

Until patches are in place, administrators are told to cut off internet access to their servers, look for signs of compromise and get ready to update straight away. Warning signs include unauthorised admin accounts, unexpected configuration edits, strange plugin files, gaps or tampering in logs and odd outbound connections. Where a breach is suspected, PaperCut recommends invoking incident response and rebuilding application servers from known-good backups.

PaperCut Hive, Pocket, Mobility Print and Print Deploy are unaffected. The company also cautioned that automated tools are reverse engineering fixes within a day or two of release.
