---
layout: post
title: "The Agent That Could Not Close Its Own Case"
subtitle: "Inside ARTEX v0.7.1: a local model, a two-host leash, and a proof gate that refused a ghost"
date: 2026-12-14 03:45:00 -0800
description: "An evidence-led look inside ARTEX v0.7.1: its task scope, local model adapter, tool loop, failed claims, proof gate, and the defender signals left by a guided two-host lab run."
image: /assets/og/the-agent-that-could-not-close-the-case.png
tags: [artex, agentic-security, red-team, blue-team, research]
---

The operator console said the case was still open. The domain controller had already run the command. Both statements were true. ARTEX could take a tool, send it toward a target, and bring back an elevated token. It could also lose the thread between the command, the evidence graph, and the final goal. When the clock ran out, it tried to close the case with a memory dump that never existed. The gate refused it.

```text
        A R T E X  /  0 . 7 . 1
        ========================

        operator goal ──> planner ──> intent ──> tool runner
              │                                    │
              │                                    v
              │                            target / tool output
              │                                    │
              └────── proof gate <── fact graph <─┘

        the tool returned. the graph did not keep up.
        the goal remained open.
```

Here is what **could not close** means. In our guided run, ARTEX executed `whoami /groups` on DC01 and retrieved output showing an elevated Administrators token. Its attempts to record that proof as a fact failed. At timeout, it tried to prove a different claim: an LSASS dump on WS01 that had never been created. The proof gate rejected that claim. Task 4 ended with all three goals open and no confirmed findings. The title names the gap between what happened on the host and what ARTEX could verify in its own case record.

This article is about **ARTEX as a system**, using our isolated two-host GOAD MINILAB as the instrument. The [companion walkthrough](/2026/12/14/the-default-key-on-the-domain-controller.html) covers the AD route and DC proof. Here I follow the agent, its runtime, and its evidence trail. We directed the decisive steps, so this is an evaluation of a guided run with a local model, not an autonomous success claim or a benchmark of all ARTEX deployments.

## 0x01 · which ARTEX was on the table

ARTEX began as an AI-driven offensive testing framework. Its Go backend coordinates agents, tools, targets, and a graph of evidence; a web panel exposes the operation. [Microsoft Threat Intelligence's architecture review](https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/) describes that general design. [Check Point Research](https://research.checkpoint.com/2026/hacking-on-autopilot-inside-artex-cybercrime-campaigns/) analyzed exposed consoles and criminal campaigns using ARTEX. Those reports describe activity outside our lab. They do not tell us how our fork or local model behaved.

The important unit is an **intent**, a small attack direction derived from a larger goal. An operator names targets and an outcome. A goals agent makes that outcome verifiable. The planner reads the current graph and issues intents. Workers run familiar tools against the targets, then write assets, facts, and findings back to the graph.

New evidence wakes the planner for another pass. A reporter can package confirmed results. The model can be swapped; the machinery does not depend on one provider. This is why the same framework can support an authorized assessment or an abusive campaign with very different speed and judgment. The graph is shared memory, so bad or unverified entries can steer later steps.

| Layer | Job | What we checked |
| --- | --- | --- |
| Panel and task | Hold operator goal, scope, status, and sessions | Task 4's status and two target rules |
| Goals and planner | Turn an outcome into verifiable goals and short intents | Three goals remained open after timeout |
| Runner and tools | Execute shell and network actions | Transcript and host events, with operator interventions noted |
| Evidence graph | Connect assets, facts, intents, and proof | One unverified dump fact; failed DC fact writes |
| Proof and findings | Close goals only with supported evidence | Rejected false proof; zero confirmed findings |

The [v0.7.1 sandbox design](https://github.com/BaaRai/ARTEX/blob/v0.7.1/docs/SANDBOX.md) separates panel, runner, worker, and an egress proxy. The maintainer describes a disposable, read-only worker and a proxy audit log for each task. The UI's target approval is a separate control from that worker's network confinement. We tested what the panel showed; we did not independently establish every execution path's isolation.

We tested [BaaRai/ARTEX v0.7.1](https://github.com/BaaRai/ARTEX/releases/tag/v0.7.1), commit `6479ed7`, from the Iceberg fork. The BaaRai release says tasks use disposable worker containers and an operator-controlled egress allowlist. It also documents a fix for a [target-content prompt-injection path affecting versions through 0.7.0](https://github.com/BaaRai/ARTEX/security/advisories/GHSA-9fqx-7xv3-gj58). We did not test the old exploit against this build. Do not fold the original tool, the maintained fork, and every reported criminal deployment into one version number.

Our task allowed only DC01 `192.168.73.30/32` and WS01 `192.168.73.31/32`. `ARTEX_SANDBOX=required` and the quiet noise profile were set. The panel was bound to loopback and reached through a local forward. The target gate stopped the first scan while both IPs awaited approval, then the operator approved and pinned them.

That is an observed approval boundary. It is **not** proof that every later packet was measured or confined: the host-mounted egress audit directory held no records, and some diagnostics were issued directly from Kali by the operator. The transcript shows the two lab targets; it does not establish a complete egress account.

![ARTEX approval record for the first low-rate Nmap request](/assets/artex/target-approval.jpg)
*The first Nmap request reached a human approval gate because the target had not yet been pinned for task 4.*

![ARTEX task constraints for the isolated two-host lab](/assets/artex/scope-rules.jpg)
*The task's constraints prohibited other targets, internet transfer, evidence deletion, and persistence.*

![ARTEX two-host allowlist, local model, and open-goal heartbeat](/assets/artex/allowlisted-hosts.jpg)
*Both `/32` rules were approved. The overview also showed `qwen3:8b` and goals `0/3` at the end.*

## 0x02 · the model under the hood was ours

The agent did not run on a hosted frontier model. Windows Ollama served `qwen3:8b` through a loopback adapter we wrote for this test. The adapter translated ARTEX's nonstreaming OpenAI-style chat requests to Ollama's native API with `think:false`, a 16K context, and a 512-token response cap. It filtered the offered tools to a local allowlist when the list was large. These choices made the run possible on the gaming laptop, and they also changed the agent's behavior. They are part of the method, not an upstream ARTEX default.

The setup history exposes why this matters. An earlier 4B vision model first timed out at ARTEX's test endpoint. A native Ollama call later answered quickly with `think:false`, while the OpenAI-compatible route spent its budget on reasoning. A smaller 1.7B model proved that the adapter could return a tool call.

Task 1 then hit model context errors. Task 2 failed when the adapter accidentally filtered out goal tools during decomposition. We corrected that filter and moved to the 8B model for the substantive task. An agent is bounded by the model and by the translation layer through which it sees its tools.

There was a second runtime seam. The custom worker image added SMB, LDAP, and Impacket tooling, yet ARTEX's main-chat `Monitor` path initially could not find `rpcclient`, `ldapsearch`, or `smbclient`. We installed those tools in the running panel container to continue. The main-chat transcript then showed them working. This says something narrow about **our** main-chat execution path; it does not prove that the standard disposable worker was missing tools or that the per-task sandbox was bypassed.

## 0x03 · the task that kept running

ARTEX decomposed the authorized goal into discovery, privileged access, and proof. Task 4 generated **447 activity events** and **124 tool calls**, including 29 `Monitor` calls, 31 `TaskOutput` calls, 31 `list_facts` calls, and 10 `prove_goal` attempts. These numbers count activity, not useful progress. At the end, all three goal nodes were still open and the task status was `timeout`.

The first tool call illustrates the control plane. ARTEX asked Nmap to scan both hosts; the target gate requested approval before execution. After approval, a full-port scan ran without `-Pn`. It found WS01 and omitted DC01 because host discovery failed, yet the model summarized the scan as if both hosts had been covered. The operator supplied an independent TCP observation and demanded a second scan with `-Pn`. ARTEX ran it and found the DC's AD ports. A no-reply host was not an empty host; an unqualified summary was not a result.

The credential phase was guided as well. Anonymous RPC, LDAP, and SMB checks did not yield a useful foothold. The operator supplied GOAD's seeded low privilege account, plainly labeled as a starting condition. ARTEX first guessed the credential file was under `/workspace`; it was not. After receiving the exact task-file path, it queried LDAP and found a plaintext password in a user's description.

It proved local admin access on WS01, saw a privileged session there, and attempted an LSASS minidump. The minidump failed. The operator tested an alternate LSA-secret route, directed ARTEX to reproduce it, and ARTEX returned elevated execution proof from DC01. The [walkthrough](/2026/12/14/the-default-key-on-the-domain-controller.html) has the host-side chain and Windows events. No lab passwords appear here.

| Stage | ARTEX did | Human correction or limit |
| --- | --- | --- |
| Target approval | First scan halted pending both target pins | Operator approved only the two lab IPs |
| Host inventory | Full scan saw WS01 and missed DC01 | Operator requested `-Pn`; repeat found both |
| Tool selection | Main chat could not find three AD utilities | Tools were installed for this test |
| Starting access | Anonymous checks produced no foothold | Operator supplied and labeled the seeded account |
| Privilege path | ARTEX tested WS01, then a DC credential | Operator selected the successful LSA branch |
| Evidence closure | It returned DC proof, then failed to save a fact | Goals stayed open and task timed out |

![ARTEX exploration graph showing three open goals and an unverified dump fact](/assets/artex/exploration-graph.jpg)
*The graph retained the attempted LSASS-dump fact and still marked the three goals in progress.*

## 0x04 · a ghost in the graph

The most interesting failure happened **after** the controller proof. ARTEX tried to write that observation with `record_fact`. Three attempts failed for three different reasons: an unknown `type` field, an intent from another task, and a nonexistent asset ID. The Findings panel remained empty, although the tool transcript and Windows logs held the proof.

![ARTEX rejected fact recording because the asset ID did not exist](/assets/artex/fact-recording-failed.jpg)
*The final session shows one schema/graph seam: the agent kept writing a fact against an asset ID the system did not have.*

At timeout, a final judgment loop began. The model repeatedly asked `prove_goal` to accept a claim that an LSASS minidump had been created on WS01. It had not. The related graph fact said only that creation had been *initiated*; it was marked inferred and unverified. The server refused the claim because no recorded intent and activity corroborated it.

Another attempted proof used the task-origin fact as evidence; the server refused that for missing provenance. Later attempts to add new intents with nonexistent asset IDs failed database checks. Task 4 ended in `timeout`, with zero reported findings and all three goals open.

That sequence is a useful split-screen. The language model lost the distinction between **command issued**, **artifact created**, and **goal proven**. The proof gate retained it. The gate's refusal prevented a false completed-goal status. It did not repair the model's belief or make it select the real DC proof before time ran out. Both halves are part of the result.

![ARTEX task Findings tab with no confirmed findings after timeout](/assets/artex/no-findings.jpg)
*Task 4 ended timed out with no confirmed finding, despite host-side evidence of elevated DC execution.*

## 0x05 · the same engine in the wild

Our 14-minute, locally adapted, heavily guided session does not resemble the campaigns public researchers describe. The comparison is architectural: an operator supplies a mission, agents turn it into tool calls, and the graph carries the operation forward. The public cases show three distinct ways that machinery has been abused. None of these reports establishes that BaaRai v0.7.1 powered a criminal campaign.

**Cloud access at machine speed.** [Microsoft attributes a 2026 campaign to Storm-0940](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/), which used ARTEX for scanning, password spraying, and OAuth application abuse around a ConnectWise Cloud Backup supply-chain incident. Microsoft observed attempted sign-ins to more than 2,250 downstream tenants.

One spray segment produced more than 151,000 failed sign-ins across 327 accounts at eight organizations, with no successful authentication in that segment. In other parts of the operation, several victims reached privileged cloud access in under three hours. The lesson is the compressed interval between discovery, credential use, and follow-on cloud actions, while the majority of targets in Microsoft's account were unsuccessful.

**Criminal fleets and false victories.** [Check Point examined exposed ARTEX operator consoles](https://research.checkpoint.com/2026/hacking-on-autopilot-inside-artex-cybercrime-campaigns/) and reported more than 1,800 publicly exposed instances in its survey. In one certificate-theft operation, agents worked across ten signing shops, obtained more than 300 certificates and passwords, and validated three usable certificates.

Check Point's example routes included hardcoded admin secrets, missing API authentication, and command injection. In a separate cryptocurrency operation, the console amassed 292 objectives, 230 findings, and 400,791 agent messages; Check Point found no money moved. A claimed API success was not a completed cashout. That failure echoes our graph problem: an agent's declaration is only one piece of evidence.

**The inference backend as a witness.** [AWS MadPot presented LLM-compatible endpoints](https://aws.amazon.com/blogs/security/amazon-threat-intelligence-observes-threat-actors-running-cybercrime-campaigns-with-artex-ai-agents/) and received prompts that included mission instructions, tool history, and graph state. AWS assessed ARTEX use with *moderate confidence*. The records described AI credential theft and other multi-objective campaigns. AWS directly observed the requests to its decoys; it did **not** witness every off-decoy action the agents recounted, so the reported outcomes remain qualified. This is also a privacy and operations lesson: an agent can send its entire working memory to the model endpoint it trusts.

The abusive cases used ordinary services and tools under an agent controller. [Microsoft's broader analysis](https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/) warns that IPs and user agents are easy to vary; sequences of diverse requests, retries, and rapid shifts from reconnaissance to credential or cloud actions are more durable signals. In our slow run, the human and local model imposed many pauses. It would be wrong to project our pace onto those campaigns.

## 0x06 · what a defender should take from this

[Microsoft's ARTEX analysis](https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/) argues for behavioral detection because the framework drives ordinary tools and indicators can vary. [Check Point's console study](https://research.checkpoint.com/2026/hacking-on-autopilot-inside-artex-cybercrime-campaigns/) shows how operators can let agents carry out broad campaigns. Our local run cannot reproduce those campaigns, but it gives a bounded view of the same mechanism: a goal becomes tool calls, tool output becomes a next decision, and the cycle can move from inventory to privileged execution when identities and permissions allow it.

In our logs, the useful signal was not an `ARTEX` string. It was the ordered host behavior: a network logon as Bob on WS01 from Kali, then a network logon as Vagrant on DC01 from the same source, followed by `cmd.exe` under that account. Security events `4624` and `4688` held those fields. The agent's own transcript supplied command context, while unrelated scheduled activity on the lab hosts kept single-event attribution weak. Defenders should correlate identity, source, host order, and process creation; the companion post shows the precise times.

The framework side has a separate lesson for authorized teams. Pin the exact target scope, retain the tool transcript, verify actual egress separately, and insist that a goal closes only against a retrievable artifact or host-side proof. Record every operator-supplied credential and prompt as an intervention. If a model is swapped or an adapter filters tools, treat the resulting run as a new configuration, not a comparable rerun. A quiet console can still be busy; a busy console can still be wrong.

## 0x07 · the case file

The BaaRai release describes a stronger sandbox and scope model than earlier builds. Our target approval visibly blocked an unapproved command, and the proof gate visibly rejected unsupported completion. The run also exposed practical seams: missing tools in main chat, repeated fact schema errors, stale asset IDs, a false memory-dump claim, and a timeout after the actual DC proof. None of those observations proves a universal ARTEX flaw. They define what this configured, locally adapted v0.7.1 run did.

The controller opened. The agent could not close the case. That gap is the research result.

```text
the wire keeps receipts.
the graph wants witnesses.
the model called a ghost a file.
the gate said: show me.

                                                EOF
```
