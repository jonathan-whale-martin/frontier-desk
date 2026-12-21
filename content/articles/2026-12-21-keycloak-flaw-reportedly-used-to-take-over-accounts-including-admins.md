---
title: Keycloak flaw reportedly used to take over accounts, including admins
slug: 2026-12-21-keycloak-flaw-reportedly-used-to-take-over-accounts-including-admins
date: '2026-12-21T05:47:04Z'
summary: A critical Keycloak authentication bypass, tracked as CVE-2026-127227, is
  reportedly being used to take over accounts, administrator accounts included, without
  passwords or MFA. Patches are available.
tags:
- Security
why_it_matters: Organisations that rely on Keycloak for single sign-on across AI tools
  and other connected applications should confirm whether they run a vulnerable release
  and install the fix promptly.
sources:
- name: BleepingComputer
  url: https://www.bleepingcomputer.com/news/security/critical-keycloak-flaw-reportedly-exploited-to-hijack-accounts/
  title: Critical Keycloak flaw reportedly exploited to hijack accounts
ai_drafted: true
---

Attackers are reportedly exploiting a critical authentication bypass in Keycloak, an open-source identity and access management platform, to seize user accounts. Administrator accounts are among those at risk, and passwords and multi-factor authentication are not needed.

The flaw, tracked as CVE-2026-127227, has a severity score of 9.6. It was reported to Red Hat on 12 November and disclosed publicly on 15 December, the day security updates were issued.

The problem stems from how Keycloak handles sign-ins through external identity providers. After a successful login, Keycloak notes that authentication happened but fails to record which user was authenticated. An attacker can log in with their own account and then be treated as a different user, including an administrator. No action from the victim is required. Attackers do need a valid account with an external identity provider linked to Keycloak, which is simple to obtain where public providers are accepted or self-service sign-up is offered.

A proof-of-concept exploit is already public. BleepingComputer has learned that incident responders are looking into intrusions where the flaw may have given attackers their first foothold, though weak logging in Keycloak makes confirmation difficult. A Hacker News post from 17 December asserted active exploitation without offering evidence; its title was later edited to drop that claim.

On 17 December, CERT-EU warned that Red Hat builds of Keycloak 26.4 and 26.6, along with Red Hat Single Sign-On 7.6, are affected. Upstream Keycloak 26.8.3 contains the fix, but the complete set of vulnerable upstream releases is still unknown.

Administrators are advised to apply the security updates without delay.
