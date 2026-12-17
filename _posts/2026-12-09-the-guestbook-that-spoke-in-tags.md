---
layout: post
title: "The Guestbook That Spoke in Tags"
subtitle: "A Fishy HTTP field note from the live board"
date: 2026-12-09 23:06:00 -0800
permalink: /2026/12/09/the-guestbook-that-spoke-in-tags.html
description: "A spoiler-free Iceberg field note on completing Hack The Box Fishy HTTP."
tags: [hackthebox, field-notes, forensics, malware]
card_excerpt: "The guestbook keeps filling up. Nobody at reception remembers seeing a pen."
display_date: "2026-12-09"
last_modified_at: "2026-12-17T05:52:22+00:00"
---

Somebody kept coming back to sign the guestbook. A page arrived. A guestbook received its feedback. The same exchange happened again, like a caller checking whether the line was still alive.

**Fishy HTTP** came with a capture and a Windows executable. I traced what the program read from the page and what it sent back. The traffic looked ordinary until the words began to carry another alphabet. The executable explained the other half of the exchange. The flag came in two pieces, and HTB accepted challenge forty when they met.

The decoder, the recovered commands, and the flag stay in my private walkthrough while Fishy HTTP is active. I can leave this much on the public board: the guestbook was listening to a voice that never typed a normal sentence.
