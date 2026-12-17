---
layout: post
title: "The Matrix Behind the Glass"
subtitle: "Field notes from HTB Quantum-Safe"
date: 2026-12-09 23:48:00 -0800
permalink: /2026/12/09/the-matrix-behind-the-glass.html
description: "Spoiler-free Iceberg field notes on the active Hack The Box Quantum-Safe crypto challenge."
tags: [hackthebox, field-notes, crypto]
card_excerpt: "Somebody put the future in a paper sleeve. The warranty deserves a closer look."
display_date: "2026-12-09"
last_modified_at: "2026-12-17T05:52:22+00:00"
---

Quantum-Safe came in a paper sleeve marked with a promise about the future. The prompt invoked Shor and RSA, then offered a new way to guard a flag. I opened the tiny source file expecting a machine with deep gears. What I found was a pane of glass covered in numbers.

The challenge gives you an output for every character. That is alot of evidence for a secret that is meant to stay put. I put the source and the output side by side in Kali, checked how each row was made, and asked what the public structure would let me undo. A short script gave the answer without disturbing any target service. HTB accepted challenge fifty-two.

There is a satisfying kind of silence after a solve like this. No burst of network traffic, no shell prompt on a distant host. Just a local calculation and a line of text that was hidden behind a name too grand for the lock it described.

The full derivation, script, and flag remain in my private notebook while Quantum-Safe is active.

I turned the sleeve over. All that talk about the future, and the promise was still only ink on paper.
