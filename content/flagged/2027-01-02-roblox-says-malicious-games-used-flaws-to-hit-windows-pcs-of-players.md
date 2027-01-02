---
title: Roblox says malicious games used flaws to hit Windows PCs of players
slug: 2027-01-02-roblox-says-malicious-games-used-flaws-to-hit-windows-pcs-of-players
date: '2027-01-02T18:28:38Z'
summary: Roblox says attackers ran code on players' Windows computers through harmful
  games between 26 and 29 December 2026, possibly taking login details. The firm has
  patched the flaws and is urging affected users to act.
tags:
- Security
why_it_matters: Organisations whose staff use Roblox on Windows devices should confirm
  updates are installed, review account activity, and scan machines, because the flaws
  could also have been used to deliver other malware.
sources:
- name: BleepingComputer
  url: https://www.bleepingcomputer.com/news/security/roblox-warns-of-malicious-games-that-can-hack-players-windows-pcs/
  title: Roblox warns of malicious games that can hack players' Windows PCs
ai_drafted: true
problems:
- 'Unsupported claim: Roblox has not yet answered questions about how many people
  were hit. (The source says BleepingComputer contacted Roblox about how many players
  were affected and received no response; the draft attributes the non-answer to Roblox
  in a way that is close but the source''s wording is about the outlet''s inquiry,
  not a general statement. Minor framing difference.)'
---

Roblox has warned players that criminals abused remote code execution (RCE) flaws hidden in harmful games to run commands on Windows machines. Security notices sent to affected users say the incidents happened from 26 to 29 December 2026.

According to the company, the booby-trapped games were often promoted through Discord, where people were invited to "test" a title. The malicious code may have been built to capture Roblox login credentials, which would let an intruder enter an account without the password and browse friends lists, messages and inventories, or shift in-game items elsewhere. Roblox has found no sign that card payment details were accessed.

Security researcher Eric Parker identified two RCE weaknesses in Roblox: one stemmed from inadequate input cleaning and allowed Windows commands to run, while the other was a memory corruption issue. He says both can only be triggered via rogue Roblox games rather than by other players. It remains unclear whether both were leveraged in the incidents Roblox describes.

The company has logged out affected users from every session, shipped fixes for its Windows and Mac clients and game servers, and adjusted server-side configuration to stop the attacks. It reports no further attempts since 29 December. Roblox has taken down the games it discovered along with the accounts behind them, and continues searching for more while working to remove the attacker's hosting. Patches have also reached PlayStation, Xbox, Meta Quest, Android, iPhone and iPad.

Users are advised to install the newest version, change their passwords, turn on two-step verification, check active sign-ins, and run a scan with reputable security software. Anyone should also check inventories and purchase records for activity since 26 December. Parents are encouraged to help children with these steps, including changing passwords on other services used from the same device, such as email and school accounts. Roblox has not yet answered questions about how many people were hit.
