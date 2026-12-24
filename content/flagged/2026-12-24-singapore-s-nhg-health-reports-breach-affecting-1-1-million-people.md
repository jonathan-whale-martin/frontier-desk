---
title: Singapore's NHG Health reports breach affecting 1.1 million people
slug: 2026-12-24-singapore-s-nhg-health-reports-breach-affecting-1-1-million-people
date: '2026-12-24T22:59:53Z'
summary: NHG Health has reported a breach of its customer relationship management
  system that affects around 1.1 million people. The exposed details include names,
  contact information, NRIC numbers, ages and administrative codes for chronic diseases.
  The health minister said AI tools may have been involved.
tags:
- Security
- AI search
why_it_matters: Organisations relying on third-party survey or CRM tools should confirm
  those products and their vendors are kept up to date, and should guard session keys
  closely.
sources:
- name: BleepingComputer
  url: https://www.bleepingcomputer.com/news/security/singapore-healthcare-data-breach-impacts-11-million-people/
  title: Singapore healthcare data breach impacts 1.1 million people
ai_drafted: true
problems:
- 16 words in a row match a source word-for-word. Rewrite before publishing.
---

NHG Health, a public healthcare group in Singapore, has disclosed a data breach affecting approximately 1.1 million people. It serves central and northern Singapore and runs hospitals, clinics and other facilities. In a joint statement with Synapxe, the national public healthcare IT provider, the two organisations said the intrusion was spotted on 22 December during a routine scan for cyber threats.

After noticing unusual access, the IT team went through older logs and found that intruders had entered NHG Health's customer relationship management (CRM) system on three occasions in August and September 2026. They got in through a feedback survey tool used to handle contact with patients and residents. The organisations said the case involved a weakness in an application and the misuse of a session key, which made the intruders' actions harder to tell apart from genuine use.

Once the breach came to light, the affected account was switched off and the customer experience surveys were taken down. The stolen-or-exposed information covers names, contact details, National Registration Identity Card (NRIC) numbers, ages and administrative codes linked to chronic conditions. The CRM system sits in an external cloud setup that is separate from the systems holding patient medical records and financial data, and those were not compromised.

Health Minister Ong Ye Kung said on Facebook that investigators had seen no sign that data had been altered or extracted, and that no ransom had been demanded. He described it as possibly another opportunistic attack that used AI tools to exploit weaknesses. Authorities have not said whether any particular AI tools were used.

Vendors linked to the application include NTT, Avanade, Microsoft, Sitecore and Vercel. Ong did not name the vendor whose software held the suspected flaw. No new intrusions have been found since a security patch was applied in October.

Ong warned that AI-assisted attacks are making healthcare and other public services more exposed. The Ministry of Health plans to patch more often and to use AI for penetration testing. The matter has been referred to the Cyber Security Agency, the Personal Data Protection Commission and the police. NHG Health has urged patients to watch out for identity fraud and phishing.
