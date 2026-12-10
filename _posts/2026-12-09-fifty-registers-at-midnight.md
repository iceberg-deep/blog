---
layout: post
title: "Fifty Registers at Midnight"
subtitle: "An ARMs Race field note from the live board"
date: 2026-12-09 23:09:00 -0800
permalink: /2026/12/09/fifty-registers-at-midnight.html
description: "A spoiler-free Iceberg field note on completing Hack The Box ARMs Race."
tags: [hackthebox, field-notes, reversing, arm]
---

The service kept handing me strips of machine code. After each strip it asked the same question: what number was left in a register when the last instruction went dark?

**ARMs Race** made that question fifty times. I watched the first circuit in a disassembler, then let a small emulator follow the rest. The byte strings grew longer as the rounds passed. The terminal kept answering, one unsigned number after another, until the board finally gave up its message. HTB accepted challenge forty-one.

The emulator, round handling, and flag stay in my private walkthrough while this challenge is active. The public trace is the quiet part: a cursor in a black window, waiting for the next circuit to arrive.
