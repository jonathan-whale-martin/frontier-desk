---
title: "Using AI to analyse server logs: Windows, Linux and Unix"
slug: 2026-12-17-using-ai-to-analyse-server-logs
date: 2026-12-17T09:00:00Z
summary: "Reading logs line by line is slow. Here is a practical way to use AI to analyse server logs on Windows, Linux and Unix, with the commands to filter them first and the safety steps to take before you paste anything."
tags:
- AI for business
why_it_matters: ""
sources: []
author: Jonathan Whale-Martin
type: guide
ai_drafted: true
---

For most of my career, troubleshooting meant this: monitoring raises an alert, you log on to the server, and you read the logs until something explains what went wrong. Logs are often huge, so finding the one line that matters can take a long time, especially during an outage when everyone is waiting.

"I've been troubleshooting systems since 2004, from Windows servers to Unix and Linux. For most of that time, an alert would fire and I'd log on and read through logs line by line until something explained the problem." I have troubleshooted systems in Data-centres, e-commerce platformes, public-sector.

AI doesn't replace that skill, but it can do the slowest part of it: reading thousands of lines, spotting patterns and suggesting where to look. Used well, it turns an hour of scrolling into a few minutes of checking. Used carelessly, it leaks sensitive data and sends you chasing confident guesses. This guide covers how to do it well.

## The method in one line

**Filter the logs, remove anything sensitive, give the AI context, and treat its answer as a list of things to check.**

AI works best on a focused slice of a log, not the whole thing. Most AI tools can only take in a limited amount of text at once, and even when they can take more, a smaller, relevant extract gives better answers.

## Step 1: Filter the logs first

Start with the time window around the problem and the lines that matter: errors, failures, timeouts and refused connections.
Commands i relied on for unix(solaris)/linux use to interrogate and search logs included: Grep, zgrep, Tail, less, multitail, awk. There are some examples below.

1. Basic searching with grep
bash
# Case-insensitive search for common error words
grep -iE "error|fail|fatal|crit|panic|denied|refused|timeout" /var/log/syslog

# Show line numbers and 3 lines of context around each match
grep -n -C3 -i "error" /var/log/syslog

# Count matches only
grep -ci "error" /var/log/syslog

# Search recursively through a log directory
grep -rniE "error|fatal" /var/log/

# Search compressed rotated logs (.gz) as well
zgrep -i "error" /var/log/syslog*.gz

# Exclude noisy lines
grep -i "error" /var/log/syslog | grep -v "known_harmless_message"

# Show only the filenames that contain errors
grep -rli "error" /var/log/
2. Following logs live
bash
tail -f /var/log/syslog                           # follow one file
tail -F /var/log/nginx/error.log                  # keeps following after log rotation
tail -f /var/log/syslog | grep --line-buffered -i error   # live, filtered
less +F /var/log/syslog                           # follow mode in less (Ctrl+C to scroll, F to resume)
multitail /var/log/syslog /var/log/auth.log       # several files at once (if installed)

### Linux

On systems that use systemd:

```
journalctl -p err -b
journalctl -u nginx --since "14:00" --until "14:15"
```

The first shows errors since the last boot. The second shows everything one service logged in a 15-minute window.

For traditional log files (`/var/log/syslog` on Debian and Ubuntu, `/var/log/messages` on Red Hat-based systems):

```
grep -iE "error|fail|denied|timeout" /var/log/syslog | tail -n 200
```

Web server access logs are where patterns hide. For example, to see which IP addresses received the most 503 errors in an Nginx access log:

```
awk '$9 == 503 {print $1}' /var/log/nginx/access.log | sort | uniq -c | sort -rn | head
```

If a handful of addresses account for most of the errors, you may be looking at a bot or a single misbehaving client rather than a server fault.

### Unix

Unix systems vary. On Solaris, system messages are usually in `/var/adm/messages`. On AIX, the error report is the place to start:

```
errpt | head -50
errpt -a -j <error-id>
```

The first lists recent errors. The second shows full detail for one error type.

### Windows Server

In PowerShell, to list critical events and errors from the System log in the last two hours:

```
Get-WinEvent -FilterHashtable @{LogName='System'; Level=1,2; StartTime=(Get-Date).AddHours(-2)} |
  Select-Object TimeCreated, Id, ProviderName, Message | Format-List
```

Change `System` to `Application` for application errors. To save the results to a file:

```
... | Export-Csv errors.csv -NoTypeInformation
```

Or with the built-in `wevtutil` tool:

```
wevtutil qe System /c:50 /rd:true /f:text /q:"*[System[(Level=1 or Level=2)]]"
```

## Step 2: Remove sensitive data

Logs are full of things that shouldn't leave your organisation: IP addresses, usernames, hostnames, email addresses, and sometimes passwords, session tokens or API keys that a badly written application has logged.

Before pasting into any AI tool:

1. **Check your organisation's policy.** Many companies only allow approved, business-grade AI tools for work data. Use those.
2. **Mask identifying details.** On Linux or Unix, a quick first pass:

```
sed -E 's/[0-9]{1,3}(\.[0-9]{1,3}){3}/x.x.x.x/g; s/[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+/user@redacted/g' errors.txt > errors-redacted.txt
```

In PowerShell:

```
(Get-Content errors.txt) -replace '\b\d{1,3}(\.\d{1,3}){3}\b','x.x.x.x' | Set-Content errors-redacted.txt
```

3. **Read it before you paste it.** Automatic masking misses things. Search the extract for words like `password`, `token`, `key` and `secret`.

## Step 3: Give the AI context

The same log extract gets a far better answer when the AI knows what it is looking at. A prompt that works well:

> You are helping troubleshoot a production incident.
> System: Ubuntu 22.04 web server running Nginx in front of a Python application.
> Symptom: users saw 503 errors between 14:02 and 14:11 today.
> What changed recently: a deployment at 13:55.
> Below are the filtered Nginx error log and application log for that window.
> List the most likely causes, ranked. For each, quote the log lines that support it and tell me what to check to confirm or rule it out. If the logs don't contain enough information, say so.

The last two sentences matter most. Asking for the supporting log lines makes the answer checkable, and inviting it to say "not enough information" reduces confident guessing.

## Step 4: Verify before you act

An AI can read logs quickly, but it can also invent a plausible explanation that the logs don't support. Treat each suggested cause as a hypothesis:

- **Check the quoted lines** really appear in the log and mean what the AI says.
- **Look for a timeline that fits.** Did the suspected cause happen before the symptoms started?
- **Test the cheapest explanation first,** then work up.
- **Don't run commands an AI suggests on a production server** without understanding exactly what they do.

This is where years of troubleshooting experience still matter. AI shortens the search. Judgement decides what's true.

## Beyond copy and paste

Two other approaches are worth knowing:

- **AI in monitoring platforms.** Most major log and monitoring platforms now include AI assistants that summarise incidents, group related errors and suggest causes across many servers at once. If your organisation already collects logs centrally, this is often the most powerful option, and the data stays inside a platform your company has approved.
- **AI agents on the command line.** Some AI tools can run commands, read log files directly and follow a trail from one clue to the next, much as an engineer would. They can save a lot of time, but only use them on systems you are authorised to work on, start with read-only access, and watch every command they run, especially in production.

## Quick checklist

- Have I filtered the logs to the time window and error lines that matter?
- Have I masked IP addresses, usernames, hostnames and any secrets?
- Am I using an AI tool my organisation allows for this data?
- Did I tell the AI the system, the symptom, the time window and what changed?
- Did I ask it to quote supporting log lines and to say when it doesn't know?
- Have I confirmed the cause myself before changing anything?

AI won't replace the engineer who knows what normal looks like on their systems. It gives that engineer a much faster first read, and in an outage, that can be the difference between minutes and hours.
