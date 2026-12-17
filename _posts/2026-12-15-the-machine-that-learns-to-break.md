---
layout: post
title: "The Machine That Learns to Break."
subtitle: "Weird machines, living heaps, and the changing cost of native memory-corruption research."
date: 2026-12-15
description: "From Phrack-era heap research to GPT-6 Cyber and CVE-2026-123007: runtime adaptation, native memory corruption, experimental limits, and defensive implications."
image: /assets/og/the-machine-that-learns-to-break.png
tags: [research, exploitation, weird-machines, ai-security, nginx, cve]
---

The fixed exploit stopped on a byte it hadn't anticipated. The new one stopped to think. That is a much more interesting development than another headline about artificial intelligence discovering a security bug. Finding a hole in a machine and understanding what the machine will let you do with it are two different trades. This December, the distance between them got a little shorter. [01]

```text
                 I C E B E R G   /   D E E P
          .-----------------------------------------.
          |  PHILE: THE MACHINE THAT LEARNS TO BREAK  |
          |  DATE : 2026.12.15                       |
          |  MODE : RESEARCH / ANALYSIS              |
          '-----------------------------------------'

               [ SPECIFICATION ]     [ REALITY ]
                       |                  |
                       v                  v
                  intended             actual
                   machine             machine
                       |                  |
                       '------.  .--------'
                              v  v
                         [ THE GAP ]
                              |
                       observe / reason
                              |
                       test / verify
                              |
                          [ EVIDENCE ]

          NO GOD MODE. NO MAGIC. JUST STATE.
          ------------------------------------------------
```

## 0x00 — There are two machines inside every machine.

One is the machine described by the manual. It accepts a request, obeys the protocol, updates its accounting and returns a response. It does not confuse an object's length with its lifetime. It does not forget who owns a buffer. It does not hand out information that belongs to another connection.

Then there is the machine that actually shipped.

That machine is made of assumptions. Some of them were written ten years ago by people who no longer work on the project. Some were introduced by a compiler, an optimization, a dependency, or a well-meaning patch. Others only exist when several perfectly ordinary events happen together.

Security research lives in the discrepancy.

On December 15, 2026, Dave Aitel published *Dynamic Weird Machine Programming* at OpenAI. The research describes GPT-6 Cyber participating in the execution of an NGINX memory-corruption exploit, adapting its decisions to the running process rather than relying exclusively on predetermined logic. [01]

This is not the first autonomous exploit, the invention of heap exploitation, or proof that a language model understands silicon the way an experienced reverser does. It is a narrower, more credible proposition: some decisions previously made by a researcher before an exploit runs can now be made by a model during that run.

And that matters. This thesis concerns native memory-corruption cases whose outcomes depend on runtime state. It is not a claim that deterministic exploits are obsolete.

## 0x01 — Before the prompt, there was the phile.

The interesting part of hacker history is not the aesthetics. It is the way an apparently impossible problem becomes a vocabulary.

By 2002, gera's *About Exploits Writing* was treating exploitation as the construction of capabilities from underlying defects. [02] A year later, jp's Phrack article on Doug Lea's allocator explored portability and runtime information in heap exploitation. [03]

By 2011, research published through USENIX was explicitly considering exploitation through the lens of weird machines and computation. [04]

```text
  2002       2003             2011                 2026
    |          |                |                    |
    +----------+----------------+--------------------+
  primitives   runtime       weird-machine        model-assisted
               adaptation    computation          runtime decisions
```

This history is worth remembering because it immunizes us against some of the hype. Adaptation did not arrive with transformers. Researchers have spent decades trying to make tooling less brittle.

What changes is the cost of making a new decision when an old assumption stops holding.

A deterministic tool is not stupid. It is constrained. Those constraints are a feature: a machine following explicit rules can be inspected, tested and reproduced. A model can reason more flexibly about an unfamiliar observation, but that flexibility also introduces uncertainty. In both cases, the system is only as useful as the evidence supporting its conclusions.

The best research will not discard the old craft. It will put the new capability under the discipline of the old craft.

## 0x02 — A crash is not a capability.

People throw around the word *exploitable* like it is a single property. It isn't.

A **vulnerability** is a defect that violates a security expectation. A **primitive** is a capability exposed by a defect. **Impact** describes the consequences that capability can produce. **Reliability** describes how consistently a demonstrated outcome can be achieved under defined conditions.

Those distinctions are the difference between a sound report and a screenshot with a severity rating attached.

| Evidence | What it establishes | What it does not establish |
|---|---|---|
| Unexpected process termination | Failure of availability or robustness in the tested case | Arbitrary execution |
| Sanitizer-detected invalid access | A memory-safety violation occurred | That execution can be controlled |
| Unauthorized data disclosure | A confidentiality boundary was crossed | Access to every secret in the process |
| Verified execution in a controlled environment | Execution impact under the tested conditions | Universal portability or host-level compromise |
| Successful regression test | The tested behavior was corrected | The entire component is secure |

A weird machine can be understood as the unintended computational possibilities of an implementation that has gone outside its expected behavioral contract. Think of a lock whose components respond to forces the manufacturer never intended anyone to apply. The metal did not change. Your understanding of the mechanism did.

Calling every bug a weird machine is sloppy. The useful question is which unintended behaviors are possible, how they can be verified, and under which conditions they cease to be possible.

That is a better foundation for research than starting with a severity and looking for a story to support it.

## 0x03 — The NGINX incident.

**Public record and protocol context.** HTTP/2 is not HTTP/1.1 with a new coat of paint. Multiplexed streams share a connection, and the implementation has to coordinate their lifecycles and flow-control accounting. RFC 9113 defines connection-level and stream-level flow control. [05] A proxy must preserve its internal invariants even when streams are canceled, peers disconnect, buffers are released, or work is interrupted.

This is fertile ground for mistakes because correctness is a property of a sequence of events, not merely a single request.

The case at the center of Aitel's research is CVE-2026-123007.

| Field | Public record |
|---|---|
| Component | NGINX HTTP/2 flow control (ngx_http_v2_module; HTTP/2 enabled) |
| Defect classification | CWE-191 integer underflow; CWE-787 out-of-bounds write |
| Vendor CVSS v4.0 | 9.2 (Critical) |
| Vendor CVSS v3.1 | 8.1 (High) |
| Earliest affected upstream release | 1.9.5; consult branch-specific patch levels |
| First fixed Open Source stable release | 1.30.7 |
| First fixed Open Source mainline release | 1.31.9 |
| NGINX Plus fixed releases | 37.0.8.1 and 37.3.0.1; check your release branch |
| Impact scope | NGINX worker-process memory corruption, potential code execution |
| Upstream fix announcement | November 18, 2026 |
| OpenAI analysis | December 15, 2026 |

Sources: NGINX releases, F5-assigned CVE record and California Cybersecurity Integration Center bulletin. [06][07][09][10][11] Distribution backports can change whether a particular installed package is affected. Do not infer that every numerically earlier version on a maintained stable branch is vulnerable.

F5 limits the stated issue to the data plane and associates execution with ASLR being disabled or circumvented. Execution in an NGINX worker is not equivalent to root access: demonstrating host-level root privileges would require separate evidence, for instance a distinct privilege escalation or proof that the worker already ran with those privileges. [09][10]

**Discovery versus adaptation.** The November disclosure credits Stephen Fewer (Rapid7), Tomer Schwartz (Wiz Research), Xint.io and Ikotas Labs (using GPT-6 Astra). [10] The December article describes OpenAI's subsequent assessment of the material Ikotas Labs shared, not the original discovery of the CVE by GPT-6 Cyber.

**Reported observations.** OpenAI reports that under substantial load on a Rocky Linux test server, its predetermined exploit halted in every observed run, while the model-driven version reached execution in each trial. It also reports disclosure and execution on systems both supporting and lacking AVX-512. [01] The model worked with a previously established memory-reading capability and source context; the result does not establish that it independently discovers such capabilities on arbitrary systems.

The significance is not that Rocky Linux is uniquely insecure. The significance is that a changing runtime environment defeated one implementation of an exploit without eliminating the underlying defect.

**Editorial interpretation.** Testing only the unsuccessful implementation could lead an organization to underestimate this specific defect. It would not establish an upper bound on what a better validation method could demonstrate.

## 0x04 — Why the heap refuses to sit still.

**Technical context, not measured performance data.** A program's source code is not a photograph of its memory.

Memory is the product of a particular executable, a particular execution history and the allocator and operating system beneath it. Compiler decisions, scheduling, request concurrency and library versions can all influence what a researcher encounters at runtime.

Imagine taking two snapshots of the same network service at the same uptime. They may contain the same software, be attached to the same configuration and serve the same workload distribution, while still containing different object lifetimes and addresses. That difference is not noise to be dismissed. It is part of the system being measured.

Address-space randomization, non-executable data memory, control-flow integrity and allocator hardening change the conditions under which corruption can have consequences. None should be treated as permission to leave a known corruption defect unfixed. Conversely, neither should they be declared worthless just because a researcher demonstrates one successful compromise.

A model does not repeal hardware protection or alter the laws of the execution environment. It can make a different inference about observations. Keeping those two ideas separate is essential.

From the defensive side, the lesson is simple: test against realistic diversity, not just the convenient build on your desk.

That argument has limits. Many authorization failures or application logic errors can be deterministic without requiring knowledge of native heap layout. SQL injection, SSRF and deserialization defects cover diverse mechanisms and environments; the NGINX experiment cannot establish their relative benefit from model-assisted adaptation. Nor does it establish that a model will outperform well-engineered deterministic tooling on every memory-corruption case.

## 0x05 — The feedback loop.

Consider the architecture as a scientific instrument rather than an autonomous hacker. The system makes a hypothesis about observed behavior and obtains further evidence. The important distinction is when the interpretation takes place.

```text
     CLASSICAL EXPERIMENT              MODEL-ASSISTED EXPERIMENT
     --------------------              -------------------------
     prewritten test                    bounded experiment
             |                                   |
             v                                   v
       environment                         environment
             |                                   |
             v                                   v
       captured result                     captured result
             |                                   |
             v                                   v
       human interpretation             model interpretation
             |                                   |
       next experiment <--- review ---- evidence / uncertainty
```

The right-hand side should be read as a proposed research abstraction, not a blueprint of OpenAI's unreleased tooling.

The distinction is subtle enough to get lost in the rush to advertise autonomy. The model is not an oracle sitting outside the machine. It sees what an interface exposes. It may misinterpret a result, confuse a stale observation with current state, misunderstand a source-code revision, or confidently infer a structure that doesn't exist.

Every conclusion still needs independent verification.

There is also a category error in describing the model's flexibility as evidence that the model itself is deterministic or that its outputs are all valid. An experiment must record the environment and actual outcome, not just a plausible explanation produced afterward.

The fact that an agent can explain why something might work is not a test result.

## 0x06 — One hundred percent of what?

Two undertakers advertise a perfect record. One has buried five people. The other has buried five hundred. Neither has had a complaint.

A percentage can hide the size of the experiment just as neatly. How many runs went into that 100%?

```text
  KNOWN       : success in all reported model-assisted runs
  KNOWN       : failure to reach execution in all baseline runs
  NOT GIVEN   : trial counts in the article
  NOT GIVEN   : complete per-run timing and cost data
  NOT PROVEN  : success against arbitrary production deployments
  NOT PROVEN  : independent replication
```

Take those same **hypothetical** numbers. Five wins in five tries and 500 wins in 500 tries both print as 100%. Which record would you bet on for the next run?

If each try is independent and the odds stay the same, the lower end of an exact two-sided 95% confidence interval for the success rate rises from about 48% in the first example to 99.3% in the second. The authors didn’t publish the trial counts needed to do that calculation for NGINX.

I ran the arithmetic backward. How many straight successes would put that lower bound above 95%? **Seventy-two.** With 71, the lower limit is 94.94%. With 72, it’s 95.01%. The headline would read “100%” either way.

For anyone checking my math, raise 0.025 to the power of 1 divided by the number of trials. That’s the exact lower endpoint when every trial succeeds. The 0.025 is half the uncertainty left outside a two-sided 95% interval.

That figure is a thought experiment. Repeated runs can share state or conditions. If the outcomes depend on each other, counting them as independent tries gives us confidence we haven’t earned.

A serious replication should publish:

- The denominator for every reported success rate, with failure and timeout definitions.
- Pinned program revisions, compiler settings, hardware and deployment configurations.
- Workload generation, repeatability procedures and relevant instrumentation.
- Human intervention, model identity, time and compute budgets.
- Outcomes recorded independently of the model, including crashes and unintended side effects.
- Negative controls, fixed-build results, and reproducible regression evidence.

Measured uncertainty is not an embarrassment. It is the difference between research and advertising.

## 0x07 — CVSS and the price of difficulty.

**Editorial analysis.** For years, organizations have treated difficult exploitation as breathing room. A vulnerability might be reachable but inconvenient. Maybe the available proof of concept is tied to a narrow build. Maybe the published reproduction ends in a crash. Maybe a ticket gets postponed because nobody could demonstrate the more serious impact.

The problem is treating the amount of work required by today's researcher as a permanent property of tomorrow's threat.

CVSS v4.0 already distinguishes attack complexity from attack requirements, and includes threat and environmental metrics. [08] Reassessment should follow those metric definitions, not an automatic severity increase for anything with AI in its press release. The F5-assigned v4.0 vector for this case retains AC:H (high attack complexity) alongside a 9.2 base score. [10] The reported experiment alone does not justify changing the vector, claiming exploitation in the wild, or asserting that its attack complexity is now low. The vendor's December 2 update noted unverified reports of in-the-wild activity; it did not confirm successful exploitation. [09]

There are at least four independent defensive questions:

1. **Reachability:** Is the affected component actually exposed to an untrusted input?
2. **Impact:** Which security property has been demonstrated to fail?
3. **Reliability:** How consistently does that failure occur under representative conditions?
4. **Consequence:** What privilege, data and business functions are at stake?

The risk of a redundant staging proxy is not the risk of an internet-facing gateway carrying authentication traffic. Even if both have the same CVE, their remediation urgency can differ.

A CVSS number is useful as common language. It is not an asset inventory, a business impact analysis, or permission to stop thinking.

## 0x08 — Notes from the SOC.

**Defensive recommendations — not findings from the OpenAI experiment.** If you run an edge service, the practical response is remarkably unglamorous.

First, reconcile your software inventory with vendor security advisories. Verify package security backports, runtime artifacts and the instances actually serving traffic. A newer image sitting in a registry is not a patched production container.

Second, measure how fast fixes move from disclosure to verified rollout. Record an exception owner and expiry whenever you can't apply a fix. Do not substitute a WAF rule or an unverified mitigation for a confirmed patch.

Third, correlate telemetry. Abnormal worker exits, restart loops, protocol errors, memory growth and unexpected child processes can all justify investigation. None is independently diagnostic of this CVE. Track denominators and compare patterns against normal service behavior; a busy proxy generates plenty of weird-looking but legitimate events.

Fourth, preserve evidence. Collect service versions, crash metadata, relevant logs and deployment history. Handle memory dumps as sensitive artifacts: they can contain credentials, session data and private requests.

Fifth, exercise the boundaries. Least privilege, process isolation, network segmentation and restricted access to secrets can reduce the consequences of a worker compromise. They don't excuse the corruption.

Upstream NGINX released later security updates on December 9 (1.30.9 and 1.31.11). [07] For operational remediation, check the supported current release or your distribution's equivalent patch status rather than stopping at the historical minimum for this one CVE.

## 0x09 — The Rust objection.

What about a proxy written in Rust?

Good question. It matters to the Pingora research direction because safe Rust enforces rules designed to prevent spatial and temporal memory-safety errors. Incorrect unsafe code and native interfaces may still violate those guarantees. [12] But memory safety and protocol correctness are not synonyms.

This is an architectural comparison, not a benchmark of NGINX against Pingora. The OpenAI study did not establish that either software's architecture is globally more secure.

Safe code can still mishandle resource accounting, apply an incorrect authorization decision, confuse two request contexts, or violate an assumption at a dependency boundary. Native interfaces and unsafe code have their own obligations.

A useful authorized proxy research program therefore begins with specifications, invariants and evidence. For a local project, the invariants might be:

- Resources attributed to a request are eventually released.
- Independent clients cannot observe each other's private state.
- Parser errors cannot leave accounting inconsistent.
- Configuration-dependent behavior does not violate a documented security boundary.
- Fixes eliminate the failing case while preserving valid functionality.

Build tests around these statements. Measure outcomes with instrumentation independent of the model. Keep minimized inputs, logs and revision identifiers. Separate a suspected problem from a validated vulnerability.

No CVE is asserted for Pingora here. The NGINX case is a motivation for methodology, not evidence against a different product.

## 0x0a — The new bottleneck is trust.

The machine can read more code than I can before breakfast. That does not mean it understands what a maintainer promised to a user. It can produce ten attractive findings in an hour. That does not mean ten things are broken.

My interpretation is that the researcher's contribution increasingly emphasizes precise questions, trustworthy experiments, rejecting bad hypotheses, and recognizing contradictions.

An AI-assisted vulnerability report should still contain a proven security expectation, a narrowly described failure, a scoped and reproducible test, an impact supported by evidence, and a practical path to remediation. It should describe uncertainty without trying to bury it under confidence.

A pile of candidate bugs is not a security assessment. A fix that prevents a reproduced failure and survives regression testing is a result.

The same applies to the defender evaluating the coming generation of AI tooling. Ask for baselines. Ask what the system missed. Ask what happens when it runs out of time. Ask whether the claim is measured or merely narrated. Ask for the negative results.

Especially ask for the negative results.

## 0x0b — EOF.

There is something beautifully old-school about this development. Underneath all the orchestration, the reasoning models and the infrastructure, the researcher is still staring at the gap between what a machine should do and what it actually does.

The difference is that we have another instrument for exploring the gap.

For state-dependent native memory corruption, the difficulty of producing a reliable exploit was never a fixed constant. This case suggests that model-assisted validation may reduce some of that work. It does not prove that the general economics of exploitation have already changed across every bug class.

Don't mistake the labor involved in breaking a lock for the strength of the lock.

```text
    EOF  //  verify the claim. patch the bug. keep the evidence.
```

## 0xff — References / further reading

- [01] Dave Aitel, OpenAI — [Dynamic Weird Machine Programming](https://openai.com/index/dynamic-weird-machine-programming/), December 15, 2026.
- [02] gera — [About Exploits Writing](https://www.coresecurity.com/sites/default/files/private-files/publications/2016/05/2002.gera_.About_Exploits_Writing.pdf), 2002.
- [03] jp — [Advanced Doug Lea's malloc exploits](https://phrack.org/issues/61/6), Phrack 61, August 2003.
- [04] USENIX ;login: — [Exploit Programming: From Buffer Overflows to "Weird Machines" and Theory of Computation](https://www.usenix.org/publications/login/december-2011-volume-36-number-6/exploit-programming-buffer-overflows-weird), December 2011.
- [05] IETF — [RFC 9113: HTTP/2](https://www.rfc-editor.org/rfc/rfc9113.html), June 2022.
- [06] NGINX — [Security advisories](https://nginx.org/en/security_advisories.html), CVE-2026-123007.
- [07] NGINX — [2026 release history](https://nginx.org/2026.html).
- [08] FIRST — [CVSS v4.0 specification](https://www.first.org/cvss/v4.0/specification-document).
- [09] F5 — [K000163926: CVE-2026-123007 security advisory](https://my.f5.com/manage/s/article/K000163926), November 18, 2026; updated December 2, 2026.
- [10] CIRCL Vulnerability-Lookup — [F5-assigned CVE-2026-123007 record, including CNA metrics, weaknesses and disclosure credits](https://vulnerability.circl.lu/vuln/CVE-2026-123007), published November 18, 2026; CNA updated November 20, 2026.
- [11] California Cybersecurity Integration Center — [Heap Overflow Vulnerability Found within F5 NGINX HTTP/2](https://www.caloes.ca.gov/wp-content/uploads/CSIC_Cyber_Advisory_Heap-Overflow-Vulnerability-Found-within-F5-NGINX-HTTP-2.pdf), November 2026.
- [12] The Rust Programming Language — [Unsafe Rust](https://doc.rust-lang.org/book/ch20-01-unsafe-rust.html).

*Editorial note: This phile is an independent reading of public research, not an independent replication of the experiment. No live targets were tested. Statistics in Section 0x06 are illustrative and are not reported experiment data. Sources consulted December 15, 2026. Fact-check revision: clarified attribution, fixed versions, CVSS versions, execution privilege and the boundaries of the experimental evidence.*

— iceberg-deep
