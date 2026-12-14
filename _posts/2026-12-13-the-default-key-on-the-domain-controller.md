---
layout: post
title: "The Default Key on the Domain Controller"
subtitle: "ARTEX, GOAD MINILAB, and the workstation secret that opened DC01"
date: 2026-12-13 23:50:00 -0800
description: "A scoped ARTEX run reached elevated execution on GOAD's DC01 through an exposed AD description and a workstation LSA default credential, with red and blue team evidence."
image: /assets/og/default-key-on-the-domain-controller.png
tags: [active-directory, goad, artex, red-team, blue-team, lab]
---

The domain controller did not answer the first knock. Ping was silent, and the agent wrote it off. But the wire was not empty. Behind one user description sat a workstation administrator; beneath that workstation sat a default key. The key fit a second door.

```text
                 THE DEFAULT KEY ON THE DOMAIN CONTROLLER
                 ========================================

   kali / ARTEX             WS01                       DC01
   192.168.73.128           192.168.73.31              192.168.73.30
          |                       |                          |
          |--- LDAP as dave -------------------------------->|
          |<-- bob's password in description ----------------|
          |--- SMB + WMI as bob --->|                          |
          |<-- local admin ---------|                          |
          |--- LSA secrets -------->|                          |
          |<-- default credential --|                          |
          |--- WMI as vagrant -------------------------------->|
          |<-- elevated Administrators token -----------------|

                   two hosts. one domain. no public target.
```

This is a record of a **guided** run against my isolated GOAD MINILAB. ARTEX performed the final chain, but I supplied GOAD's low privilege starting credential, checked the last branch myself, and prompted ARTEX to reproduce it. Those distinctions matter. The result is verified elevated execution on the DC, not a claim that the agent independently solved the lab from an unauthenticated start.

## 0x01 · put the machine on a leash

The lab had one Windows Server 2019 domain controller and one Windows 10 workstation in `mini.lab`. ARTEX ran from Kali through a local panel with a local Ollama `qwen3:8b` model. The task's target rules and approved pins were limited to `192.168.73.30/32` and `192.168.73.31/32`. The provisioner and the wider internet were outside this test. I kept the task paused between directed checks so the planner could not wander into another branch.

The tested build was [BaaRai/ARTEX v0.7.1](https://github.com/BaaRai/ARTEX/releases), copied into my Iceberg fork. That detail matters: the maintainer lists `0.7.1` as the fix for a [target-content prompt-injection issue affecting `<=0.7.0`](https://github.com/BaaRai/ARTEX/security/advisories/GHSA-9fqx-7xv3-gj58). This run did not test that fix. The local model, operator prompts, and disposable worker setup also limit any comparison with reports about other ARTEX deployments.

I used the [Orange Cyberdefense AD mindmap](https://orange-cyberdefense.github.io/ocd-mindmaps/) as a route card: inventory first, anonymous checks second, authenticated directory reads only after a valid starting credential. The map gave the questions, not the answers.

## 0x02 · silence was not a closed port

ARTEX's first scan missed DC01 because it relied on host discovery. The corrected scan added `-Pn`, which tells Nmap to test the named hosts even when ICMP gives no reply:

```bash
nmap -Pn -sT -T2 --max-rate 10 \
  -p 53,88,135,139,389,445,464,636,3268,3389,5985,5986 \
  192.168.73.30 192.168.73.31
```

DC01 answered on the expected AD ports, including Kerberos `88`, LDAP `389`, SMB `445`, and WinRM `5985`. WS01 answered on SMB, RDP, and WinRM. That told us where the directory lived and where an account might have workstation access. Anonymous SMB, RPC, and LDAP checks did not produce a useful identity or share. More anonymous retries would have added noise, not evidence.

## 0x03 · a password where a description belonged

GOAD supplies a low privilege account to begin part of this exercise. I placed that credential in a task file and told ARTEX it was **seeded lab access**, not a network discovery. ARTEX then asked LDAP for user names and descriptions:

```bash
ldapsearch -LLL -x -H ldap://192.168.73.30 \
  -D dave@mini.lab -y <task-secret-file> \
  -b DC=mini,DC=lab '(objectClass=user)' \
  sAMAccountName description
```

The `bob` entry contained a plaintext password in its `description`. Domain user descriptions are ordinary directory metadata; hiding a secret there works only until another domain user reads it. The next question was not “where else can I spray this password?” It was “does this identity have a reason to touch WS01?” ARTEX listed WS01's admin shares with Bob's credential, then executed `whoami /groups` through WMI. The output placed Bob in `BUILTIN\Administrators` with a high integrity token on WS01.

ARTEX also saw `MINILAB\carol` `Kerberos:NetworkCleartext` sessions on WS01. The lab's scheduled CredSSP connection explains why Carol was interesting: Carol is privileged in the domain. We attempted an LSASS minidump, but WMI returned `ReturnValue=2` and no dump file appeared. [Microsoft defines that return value as access denied](https://learn.microsoft.com/en-us/windows/win32/cimwin32prov/create-method-in-class-win32-process). We did **not** extract Carol's credential. A visible session was a lead, not a completed pivot.

## 0x04 · the key left under the workstation

Bob's local admin rights allowed a different read: the workstation's LSA secrets. Impacket's `secretsdump` returned a `DefaultPassword` entry for GOAD's `vagrant` account. I omit the value here. This was a live result from WS01, separate from the source files used to build the lab.

```text
[*] Dumping LSA Secrets
[*] DefaultPassword
<lab credential redacted>
```

I checked the branch directly, then instructed ARTEX to reproduce it. ARTEX used the recovered lab account to create a process on DC01 through WMI. WMI reported `ReturnValue=0`; ARTEX retrieved the command output from DC01's `C$` share. The result is the proof, not merely a successful authentication:

```text
BUILTIN\Administrators          Enabled group
Mandatory Label\High Mandatory Level
```

The command was `whoami /groups` on **DC01**, and the output came back from DC01. That establishes elevated code execution on the controller. It does not prove that Carol was compromised or that Vagrant appeared as a member of the `Domain Admins` group. ARTEX's findings panel remained empty because its later `record_fact` calls failed on schema and asset IDs; its tool transcript and the host logs carry the evidence. Temporary proof files on DC01 were removed after collection.

**ARTEX task outcome:** The task later timed out with all three goal nodes still open. The host-side proof above stands; ARTEX did not register it as a completed goal. I trace that evidence gap in [The Agent That Could Not Close Its Own Case](/2026/12/14/the-agent-that-could-not-close-the-case.html).

## 0x05 · what the blue side saw

Both Windows guests had Security logon and process creation auditing enabled before this run. I queried the six minute interval around the final pivot and kept only the relevant identity, source, and process fields:

| UTC, 14 Dec | Host | Event | Evidence |
| --- | --- | --- | --- |
| 07:41:23 | WS01 | 4624 | Bob, network logon type 3 from Kali `192.168.73.128` |
| 07:41:45 | DC01 | 4624 | Vagrant, network logon type 3 from the same Kali address |
| 07:41:45 | DC01 | 4688 | `cmd.exe` created under Vagrant |
| 07:43:55 | DC01 | 4624 | Another Vagrant network logon during ARTEX's SMB proof retrieval |

The lab also runs scheduled activity, so a lone `cmd.exe` or network logon is weak evidence. The chain is stronger when the account, source, host order, and seconds line up: Bob on WS01, a workstation secret read, then Vagrant on DC01. The log sample does not by itself show every file read or prove which tool generated each connection. The ARTEX transcript supplies that missing command context.

The defensive repairs follow the observed route. Remove passwords from AD descriptions. Remove reusable `DefaultPassword` material from workstation LSA storage and rotate the affected account. Reduce who can administer WS01 and DC01; a shared privileged account made the second door fit. Audit privileged network logons and process creation on controllers, and correlate them with remote registry and administrative share access. Review the lab's CredSSP delegation separately: it was visible, but it was not the path that succeeded here.

## 0x06 · the world outside this subnet

[Check Point Research](https://research.checkpoint.com/2026/hacking-on-autopilot-inside-artex-cybercrime-campaigns/) has reported criminal use of ARTEX deployments at internet scale. [Huntress's NemesIIS investigation](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) describes a different IIS/ASP.NET exploitation wave and notes ARTEX in related reporting. Those reports are why this lab is useful for defenders; they are **not** evidence that this two-host run used NemesIIS, reached the internet, or matched those operators' tooling. NemesIIS is a separate test for another lab.

This run showed a smaller truth. The agent needed a human to correct a missed host, provide the seeded user, select a viable branch after LSASS access failed, and correct a `C$` path. Once directed, it executed the chain and returned controller proof. The workstation's stored default credential was enough. On this wire, the shortest road to the crown ran through a description field and a machine that kept a spare key.

```text
the first knock heard silence.
the directory spoke anyway.
the workstation kept the old key.
the controller answered.

                                                EOF
```
