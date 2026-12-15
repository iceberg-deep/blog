---
layout: post
title: "The Orange Wire"
card_title: "The Orange Wire · Cloudflare and the Anatomy of a Surveillance Chokepoint"
subtitle: "Cloudflare and the Anatomy of a Surveillance Chokepoint"
date: 2026-12-15 07:00:00 -0800
author: Iceberg
excerpt: "In 2025, Cloudflare received 76 court orders for real-time metadata. All 76 came with a gag order. One page later, the Title III wiretap count is zero."
description: "Cloudflare received 76 court orders for real-time metadata in 2025. Every one came with a gag order. One page later, the Title III wiretap count is zero."
image: /assets/og/the-orange-wire.png
tags: [research, privacy, surveillance, cloudflare]
---

In 2025, Cloudflare received **76 court orders for real-time metadata**. Every one came with a gag order. Turn one page in the same report and the Title III wiretap count is **zero**.

<pre aria-label="Fictional dial-up bulletin board welcome screen"><code>CONNECT 14400

                +
               /|\
          ____/ | \____
         /    __|__    \
        /____/     \____\
          |  |  +  |  |
       ___|__|_____|__|___

       THE BELFRY BBS
       1 NODE   8N1   ANSI
       NO CALLER LOGS KEPT

Press ESC twice for the menu.</code></pre>

## 00 / THE NIGHT SHIFT

Say it’s 1994. It’s two in the morning and you’ve just spent forty minutes getting a busy signal from a one-line board three counties over. The modem finally quits screaming. Up comes a little green church, drawn one miserable character at a time.

*NO CALLER LOGS KEPT.*

I believe the sysop.

I have a few questions for the phone company.

Open Cloudflare’s [transparency report to page ten](https://cf-assets.www.cloudflare.com/slt3lc6tev37/zItVXCvbb4LZpYG4Uh10R/7b27bba39755f0a4344acb946977704d/2H_2025_Cloudflare_s_Transparency_Report_Legal-v2.pdf#page=10). A Title III wiretap would require the company to turn over the contents of communications in real time. Cloudflare says it has never received one.

Now hit [Page Up](https://cf-assets.www.cloudflare.com/slt3lc6tev37/zItVXCvbb4LZpYG4Uh10R/7b27bba39755f0a4344acb946977704d/2H_2025_Cloudflare_s_Transparency_Report_Legal-v2.pdf#page=9).

There’s a table for **pen register and trap and trace orders**. Twenty-six in the first half of 2025. Fifty in the second. Under these orders, Cloudflare says it supplies limited information about traffic as it comes in. One example it gives is the IP address of a visitor to a website.

The word that kept me up was *forward-looking*.

You can spend all night arguing with a sysop about what he did with last Tuesday’s caller log. The order on page nine can get there **before the caller does**.

There’s a catch in the fine print. The count of 76 includes extensions covering the same domains. How many separate investigations were there? How many people came through the door while somebody was taking down numbers?

The table runs out of columns.

This is a story about where the phone company went when we quit dialing boards. Start with the little orange cloud next to a DNS record.

## 01 / FOLLOW THE PACKETS

In Cloudflare’s DNS panel, an [orange cloud][28] means the record is proxied. For an ordinary HTTPS request that reaches the origin server in Full (strict) mode, the circuit looks like this.

<pre aria-label="Two separate encrypted connections with Cloudflare in the middle"><code>  YOUR BROWSER
       |
       |  TLS session A
       |
  [ CLOUDFLARE ]---- inspection
       |       \---- cache
       |        \--- optional logs
       |
       |  TLS session B
       |
  ORIGIN SERVER</code></pre>

[Full (strict)][1] encrypts both legs and validates the certificate at the origin. Both sessions have an end at Cloudflare. There, the proxy can read the HTTP request. If a cached copy will do, the second phone never rings.

A visitor can send the request over a perfectly good encrypted connection. The site can receive it over another perfectly good encrypted connection. The machine in the middle gets a vote on whether to let it through.

| At the proxy | What can be visible |
|---|---|
| HTTP headers | Host, user agent, cookies and authorization fields |
| HTTP content | Path, query string and bodies, subject to any separate application encryption |
| Network metadata | Client IP, connection times and TLS properties |
| Security processing | Firewall decisions, bot classifications and rate-limit events |

A DNS-only record leaves the web connection out of that proxy path. Other products have their own boundaries. [Access][31] can record authentication events. A DNS resolver sees the questions sent to it. Installing WARP alone doesn’t give the service a clear view inside every third-party HTTPS connection. [Gateway documents the additional requirements][30].

Three questions belong in the margin of every one of these diagrams. What can the box see? What does it keep? What can somebody make it hand over?

## 02 / THE SIZE OF THE WIRE

On December 15, 2026, [W3Techs][2] detected Cloudflare’s reverse proxy on **31.3% of all relevant sites in its survey**. Throw away the sites where the survey couldn’t identify a reverse proxy and the figure jumps to **87.1%**.

<pre aria-label="Share among sites with an identified reverse proxy on December 15, 2026"><code>  KNOWN REVERSE PROXY USERS
  --------------------------------
  Cloudflare    87.1%  ###########
  CloudFront     5.0%  #
  Fastly         2.7%  .
  --------------------------------
  Approximate bars. Sites can
  show up under several names.</code></pre>

The [sample][4] covers more than 20 million sites. Subdomains are grouped. Redirects and duplicates are excluded. A parish newsletter and a site that keeps a million people up all night each get a vote. You can’t turn 87.1% into a share of the Internet’s traffic.

Within the [top 1,000 sites][23], Cloudflare’s share among those with an identified proxy is 61.2%. For an even twelve months across the full known-proxy sample, the [historical series][3] goes from 81.6% on December 1, 2025 to 86.8% on December 1, 2026. That’s a gain of 5.2 percentage points.

Now count the calls. Cloudflare’s [December 2025 review][5] put average HTTP volume above 81 million requests a second, with a peak above 129 million. The company reported about 67 million DNS queries a second across its authoritative and recursive services combined. Its network spanned 330 cities in more than 125 countries and regions.

On [September 30, 2026][36], Cloudflare put the HTTP average at **115 million requests a second**, with peaks above 150 million.

The back of an envelope, using the older rates so you can check the arithmetic against the accompanying data file, looks like this.

```text
 HTTP   81,000,000 x 86,400
       = 6,998,400,000,000 per day

 DNS    67,000,000 x 86,400
       = 5,788,800,000,000 per day
```

Those are daily equivalents at constant rates. One human reading a page can cause dozens of requests. A bot can make plenty without a human in the room. The arithmetic tells you nothing about the number of records sitting on disk.

### The view from the routing table

On December 15, the [Hurricane Electric snapshot][6] for Cloudflare’s network, AS13335, listed 6,045 originated prefixes, 12,007 announced prefixes, 2,135 observed peers and 364 exchanges. Those counts depend on what the collector can see. An advertised block of addresses can’t tell you whose traffic was decrypted or what went into a government return.

## 03 / THE LOG FILE IS A MAP

I’ll take a field manual over a conspiracy thread any night. Here are ten names from Cloudflare’s [HTTP request logging schema][7].

```text
  ClientIP
  ClientRequestHost
  ClientRequestURI
  ClientRequestMethod
  ClientRequestUserAgent
  ClientSSLProtocol
  EdgeColoCode
  EdgeStartTimestamp
  EdgeResponseStatus
  RayID
```

The third field includes the path and query string. Cloudflare also documents how customers can select [headers and cookies][8] for logging. Here’s a **made-up record** using a few of those standard fields.

```json
{
  "ClientIP": "192.0.2.42",
  "ClientRequestHost": "example.test",
  "ClientRequestURI": "/account?view=profile",
  "ClientRequestMethod": "GET",
  "ClientSSLProtocol": "TLSv1.3",
  "EdgeResponseStatus": 200,
  "RayID": "synthetic-example"
}
```

That field list is a menu. It would be a lousy inventory of what the company actually stores. It would make an even worse inventory of what a particular court order produced.

An IP address might belong to a household, an office or a VPN exit shared by a thousand strangers. Even [Ray IDs][27], which help track requests, can repeat. Joining records across sites would require access, a common basis for comparison and some way of separating the people who share a connection. The schema establishes none of those things.

[Cloudflare Radar][9] gives the public a view of aggregate activity. Page nine of the transparency report describes a much smaller unit of interest. One address coming in the door.

## 04 / THE LETTER THAT COULDN’T BE DISCUSSED

There’s a reason to take the gag orders seriously. We know something about the shelf life of one.

Cloudflare [says the FBI served it][10] with National Security Letter NSL-12-358696 in February 2013. The company objected. According to [its account of the case][33], the FBI withdrew the demand that July and Cloudflare supplied no customer information under that letter.

The gag survived the demand by more than three years.

Here’s the [December 2016 FBI notice in the court record](https://www.eff.org/files/2017/01/09/16-16082_dkt_66.pdf#page=3) allowing the company to disclose certain facts. One wrinkle worth keeping in the file is that the [Ninth Circuit’s amended opinion, pages 19 and 22–23](https://cdn.ca9.uscourts.gov/datastore/opinions/2022/05/11/16-16067.pdf#page=19), places two litigated Cloudflare letters in 2012. I couldn’t reconcile the dates from the [public case history][11]. February 2013 is Cloudflare’s date for service of the numbered letter.

### The columns in the book

The gag on that FBI letter and the orders on page nine came out of different legal processes. Here’s how Cloudflare [kept the books in 2025][12].

| US process | Jan–Jun | Jul–Dec |
|---|---:|---:|
| Criminal subpoenas received | 354 | 336 |
| Some data produced | 61% | 54% |
| With nondisclosure order | 62% | 65% |
| Criminal court orders, separate category | 46 | 70 |
| Some data produced | 70% | 76% |
| With nondisclosure order | 85% | 90% |
| **Pen register / trap and trace orders** | **26** | **50** |
| Some data produced | 88% | 96% |
| With nondisclosure order | 100% | 100% |
| Title III wiretap orders | 0 | 0 |
| National security demands received, NSL/FISA combined | 0–249 | 0–249 |
| National security demands answered, NSL/FISA combined | 0–249 | 0–249 |

That makes 690 criminal subpoenas and 116 in the general criminal court order category. Cloudflare counts the 76 pen register and trap and trace orders separately. The company says it produced *some* data in 88% of those cases in the first half and 96% in the second. The table won’t tell you which fields it turned over in any one case.

Under [18 USC § 3127](https://www.law.cornell.edu/uscode/text/18/3127), the pen register and trap and trace definitions exclude the contents of communications. [Section 3123](https://www.law.cornell.edu/uscode/text/18/3123) allows an order under that section to run for up to sixty days. A court can grant extensions of up to sixty days each.

And there, down in the footnote, is the bit that spoils a perfectly good scare headline.

| Year | Orders received |
|---|---:|
| [2022](https://assets.ctfassets.net/slt3lc6tev37/6g60HDCGGkpcsUyLYlLt72/53bbd3da918b5fdbba3a731e50672e14/2H_2023_Transparency_report.pdf#page=19) | 60 |
| [2023](https://assets.ctfassets.net/slt3lc6tev37/6g60HDCGGkpcsUyLYlLt72/53bbd3da918b5fdbba3a731e50672e14/2H_2023_Transparency_report.pdf#page=19) | 28 |
| [2024](https://cf-assets.www.cloudflare.com/slt3lc6tev37/2BmbjEkYKHyCBKwipz2Hjf/bed72e2328f2967941a17d773005a2d6/H2_2024_LegalRequestsforInformationTransparencyReport_AQFinal.pdf#page=8) | 22 |
| [2025](https://cf-assets.www.cloudflare.com/slt3lc6tev37/zItVXCvbb4LZpYG4Uh10R/7b27bba39755f0a4344acb946977704d/2H_2025_Cloudflare_s_Transparency_Report_Legal-v2.pdf#page=9) | 76 |

Start the graph in 2024 and the count more than triples. Back up two more years and the increase is about 27%. Cloudflare says the 2025 figure includes extensions on the same domains. The rows don’t say how many new investigations account for the jump.

If I could have one more column, I’d take **first orders, extensions excluded**.

### Static on the line

There’s another temptation down at the bottom of the big table. Pick your favorite number between zero and 249 and call it the answer. They’re all compatible with the published band. Cloudflare combines National Security Letters and FISA orders and describes a six-month reporting delay. I’ve used the range printed in the table on page 11. The prose above it gives the upper end as 250.

The US [Privacy and Civil Liberties Oversight Board’s 2023 report][13] describes how intelligence collection through providers worked under Section 702 and how it differed from collection on the backbone. It gives historical context. It supplies no basis for naming Cloudflare as a participant.

## 05 / 1.1.1.1 AND THE CONFESSIONAL

The web proxy and the public DNS resolver are two different services. DNS over HTTPS or TLS encrypts the road to the resolver. Somebody at the far end still has to hear the question.

Cloudflare’s [1.1.1.1 policy][14] says it truncates source IP addresses and deletes the truncated addresses and ordinary public resolver logs within 25 hours. It describes limited samples without those addresses used to build aggregates. A regional count of queries for a domain, for example, can survive indefinitely.

A separate diagnostic provision permits random sampling of up to 0.05% of network packets across services. Reading that percentage as a sample of identifiable DNS queries would get both the numerator and the denominator wrong.

Here’s a document worth keeping if you’re inclined to distrust the whole operation. [KPMG’s examination][15], signed March 23, 2026, covered specified controls during calendar year 2024. They included address truncation, deletion of the truncated addresses, the sampling ceiling and removal of DNS payload from sampled flow data. KPMG issued a favorable opinion on those controls.

The dates and the product name matter. You can give that examination its due without extending its conclusions to the web proxy or to the government demands in the previous section.

## 06 / THREE FAILURES AT THE EDGE

**February 2017.** Google’s Project Zero found what came to be called Cloudbleed. A flaw in Cloudflare’s edge software let bits of memory leak into web responses. During the worst stretch, February 13–18, the company [estimated][16] that about one request in 3.3 million could have leaked memory. That’s an estimate of potential exposure. [Cloudflare’s follow-up][17] explains why material from an entirely different customer could wind up on the page.

Consider the sheer indignity of getting your encryption right only to have a scrap of somebody else’s conversation turn up in the mail.

**November 18, 2025.** A change in database permissions led to [duplicate entries in a bot-management configuration file][18]. The oversized file spread across the network. [Cisco ThousandEyes][19] observed HTTP 500 errors across dependent services. The packets could get there. It was the machinery answering the door that had fallen over.

**December 5, 2025.** Cloudflare says [a change to request-body processing][20] caused about 25 minutes of disruption. Affected customers accounted for roughly 28% of the HTTP traffic Cloudflare served. That figure measures the size of the customer group. It doesn’t tell us what fraction of requests failed.

One confidentiality failure. Two outages. Three occasions when somebody else’s machine became your problem.

## 07 / WHY WOULD ANYONE GIVE THIS AWAY?

The least mysterious document in the file is the annual report.

In its [2025 Form 10-K][24], Cloudflare describes what it gets out of free customers. They bring scale, put the name in front of developers and help attract the next crop of customers and employees. Its [fiscal 2025 results][21] show $2.168 billion in revenue, up 29.8% from the year before.

There’s a perfectly ordinary business case for giving away the first account. The free tier also means a fellow putting up a little site on a Sunday afternoon can make the same choice of intermediary as a multinational corporation. Multiply that decision by a few million Sunday afternoons.

## 08 / CHECK MY ARITHMETIC

Two files go with this issue.

- [The order book, 2013–2025 (CSV)](/assets/data/orange-wire-orders.csv) gives the counts, reporting periods and source pages for pen register and trap and trace orders.
- [The original 43 measurements and calculations (CSV)](/assets/data/orange-wire-telemetry.csv) includes survey snapshots, operator figures, legal disclosures, units and caveats. The 5.5-point comparison in that file runs from December 1, 2025 through December 15, 2026. Section 02 uses matching dates for the one-year figure.

To reproduce the 76, go to [page nine](https://cf-assets.www.cloudflare.com/slt3lc6tev37/zItVXCvbb4LZpYG4Uh10R/7b27bba39755f0a4344acb946977704d/2H_2025_Cloudflare_s_Transparency_Report_Legal-v2.pdf#page=9) and add the two entries under *Received*. Leave the accounts and domains columns alone. For the earlier years I used the historical table in [the second half of 2023](https://assets.ctfassets.net/slt3lc6tev37/6g60HDCGGkpcsUyLYlLt72/53bbd3da918b5fdbba3a731e50672e14/2H_2023_Transparency_report.pdf#page=19), then the [2024 edition](https://cf-assets.www.cloudflare.com/slt3lc6tev37/2BmbjEkYKHyCBKwipz2Hjf/bed72e2328f2967941a17d773005a2d6/H2_2024_LegalRequestsforInformationTransparencyReport_AQFinal.pdf#page=8). The first year is a single annual entry. The old *Answered* column and the newer *Some data produced* column ask different questions.

One loose thread for the archivists. The [original table for the second half of 2020](https://www.cloudflare.com/resources/assets/slt3lc6tev37/7yVWG0hLy1d9627Ia6PoeJ/fb348cc38d32b88df51f72f4e100f5e6/Transparency-Report-H2-2020.pdf#page=12) says three. The [2021 edition](https://assets.ctfassets.net/slt3lc6tev37/1gCW0y2wGFvYdSMXG4cRPK/02ee106a98df06ca686912663b8448ca/Transparency-Report-2H-2021.pdf#page=15) and the later historical table say four. The file uses four. I couldn’t find an explanation for the change.

All the figures here come from public records. I had no private traffic logs, intercepted communications or classified material.

## 09 / EVIDENCE LEDGER

| Claim | What holds up |
|---|---|
| A proxied site can put Cloudflare inside the HTTPS trust boundary. | Documented in the architecture. |
| A provider outage can take many otherwise unrelated services down together. | Independently observed. |
| A court can require prospective disclosure of limited visitor metadata. | Described by Cloudflare in its legal reporting. |
| The FBI sought Cloudflare customer information under a gag. | Documented in the NSL record. |
| Cloudflare was set up as an NSA honeypot or knowingly supplies a mass-surveillance feed to the agency. | I found no evidence establishing either allegation. |

Read the [company’s statement][22] carefully. Cloudflare says it has never provided law enforcement with a feed of its customers’ **content** passing through the network. It also says it has never handed over encryption keys or installed law enforcement equipment on the network.

That word *content* is doing its proper, very specific job. The statement and the seventy-six orders can both be true.

## 0A / LAST CALL

Back at the Belfry, the sysop’s got a day job. He pays for the second phone line out of his own pocket. He wrote the little bit about caller logs because he figured the people who called his board deserved to know.

If you run a site today, make the same promise only as far as you can keep it. Find out where HTTPS ends, which logs leave the machine, who has copies and when they go away. If a message has to stay private even from the intermediary, give it encryption that ends with the recipient.

And if you want a decent question to put to the fellow who runs the switch, try this one.

*When you say you keep no caller logs, what happens if the order comes in before I call?*

```text
  0D  0A
  NO CARRIER
  EOF  //  ICEBERG
```

## 0B / THE FILE DRAWER

[Cloudflare’s 2025 report, pages 6–11][12] · [The company’s standing commitments][22] · [The FBI notice, page 3](https://www.eff.org/files/2017/01/09/16-16082_dkt_66.pdf#page=3) · [The amended Ninth Circuit opinion](https://cdn.ca9.uscourts.gov/datastore/opinions/2022/05/11/16-16067.pdf#page=19) · [KPMG’s resolver examination][15]

[W3Techs survey methods][4] · [Proxy history][3] · [Cloudflare’s 2025 network review][5] · [September 2026 update][36] · [Independent outage observations][19]

*Filed December 15, 2026. The surveys and routing tables change over time. The two CSV files preserve the figures used in this issue.*

[1]: https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/
[2]: https://w3techs.com/technologies/overview/proxy
[3]: https://w3techs.com/technologies/history_overview/proxy
[4]: https://w3techs.com/technologies
[5]: https://blog.cloudflare.com/radar-2025-year-in-review/
[6]: https://bgp.he.net/AS13335
[7]: https://developers.cloudflare.com/logs/logpush/logpush-job/datasets/zone/http_requests/
[8]: https://developers.cloudflare.com/logs/logpush/logpush-job/custom-fields/
[9]: https://developers.cloudflare.com/radar/
[10]: https://www.cloudflare.com/transparency/2h2016/
[11]: https://clearinghouse.net/case/14108/
[12]: https://cf-assets.www.cloudflare.com/slt3lc6tev37/zItVXCvbb4LZpYG4Uh10R/7b27bba39755f0a4344acb946977704d/2H_2025_Cloudflare_s_Transparency_Report_Legal-v2.pdf
[13]: https://documents.pclob.gov/prod/Documents/OversightReport/054417e4-9d20-427a-9850-862a6f29ac42/2023%20PCLOB%20702%20Report%20%28002%29.pdf
[14]: https://developers.cloudflare.com/1.1.1.1/privacy/public-dns-resolver/
[15]: https://cf-assets.www.cloudflare.com/slt3lc6tev37/7tcP0k0xUM8iDCacah9ARy/5c6b296e2fc24813368f6e2b4e58fd3a/Cloudflare_1.1.1.1_Examination_Report.pdf
[16]: https://blog.cloudflare.com/incident-report-on-memory-leak-caused-by-cloudflare-parser-bug/
[17]: https://blog.cloudflare.com/quantifying-the-impact-of-cloudbleed/
[18]: https://blog.cloudflare.com/18-november-2025-outage/
[19]: https://www.thousandeyes.com/blog/cloudflare-outage-analysis-november-18-2025
[20]: https://blog.cloudflare.com/5-december-2025-outage/
[21]: https://www.sec.gov/Archives/edgar/data/1477333/000147733326000008/q425exhibit991.htm
[22]: https://www.cloudflare.com/transparency/
[23]: https://w3techs.com/technologies/cross/proxy/ranking
[24]: https://www.sec.gov/Archives/edgar/data/1477333/000147733326000016/cloud-20251231.htm
[27]: https://developers.cloudflare.com/fundamentals/reference/cloudflare-ray-id/
[28]: https://developers.cloudflare.com/dns/proxy-status/
[30]: https://developers.cloudflare.com/cloudflare-one/traffic-policies/http-policies/tls-decryption/
[31]: https://developers.cloudflare.com/cloudflare-one/insights/logs/dashboard-logs/access-authentication-logs/
[33]: https://blog.cloudflare.com/cloudflares-transparency-report-for-second-half-2016-and-an-additional-disclosure-for-2013-2/
[36]: https://blog.cloudflare.com/agentic-web/
