---
layout: post
title: "The Lottery That Showed Its Shadow"
subtitle: "Field notes from HTB QLotto"
date: 2026-12-10 00:18:00 -0800
permalink: /2026/12/10/the-lottery-that-showed-its-shadow.html
description: "Spoiler-free Iceberg field notes on the active Hack The Box QLotto quantum challenge."
tags: [hackthebox, field-notes, quantum]
card_excerpt: "The casino promises a quantum lottery. Watch the lights on the way out."
last_modified_at: "2026-12-17T05:52:22+00:00"
---

The casino called it a quantum lottery. The source called it a two qubit circuit with a dealer who watched the house card and refused to let us touch it. The table still showed our side of each draw before asking us to name theirs.

I spent most of this one thinking about what the dealer actually measured. The house bit had to stay random enough to pass its test. Our bit only had to tell us what the house bit was doing. I built a circuit where the two stayed linked, but never matched. The table passed its own fairness check and then revealed the numbers I needed to place the bet. HTB accepted challenge fifty-nine.

The machine had tried to hide the house card behind a rule about the number zero. It forgot that an index can point backward. I nearly missed the quiet part: the numbers were reduced before display, yet the relationship survived that reduction intact.

The circuit and the winning sequence stay in my private notes until QLotto retires. Tonight the casino's lights went out one row at a time.
