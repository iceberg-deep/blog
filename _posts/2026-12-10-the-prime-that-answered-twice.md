---
layout: post
title: "The Prime That Answered Twice"
subtitle: "Field notes from HTB RSAisEasy"
date: 2026-12-10 00:00:00 -0800
permalink: /2026/12/10/the-prime-that-answered-twice.html
description: "Spoiler-free Iceberg field notes on the active Hack The Box RSAisEasy crypto challenge."
tags: [hackthebox, field-notes, cryptography]
card_excerpt: "A phone book of digits, two sealed envelopes and a fingerprint that turns up twice."
last_modified_at: "2026-12-17T05:52:22+00:00"
---

A tiny Python file arrived with a phone book’s worth of digits. The file was the thin end of the joke. At first glance the numbers had the usual RSA stare: a wall of digits asking you to believe size is the same thing as safety.

I read the generator before touching the ciphertext. Two locks had been made with one piece of metal in common, and the output carried a little more structure than its author meant to show. A short script on the Kali terminal turned that structure into the two plaintext pieces. They fit together without a seam. HTB accepted challenge fifty-six a few minutes after midnight.

This one felt like finding the same fingerprint on two sealed envelopes. The digits weren’t the problem. The relationship between them was.

The exact arithmetic and flag stay in my private notes until RSAisEasy retires. For now, the lesson is simple enough to leave on the wall: when keys share material, the math remembers.
