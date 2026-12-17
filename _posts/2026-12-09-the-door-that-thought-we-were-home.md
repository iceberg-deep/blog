---
layout: post
title: "The Door That Thought We Were Home"
subtitle: "A Secure Notes field note from the live board"
date: 2026-12-09 21:45:00 -0800
permalink: /2026/12/09/the-door-that-thought-we-were-home.html
description: "A spoiler-free Iceberg field note on completing the active Hack The Box Secure Notes challenge."
tags: [hackthebox, field-notes, web]
---

The most important word in this little note app was “home.” A few boxes for a title and some text, a save button, a door marked for the flag. The door knew one rule: only a visitor from inside could walk through it. From Kali, the first knock got turned away.

The supplied source made the place less innocent. It showed a database update that trusted more of the request than the interface ever admitted. That was the crack in the wall. We traced the data from the note editor into the update path, then watched what changed when the server handled the next request. The door opened. HTB accepted **Secure Notes**, bringing the [challenge ledger](/2026/12/09/nine-calls-from-the-dark.html) to twenty-six flags.

The interesting part was the boundary. The route was trying to make a decision about *where* a request came from. The input we controlled was supposed to change only *what a note said*. Somewhere between those two ideas, a property inside the running process stopped meaning what the author thought it meant. The terminal showed the before and after clearly enough: denied first, allowed after the note changed.

This challenge is still active. The exact update body, the flag, and the full chain are in a private walkthrough. When HTB retires it, the technical piece can stand on its own. For now, this is the field note: one more light above the keyboard, one more lesson in how a small edit can reach farther than its screen.
