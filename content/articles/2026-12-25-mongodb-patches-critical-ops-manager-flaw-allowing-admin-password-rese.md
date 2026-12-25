---
title: MongoDB patches critical Ops Manager flaw allowing admin password resets
slug: 2026-12-25-mongodb-patches-critical-ops-manager-flaw-allowing-admin-password-rese
date: '2026-12-25T13:56:39Z'
summary: MongoDB has warned of a critical authentication bypass in its Ops Manager
  platform, tracked as CVE-2026-155101, that could let unauthenticated attackers take
  over accounts, including the Global Owner. Fixed versions are available, and interim
  mitigations are advised.
tags:
- Security
why_it_matters: Businesses running self-hosted Ops Manager should confirm they are
  on a fixed version or apply the interim configuration change and access restrictions.
sources:
- name: BleepingComputer
  url: https://www.bleepingcomputer.com/news/security/critical-mongodb-ops-manager-flaw-lets-hackers-reset-admin-passwords/
  title: MongoDB warns of critical flaw enabling admin password resets
ai_drafted: true
---

MongoDB has warned of a critical vulnerability in Ops Manager, its on-premises platform for deploying, monitoring, backing up and scaling self-hosted MongoDB databases. The flaw is tracked as CVE-2026-155101, according to BleepingComputer.

MongoDB said the issue is a Unicode case-handling mismatch in the password reset feature. On installations where self-registration is enabled, which is the default, an unauthenticated attacker can register an account whose username differs from a target user's only by upper- and lowercase Unicode variations. Using that account's password reset token, the attacker can overwrite the target's password.

If the target is the Global Owner, the attacker could gain full administrative control of the Ops Manager console. That would allow them to read or change data in every organisation and project, while locking out legitimate admins.

MongoDB says versions 9.0.0 to 9.0.2 and 8.0.0 to 8.0.28 are affected. Ops Manager 8.0.29 and 9.0.3 contain fixes.

BleepingComputer reports, citing Shodan, that only 255 instances had been upgraded to the patched 8.0.29 version. The site said it could not determine how many internet-exposed instances run Ops Manager.

Administrators who cannot patch straight away are advised to set mms.user.invitationOnly=true in the Ops Manager configuration file, restrict console access to a VPN or internal network, and check logs for new accounts with lookalike Unicode names or unexpected password resets.

BleepingComputer reports that the flaw is not yet known to be actively exploited.
