---
title: Intuit and OpenAI unveil NightFalcon to hunt security flaws in business workflows
slug: 2026-12-04-intuit-and-openai-unveil-nightfalcon-to-hunt-security-flaws-in-busines
date: '2026-12-04T07:58:59Z'
summary: Intuit and OpenAI have developed NightFalcon, an AI security-review tool
  that follows business workflows across multiple services and code repositories.
  Intuit says 87% of the tool's findings were real vulnerabilities that have been
  fixed, and it has released the tool as open source.
tags:
- OpenAI
- AI for business
why_it_matters: It shows AI being applied to check whether business rules and access
  permissions hold together across connected services, not just to scan individual
  pieces of code. That matters for any company whose software changes quickly.
sources:
- name: OpenAI
  url: https://openai.com/business/customer-stories/intuit
  title: Intuit and OpenAI build NightFalcon to secure complex workflows
ai_drafted: true
---

Intuit and OpenAI have developed NightFalcon, an AI-driven security review system designed to catch weaknesses in business processes that stretch across several services and code repositories, according to a customer story published by OpenAI.

The system draws on OpenAI models accessed through Daybreak Red and Daybreak Blue, alongside Intuit's detailed understanding of its own applications. It first charts how services, data and workflows are linked, then deploys agents to look into possible vulnerabilities. Findings rated as more serious face a second round in which separate agents question the evidence. The output is a set of reports containing the affected code, reproduction steps and proposed fixes.

Intuit says 87% of the findings produced by NightFalcon were confirmed vulnerabilities that were subsequently fixed; the rest were judged harmless. The most frequent categories were authorisation gaps, at roughly three in ten, followed by excessive permissions at close to two in ten and missing authentication at about one in seven.

To illustrate the problem, the source describes a reimbursement process in which a missing permission check could allow a user to alter an approved sum, and the altered figure could then be paid without a fresh sign-off. Intuit's security lead, identified in the source only as Lee, says the tool frees security engineers to concentrate on design flaws.

Intuit has open-sourced NightFalcon so that other security teams can extend it. The 87% figure comes from Intuit's own account of its internal use and has not been independently checked.
