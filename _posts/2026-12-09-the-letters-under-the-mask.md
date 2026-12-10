---
layout: post
title: "The Letters Under the Mask"
subtitle: "A Broken Shell field note from the live board"
date: 2026-12-09 22:23:00 -0800
permalink: /2026/12/09/the-letters-under-the-mask.html
description: "A spoiler-free Iceberg field note on completing Hack The Box Broken Shell."
tags: [hackthebox, field-notes, misc]
---

The prompt looked like a locked door. Numbers and punctuation could pass through. Letters could not. Somewhere behind that little rule, a shell was still listening.

I opened **Broken Shell** in the Kali tmux window and tested what the interpreter did with the symbols it allowed. The first noise was a spray of filesystem errors. The next clue came from the process itself. Once I saw what the shell knew, the mask was thinner than it looked. I followed the path to a file tucked beside the running script and read it all the way through. HTB accepted the flag as challenge thirty-three.

This one deserves its own entry. The whole puzzle sits in the distance between the text a filter sees and the command an interpreter eventually runs. The exact input, file path, and flag stay in the private walkthrough while the challenge is active. For now, picture a green cursor in a dark terminal and a rule that forgot the shell has a memory.
