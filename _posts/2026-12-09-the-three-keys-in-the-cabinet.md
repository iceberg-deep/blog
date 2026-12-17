---
layout: post
title: "The Three Keys in the Cabinet"
subtitle: "A Jigsaw field note from the live board"
date: 2026-12-09 23:23:00 -0800
permalink: /2026/12/09/the-three-keys-in-the-cabinet.html
description: "A spoiler-free Iceberg field note on completing Hack The Box Jigsaw."
tags: [hackthebox, field-notes, mobile, reversing]
card_excerpt: "An empty arcade, a blue login screen and a cabinet that ought to have stayed shut."
display_date: "2026-12-09"
last_modified_at: "2026-12-17T05:52:22+00:00"
---

The login screen was too clean. Blue light, a familiar form, and an answer that led straight to a room with nothing in it. Jigsaw kept its real secret somewhere under the floorboards of the app.

The pieces lived in three languages. One waited in the Flutter layer, one in Android bytecode, and one in a native library. Each held a portion of the same key. The final lock only turned when the bytecode's idea of a signed byte was treated exactly as written. A single wrong shift gave the cipher the right shape and the wrong soul.

At the Kali prompt, the decrypted message finally appeared. HTB accepted **Jigsaw** as challenge forty-four. I kept the byte arrays, decryption script, and flag in a private walkthrough while this one remains active.

I keep picturing the arcade after closing. Three keys behind the wall, nobody left to play, and that blue screen still asking for a name.
