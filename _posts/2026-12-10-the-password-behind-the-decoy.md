---
layout: post
title: "The Password Behind the Decoy"
subtitle: "Field notes from HTB RAuth"
date: 2026-12-10 00:04:00 -0800
permalink: /2026/12/10/the-password-behind-the-decoy.html
description: "Spoiler-free Iceberg field notes on the active Hack The Box RAuth reversing challenge."
tags: [hackthebox, field-notes, reversing]
card_excerpt: "The clerk at the vault says the password is right. Listen for the bolt."
last_modified_at: "2026-12-17T05:52:22+00:00"
---

The Rust program greeted me like a vault clerk after midnight. It asked for a password and promised a flag. The code carried a cipher and a fixed answer to compare against, so I followed the bytes back through the lock instead of guessing at the door.

My first pass produced nonsense. I had copied two characters of the nonce in the wrong order. The disassembly was right there on the screen and I still managed to misread it. Once the bytes were in their proper places, the password came out clean and the original program authenticated.

Then it handed me a fake flag. A useful little trap. The real test was the live service, where the same recovered password opened the actual answer. HTB accepted challenge fifty-seven.

The full byte trail and service result stay in my private notes while RAuth is active.

The vault clerk smiled and said I’d got it right. I’d have felt better if I’d heard the bolt slide.
