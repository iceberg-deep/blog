---
layout: post
title: "The Console That Kept Knocking"
subtitle: "ARTEX, sixty-four logons, and the four minutes I almost left out"
date: 2026-12-13 22:26:34 -0800
permalink: /2026/12/13/the-console-that-kept-knocking.html
description: "A workstation logged 32 sign-ins from one address in the first four minutes of an ARTEX task. I rolled the clock back four minutes and found the same thing waiting for me."
image: /assets/og/artex-goad-lab.png
tags: [field-notes, active-directory, red-team, blue-team, artex]
---

Thirty-two successful logons from one address in four minutes. Sixteen of them stamped `NetworkCleartext`. The ARTEX panel said `running`. Hell of a screenshot if you crop the clock out.

```text
                   THE MIDNIGHT SHIFT
                 .-------------------.
                 |  WS01  /  4624    |
                 '---------+---------'
                           |
    minute       -4 -3 -2 -1 | +1 +2 +3 +4
    type 3        4  4  4  4 |  4  4  4  4
    type 8        4  4  4  4 |  4  4  4  4
    -------------------------+-------------
    from DC01       32       |      32
                             ^
                      task created
```

## 0x01 · rewind the tape

I pulled the four minutes **before** the task. Same workstation. Same source. Same eight logons every minute. Whatever was knocking had been at the door before I gave ARTEX the job.

I wanted to know what I could put in an incident report with my name under it. The panel knew when it gave out work. Windows knew when it created a logon session. I was the one trying to make them tell the same story.

## 0x02 · red team / the receipt

The lab was GOAD MINILAB in VMware. A Windows Server 2019 domain controller, a Windows 10 workstation and an Ubuntu guest that built the directory. Kali ran ARTEX v0.7.1 with a local Qwen model and a custom adapter. The guests shared a host-only network. They also had NAT adapters for provisioning.

The exercise covered two Windows guests. I took the starting condition from the Orange Cyberdefense AD mindmap. No credentials supplied. The question for the review was simple enough. Could I tie a Windows event to the machine running ARTEX?

Three attempts left three very different records.

* **01** — The model rejected an oversized prompt. The worker marked its job blocked. The top of the panel still said `running`.
* **02** — My adapter filtered out all three tools the planning step needed. The model returned prose and the task failed. That one was mine.
* **03** — The panel created the task at `06:26:34 UTC`. Eight seconds later a worker claimed it. At the last status check in this sample the worker was still running.

A useful red team report should let a second person verify each claim. For this one, the receipt ends at *worker claimed the job*. I had no matching outbound connection record in the saved evidence. The changes between attempts also rule out treating this as a performance comparison between models or releases.

## 0x03 · blue team / two clocks, one minute at a time

Before the first attempt I checked the Security audit policy on both guests and saved the last record number on each. I pulled the logs later, with a fixed cutoff so the collection itself stayed outside the sample.

I split the sample at task creation. All times below are UTC on December 14, 2026. Both windows include the first timestamp and exclude the last. The earlier window overlaps the tail end of the first attempt and the failed second attempt. It tells us what was happening before task three. I can't call it an idle baseline.

```text
    A   06:22:34  ->  06:26:34
    B   06:26:34  ->  06:30:34

    security log                           A     B
    -----------------------------------  ---   ---
    WS01  4624  type 3  from DC01         16    16
    WS01  4624  type 8  from DC01         16    16
    WS01  4624  type 5  service            3     2
    WS01  4688  process starts            29    34
    DC01  4688  powershell.exe starts      4     4
    DC01  4768  client WS01               16    16
    DC01  4769  client WS01               16    16
```

Those are selected counts from 307 workstation records and 274 domain controller records. A few things worth circling in red.

**Read the source field.** On the workstation, all 64 logons in the diagram listed the domain controller's lab address. The other five were service logons. Across both machines, none of the logon or Kerberos events I checked (4624, 4625, 4768, 4769 and 4771) listed Kali's lab address. A connection can leave no authentication event at all. Whether any packets arrived is still an open question.

**Read the whole definition.** [Event 4624](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4624) records a logon session on the receiving machine. Type 3 means a network logon. Type 8 means the authentication package received an unhashed password. The word *cleartext* describes that handoff inside Windows. To make a claim about the bytes on the wire, I'd need evidence from the transport. Sixty-four events also tell me nothing about how many different people were there.

**Count the boring stuff.** The domain controller logged one PowerShell start in every minute of the sample. The provisioning log showed a scheduled PowerShell job with a one-minute interval. That's a lead. I'd want the Task Scheduler history and matching process IDs before I put that job down as the cause. [4688](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4688) records a process start. [4768](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4768) and [4769](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4769) give the controller's side of Kerberos ticket activity. Adding those three columns together would count different things and call the result an incident.

## 0x04 · outside the glass

The [FBI's November FLASH](https://www.ic3.gov/CSA/2026/261113.pdf) describes malicious ARTEX use dating back to at least August 2026. [Check Point Research](https://research.checkpoint.com/2026/hacking-on-autopilot-inside-artex-cybercrime-campaigns/) counted 1,608 live public panels in its sample. That's a count of exposed interfaces. It tells you very little about the number of victims.

[Microsoft Threat Intelligence](https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/) describes a useful signal for defenders. Look for several kinds of activity in quick succession, including repeated variations and sudden changes in what a client does. The detail I care about is the change. A graph of my workstation would have shown a beautiful square block of activity whichever side of the line I picked.

For a SOC looking at that graph, I'd keep the alert open long enough to answer three questions.

1. **What changed?** Pull an equal stretch of time before the alert. Group logons by destination, source and type. Keep missing addresses in a separate bucket.
2. **Who saw the connection?** Check the firewall or flow records for the same interval and account for address translation. If that data was never collected, write the gap into the ticket.
3. **What needs protection now?** Keep management consoles private, restrict administrative access, and review unexpected remote logons against the jobs that actually own them. Preserve the events before changing a rule. A familiar source deserves scrutiny too.

## 0x05 · last line in the book

My ticket would read *recurring domain-controller logons, origin of the schedule unconfirmed, no attributable ARTEX logon in the sample*. The rest of the run falls outside these eight minutes.

Keep the four minutes before the alarm.
