---
layout: post
title: "The Log That Learned PHP"
subtitle: "A Secure Server field note from the live board"
date: 2026-12-09 22:31:00 -0800
permalink: /2026/12/09/the-log-that-learned-php.html
description: "A spoiler-free Iceberg field note on completing Hack The Box Secure Server."
tags: [hackthebox, field-notes, secure-coding]
---

The wallpaper on this old website was starting to peel. A few project pages, old colors, a menu that changed the room when you clicked it. Behind the wall was a log that could be read as something far more dangerous than a record.

**Secure Server** gave me source code and an attack sketch. I replayed the failure on the HTB instance, then followed the trail to the page that chose project files. The repair was small enough to fit on one screen. I sent it through the site's shared directory and ran the checker. The ordinary pages still worked. A fresh project name worked too. The two attack tests went dark, and HTB accepted challenge thirty-five.

The exact path, patch, and flag are in the private walkthrough until the challenge retires. This public note is about the moment a log stopped being a script. It went back to being evidence, where it belonged.
