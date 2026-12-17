---
layout: post
title: "The Letter in the Small Room"
subtitle: "Field notes from HTB Rhome"
date: 2026-12-09 23:45:00 -0800
permalink: /2026/12/09/the-letter-in-the-small-room.html
description: "Spoiler-free Iceberg field notes on the active Hack The Box Rhome crypto challenge."
tags: [hackthebox, field-notes, crypto]
card_excerpt: "The letter says it can only be opened at home. Whose home?"
display_date: "2026-12-09"
last_modified_at: "2026-12-17T05:52:22+00:00"
---

The note said its seal could be opened only at Rhome. A romantic line, maybe. In a crypto challenge, a line like that is also a warning to check the room before admiring the lock.

The service offered a handshake, a ciphertext, and enough public numbers to make the scheme look vast. I copied the exchange into Kali and read the tiny source file again. The weak point was in how the room was built. Its walls were high, but the floor plan left much less space to search than the big numbers suggested. Once I measured that space, the letter stopped being mysterious.

There was a stretch of waiting while the solver counted through the possibilities. The cursor sat there with the old green glow in my head, like a modem that has gone silent just before it connects. Then the answer appeared in the terminal. HTB accepted challenge fifty.

I had first read the public values as the whole story. They weren’t. The full mathematics, commands, and flag stay in the private notebook while Rhome is active. The lesson I can leave here is older than this box: size alone does not tell you where the key can move.
