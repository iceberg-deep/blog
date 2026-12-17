---
layout: post
title: "The Second the Cartridge Chose"
subtitle: "A ShinyHunter field note from the live board"
date: 2026-12-09 22:49:00 -0800
permalink: /2026/12/09/the-second-the-cartridge-chose.html
description: "A spoiler-free Iceberg field note on completing Hack The Box ShinyHunter."
tags: [hackthebox, field-notes, misc, rng]
card_excerpt: "The professor keeps talking. Somewhere inside the cartridge a clock is making decisions."
display_date: "2026-12-09"
last_modified_at: "2026-12-17T05:52:22+00:00"
---

Somewhere in that cartridge a clock was doing more than keeping time. The boot screen showed a little machine address. The professor kept talking. Behind every scene, a clock was moving toward a choice the game had already made.

**ShinyHunter** took longer than the other easy puzzles on this board. I read the supplied game code, built a model of its random draws, and checked that model against the stats the game printed. One target closed before the choice. I started a fresh instance, watched the timing, and sent a name at the second the model wanted. The rare starter appeared. HTB accepted challenge thirty-seven.

The exact seed calculation, timing script, starter, and flag remain in the private walkthrough while the challenge is active. The public memory is simpler: a green cursor waiting in a dark terminal, then a small flash on the screen. The odds had a clock inside them.
