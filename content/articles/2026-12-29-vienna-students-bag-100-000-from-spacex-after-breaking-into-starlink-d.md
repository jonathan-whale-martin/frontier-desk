---
title: Vienna students bag $100,000 from SpaceX after breaking into Starlink dish
slug: 2026-12-29-vienna-students-bag-100-000-from-spacex-after-breaking-into-starlink-d
date: '2026-12-29T20:02:18Z'
summary: Two TU Wien students found a flaw that let them run code remotely on a Starlink
  terminal and took control of its operating system. SpaceX paid them a $100,000 bounty
  and patched the flaw within hours of hearing about it.
tags:
- Security
why_it_matters: The story shows that a flaw in a widely used connected device can
  be disclosed to its maker and fixed very quickly, and that researchers can be paid
  for doing so. It also shows how a determined attacker with the right mix of skills
  could have reached the same system.
sources:
- name: The Record
  url: https://therecord.media/starlink-hack-vienna-students
  title: Two Vienna students hacked a Starlink dish, netting $100,000 SpaceX bounty
ai_drafted: true
---

Two students from the Vienna University of Technology (TU Wien) have received a $100,000 bug bounty from SpaceX, after finding a way into the operating system of a Starlink satellite terminal, Recorded Future News reports.

Georg Felber and Johannes Berndorfer bought their second-hand dishes in November 2025 and tracked down the bug at about the end of that year. They presented their findings at the Chaos Communication Congress in Hamburg.

The flaw was an unauthenticated remote code execution weakness. Exploiting it required access to the dish's local network. The pair linked two separate vulnerabilities to get around SpaceX's protections and seize control of the terminal's operating system.

The students told Recorded Future News they reported the problem to SpaceX last March, and the firm fixed it within a matter of hours. Felber called the terminal arguably the best embedded IoT device security he had ever encountered.

It is unclear whether anyone else abused the weaknesses before they were patched. Berndorfer said that an attacker with the same access could in theory alter any data the dish handled, though other safeguards in SpaceX's wider infrastructure might restrict the damage.

SpaceX has since granted the students research access, and they have flagged further, less serious flaws. The company had not responded to a request for comment at the time of publication.
