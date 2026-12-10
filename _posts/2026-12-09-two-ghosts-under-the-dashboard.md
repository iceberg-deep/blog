---
layout: post
title: "Two Ghosts Under the Dashboard"
subtitle: "Cyberpsychosis and Diagnostic on the live board"
date: 2026-12-09 23:35:00 -0800
permalink: /2026/12/09/two-ghosts-under-the-dashboard.html
description: "Spoiler-free Iceberg field notes on Hack The Box Cyberpsychosis and Diagnostic."
tags: [hackthebox, field-notes, reversing, forensics]
---

Two more signals came through the Kali screen tonight. One hid the evidence from the operating system. The other dressed a hostile instruction as a document about layoffs. They fit together in one notebook because both asked the same question: what did the machine decide to leave out of view?

## Cyberpsychosis

A small Linux guest booted into a bare shell. The rootkit was already in the room, erasing its own footprints and the directory I needed. The module left enough of its logic in the supplied binary to understand its tricks. I restored the view, removed the hook, and found what the filesystem had been keeping. HTB accepted challenge forty-seven.

## Diagnostic

The second artifact arrived wearing a Word document's name. The wrapper pointed to an HTML page, and that page tried to turn a Windows diagnostic handler into a path toward more code. I read the chain as evidence and decoded the nested text without launching it. The answer was hiding in the command's chosen filename. HTB accepted challenge forty-eight.

Both full walkthroughs, including the commands and flags, stay private while these challenges are active. The public note can keep the scene: a black terminal, a directory that blinked back into existence, and a document that wanted very badly to be opened.
