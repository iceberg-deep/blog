---
layout: post
title: "Everything Dies Eventually."
subtitle: "Your Encryption Just Has a Date."
date: 2026-06-27
description: "The quantum threat to crypto is real. The doomsday version on your feed isn't. What actually breaks, what survives, and why harvest now decrypt later is the part that should scare you."
image: /assets/og/everything-dies-eventually.png
tags: [post-quantum, cryptography, security]
---

The obituary for your encryption is missing a date. That hasn’t stopped the funeral industry from sending estimates.

The question worth asking today is how long your secrets have to last.

```
            +----------------------+
            |       R . I . P      |
            |                      |
            |   RSA   ECC   DH     |
            |   key exchange and   |
            |   digital signatures |
            |                      |
            |   d. the day a CRQC  |
            |      finally boots   |
        ____|______________________|____
        harvest now  >>>>>>>>  decrypt later

        still standing:  AES 256  .  hashing
```

So pour yourself something dark, put on something from 2004 that your parents hated, and let me walk you through how the lights actually go out.

## What dies first

A sufficiently powerful quantum computer would put widely used forms of public-key cryptography at risk. Think about two jobs. A key exchange lets strangers agree on a secret. A digital signature lets you check who signed a message and whether it changed.

The obituary above names families of public-key systems. A file encrypted with AES is a different question. Start with the filing cabinet, then ask how the key got to the person who locked it.

## The plot twist nobody screenshots

Here’s the part that ruins a good doom post. We already built the replacement.

In August 2024, [NIST finalized the first three post-quantum standards](https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards). ML-KEM, ML-DSA and SLH-DSA. A generation raised on the prospect of a cryptographic apocalypse gets to spend its evenings filing change requests.

The future arrives as a deprecation notice.

## The thing that should actually keep you awake

A secret has two dates on its headstone. The day somebody got a copy and the day it stopped mattering.

The risk is called “harvest now, decrypt later.” Someone might keep encrypted material today in the hope of reading it years from now. A stolen diary can sit unopened on a shelf for a very long time.

I don’t know who has a copy of your diary. That’s rather the point.

## About that doomsday date

Let’s talk timelines, since everyone loves to pick a year and panic.

I can give you the publication date of a standard. I can’t give you the day a future computer will put your particular archive at risk.

Those two clocks explain the urgency. A hospital may need to keep a record confidential for decades. A system upgrade may take years. Neither deadline waits for a prediction market to settle.

## And no, quantum does not make deepfakes

Please for the love of everything, stop welding these two monsters into one. A quantum computer does not forge your video evidence. That is generative AI, an entirely separate creature with its own body count. They are not the same beast wearing different eyeliner.

A signature can help establish the history of a file. Even a perfectly authentic photograph can come with a lying caption. The camera never took an oath.

## What you actually do, since you did not ask

- Inventory the cryptography you rely on.
- Check whether you can replace an algorithm without rebuilding the whole system.
- Give priority to secrets that need to stay private for years.

That’s the ritual. Deeply unglamorous. The cryptographic equivalent of flossing.

## The closing nobody wants

The sky is not falling. It never is. It just lowers itself slowly while everyone argues about the exact hour.

The only date I’d write in ink is the day you plan to start the migration.

Everything dies eventually. Your encryption just has a date. Plan around it.

```text
[ epitaph ]  check the date.
+---------------------- EOF --+
```
