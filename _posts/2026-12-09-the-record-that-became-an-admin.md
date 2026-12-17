---
layout: post
title: "The Record That Became an Admin"
subtitle: "A Powergrid field note from the live board"
date: 2026-12-09 22:15:00 -0800
permalink: /2026/12/09/the-record-that-became-an-admin.html
description: "A spoiler-free Iceberg field note on completing Hack The Box Powergrid."
tags: [hackthebox, field-notes, secure-coding]
card_excerpt: "The lights go out. On the dashboard, one little record gets a promotion."
display_date: "2026-12-09"
last_modified_at: "2026-12-17T05:52:22+00:00"
---

Powergrid came dressed as a blackout story. Inside the challenge editor sat a small web application and a user file that had been asked to carry more trust than it could hold. The login flow looked ordinary. The registration path was where the old record format started to crack.

I read the route, traced the write into the user store, and made a narrow repair at the boundary where new names enter. The editor accepted the change. The first verification still said the hole was open. That was a process problem: the application had not loaded the new code. After a restart, verification returned a flag, and HTB accepted **Powergrid** as our thirty-first challenge.

The full patch and the failure path remain in a private walkthrough while Powergrid is active. The public note is the smell of the bug: a plain text record format, a field that did not respect its boundaries, and a privilege that emerged from the next read. The lights came back only when the old process died.
