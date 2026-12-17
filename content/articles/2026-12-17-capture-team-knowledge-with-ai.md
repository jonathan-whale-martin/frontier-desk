---
title: "Capture team knowledge before it walks out the door: using AI to build runbooks"
slug: 2026-12-17-capture-team-knowledge-with-ai
date: 2026-12-17T09:30:00Z
summary: "In many organisations, critical know-how lives in a few people's heads. Here is a practical way to use AI to turn everyday work into runbooks and documentation, without asking experts to spend days writing."
tags:
- AI for business
why_it_matters: ""
sources: []
author: Jonathan Whale-Martin
type: guide
ai_drafted: true
---

Every organisation has them: systems that only one or two people really understand. When something breaks, everyone waits for them. When they go on holiday, nobody touches that system. When they leave, the knowledge leaves with them.

This is often called a knowledge silo, or key person risk. Some engineers call it the "bus factor": how many people would need to be unavailable before nobody can support a system. A bus factor of one is a real business risk.

I've seen this pattern many times in long-running technical environments. "On one platform I supported, only one engineer knew how to restart a critical batch process in the right order. When it failed during their holiday, what should have been a ten-minute fix took most of a day. Knowledge share is often an issue in some organisation's and severely impacts support on many occasions and situations. I have since used AI to create guides for me of my command history in a new project. This reference aid has really helped me to find exactly the command i need when i need it and if you are supporting mission critical systems then you will be aware that time is an important major factor for any outage.


## Why knowledge gets stuck

It is rarely just stubbornness. The usual causes are practical:

- **No time.** Documentation always loses to the next urgent task.
- **It's hard to write down.** Experienced people often don't realise what they know until someone asks the right question.
- **No reward.** People are recognised for fixing outages, not for preventing them by teaching others.
- **Job security.** Being the only person who understands a system can feel like protection.

AI can't fix the last two on its own. Those need managers to value and recognise sharing. But it can largely remove the first two, by turning knowledge capture from a writing task into a checking task.

## The idea: capture as you work, let AI draft, let experts check

Instead of asking an expert to write a runbook from scratch, capture the raw material while they do the work, and let AI turn it into a first draft. The expert then spends fifteen minutes correcting a draft instead of two hours staring at a blank page.

## Step 1: Pick the systems that matter most

Don't try to document everything. List your systems and ask two questions about each:

1. If this broke at 3am, who could fix it?
2. How bad would it be if they weren't available?

Start with the systems where the answer to the first is one name and the answer to the second is "very bad".

## Step 2: Capture the raw material

Good sources are things that already happen during normal work:

- **Recorded walkthroughs.** Ask the expert to share their screen and talk through a routine task, such as a restart, a failover or a monthly check, while it's recorded. Talking while doing comes naturally to most people.
- **Incident notes and tickets.** The timeline of a real incident is one of the richest sources of know-how.
- **Chat threads** where someone explained how something works.
- **Command history** from a session where the task was carried out, with any passwords or secrets removed.

Always get people's agreement before recording them, and follow your organisation's rules on recording and data.

I often ask a user to share a screen so I can watch the issue happen in real time. Just writing a quick message in a support platform, email or chat does not very often capture all the information you need to resolve the issue quickly or to further incestigate or pass on to the relevent team or teams.

## Step 3: Let AI draft the runbook

Transcribe the recording (many meeting and video tools can do this automatically), then give the transcript and any notes to an AI tool your organisation approves, with a clear structure to fill. A prompt that works well:

> Using only the transcript and notes below, write a runbook for [task] with these sections:
> Purpose; When to use it; Prerequisites and access needed; Step-by-step instructions, with exact commands; How to check it worked; How to roll back; Who to contact.
> Use only information in the material provided. Where a step, value or detail is missing or unclear, write "UNKNOWN: ask [expert's name]" instead of guessing.

That last instruction is the most important. AI tools fill gaps with plausible-sounding guesses, and a runbook with an invented step is worse than no runbook at all. Marking gaps clearly turns them into a short list of questions for the expert.

## Step 4: The expert reviews, not writes

The expert reads the draft, corrects mistakes and answers the "UNKNOWN" questions. This usually takes a fraction of the time it would take to write from scratch, and it is far easier to fit around real work.

## Step 5: Test it with someone else

A runbook only works if someone other than its author can follow it. Ask a colleague who doesn't know the system to follow it, ideally on a test system or during a planned maintenance window, with the expert watching but not helping. Every place they get stuck is a gap to fix.

Runbooks and guides should always be followed and checked by a colleague, what makes sense to one person very often makes no sense at all to the next. Make descriptions as general and user friendly as possible, You have to take into account the technical knowledge of the reader and not assume someone has exactly the same knowledge of a system as the originator. 

## Step 6: Keep it alive

Documentation decays as systems change. Build updating into normal work:

- After every incident, ask "does the runbook need changing?" and let AI draft the update from the incident notes.
- Give each runbook an owner and a "last checked" date.
- Store runbooks somewhere people actually look during an incident, not in a forgotten folder.

## Cautions

- **Remove secrets.** Never put passwords, keys or tokens into a runbook or an AI tool. Point to where credentials are kept instead.
- **Respect confidentiality.** Use approved AI tools for internal information, and follow your organisation's data rules.
- **Check commands carefully.** A wrong command in a runbook can cause the next outage. Test before you trust.
- **Don't let AI replace the conversation.** The best runbooks come from experts who feel their knowledge is valued. Recognise the people who share it.

## Quick checklist

- Have we listed the systems with a bus factor of one?
- Are we capturing walkthroughs, incident notes and explanations as part of normal work?
- Does our AI prompt use a fixed structure and mark gaps as "UNKNOWN" instead of guessing?
- Has the expert reviewed the draft, and has someone else successfully followed it?
- Is there an owner and a review date for each runbook?

Knowledge silos rarely disappear because someone writes a policy. They disappear when sharing becomes easy and valued. AI handles the easy part: turning the work people already do into documentation others can use.
