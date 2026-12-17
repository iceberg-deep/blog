---
layout: post
title: "The Board That Doesn't Lie."
subtitle: "Eight finished jobs, one text mirror and twelve missing coats."
date: 2026-06-28 16:00:00 -0700
description: "My project board says eight jobs are done. The file next to it says one. Then I tried to match twelve test runs to the project history."
image: /assets/og/the-board-that-doesnt-lie.png
tags: [devtools, open-source, pmms]
last_modified_at: "2026-12-17T05:52:22+00:00"
---

The board says eight jobs are done. The file next to it says one.

They’re both in my repository. I called this thing *The Board That Doesn’t Lie*, so I suppose we’d better have the inquest here.

```text
       P M M S   //   INQUEST
       +---------------------+
       |  witness A     8/18 |
       |  witness B      1/3 |
       +---------------------+
           both under oath
```

## 0x01 · call the first witness

PMMS stands for Project Monitoring and Management System. I wanted a board for the work, a log for the decisions and a dashboard for the numbers. Three HTML pages. Think of Jira as a whole city, with traffic and parking and a mayor. I wanted a pocket knife.

The [board file][cards] holds eighteen cards. Eight sit in the Done column. Two are in review, two in progress, two ready and four waiting in the backlog. Count them yourself. The dead are unusually cooperative tonight.

Now open the [text mirror][mirror]. Three cards. One done.

The first clue is the word *Example*. The second is a sentence above the table explaining that someone has to update the mirror by hand. The little table is a demonstration. I’d put two clocks on the wall and left the cardboard hands on one of them.

That’s the deal with a project dashboard. Before I believe a number, I want to know which file supplied it, who updated it and what it counts.

## 0x02 · twelve little headstones

The [metrics file][metrics] has a note calling it real continuous integration history. That’s the record of automated checks a project runs as the code changes. Each of the twelve entries carries a short commit ID, a bit like a claim ticket for a particular revision.

So I tried to collect the coats.

The [published history at the revision I checked][history] has two commits. **None of the twelve IDs matches the start of either one.** Eleven entries have dates earlier than the first commit in that history.

That could happen if the project moved, if somebody replaced its history or if the entries were examples all along. These files alone can’t settle which. They do settle what I can honestly claim here. I can show you how PMMS displays a test result. I can’t vouch for those twelve runs.

<details markdown="1">
<summary>Check my count · four records, one revision</summary>

I used [revision 8f0bf3e][revision] for the December review. The two commits in its ancestry start with `8f0bf3e` and `4c07cea`. I compared the first seven characters of each with the `commit` field in every metrics entry. For the dates I used the calendar day in each entry and the earliest UTC commit date, June 28, 2026.

The [decision log][decisions] names flat files as the source of truth. That decision makes the comparison possible. It doesn’t keep the files in sync.

</details>

## 0x03 · what green buys you

Imagine the checkout team tests a receipt printer. The machine prints the right total every time. Green across the board. On opening night the first customer asks for a refund.

Nobody wrote that test.

Now the useful question at standup is small enough to fit on a card. *Has anybody watched the printer give money back?* I can put a name beside it and leave the card open until someone has.

A dashboard can count. It can’t understand. Mix those up and you’ll ship a very good-looking corpse.

## 0x04 · the minutes of the inquest

I still like the pocket knife. A stranger can open [the MIT-licensed project][project], read the files and catch the author telling a story his own receipts won’t support.

That stranger ought to be me more often.

If I were starting a board today, I’d empty the sample history, label the example and put a link to the actual test run beside the first green light. Until then, I owe the title a small correction.

```text
     THE BOARD THAT DOESN'T LIE
                *
     * provided you cross-examine it.

     eight done. one mirror to bury.
     wear black.                  EOF
```

*December 2026 revision · I previously presented the dashboard as evidence of the project’s own progress. The files support a demonstration. The origin of the twelve recorded runs remains unresolved.*

[cards]: https://github.com/iceberg-deep/pmms/blob/8f0bf3e65b679d8207d97546d684b9bfacc06e6f/kanban-board.json
[metrics]: https://github.com/iceberg-deep/pmms/blob/8f0bf3e65b679d8207d97546d684b9bfacc06e6f/metrics.json
[decisions]: https://github.com/iceberg-deep/pmms/blob/8f0bf3e65b679d8207d97546d684b9bfacc06e6f/decisions.md
[mirror]: https://github.com/iceberg-deep/pmms/blob/8f0bf3e65b679d8207d97546d684b9bfacc06e6f/kanban.md
[revision]: https://github.com/iceberg-deep/pmms/commit/8f0bf3e65b679d8207d97546d684b9bfacc06e6f
[history]: https://github.com/iceberg-deep/pmms/commits/8f0bf3e65b679d8207d97546d684b9bfacc06e6f/
[project]: https://github.com/iceberg-deep/pmms
