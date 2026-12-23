---
title: Guitar Center reports 4.3 million customers' card details stolen in breach
slug: 2026-12-22-guitar-center-reports-4-3-million-customers-card-details-stolen-in-bre
date: '2026-12-22T23:12:53Z'
summary: Guitar Center has filed breach notices in four US states after hackers took
  card payment details and other customer information from its online store systems.
  Oregon officials put the total number of people affected at 4,372,397.
tags:
- Security
why_it_matters: Any organisation holding customer payment data should check for old
  internet-facing servers, forgotten API keys and development environments, since
  these were the routes in this breach.
sources:
- name: The Record
  url: https://therecord.media/guitar-center-says-credit-cards-stolen-data-breach
  title: Guitar Center says 4.3 million had payment card info stolen during Black
    Friday breach
ai_drafted: true
---

Guitar Center has sent breach notices in Iowa, Massachusetts, Vermont and Oregon, saying hackers took card payment data belonging to more than 4.3 million people who bought from the firm. The musical instrument seller says the attack on its e-commerce platform happened on 27 November.

By 5 December, the retailer had established that intruders had used an API key stored in an outdated cloud app to get into an internal search function. They then took advantage of a flaw in a publicly accessible old server to reach the internal database that handles online transactions, and copied information out of it.

The exported file contained records of every web order placed between 2015 and 27 November 2026. The attackers also obtained an encryption key that unlocked the card numbers. Besides those numbers, the data included customers' names, postal addresses, email addresses, phone numbers and card expiry dates, but not the security codes on the cards.

Guitar Center said most of the cards had already expired. Around 87 per cent of affected residents in Iowa had only expired cards in the file. Oregon officials said 4,372,397 people were affected overall.

The company has switched off the exposed proxy server and changed credentials. It has also shut down legacy components that are no longer used, removed sensitive records from log locations, and taken some development and test environments off the open internet. The FBI has been informed, and the company has alerted its payment processor and the card networks so that banks can watch or replace affected cards. No hacking group has claimed the attack.
