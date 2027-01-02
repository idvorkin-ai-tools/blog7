---
layout: post
title: "Amazon vs Agents: It Won't Let Mine Shop"
permalink: /amazon-vs-agents
tags:
  - ai
  - versus agents
redirect_from:
  - /amazon-hostile-to-agents
ai_default_image: true
---

I want my AI assistant to reorder the usual stuff and compare options for me. Amazon says no. It blocks the agents I'd send, and it took the product names out of its emails, so my agent can't even look up what I bought.

{% include ai-slop.html percent="85" %}

<!-- prettier-ignore-start -->
<!-- vim-markdown-toc-start -->

- [It blocks the agents I want to shop with](#it-blocks-the-agents-i-want-to-shop-with)
- [Its emails stopped telling me what I bought](#its-emails-stopped-telling-me-what-i-bought)
- [What's in it for Amazon?](#whats-in-it-for-amazon)
- [Apple does it differently](#apple-does-it-differently)

<!-- vim-markdown-toc-end -->
<!-- prettier-ignore-end -->

## It blocks the agents I want to shop with

Amazon's [robots.txt](https://www.amazon.com/robots.txt) disallows not just training crawlers but the agents that act for a person: `ChatGPT-User`, `Claude-User`, `Perplexity-User` and Google's Project Mariner ([Modern Retail](https://www.modernretail.co/technology/amazon-expands-its-fight-to-keep-ai-bots-off-its-e-commerce-site/)).

When Perplexity's Comet browser shopped anyway, Amazon sued. A judge [blocked Comet in March 2026](https://www.geekwire.com/2026/judge-blocks-perplexitys-ai-bot-from-shopping-on-amazon-in-early-test-of-agentic-commerce/), and the Ninth Circuit [reversed it in August](https://www.yahoo.com/news/politics/articles/perplexity-wins-appeal-against-amazon-201603244.html), reasoning that Amazon's users, not Perplexity, were the ones accessing the site. That's how I see it too: my agent is me, with less patience for scrolling.

## Its emails stopped telling me what I bought

Order and shipping emails now say "Your Beauty item is confirmed!" or "Ordered: 1 Essentials item", with a total and a link but no product name ([Michael Tsai](https://mjtsai.com/blog/2020/06/01/unhelpful-amazon-order-confirmation-e-mails/) has tracked the stripping since 2020).

Gmail used to be where I searched for when I last bought the air filters, or skimmed what was arriving today. Now every Amazon email says the same nothing. I have to log in to Amazon to find out, and so would my agent, which isn't allowed in.

## What's in it for Amazon?

To be fair, there are real reasons. An agent holding my password is a fraud risk, and itemized emails fed the analytics firms that scrape inboxes.

But Amazon likes agents fine when they're its own. Rufus, its shopping chatbot, helps me shop on Amazon. [Buy for Me](https://www.aboutamazon.com/news/retail/amazon-shopping-app-buy-for-me-brands) goes to other brands' websites and buys there on my behalf, which is what Amazon won't let my agent do on Amazon.

An agent that works for me skips the ads and buys the cheaper one. An agent that works for Amazon doesn't have to. Both fixes protect Amazon's data and its ad business more than they serve me, whatever [the first Leadership Principle](/amazon#customer-obsession) says.

## Apple does it differently

[Apple's scariest dialog](/apple-vs-agents) is hostile in its own way: a stop sign and five OKs before an agent may use my Mac. But at the end there's a button that says yes. On Amazon there's no button.
