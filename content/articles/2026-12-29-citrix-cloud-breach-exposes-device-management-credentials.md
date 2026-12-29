---
title: Citrix cloud breach exposes device management credentials
slug: 2026-12-29-citrix-cloud-breach-exposes-device-management-credentials
date: '2026-12-29T20:02:18Z'
summary: Citrix says an intruder entered its Endpoint Management cloud service on
  24 December and copied customer data, including credentials, tokens and keys. Customers
  are told to rotate secrets and look for unusual activity.
tags:
- Security
why_it_matters: Organisations that run Citrix's cloud device management tool need
  to rotate exposed credentials now and decide whether they owe regulators a breach
  notification.
sources:
- name: The Record
  url: https://therecord.media/citrix-cyberattack-breach-cloud
  title: Citrix says breach exposed customers’ device management credentials
- name: BleepingComputer
  url: https://www.bleepingcomputer.com/news/security/mistral-ai-urges-vibe-sandbox-users-to-rotate-creds-after-breach/
  title: Mistral AI discloses breach, asks users to rotate credentials
- name: BleepingComputer
  url: https://www.bleepingcomputer.com/news/security/citrix-urges-customers-to-rotate-api-keys-access-tokens-after-cloud-breach/
  title: Citrix discloses breach, urges customers to rotate credentials
ai_drafted: true
---

Citrix says an unauthorised party reached the production environment of its Citrix Endpoint Management (CEM) cloud service on 24 December and copied customer information. The firm made the breach public on Monday, and the details here come from reporting by The Record and BleepingComputer.

CEM lets organisations look after staff phones and laptops remotely. Sales intelligence firm Enlyft puts the number of users at roughly 1,700 organisations, among them hospitals, banks, insurers and government bodies. Citrix has neither said how many customers were hit nor named any of them.

Reportedly, the copied material covers user names, email addresses, mobile numbers, device location histories, directory and gateway settings, plus credentials, tokens, certificates and keys. Citrix states that it regards every credential and key held in the service for an affected customer as compromised.

According to reports, the attacker first took control of a single server through CVE-2026-90436, a weakness in Apache Axis 1.4, and then moved on to customer databases and backups. Citrix has not revealed when it first became aware of the vulnerability, and it has not blamed anyone for the attack.

Citrix says it has rebuilt the cloud service, replaced its own secrets and stripped out the vulnerable component. The on-premises XenMobile Server was not hit by the cloud incident, although a separate Citrix advisory notes that the same flaw has been used against XenMobile servers that lack the patch.

Citrix recommends that every CEM cloud customer, whether or not it has been told of the breach, replace API keys, tokens and certificates, reset directory credentials, change Wi-Fi and VPN passwords, and review activity since 24 December. Staff should also be warned about phishing that impersonates them. Citrix has left it to customers to judge whether they have to notify regulators.

Neither outlet reports a customer count, so the scale of the breach remains unclear.
