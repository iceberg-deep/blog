---
layout: post
title: "Stealing a Mind Through the Keyhole"
subtitle: "What a Distillation Attack Actually Is"
date: 2026-06-27 09:00:00 -0700
description: "Two sets of account totals, a vendor’s allegations and a missing report card. What model distillation means and how much the public numbers can establish."
image: /assets/og/stealing-a-mind-through-the-keyhole.png
tags: [ai-security, model-extraction, distillation]
last_modified_at: "2026-12-17T05:52:22+00:00"
---

Suppose a student spends a term taking notes through the keyhole. By June he can give the lecture, right down to the professor’s nervous cough. What, exactly, has he learned? And who let him into the hall?

```text
        TEACHER
          |
          |  answers
          v
        STUDENT
          |
          +-- what carried over?
```

## 0x01 · how a student learns from a teacher

Distillation is old and boring and completely legitimate. You take a big, expensive, smart model. You ask it a mountain of questions. You write down the answers. Then you train a smaller, cheaper model to imitate those answers. The little model never sees how the big model thinks. It only sees what the big model says, and it learns to say the same kind of thing.

That is it. A student copying a tutor's answers until the student can fake the tutor. Frontier labs do this to themselves on purpose all day long, it is how you get a small fast cheap model that behaves almost like the giant one. The technique is not the crime. Remember that, because the headlines will try to make you forget it.

Permission changes the story. It also changes what I owe you as a reporter. I can show you what the vendor alleged. I can’t show you a court ruling on those allegations.

## 0x02 · When a tool becomes an attack

I ask three questions when I read an allegation of unauthorized copying.

One, scale. Not a person poking a chatbot, a machine firing millions of carefully shaped queries designed to map the target model's behavior across every domain you care about.

Two, authorization. Whose answers were used, and on what terms?

Three, intent. You are not asking because you want answers. You are asking because you want the answers as training data, to build a competitor that approximates the original at a fraction of the cost and time it took to make it.

The charge here is that a competitor obtained examples on terms the supplier had expressly refused. That’s the allegation I’m examining.

## 0x03 · The receipts

There are two sets of numbers in circulation. They come from different accounts of events.

According to [reporting on Anthropic’s June 10 letter](https://www.marketscreener.com/news/anthropic-claims-alibaba-ran-brazen-campaign-to-access-its-claude-ai-model-update-ce7f5fd8dd8bf723), the company alleged that Alibaba used nearly 25,000 accounts for almost 29 million exchanges with Claude. Those counts are Anthropic’s. I haven’t seen the underlying account records.

[Anthropic’s February disclosure](https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks) described a separate set of campaigns involving roughly 24,000 accounts and more than 16 million exchanges. Similar account counts make these awfully easy to confuse. I wouldn’t add them together without knowing whether the records overlap.

And even a perfect count of questions wouldn’t tell us how good the student became.

## 0x04 · The missing report card

Imagine the school handing you a list of every book a pupil borrowed. You could reconstruct the syllabus with frightening precision.

You’d still need to see the exam.

## 0x05 · did the student learn when to say no?

Here’s the risk I’d put on the exam.

A student can learn from examples of refusal as well as examples of compliance. Which examples made it into training? What happened when the student faced a question outside the set? The vendor’s account totals answer neither question.

That leaves a risk worth investigating. A system could imitate useful behavior while leaving behind safeguards its users assume came with it.

## 0x06 · What the policy argument leaves out

The political appeal of the story is obvious. A rival appears to have found a cheap route around an expensive obstacle. But how cheap was it?

A bill for questions leaves out the cost of training a student and checking its work. If I sold you a university education for the price of a library card, you’d have questions about the diploma.

## 0x07 · who had permission?

Do not let the war drums rewrite the definition. Distillation is a normal, legitimate, widely used training method. The math is not evil. A small model learning from a big one is how half the cheap fast models you actually use got made.

I’d like to see the attendance register and the exam paper side by side. Until then, I can report the allegations about access. I can’t grade the student.

## 0x08 · Outro

```text
the hallway was crowded.
the grade book is still shut.

                                                            EOF
```

*December 16 revision. I’ve separated provider allegations from my interpretation and clarified what account counts can establish.*

---

*Dispatch 1 of 4*  ·  **The keyhole**  /  [Mythos](/2026/06/28/mythos.html)  /  [Guarding the keyhole](/2026/06/28/guarding-the-keyhole.html)  /  [Conscience](/2026/06/28/conscience-doesnt.html)
