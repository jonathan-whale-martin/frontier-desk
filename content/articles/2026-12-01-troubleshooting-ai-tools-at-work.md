---
title: "Troubleshooting AI tools at work: what to do when AI gets it wrong"
slug: 2026-12-01-troubleshooting-ai-tools-at-work
date: 2026-12-01T14:00:00Z
summary: "AI tools fail differently from normal software, with no error codes and confident wrong answers. A step-by-step troubleshooting method for teams who rely on AI every day."
tags:
- AI for business
why_it_matters: ""
sources: []
author: Jonathan Whale-Martin
type: guide
ai_drafted: true
---

When normal business software breaks, it usually tells you. You get an error message, a code, a log entry, something to search for. AI tools are different. When they go wrong, they often look exactly like they are working: the answer arrives quickly, it is well written, and it is wrong.

That makes AI problems easy to miss and hard to fix by guesswork. The good news is that the same troubleshooting discipline used for business-critical applications works for AI too. You just need to know where AI tools tend to fail.

"I've spent the last 20 years troubleshooting all kinds of systems, from Windows servers to Unix and Linux, often diagnosing problems by reading error logs line by line." Initially monitoring would alert me me to an issue that needed further investigation by interrogating the logs. Of course logs can be very often huge so pinpointing the issue could be time consuming sometimes. AI has changed this. I will go into detail in my second guide.

## Step 1: Describe the symptom precisely

"The AI is rubbish" is not something anyone can fix. Start by writing down exactly what went wrong. Most AI problems fall into one of these types:

- **Wrong or invented facts.** It states something untrue with confidence, such as a policy that doesn't exist or a figure it made up.
- **Ignored instructions.** You asked for 200 words, British spelling or a table, and got something else.
- **Inconsistent results.** The same request gives a good answer one day and a poor one the next.
- **Refusals.** It declines a perfectly normal work task.
- **Forgetting.** In a long conversation it loses track of details you gave earlier.
- **Out-of-date answers.** It describes products, prices or rules as they were, not as they are.
- **Integration failures.** A connected tool, automation or API stops working, times out or returns errors.

Save the exact prompt, any files you attached, the output and the time. Screenshots are fine. Without these, you are troubleshooting from memory.

## Step 2: Reproduce it

Run the same request again, ideally three to five times. AI tools are not fully predictable: the same input can produce different outputs. Note how often the problem appears. "Wrong every time" and "wrong one time in five" usually have different causes.

Then check whether anything changed. AI companies update their models regularly, and a tool that behaved well last month may behave differently after an update. Check which model or version you are using, whether a colleague changed shared settings or instructions, and whether the documents the tool draws on have changed.

One of the most difficult errors that i have previously tried to find the source of are 503 'Service Unavailable' browser errors. They can include Server overloads, maintenance and updates, app craches and misconfigurations, CDN, edge or origin issues (example: Cloudflare) often caused by bots. Causing an outage to the website. This required quick investigations to find the true source and a fix.

## Step 3: Isolate the cause

Once you can reproduce the problem, match it to the most likely cause.

**Wrong or invented facts.** The model is filling a gap. It either doesn't have the information or wasn't told to use only the information you gave it. Give it the source material directly, tell it to answer only from that material and to say "I don't know" when the answer isn't there, and ask it to quote or cite where each fact came from. Then check those citations.

**Ignored instructions.** Important instructions are often buried, vague or contradicting each other. Put the most important requirements first, number them, and remove anything that conflicts. A short example of exactly what you want is often worth more than a paragraph of description.

**Inconsistent results.** The prompt leaves too much room for interpretation. Turn successful requests into a reusable template with the same structure, the same instructions and an example of a good answer. If your tool offers a setting for creativity or "temperature", lower it for factual work.

**Refusals.** Safety systems sometimes misread an ordinary request as a risky one. Explain the business context plainly, break large tasks into smaller steps, and check whether your organisation's admin settings restrict certain features.

**Forgetting.** Long conversations can exceed how much the model can keep track of at once. Start a fresh conversation for each new task, and begin it with a short summary of the key facts.

**Out-of-date answers.** Models learn from data up to a fixed date. For anything that changes, such as prices, laws, product features or who holds a job, give the tool current information or use a version that can search the web, and check the answer against an official source.

**Integration failures.** Treat these like any other system fault. Check the provider's status page for outages, then check permissions, usage limits and whether an access key or connection has expired. Expired keys and reached spending limits are among the most common causes of an automation that "suddenly stopped working".

## Step 4: Change one thing at a time

It is tempting to rewrite the whole prompt and hope. Resist it. Change one thing, test again, and keep notes. If you change five things at once and the problem disappears, you won't know which change fixed it, or what to do when it comes back.

Build a small test set: five to ten real examples, including the ones that failed, with a note of what a good answer looks like. Run every change against the whole set. A fix that solves one case but breaks three others is not a fix.

## Step 5: Put permanent checks in place

Once a problem is fixed, make sure it stays fixed and that the next one is caught early:

- **Human review** for anything that goes to customers, affects money or makes a decision about a person.
- **Sources on every factual answer**, so checking takes seconds rather than minutes.
- **A simple log** of known problems and their fixes, shared with the team.
- **A clear owner** for each AI tool, who watches for vendor updates and re-runs the test set after a change.
- **An easy way for staff to report bad answers**, with the prompt and output attached.

## When to escalate to the vendor

If you have tried the steps above and the problem persists, contact the tool's support team. You will get a much faster answer if you send:

1. The exact prompt, files and output, with the date and time.
2. The model or version, and the product or plan you are on.
3. How often it happens, and how to reproduce it.
4. What you have already tried.

## Quick checklist

- Have I written down the exact symptom and saved the prompt and output?
- Can I reproduce it, and how often does it happen?
- Has the model, a setting, or the source material changed?
- Have I given the tool the information it needs, and told it to say when it doesn't know?
- Did I change only one thing before testing again?
- Is there a human check before this output reaches a customer?

AI tools are now part of everyday work, and like any business system, they need someone who understands how they fail. The teams that get the most from AI aren't the ones with the cleverest prompts. They are the ones that notice problems early, fix them methodically and check the results.

Are you an Engineer or a Developer. Depending on your role one thing remains true that depending on your role you have your own independent unique strategy for finding a problem and then subsequently understanding this in a way that makes sense to you and your role. AI does help you to start understanding the other side of the fence. In all of my roles there has always been a constant intentional divide between dev teams and operations. Anyone who has ever worked in a DevOps role will understand this and will have experienced the same somewhere in the work history.

What never made sense to me is why this was never avoided. Now it can AI allows an Engineer to understand Development and a Developer to understand Operations therefore levelling out the playing field. What do you think. Is this a good thing or a bad thing?
