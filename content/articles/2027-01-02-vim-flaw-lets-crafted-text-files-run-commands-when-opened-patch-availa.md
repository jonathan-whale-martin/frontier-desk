---
title: Vim flaw lets crafted text files run commands when opened, patch available
slug: 2027-01-02-vim-flaw-lets-crafted-text-files-run-commands-when-opened-patch-availa
date: '2027-01-02T06:33:00Z'
summary: A flaw in the terminal version of the Vim text editor, tracked as CVE-2026-160591,
  lets attackers run operating system commands when a user opens a specially crafted
  text file. No attacks have been reported so far, but proof-of-concept exploits are
  public.
tags:
- Security
why_it_matters: Anyone running terminal Vim on Linux or Unix-like systems is exposed,
  especially developers who open files from untrusted sources, and should update to
  version 9.2.1608 or later.
sources:
- name: BleepingComputer
  url: https://www.bleepingcomputer.com/news/security/vim-flaw-lets-a-crafted-text-file-run-commands-when-opened/
  title: New Vim flaw allows Linux, macOS command execution when opening files
ai_drafted: true
---

Attackers can run arbitrary operating system commands on Linux and other Unix-like systems by getting users to open specially crafted text files in the terminal-based Vim editor, according to BleepingComputer.

The flaw, tracked as CVE-2026-160591, carries a high severity score of 8.5. It affects terminal builds of Vim released before 9.2.1608, which came out on December 27. The graphical version is not affected.

Per the Vim maintainers' advisory, injected commands run with the privileges of whoever opens the file. Modeline protection in strict mode, which is on by default for non-root users, does not stop the attack. The root cause is weak validation of terminal key-code options. This lets a malicious file alter how Vim handles automatic terminal responses, and BleepingComputer says this can happen with no extra keystrokes and no security warning. The flaw also reaches into Vim's sandbox restrictions.

No attacks have been publicly reported, but proof-of-concept exploits are available. One researcher demonstrated the flaw on macOS 15.8.3 running Vim 9.1.1752, with commands executed just by opening the file. The same file failed to trigger the flaw on a patched Vim 9.2.1608 build.

Depending on the victim's privileges, an attacker could read sensitive information, alter files, install malware or compromise development environments.

The fix blocks terminal key-code changes made through modelines and sandboxed contexts. Users and administrators should move to Vim 9.2.1608 or later, or to a distribution package that includes the fix. Organisations should also take care with untrusted text files, third-party source code repositories and their associated tags files.
