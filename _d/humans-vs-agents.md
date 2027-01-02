---
layout: post
title: "Humans vs Agents: Which Complaints Hold Up?"
permalink: /humans-vs-agents
tags:
  - ai
  - versus agents
redirect_from:
  - /ai-complaints
  - /against-ai
ai_default_image: true
---

Doomers expect the world to go boom. [Bloomers](https://knowledge.wharton.upenn.edu/article/embracing-ai-are-you-a-doomer-gloomer-zoomer-or-bloomer/) expect it to bloom. I'm a bloomer: incredibly optimistic about AI, and talking to agents all day. So maybe you shouldn't trust me.

{% include ai-slop.html percent="95" %}

Here are the arguments I keep having: it drinks the rivers dry, raises the power bill, takes the kids' first jobs. I had my AI look each one up. Water mostly falls apart. Several of the others don't.

{% include alert.html content="My AI did the research, and it's Claude, made by Anthropic. That's one of the companies people are complaining about, so follow the links." style="info" %}

| The complaint                  | Where it stands in January 2027                            |
| ------------------------------ | ---------------------------------------------------------- |
| It drinks our water            | **Mostly wrong**, but it can be right in one town          |
| It raises our power bills      | **Partly right**: tiny per question, real on one big grid  |
| It takes our jobs              | **Nobody knows yet**; worst signs are for beginners        |
| It was trained on stolen work  | **Partly right**: taken without asking, yes; illegal, open |
| It fills the world with slop   | **Partly right**                                           |
| It makes us think less         | **Partly right**: depends on who does the work             |
| It'll run out of training data | **Maybe for public text**; there are other ways to learn   |
| It's just a stochastic parrot  | **Hard to believe now**, though it still makes things up   |
| You can't trust it with keys   | **Right**                                                  |

<!-- prettier-ignore-start -->
<!-- vim-markdown-toc-start -->

- [Water](#water)
- [Electricity](#electricity)
- [Jobs](#jobs)
- [Stolen work](#stolen-work)
- [Slop](#slop)
- [Thinking less](#thinking-less)
- [Running out of data](#running-out-of-data)
- [Just a parrot](#just-a-parrot)
- [Trusting agents](#trusting-agents)

<!-- vim-markdown-toc-end -->
<!-- prettier-ignore-end -->

## Water

**Per question it's drops.** Google measured its typical Gemini text question at [0.26 mL](https://arxiv.org/abs/2508.15734), about five drops. I used to say half a liter per question on [my own AI page](/ai-faq#what-about-ais-environmental-impact). That was wrong: the study it comes from says half a liter for [10 to 50 answers](https://arxiv.org/abs/2304.03271), and that was GPT-3.

**Isn't it a closed system?** I thought so too, and half of it is. The water that touches the computers can go round and round. But then the heat has to leave the building, and the cheap way is a [cooling tower that evaporates water](https://arxiv.org/abs/2603.02705). That water's gone. You can skip the evaporating: Microsoft has a design where the loop is [filled once, when it's built](https://www.microsoft.com/en-us/microsoft-cloud/blog/2024/12/09/sustainable-by-design-next-generation-datacenters-consume-zero-water-for-cooling/). It takes more electricity, and many power plants use water too.

**For the whole US it's small.** All data centers, AI or not, used 17.4 billion gallons themselves in 2023, and their power plants another 211 billion. Together that's [under 1% of the country's water](https://www2.itif.org/2026-data-centers-water.pdf).

**For one town it can be a lot.** Of 65 data centers, the smallest took 270 gallons a day and the biggest [3.9 million](https://pacinst.org/wp-content/uploads/2026/09/Issue-Brief_AI-Data-Centers-2026_Final.pdf). Three quarters of what they all took was drinking water. If the big one's in your dry county, the national average is no comfort.

## Electricity

**Per question, small again:** 0.24 Wh, less than [nine seconds of TV](https://arxiv.org/abs/2508.15734). Agents that work for an hour use far more than one question does.

**All together, it's growing fast.** Data centers used [17% more electricity in 2025](https://www.iea.org/news/data-centre-electricity-use-surged-in-2025-even-with-tightening-bottlenecks-driving-a-scramble-for-solutions), when everything together grew 3%.

**Bills depend on where you live.** On PJM, the biggest US grid, the independent monitor puts $6.3 billion of a $16.4 billion yearly cost down to data centers. Its president [says](https://www.industrialinfo.com/iirenergy/industry-news/article/report-data-centers-create-about-us63-billion-in-electric-costs-for-pjm-customers--360334) "This is a cost being imposed on all customers in the PJM footprint." Outside PJM, a study of [what drives electricity rates](https://www.ethree.com/wp-content/uploads/2026/05/Understanding-the-Drivers-of-Rising-Electricity-Rates-and-the-Role-of-Data-Centers_E3-2026.pdf) didn't find the same.

## Jobs

**Mass layoffs from AI haven't shown up.** Yale keeps a tracker, and in December it [said](https://budgetlab.yale.edu/research/tracking-impact-ai-labor-market) "Measures of AI usage show no connection to changes in employment or unemployment."

**Beginners are the worry.** In jobs AI can do, workers aged 22 to 25 are [19% below](https://digitaleconomy.stanford.edu/app/uploads/2026/08/Canaries_August2026.pdf) where they'd be if they had kept up with their peers in other jobs. Companies aren't firing them, they just don't hire them. The authors are careful: they call these "early, descriptive indicators", not proof that AI did it.

If it's true, it's the worst one on this page. Nobody becomes an expert without being a beginner first.

**What's left for me?** There's some chance no jobs are left. But as long as there are jobs, I'm pretty sure I'll have one. If the agent writes the code, two things stay mine: saying what should be built, and making sure it's right. I wrote that up in [What's Left in Engineering?](/whats-left) It's how an old hand sees it, and a beginner may not get the chance to learn either one.

## Stolen work

**Hold on, this isn't new.** Since the dawn of time we've been taking content and changing it. Writers learn by reading, and bands start with covers. So learning from other people's work seems totally reasonable to me. It doesn't seem broken.

**What's new is how much, and how they got it.** They didn't ask. Anthropic downloaded over seven million pirated books. A judge said training on books was fair use, but [keeping the pirated ones wasn't](https://storage.courtlistener.com/recap/gov.uscourts.cand.434709/gov.uscourts.cand.434709.231.0_4.pdf), and the company settled for $1.5 billion, [about $3,000 a book](https://www.npr.org/2025/09/05/nx-s1-5529404/anthropic-settlement-authors-copyright-ai). No US appeals court has ruled on training itself for the kind of AI I use, as far as I could find.

**Then should you be allowed to distill?** Distilling is training your AI on the answers of a better one. To me that looks like what the labs did with everybody's work in the first place. But they forbid it: OpenAI says you can't ["use Output to develop models that compete with OpenAI"](https://openai.com/policies/row-terms-of-use/), and [Anthropic's terms](https://www.anthropic.com/legal/commercial-terms) say about the same. Anthropic does call distilling ["a widely used and legitimate training method"](https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks). It was objecting to three Chinese labs that it says used 24,000 fake accounts to do it. Fake accounts are a fair complaint. But a lab telling others not to learn from its work is a little funny. And yes, the AI that helped me write this is theirs.

I still try to credit people, and I pay creators directly when I can.

## Slop

**There's a lot of it, and it isn't most of the web.** Pew looked at 10,000 pages in July, and [10% showed significant signs of AI writing](https://www.pewresearch.org/data-labs/2026/08/20/how-much-of-the-internet-is-written-with-ai/). Tools that spot AI make mistakes, and AI-written doesn't have to mean bad.

**Somebody has to read it.** The people behind curl, which is in nearly everything, stopped paying for bug reports because the fake ones buried them: ["Not even one in twenty was real."](https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/)

**Human sludge was here first.** From [AI Slop vs. Human Sludge](/chow#ai-slop-vs-human-sludge):

> "Humans produce low-density garbage without any AI help ... The bar isn't 'as good as a human.' The bar is 'as good as the actual content humans produce' - and that bar is surprisingly low."

But sludge took somebody an afternoon to write, and slop takes a second.

**And maybe they haven't tried the latest models.** They're incredible. If what you remember is the emoji-laden stuff from a couple of years ago, try again. That's a bloomer talking, and a good model in lazy hands still makes slop.

## Thinking less

**This one isn't new either.** Since the dawn of time there have been people who want to dive really deep and understand everything, and people who don't. When I finished engineering school in Canada, we had a ceremony for it, the [Ritual of the Calling of an Engineer](https://en.wikipedia.org/wiki/Iron_Ring). What I remember is that as engineers, we're responsible for deeply understanding the world, to make sure it works correctly. We take that on for everybody who doesn't. You get [an iron ring](/Canadian-Spotting) to remember it by. Kipling wrote the ritual, and his poem [The Sons of Martha](https://en.wikipedia.org/wiki/The_Sons_of_Martha) is about the people who take it on. So the people who go deep will keep going deep, and the people who don't, won't. That's just how it's going to be.

**The worry is the ones still learning.** It depends on who does the work. High school students who practiced math with plain GPT-4 did 48% better while they had it. When it was taken away, they did [17% worse than students who never had it](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/). A version that gave hints and not answers mostly avoided that.

Another study found the same split the other way around: students who used AI as a tutor [still knew more a week later](https://arxiv.org/abs/2607.08849), and the gain faded for those who let it write for them.

This is the one I watch in myself. [The struggle was the point](/ai-faq#am-i-outsourcing-my-thinking).

## Running out of data

**For public text, it could be soon.** The best-known estimate is from 2024. It says AI will have used up everything people have written in public [between 2026 and 2032](https://epoch.ai/blog/will-we-run-out-of-data-limits-of-llm-scaling-based-on-human-generated-data).

**That isn't the same as being stuck.** The same people list three ways on: text made by AI, learning from things that aren't text, and getting more out of what's there. They also say AI-made text was only shown to help reliably in narrow areas like math and coding. And doesn't AI go bad if it eats its own output? It does if that replaces the human writing. If you [keep the human writing in the mix](https://arxiv.org/abs/2404.01413), it doesn't.

## Just a parrot

**The phrase is from a 2021 paper.** It said a language model stitches words together from what it has seen, ["without any reference to meaning: a stochastic parrot"](https://doi.org/10.1145/3442188.3445922).

**Parrots don't do new math.** In May, a model from OpenAI [disproved a conjecture by Erdős](https://openai.com/index/model-disproves-discrete-geometry-conjecture/) that had stood since 1946, and outside mathematicians checked the proof. It wasn't a model built for math. To be fair, it combined ideas people already had, and it [got there only half of the time](https://www.understandingai.org/p/openais-milestone-math-breakthrough).

**It does still make things up.** When Anthropic looked inside its own model, it found it [planning its rhymes ahead](https://www.anthropic.com/research/tracing-thoughts-language-model), which isn't parroting. It also found it inventing steps to get to an answer it couldn't work out.

## Trusting agents

**This complaint is right.** An agent can't reliably tell my orders from a stranger's text on a page it reads. In a public contest, [all 13 top models were fooled](https://arxiv.org/abs/2603.15714), between 0.5% and 8.5% of the time. Britain's cyber agency says this kind of attack ["may never be totally mitigated"](https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection).

That's why I think [Apple's scariest dialog](/apple-vs-agents) is right to scare me. [Amazon's reason](/amazon-vs-agents#whats-in-it-for-amazon) for blocking my agent is this one too, with its own interests on top.
