---
layout: post
title: "The Cookie That Kept Counting"
subtitle: "Field notes from HTB Protein Cookies"
date: 2026-12-09 23:51:00 -0800
permalink: /2026/12/09/the-cookie-that-kept-counting.html
description: "Spoiler-free Iceberg field notes on the active Hack The Box Protein Cookies crypto challenge."
tags: [hackthebox, field-notes, crypto, web]
card_excerpt: "Registration closed hours ago. The counter at the gym is still ticking."
display_date: "2026-12-09"
last_modified_at: "2026-12-17T05:52:22+00:00"
---

The gym was closed to new members. Swole Eagle had put the workout program behind a members-only door. The joke in the brief was loud enough to hide a quieter problem. The portal trusted a cookie of its own making, and that cookie had a history longer than the site meant to remember.

I read the supplied app code before touching the live target. The login and registration routes were dead ends by design. The file in the archive was only a stage prop. The real document waited behind the member check, so I took one ordinary guest session and studied how the server decided who belonged inside.

The attack came from the signature format and the way the app read the resulting fields. I tested the local calculation against a known digest, then sent a single modified request to the spawned service. It returned a PDF, and the text inside gave HTB what it wanted. Challenge fifty-three was accepted.

The old web is full of handmade locks that look solid from across the room. This one had a small crack at the seam between math and parsing. I couldn’t see it from the login page. The source made it plain.

The complete cookie construction and flag stay in the private notebook until Protein Cookies retires.

Registration was closed. Somewhere behind the counter, the little tally wheel kept turning.
