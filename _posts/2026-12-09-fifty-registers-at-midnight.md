---
layout: post
title: "Fifty Registers at Midnight"
subtitle: "An ARMs Race field note from the live board"
date: 2026-12-09 23:09:00 -0800
permalink: /2026/12/09/fifty-registers-at-midnight.html
description: "A spoiler-free Iceberg field note on completing Hack The Box ARMs Race."
tags: [hackthebox, field-notes, reversing, arm]
card_excerpt: "Fifty rounds of the same question. After the last one, the silence feels like a trick."
display_date: "2026-12-09"
last_modified_at: "2026-12-17T05:52:22+00:00"
---

The first strip of machine code came with a question. When the lights go out, what number is left in the register?

Think of a register as a tiny chalkboard inside the processor. I wanted the number still written there when the bell rang.

**ARMs Race** asked that question fifty times. I watched the first circuit in a disassembler, then let a small emulator follow the rest. The byte strings grew longer as the rounds passed. The terminal kept answering, one unsigned number after another, until the board finally gave up its message. HTB accepted challenge forty-one.

The emulator, round handling, and flag stay in my private walkthrough while this challenge is active.

After fifty rounds I caught myself waiting for the fifty-first. The cursor blinked. For once, it was my turn to ask a question.
