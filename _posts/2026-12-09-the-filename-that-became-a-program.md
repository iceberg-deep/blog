---
layout: post
title: "The Filename That Became a Program"
subtitle: "NemesIIS, CVE-2026-142748, and the web server that compiled an address into code"
date: 2026-12-09 23:00:00 +0000
description: "NemesIIS turned a request path into VB code. A nonce probe and a separate IIS-worker foothold show where the proof ends and the shell begins."
image: /assets/og/default.png
tags: [security-research, cve, iis, aspnet, open-source]
---

Somewhere inside a Windows web server, a request arrived looking like a filename. The server took that name, wrote it into a program, and asked a compiler to make the program real. The name contained a closing quote. After the quote came instructions. The compiler did exactly what compilers do.

That is NemesIIS, **CVE-2026-142748**. It is a pre-authentication code execution flaw in classic ASP.NET on .NET Framework. [Searchlight Cyber and OpenAI reported it to Microsoft on December 2, 2026](https://www.slcyber.io/research/nemesiis); Microsoft shipped the fix on December 8. I did not discover this bug. [Adam Kues's technical writeup](https://www.slcyber.io/research/nemesiis-writeup) and [VulnCheck's root cause analysis](https://www.vulncheck.com/blog/cve-2026-142748-nemesiis) did the heavy lifting. My contribution here is a small, open-source tool for server owners and authorized testers.

**Tool:** [NemesIIS server check and execution probe](https://github.com/iceberg-deep/nemesiis-callback-poc) — a read-only Windows patch check plus a one-request execution proof for authorized tests.

```
        N E M E S I I S
        =====================
        HTTP.sys reads an address
        IIS keeps a different one
        ASP.NET writes the name into source
        VB reads past the closing quote

        one request in.
        one matching signal out.
        the marker probe stops there.
                                 影
```

## 0x01 · a filename in a compiler directive

ASP.NET Framework compiles `.aspx` pages on the server. To make compiler errors point back to the right page and line, its VB generator records the page's physical path in a directive shaped like this:

```vb
#ExternalSource("C:\inetpub\wwwroot\page.aspx", 1)
```

The dangerous part is the quote around the path. Before the patch, the path could carry attacker-controlled characters into that directive without safe escaping. A Unicode closing quote ends the filename. A Unicode line separator starts another line. If those bytes make it all the way through the URL parser and path checks, the next line is code chosen by the requester. This is a code-generation bug, not a magic `.aspx` upload.

The street map is crowded. HTTP.sys parses the request first. IIS rewrites it. ASP.NET resolves a physical path. Windows decides what file that path names. Each one has a slightly different idea of where the path ends. Those quirks are the tunnel. The unescaped `#ExternalSource` filename is the door at the end.

The first mismatch is a directory named `...`. HTTP.sys and IIS can let that name pass as an ordinary segment. Under legacy .NET Framework path handling, ASP.NET can collapse it as parent traversal. The setting follows the application's **target framework**, which can remain old even when the installed .NET Framework runtime is current. A long path also trips a weaker fallback in ASP.NET's suspicious-path check. [Searchlight's source-level analysis](https://www.slcyber.io/research/nemesiis-writeup) traces both decisions. The same bytes have now been treated as a directory by one layer and a way out by another.

The second mismatch is stranger. ASP.NET's cookieless session feature puts a token in the URL, shaped like `/(S(id))/page.aspx`. In the vulnerable rewrite path, a saved offset for the query does not move back when traversal removes characters from the path being built. Characters that HTTP.sys checked as query text can become path text later. This is how a request crosses the validation boundary with a dangerous path intact. It is also why a normal-looking 404 or 400 from a different request shape tells us almost nothing about this chain.

The full, default-site chain is especially ugly because it does not need an application page supplied by the operator. Traversal can reach a compressed ASPX page in Windows' WinSxS component store. That page can compile as VB.NET. The request's encoded curly quote closes the string in `#ExternalSource`; U+2028 starts another source line; an injected static initializer can run before ASP.NET produces a later path error. The page address became a program. [Searchlight](https://www.slcyber.io/research/nemesiis-writeup) and [VulnCheck](https://www.vulncheck.com/blog/cve-2026-142748-nemesiis) published the chain. This is platform behavior, not an uploaded web shell or a forgotten login form.

## 0x02 · one request, one honest signal

For server owners, the first check is local. Run [`check_host.ps1`](https://github.com/iceberg-deep/nemesiis-callback-poc/blob/main/check_host.ps1) on the Windows server to read its installed .NET Framework release and `System.Web.dll` file versions. It compares them with published fixed builds, makes no network request, and says when a build needs manual review. A file-version check is patch evidence; a restart and the running application still matter.

For an execution proof, I wanted the target to say one thing: **you are vulnerable**. The [probe](https://github.com/iceberg-deep/nemesiis-callback-poc/blob/main/probe.py) now has two narrow routes. With a known VB-compiled `.aspx` page, injected VB makes one HTTP callback to a listener holding a random nonce. With the cookieless/WinSxS route, injected VB sets a response header to a fresh nonce. The second route needs the correct component directory for the target Windows build. Neither route runs an OS command, reads a target file, or leaves a page behind.

```text
python3 probe.py --target https://authorized-iis.example \
  --winsxs-dir <component-directory>

VULNERABLE: matching injected response header
```

That matching signal is the line between suspicion and proof. A banner that says “Microsoft-IIS” identifies a product. A 500 error identifies an error. A response header with the **exact nonce injected into the VB statement** means the statement ran in the worker process. A missing header remains **inconclusive**: the component name may be wrong, a filter may normalize the URL, the application may compile as C#, or the runtime may be patched. The callback route has its own limits, including target egress to the listener.

In an authorized IIS lab, the first version of my **known-page callback** route received HTTP 400 and no callback. It could not validate that default-site setup. The corrected **WinSxS marker** route returned HTTP 200 with the exact injected nonce in the response header. A wrong-component control returned HTTP 404 with no marker, and the revised tool classified it as inconclusive. That is a live execution proof for one lab route. I have not tested a patched clone or established that every IIS build behaves the same way. I am withholding the active lab machine's identifying details and walkthrough under [Hack The Box's publication rules](https://help.hackthebox.com/en/articles/12325897-hack-the-box-platform-rules). The local patch checker was exercised on a Windows host, but still needs validation on each supported server build.

**Update, December 15:** I ran a separate, publicly documented full-chain lab script after the marker test. The target fetched its second-stage assembly and returned HTTP 500. Then a command shell connected from the target. `whoami` identified a web-service account; `tasklist` showed the IIS worker; `netstat -ano` put the established callback socket on that same `w3wp.exe` process ID. The 500 alone would prove nothing. The fetched stage, interactive command output, and process/socket match together establish a foothold under the worker's identity in this one authorized lab. They do not establish administrator access, a foothold on every IIS host, or a patched-build control.

The distinction matters. My published marker probe stops after the nonce response and does not fetch code or start a shell. The separate full-chain script did both. I did not discover that chain. The active machine's identifying details stay in private notes under HTB's publication rules.

## 0x03 · IR dispatch: read the wire, then the worker

**Blue-team advisory · 16 December 2026 · CVE-2026-142748.** One request can cross HTTP.sys, IIS, ASP.NET and the VB compiler with four different meanings. Hunt for the *combination* of path anomalies, compilation and worker-process behavior. A lone HTTP 500 or IIS banner is not an indicator of successful execution. [Searchlight's technical analysis](https://www.slcyber.io/research/nemesiis-writeup) supplies the request mechanics; the lab observations below are mine.

| Signal | What to collect | What it means |
| --- | --- | --- |
| **Crafted request target** | Preserve the raw URL at the edge or reverse proxy. Look for an overlong path with repeated `...` segments, a cookieless token such as `/(S(...))/` or `/(X(...))/`, encoded curly quotes (`%E2%80%9C` or `%E2%80%9D`), encoded U+2028 line separators (`%E2%80%A8`), and traversal near a query/backslash boundary. A route into `Windows/WinSxS` and an `.aspx` page raises priority. | A **hunt lead**, not proof of execution. These bytes come from published exploit mechanics; encodings and path shapes can vary. Correlate on the same request and time window rather than matching a single substring. |
| **Execution marker** | For an authorized test, retain the exact outbound request and response. My marker probe set an `X-Marker` response header to a fresh nonce embedded in the injected VB statement; the lab response matched it exactly. | A matched nonce is **execution proof for that test**. The header name and value belong to the tester, so neither is a general attacker IOC. No marker, or an HTTP 400/404/500 alone, is inconclusive. |
| **Worker-process egress** | In the separate full-chain lab test, record the remote destination, time, connection state and owning process. The target fetched a second stage and an established callback socket belonged to `w3wp.exe`; interactive commands ran under the web-service identity. | **Observed foothold evidence in this lab**, when correlated with the request and command output. The IP, port and PID were temporary. An in-process payload need not create a child process. Unexpected `w3wp.exe` egress on a production host deserves investigation, but is not automatically malicious. |
| **Compiled or spawned artifacts** | Check ASP.NET temporary compilation output around the request time, and inspect any unexpected child processes or files associated with the application pool. | **Collection leads, not artifacts we recovered.** [CERT-EU recommends checking for web shells, new files and unexpected `w3wp.exe` children](https://www.cert.europa.eu/publications/security-advisories/2026-024/). Their absence does not clear an in-process execution path. |

**First hour.** Preserve raw edge requests and response headers before retention windows close. Capture the IIS worker's process identity, active connections and relevant memory under your IR procedure. Pull HTTP.sys, IIS and ASP.NET records for the same UTC window, then compare raw and normalized paths: the parser disagreement is the point of this bug. Scope outbound connections, child processes, files and secrets readable by the application-pool identity. If execution is confirmed, isolate the host as your response plan requires, preserve evidence, patch and restart, then rotate exposed machine keys and `web.config` or connection-string secrets where access cannot be ruled out. [CERT-EU's advisory](https://www.cert.europa.eu/publications/security-advisories/2026-024/) provides the broader remediation guidance.

**What this lab did not collect.** The usual `C:\inetpub\logs\LogFiles` directory was absent. A narrow sample of Application events predated the test. We recovered no request record or temporary compilation artifact from those checks. That is a collection gap, not evidence that no log or artifact exists elsewhere. The next controlled experiment is a patched clone with the same request and a fresh nonce, collecting HTTP.sys, IIS and ASP.NET telemetry side by side. Until then, the confirmed local host trace is the `w3wp.exe` socket; the rest of the table is labeled according to its source and strength.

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
