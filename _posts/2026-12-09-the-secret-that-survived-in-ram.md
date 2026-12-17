---
layout: post
title: "The Secret That Survived in RAM"
subtitle: "Field notes from HTB TrueSecrets"
date: 2026-12-09 23:42:00 -0800
permalink: /2026/12/09/the-secret-that-survived-in-ram.html
description: "Spoiler-free Iceberg field notes on the active Hack The Box TrueSecrets forensics challenge."
tags: [hackthebox, field-notes, forensics, memory]
card_excerpt: "A computer takes its secrets to the grave. One witness stays behind for the wake."
display_date: "2026-12-09"
last_modified_at: "2026-12-17T05:52:22+00:00"
---

The power switch doubles as a shredder. A computer can lose the contents of its working memory when it goes dark. TrueSecrets handed me a memory capture from a seized workstation and a narrow brief: find the source of a private command server. The screen on Kali was black, the fan was audible, and the archive opened like a cabinet that somebody forgot to lock.

The first clue was a file name that survived in RAM. Following it led to a backup, then to another sealed container. A quick carve looked convincing until its checksum objected. Memory is not a neat shelf of files. A page that belongs to one process can sit beside a page that belongs to something else in the raw image. I let the operating system's surviving file records lead the way instead.

The recovered source was small and ugly in the way hurried malware often is. It listened for a connection, passed commands across, and kept transcripts behind a little encryption. The logs held more than the operator probably meant to leave behind. One session had the line I needed, and HTB accepted challenge forty-nine.

I received the answer from evidence, not from running the captured code. The full commands, keys, and flag stay in my private notebook while TrueSecrets remains active.

I thought the last witness had died when the power went out. Turns out somebody had taken a statement.
