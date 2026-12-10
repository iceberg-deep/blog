---
layout: post
title: "The Hungry Stack"
subtitle: "An Execute field note from the live board"
date: 2026-12-09 23:11:00 -0800
permalink: /2026/12/09/the-hungry-stack.html
description: "A spoiler-free Iceberg field note on completing Hack The Box Execute."
tags: [hackthebox, field-notes, pwn, shellcode]
---

The program promised to eat code, then picked through the first mouthful for bytes it disliked. The stack waited behind that little inspection like an open trapdoor.

**Execute** was a compact pwn challenge with source code and a remote target. I read the filter, checked the memory permissions, and gave the program a small first course. The next course reached a shell. A test flag in the archive stayed on the desk while the real one came back from the target. HTB accepted challenge forty-two.

The payload bytes, shell steps, and flag remain in the private walkthrough until retirement. The public trace is a simple sound from the live terminal: `READY`, then the path where the program was standing.
