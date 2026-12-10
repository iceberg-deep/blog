---
layout: post
title: "The Filename That Became a Program"
subtitle: "NemesIIS, CVE-2026-142748, and the web server that compiled an address into code"
date: 2026-12-09 23:00:00 +0000
description: "A source-level tour of NemesIIS and an open-source, one-request callback probe for authorized IIS research. The filename escaped its quotes; the compiler did the rest."
image: /assets/og/default.png
tags: [security-research, cve, iis, aspnet, open-source]
---

Somewhere inside a Windows web server, a request arrived looking like a filename. The server took that name, wrote it into a program, and asked a compiler to make the program real. The name contained a closing quote. After the quote came instructions. The compiler did exactly what compilers do.

That is NemesIIS, **CVE-2026-142748**. It is a pre-authentication code execution flaw in classic ASP.NET on .NET Framework. [Searchlight Cyber and OpenAI reported it to Microsoft on December 2, 2026](https://www.slcyber.io/research/nemesiis); Microsoft shipped the fix on December 8. I did not discover this bug. [Adam Kues's technical writeup](https://www.slcyber.io/research/nemesiis-writeup) and [VulnCheck's root cause analysis](https://www.vulncheck.com/blog/cve-2026-142748-nemesiis) did the heavy lifting. My contribution here is a small, open-source tool for server owners and authorized testers.

**Tool:** [NemesIIS server check and callback PoC](https://github.com/iceberg-deep/nemesiis-callback-poc) — a read-only Windows patch check plus an optional one-request execution proof.

```
        N E M E S I I S
        =====================
        HTTP.sys reads an address
        IIS keeps a different one
        ASP.NET writes the name into source
        VB reads past the closing quote

        one request in.
        one callback out.
        no shell, no stolen files.
                                 影
```

## 0x01 · a filename in a compiler directive

ASP.NET Framework compiles `.aspx` pages on the server. To make compiler errors point back to the right page and line, its VB generator records the page's physical path in a directive shaped like this:

```vb
#ExternalSource("C:\inetpub\wwwroot\page.aspx", 1)
```

The dangerous part is the quote around the path. Before the patch, the path could carry attacker-controlled characters into that directive without safe escaping. A Unicode closing quote ends the filename. A Unicode line separator starts another line. If those bytes make it all the way through the URL parser and path checks, the next line is code chosen by the requester. This is a code-generation bug, not a magic `.aspx` upload.

The street map is crowded. HTTP.sys parses the request first. IIS rewrites it. ASP.NET resolves a physical path. Windows decides what file that path names. Each one has a slightly different idea of where the path ends. [Searchlight's analysis](https://www.slcyber.io/research/nemesiis-writeup) shows how a long path triggers weaker legacy checking, how a cookieless token and `?..` mismatch can move query bytes into the path, and how triple-dot traversal reaches a VB-compiled ASPX file outside the web root. Those quirks are the tunnel. The unescaped `#ExternalSource` filename is the door at the end.

The full, default-site chain is especially ugly because it does not need an application page supplied by the operator. A compressed ASPX page in WinSxS can become the compilable page. That is why an unchanged IIS site with classic ASP.NET may be exposed. The bug is in the platform's handling, not in a developer's login form or a forgotten admin panel.

## 0x02 · a callback instead of a shell

For server owners, the first check is local. Run [`check_host.ps1`](https://github.com/iceberg-deep/nemesiis-callback-poc/blob/main/check_host.ps1) on the Windows server to read its installed .NET Framework release and `System.Web.dll` file versions. It compares them with published fixed builds, makes no network request, and says when a build needs manual review. A file-version check is patch evidence; a restart and the running application still matter.

For an execution proof, I wanted the target to say one thing: **you are vulnerable**. The [callback probe](https://github.com/iceberg-deep/nemesiis-callback-poc/blob/main/probe.py) sends one crafted GET to a target with a known VB-compiled `.aspx` page. Its injected VB creates a `Net.WebClient` and requests a random nonce path on a listener you control. The listener accepts only that exact path, records the source address, and replies with the phrase. It executes no OS command, reads no local file, and leaves no page behind.

```text
python3 probe.py --target http://iis-lab.example \
  --page /v.aspx \
  --callback http://researcher.example:8000

VULNERABLE: matching callback from <target address>
```

That callback is a real execution signal. A banner that says “Microsoft-IIS” is only a product hint. A 500 error is only an error. A matching nonce arriving from the server means the VB statement ran in its worker process. The listener must be reachable from the target, so a missing callback means **inconclusive**, not patched. A firewall, wrong page language, URL normalization, or lack of egress can all hide a vulnerable system from this narrow check.

The public remote probe deliberately uses the **known-page variant** described by [VulnCheck](https://www.vulncheck.com/blog/cve-2026-142748-nemesiis). It does not implement the WinSxS and cookieless path needed for a default-site check. I tested its payload construction and callback listener locally; I have not validated that probe against a vulnerable Windows lab. The local patch checker was exercised on a Windows host, but still needs validation on each supported server build. The repository says so in its README. A line of output should never claim more than the test actually proved.

## 0x03 · Devel is another ghost

On the same night I rooted Hack The Box's Devel through anonymous FTP pointing into the IIS web root, followed by an old Windows 7 kernel bug. Devel runs IIS 7.5. That box is an excellent lesson about upload directories and execution directories sharing a floorboard; it is **not** a NemesIIS target. The two paths both end in code running under IIS, but their entry points and affected systems are different. The [Devel writeup](https://github.com/iceberg-deep/blog/blob/master/_posts/2017-10-21-the-loading-dock.md) follows that separate chain.

## 0x04 · close the door

The fix is the [December 2026 .NET Framework security update for the affected Windows build](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748), followed by the required restart. Do not decide patch state from the HTTP banner. Confirm the installed .NET Framework update on the host. Where an update cannot land immediately, [VulnCheck documents a legacy-path-handling mitigation](https://www.vulncheck.com/blog/cve-2026-142748-nemesiis), but that is a temporary bridge and needs careful validation in the application.

For a hunt, look for unusually long URL paths, encoded Unicode quotation marks and line separators, `..%20` or triple-dot traversal, and cookieless path tokens. Those are leads, not a one-line verdict. [CERT-EU's advisory](https://www.cert.europa.eu/publications/security-advisories/2026-024/) collects detection and patch guidance. Published reports describe exploitation in the wild; I have no independent count for the circulating claim of thousands of ARTEX nodes, so I am not printing that number as fact.

## 0x05 · outro

```
the address was supposed to name a page.
the page name was written into a program.
the quote closed early.

the compiler did not know it was being robbed.
it only knew how to build.

patch the runtime. read the request path.
make your proof tell the truth.
wear black.

                                                   EOF
```
