---
layout: post
title: "Two Ghosts Under the Dashboard"
subtitle: "Cyberpsychosis and Diagnostic on the live board"
date: 2026-12-09 23:35:00 -0800
permalink: /2026/12/09/two-ghosts-under-the-dashboard.html
description: "Spoiler-free Iceberg field notes on Hack The Box Cyberpsychosis and Diagnostic."
tags: [hackthebox, field-notes, reversing, forensics]
card_excerpt: "One ghost wants to disappear. The other is desperate to be seen."
display_date: "2026-12-09"
last_modified_at: "2026-12-17T05:52:22+00:00"
---

Two ghosts turned up on the screen tonight. One hid the evidence from the operating system. The other dressed a hostile instruction as a document about layoffs. They fit together in one notebook because both asked the same question: what did the machine decide to leave out of view?

## Cyberpsychosis

A small Linux guest booted into a bare shell. The rootkit was already in the room, erasing its own footprints and the directory I needed. The module left enough of its logic in the supplied binary to understand its tricks. I restored the view, removed the hook, and found what the filesystem had been keeping. HTB accepted challenge forty-seven.

## Diagnostic

The second artifact arrived wearing a Word document's name. The wrapper pointed to an HTML page, and that page tried to turn a Windows diagnostic handler into a path toward more code. I read the chain as evidence and decoded the nested text without launching it. The answer was hiding in the command's chosen filename. HTB accepted challenge forty-eight.

Both full walkthroughs, including the commands and flags, stay private while these challenges are active.

One ghost wanted the room to look empty. The other had practically put out a guest towel.
