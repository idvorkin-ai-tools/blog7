---
layout: post
title: "Apple's Scariest Dialog: Hostile to Agents, or Protecting Me?"
permalink: /apple-vs-agents
tags:
  - ai
  - security
redirect_from:
  - /apple-hostile-to-agents
ai_default_image: true
---

Apple has gone crazy on the scary dialogs. I gave one of my own apps, [Live Control](/mac-enabling-environment#what-sees), permission to see and use my Mac, and got a stop sign, a wall of my own photos, and five things to OK one at a time. Is Apple hostile to agents, or is it just protecting users? I think it's protecting users. But the safer choice it offers doesn't work for agents, and that part is hostile.

{% include ai-slop.html percent="95" %}

{% include blob_image_float_right.html src="blog/apple-scariest-dialog.webp" alt="A Mac dialog with a red stop sign: Your Mac will not be able to protect your data from Live Control. Under it are rows of small photos, blurred here, and five red OK buttons, from Read, Change, Delete, and Export All Your Data to Read and Monitor Everything. The last button is Allow System & App Protection Override" %}

<!-- prettier-ignore-start -->
<!-- vim-markdown-toc-start -->

- [The dialog is right](#the-dialog-is-right)
- [It says the same about everyone](#it-says-the-same-about-everyone)
- [The safer choice doesn't work for agents](#the-safer-choice-doesnt-work-for-agents)
- [What's in it for Apple?](#whats-in-it-for-apple)
- [What I want instead](#what-i-want-instead)

<!-- vim-markdown-toc-end -->
<!-- prettier-ignore-end -->

## The dialog is right

An app with this permission can read my messages, press any button, and watch what I type. That was true when the setting was called Accessibility and took one switch. Now you can't miss it.

Apple says agents are a reason. From its [October note](https://developer.apple.com/news/?id=p6zjojqw) on Full Disk Access, the sister permission that got the same treatment:

> "As AI agents become increasingly capable and autonomous, the risks associated with this level of access will grow substantially."

I agree. An agent reads web pages and mail written by strangers, and [some of those will try to give it orders](/ai-security#attack-vectors). An agent that can be talked into things, holding the keys to my whole Mac, deserves a stop sign.

## It says the same about everyone

A volume control needs this permission too. Its makers, Rogue Amoeba, [say](https://weblog.rogueamoeba.com/2026/12/09/soundsource-6-3-and-new-macos-permissions/):

> "This dialog implies that the app will access frightening amounts of personal data. SoundSource most certainly does not."

Adam Engst at [TidBITS](https://tidbits.com/2026/12/08/macos-27-3-makes-app-permissions-scarier-and-more-confusing/) wants apps to be able to say what they need it for. They can't, so the volume control and the agent get the same five warnings. When every app gets the stop sign, I learn to press OK five times.

## The safer choice doesn't work for agents

Apple did add a smaller permission. With [Choose Apps](https://support.apple.com/en-us/149699), I pick which apps another app may control, and whether it has to ask first. That's what I'd want for an agent.

But [Claude Code's own instructions](https://code.claude.com/docs/en/computer-use) say to skip it:

> "Claude can't click or type reliably if you click Choose Apps."

So the choice is everything or nothing, and people who want an agent will pick everything. The warning is honest, and it still moves me to the riskier button.

## What's in it for Apple?

Amazon did this first. It [blocks the agents I want to shop with](/amazon#customer-obsession), and its order emails stopped saying what I bought, so an agent can't learn it from my Gmail either. The reason it gives is safety. What's in it for Amazon: it has its own shopping agent, Rufus.

Apple's stated reason is that people should know what they're giving away. I believe that. The rest is my guess:

1. **Its own agents come next, and they'll be the safe ones.** Apple has [App Intents](https://developer.apple.com/documentation/appintents), where each app decides what Siri may do in it. That really is safer than an agent that can click anything. It also makes Apple the one who decides what an agent can do. Nick Heer [bets](https://pxlnv.com/linklog/apple-previews-fda-restrictions/) "you will not need to jump through hoops to give Siri access to all the same stuff."
2. **It doesn't want the blame.** Some agent will leak somebody's messages, and the headline will say "Mac". Now Apple can say it warned you, five times.
3. **It was quick.** The old permission was built for screen readers, which need everything. Splitting it finely is slow work, and a red dialog isn't.

There's a big difference: Amazon says no, and Apple says "are you sure?" five times. I can still say yes on my Mac. What would change my mind about the first guess is a Choose Apps that works for everyone's agents.

## What I want instead

- **Choose Apps that works:** clicking and typing in the two apps I picked, and nowhere else.
- **A reason from the app:** "I change the volume", with Apple holding it to that.
- **A time limit:** yes for the next hour, not forever.
- **Look without touching:** Live Control mostly needs to see what I'm pointing at.

Until then I press OK five times, for apps I built or trust. I'd rather have a smaller yes to give.
