---
layout: post
title: "The Directory the Loader Erased"
subtitle: "A Suspicious Threat field note from the live board"
date: 2026-12-09 22:45:00 -0800
permalink: /2026/12/09/the-directory-the-loader-erased.html
description: "A spoiler-free Iceberg field note on completing Hack The Box Suspicious Threat."
tags: [hackthebox, field-notes, forensics]
card_excerpt: "The folders are right there. The witness swears the room is empty."
display_date: "2026-12-09"
last_modified_at: "2026-12-17T05:52:22+00:00"
---

The folders were there. The tools swore they were gone. That is a different kind of haunting.

**Suspicious Threat** handed me a root shell and a machine whose library loader had been taught to lie. I read the load path, examined the suspicious library with the few tools the system still carried, and compared what the filesystem showed before and after the hook was gone. A directory stepped back into view. Inside it was the evidence HTB wanted. Challenge thirty-six is complete.

The command trail and flag stay in the private walkthrough while the challenge is active. The public version is this: when a trusted tool says the room is empty, check who taught the tool to see. The floorboards were never clean. The witness was compromised.
