---
layout: post
title: "Everything Dies Eventually."
subtitle: "Your Encryption Just Has a Date."
date: 2026-06-27
description: "A hospital changes its records system in 2030. Who updates the copy that left the building two years earlier? A field note on the long life of a secret."
image: /assets/og/everything-dies-eventually.png
tags: [post-quantum, cryptography, security]
last_modified_at: "2026-12-17T05:52:22+00:00"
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

## The names on the headstone

A sufficiently powerful quantum computer would put widely used forms of public-key cryptography at risk. Think about two jobs. A key exchange lets strangers agree on a secret. A digital signature lets you check who signed a message and whether it changed.

The obituary above names families of public-key systems. A file encrypted with AES is a different question. Start with the filing cabinet, then ask how the key got to the person who locked it.

## Three standards and a change request

Here’s the part that ruins a good doom post. We already built the replacement.

In August 2024, [NIST finalized the first three post-quantum standards](https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards). ML-KEM, ML-DSA and SLH-DSA. A generation raised on the prospect of a cryptographic apocalypse gets to spend its evenings filing change requests.

The future arrives as a deprecation notice.

## The unopened diary

A secret has two dates on its headstone. The day somebody got a copy and the day it stopped mattering.

The risk is called “harvest now, decrypt later.” Someone might keep encrypted material today in the hope of reading it years from now. A stolen diary can sit unopened on a shelf for a very long time.

I don’t know who has a copy of your diary. That’s rather the point.

## A deadline you can actually calculate

Try a little calendar arithmetic. These are made-up dates.

Suppose a hospital has to keep a record private until 2046. Replacing its old records system takes four years. If it starts in 2026, the new system goes live in 2030. What happens to a copy somebody made in 2028?

The upgrade reaches the hospital’s archive. It can’t reach into a stranger’s desk drawer and replace the copy sitting there. That’s why the useful planning meeting starts with a list of records and how long each one matters.

## A signed photograph can still lie

Picture a genuine photograph of an empty hospital ward. The caption reads *Five minutes after the evacuation*. The photographer took it three weeks before the ward opened.

A signature can help establish the history of a file. Even a perfectly authentic photograph can come with a lying caption. The camera never took an oath.

## Three jobs for Monday

- Inventory the cryptography you rely on.
- Check whether you can replace an algorithm without rebuilding the whole system.
- Give priority to secrets that need to stay private for years.

That’s the ritual. Deeply unglamorous. The cryptographic equivalent of flossing.

## The date in ink

The blank on that headstone bothered me less once I noticed the blank on the work order.

Somebody has to fill in the box marked *start date*.

Everything dies eventually. The diary has a long life ahead of it.

```text
[ epitaph ]   date unknown
[ work order ]  start ________
+---------------------- EOF --+
```
