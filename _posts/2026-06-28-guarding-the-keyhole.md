---
layout: post
title: "Guarding the Keyhole"
subtitle: "How Defenders Actually Catch a Distillation Attack"
date: 2026-06-28 02:00:00 +0000
description: "You cannot lock a door that has to answer paying customers. So how do you actually catch a distillation attack? Read the shape of the traffic, salt the outputs, and price the heist."
image: /assets/og/guarding-the-keyhole.png
tags: [ai-security, defense, distillation]
last_modified_at: "2026-12-17T05:52:22+00:00"
---

You cannot lock a door that has to stay open. That is the whole defensive problem in one sentence. The API exists to answer paying customers, and the extractor is paying, or at least laundering money that looks enough like paying. You cannot block the queries without blocking the business. So defense against a distillation attack is not a lock. It is everything you do once you accept that the door stays open.

```
        T H E   K E Y H O L E ,   W A T C H E D
        =======================================
        queries  )))  )))  )))  )))  )))   the sweep
                  \                   /
                   \     one shape   /
                    v               v
                 [ S E N T R Y ]   reads the pattern,
                                   not the question
                       |
                       v
        every answer leaves wearing a mark.
        clone the answers, you clone the mark.
                                            守
```

## 0x01 · you cannot lock the door

A service that answers questions for a living has a problem. A customer and somebody collecting examples for a rival model can ask the very same question. Even a pattern across accounts needs interpretation. See [Anthropic’s February disclosure](https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks) for the provider’s view.

A pattern can justify a closer look. Proving who was behind it takes more work.

## 0x02 · see the shape, not the request

Detection lives at the altitude where the pattern shows up. One account asking ten thousand coding questions trips an alarm. Ten thousand accounts asking one coding question each does not, unless you can see all ten thousand at once and notice they rhyme.

That broad view is a privilege of the provider. Outside the building, the rest of us have to ask which ordinary customers could have made the same pattern.

## 0x03 · salt the well

You probably cannot stop them copying. So make the copy carry evidence.

This is the interesting front, and the most research stage, so hold it loosely. The idea is to watermark the outputs, to bias the model's word choices into a statistical pattern that is invisible to a reader but obvious to anyone holding the key. Seed canary responses, distinctive answers to rare prompts that no honest training set would ever contain.

If an unusual marker turns up in a second system, it gives you a lead. How often would it appear by chance? Could both systems have seen the same public document? I’d want those answers before putting a name on the file.

The catch is that distillation is lossy by design, and a watermark can wash out in the same blur that smears the safety. So this is a probabilistic smell, not a serial number. Useful, not magic.

## 0x04 · raise the cost

If you cannot stop it and cannot always catch it, you make it expensive enough to hurt.

Every extra identity check, payment review or limit has a cost. A small research group and a large competitor may both want more capacity on deadline. Only one of them can casually pay for another week of paperwork.

Ask who abandoned the service after the check. That number belongs next to the number of accounts it stopped.

Imagine a hundred people in the queue and ten turned away. The night manager writes “ten stopped” and calls it a success. In the morning, nine people come back with valid tickets.

Nine of the ten rejections were mistakes. Was the tenth a good catch? We still don’t know. An empty chair in the complaints office makes a rotten witness.

## 0x05 · the customer who never came back

Here is the part the vendor pitch leaves out. Every one of these defenses is also a tax on the people you actually want. Identity checks annoy legitimate users. Rate limits throttle your biggest fans. Aggressive anomaly detection flags the harmless weirdo who really does ask ten thousand coding questions. Defense is a dial, not a switch, and cranking it hurts the business you are protecting.

Even an expensive review can miss misuse. Count the mistakes in both directions.

Hold both. You cannot lock the keyhole. You can absolutely make whoever looks through it regret the bill.

## 0x06 · outro

```
you cannot close the keyhole. it has to answer the room.
so you watch the shape, you salt the answers, you price the heist.
not a wall. a tax, a tripwire, and a fingerprint.

the accountant would like to see both columns.

watch your traffic. mark your outputs. wear black.

                                                            EOF
```

*December 16 revision. I’ve separated provider allegations from my interpretation and clarified what account counts can establish.*

---

*Dispatch 3 of 4*  ·  [The keyhole](/2026/06/27/stealing-a-mind-through-the-keyhole.html)  /  [Mythos](/2026/06/28/mythos.html)  /  **Guarding the keyhole**  /  [Conscience](/2026/06/28/conscience-doesnt.html)
