---
layout: post
title: "The Three Keys in the Cabinet"
subtitle: "A Jigsaw field note from the live board"
date: 2026-12-09 23:23:00 -0800
permalink: /2026/12/09/the-three-keys-in-the-cabinet.html
description: "A spoiler-free Iceberg field note on completing Hack The Box Jigsaw."
tags: [hackthebox, field-notes, mobile, reversing]
---

The login screen was too clean. Blue light, a familiar form, and an answer that led straight to a room with nothing in it. Jigsaw kept its real secret somewhere under the floorboards of the app.

The pieces lived in three languages. One waited in the Flutter layer, one in Android bytecode, and one in a native library. Each held a portion of the same key. The final lock only turned when the bytecode's idea of a signed byte was treated exactly as written. A single wrong shift gave the cipher the right shape and the wrong soul.

At the Kali prompt, the decrypted message finally appeared. HTB accepted **Jigsaw** as challenge forty-four. I kept the byte arrays, decryption script, and flag in a private walkthrough while this one remains active. The public record is the image of that false login glowing in an empty arcade, with three keys hidden behind the wall and the last one almost lost to a sign bit.
