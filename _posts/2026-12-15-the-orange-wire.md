---
layout: post
title: "The Orange Wire // The Honey Pot Papers"
subtitle: "Cloudflare and the anatomy of a surveillance chokepoint"
date: 2026-12-15 07:00:00 -0800
author: Iceberg
excerpt: "Cloudflare received 76 court orders for real-time metadata in 2025, including extensions. All 76 carried gag orders. A line on a 2006 message board sent me looking for what went back up the wire."
description: "Cloudflare received 76 orders for real-time metadata in 2025, including extensions. What do a spam trap and an NSA journal tell us about who got what?"
image: /assets/og/orange-wire-honey-pot-papers.png
tags: [research, privacy, surveillance, cloudflare]
---

In 2025, Cloudflare received **76 court orders for real-time metadata**, including extensions of earlier orders. Every one came with a gag order. Turn one page in [the same report](https://cf-assets.www.cloudflare.com/slt3lc6tev37/zItVXCvbb4LZpYG4Uh10R/7b27bba39755f0a4344acb946977704d/2H_2025_Cloudflare_s_Transparency_Report_Legal-v2.pdf#page=9) and the Title III wiretap count is **zero**.

<pre aria-label="Iceberg-Deep, The Orange Wire. The fictional Belfry BBS welcomes callers and promises no caller logs."><code>.--- I C E B E R G / D E E P ---.
| PHILE 15 DEC 26 / ORANGE WIRE |
|   CONNECT 14400   8N1   ANSI  |
|               +               |
|              /|\              |
|         ____/ | \____         |
|        /    __|__    \        |
|       /____/     \____\       |
|         |  |  +  |  |         |
|      ___|__|_____|__|___      |
|  THE BELFRY BBS   /   1 NODE  |
|      NO CALLER LOGS KEPT      |
|    LAST CALLER ... UNKNOWN    |
'-------------------------------'</code></pre>

## 00 / THE NIGHT SHIFT

Say it’s 1994. It’s two in the morning and you’ve just spent forty minutes getting a busy signal from a one-line board three counties over. The modem finally quits screaming. Up comes a little green church, drawn one miserable character at a time.

*NO CALLER LOGS KEPT.*

I believe the sysop.

I have a few questions for the phone company.

Open Cloudflare’s transparency report to [page ten](https://cf-assets.www.cloudflare.com/slt3lc6tev37/zItVXCvbb4LZpYG4Uh10R/7b27bba39755f0a4344acb946977704d/2H_2025_Cloudflare_s_Transparency_Report_Legal-v2.pdf#page=10). A Title III wiretap would require the company to turn over the contents of communications in real time. Cloudflare says it has never received one.

Now hit *Page Up*.

There’s a table for **pen register and trap and trace orders**. Twenty-six in the first half of 2025. Fifty in the second. Under these orders, Cloudflare says it supplies limited information about traffic as it comes in. One example it gives is a website visitor’s IP address.

The word that kept me up was *forward-looking*.

You can spend all night arguing with a sysop about what he did with last Tuesday’s caller log. The order on page nine can get there **before the caller does**.

The footnote on page nine says the extensions covered the same domains as the original orders. How many separate investigations were there? How many callers had their numbers taken down?

The table runs out of columns.

I wanted to know how a company got into a position to take down so many numbers in the first place. I wound up on a twenty-year-old message board, reading an argument about who paid for the coffee.

<style>
.article .belfry-menu{margin:18px 0 26px;border:1px solid var(--border);background:#090e09;border-radius:7px;font:14px/1.6 var(--mono)}
.article .belfry-menu summary{cursor:pointer;color:var(--accent);padding:10px 14px}
.article .belfry-menu summary:hover,.article .belfry-menu summary:focus-visible{color:#fff}
.article .belfry-menu nav{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(266px,100%),1fr));gap:0 10px;padding:0 14px 12px}
.article .belfry-menu a{padding:6px 0;color:var(--text);text-decoration:none;border-top:1px dotted var(--border)}
.article .belfry-menu a:hover,.article .belfry-menu a:focus-visible{color:var(--accent);text-decoration:underline}
.article .belfry-menu b{color:var(--accent-dim);margin-right:8px}
.article :is(h2,h3,[id]){scroll-margin-top:82px}
.article .wire-anchor{display:block;height:0}
.article blockquote{margin-inline-start:clamp(12px,3vw,32px);border-left-color:var(--accent)}
.article blockquote p:last-child{margin-bottom:0}
.article h3 .wire-back{display:inline-block;margin-left:.6em;font:normal .8rem/1.7 var(--mono);white-space:nowrap}
.article table{font-variant-numeric:tabular-nums}
@media(max-width:530px){.article .post-title{font-size:26px;text-wrap:balance}.article th,.article td{padding:6px;overflow-wrap:anywhere}.article pre{padding:12px}.article pre code{font-size:11.5px}}
</style>

<details class="belfry-menu">
<summary>THE BELFRY BBS &nbsp; / &nbsp; File directory</summary>
<nav aria-label="Jump to a section of the investigation">
<a href="#spam-trap"><b>01</b>The dead letter office</a>
<a href="#honey-pot-papers"><b>02</b>The Honey Pot Papers</a>
<a href="#money"><b>03</b>Follow the money</a>
<a href="#handoff"><b>04</b>The man in both files</a>
<a href="#wire"><b>05</b>The orange wire</a>
<a href="#cost"><b>06</b>The price of a free line</a>
<a href="#confessional"><b>07</b>The confessional</a>
<a href="#government"><b>08</b>Who gets a copy?</a>
<a href="#orders"><b>09</b>The gag that outlived the letter</a>
<a href="#return"><b>0A</b>The Honey Pot Papers // The Return Path</a>
<a href="#records"><b>0B</b>Download the records</a>
<a href="#last-call"><b>0C</b>Last call</a>
</nav>
</details>

<h3 id="timeline">The dates on the wire</h3>

| When | What the records show |
|---|---|
| [October 2006](#honey-pot-papers) | Project Honey Pot catches the spam that Xu and Hero later map in an NSA journal. |
| [March 2009](#money) | Work begins on Cloudflare. The founders announce financing in November. |
| [April 2012](#handoff) | Graham-Cumming explains how eight years of bot history helped build ScrapeShield. |
| [2013–2016](#orders) | The FBI withdraws a demand for customer information. The gag lasts over three more years. |
| [March 2016](#directory-assistance) | A dispute over Tor puts Cloudflare’s treatment of visitors under scrutiny. |
| [May 2016](#second-michigan-team) | A team including Michigan researchers samples live connections at Cloudflare. |
| [July 2018](#michigan-receipt) | A second study examines customers’ country rules. |
| [2025](#order-counts) | Cloudflare receives 76 orders for real-time metadata, including extensions. |
| [December 2026](#02--the-size-of-the-wire) | W3Techs measures how many sites use Cloudflare’s reverse proxy. |

<h2 id="spam-trap">01 / THE DEAD LETTER OFFICE</h2>

Picture a telephone with an unlisted number in a locked room. You give the number to exactly one person. Six months later a stranger calls to sell you a time-share in Boca Raton.

Now you know something about your friend.

In 2004, [Matthew Prince and Lee Holloway](https://www.cloudflare.com/our-story/) did a rather elegant version of this with email. Project Honey Pot put decoy addresses on the web. Each was tied to a particular visit. When junk mail arrived, the researchers could connect the message to the visit during which the address had been picked up. They could even study how addresses moved between the people collecting them and the people sending the mail.

The outfit behind it, [Unspam Technologies](https://www.projecthoneypot.org/about_us.php), said it worked with law enforcement and shared material with anti-spam developers and researchers. Volunteers supplied places to put the traps.

On July 25, 2006, in a thread titled [*I Got Spam*](https://www.projecthoneypot.org/board/read.php?f=8&i=81&t=81), a poster signing as M.Prince said Unspam did some work for governments. He said it wasn’t using the project’s data to run a blacklist or filter for those clients. As for the project’s income, he figured the ads barely covered the engineers’ coffee.

A reader kept after him. On August 4, Prince came back with the part of the answer I’d been looking for.

> There are some IP reputation services that get our data in exchange for data they share back with us.

[Read the rest of his reply.](https://www.projecthoneypot.org/board/read.php?f=8&i=81&t=81) The Internet Law Group got a feed to pursue spammers. Other parties traded software or services for data. Researchers got collections of spam to study. Prince recalled making roughly 100,000 messages available at a conference. He said the project wasn’t charging for access at the time.

You could go through the books looking for a check made out to Unspam and miss the entire transaction.

Prince left the reputation outfits unnamed. Cloudflare was still years away. When it came along and got the benefit of the old traps, **what went back up the wire?**

I started with the [difference between a live feed and an archive](https://www.projecthoneypot.org/services_overview.php). One keeps coming in after you go to bed. The other can sit on a disk for twenty years and still tell you something about a particular week in October.

<h2 id="honey-pot-papers">02 / THE HONEY POT PAPERS</h2>

On the cover of [*The Next Wave*, volume 18, number 3](https://www.nsa.gov/portals/75/documents/resources/everyone/digital-media-center/publications/the-next-wave/TNW-18-3.pdf), you’ll find the name of the National Security Agency.

On [printed page 34](https://web.eecs.umich.edu/~hero/Preprints/XuTNW10.pdf#page=9), you’ll find two of the men who started Cloudflare.

The article is *Revealing Social Networks of Spammers*. Kevin S. Xu and Alfred O. Hero III at the University of Michigan thank Matthew Prince, Eric Langheinrich and Lee Holloway of Unspam for providing the Project Honey Pot dataset. In the next sentence they credit the Office of Naval Research and the National Science Foundation with partial support for their work.

It’s a hell of a paragraph to come across at two in the morning.

Before anybody starts cutting it out and drawing red circles around it, flip back to [Figure 3](https://web.eecs.umich.edu/~hero/Preprints/XuTNW10.pdf#page=6). There’s a date in the caption.

**October 2006.**

The researchers were drawing a map of spammers who used the same mail servers. They’d already described the period in [an earlier conference paper](https://web.eecs.umich.edu/~hero/Preprints/SpamICC2009Final.pdf#page=4). The [original Cloudflare beta announcement](https://www.projecthoneypot.org/cloudflare_beta.html) dates the start of work on Cloudflare to March 2009.

That graph has an alibi. The traffic in it predates Cloudflare by more than two years.

<pre aria-label="Project Honey Pot data went to Michigan researchers and informed Cloudflare products. The Michigan researchers published an article in The Next Wave."><code>        PROJECT HONEY POT
                |
          +-----+-----+
          |           |
       spam data   bot history
          |           |
       Michigan    Cloudflare
          |
       article
          |
     THE NEXT WAVE
      vol.18 no.3</code></pre>

The [journal’s masthead](https://www.nsa.gov/portals/75/documents/resources/everyone/digital-media-center/publications/the-next-wave/TNW-18-3.pdf#page=2) explains that the authors speak for themselves. The acknowledgments tell us who supplied data to the university. They don’t tell us that the university forwarded the underlying mail to the NSA. For that I’d want the submission inventory or a delivery receipt.

Keep **Xu** and **Hero** in the margin. We’ll check both names against [the Michigan team that studied Cloudflare connections](#second-michigan-team).

What the authors *did* leave us was a set of three numbers. You can look up every one.

<h2 id="money">03 / FOLLOW THE MONEY</h2>

I took the three grant numbers on page 34 to the federal books. Every one led to the **Regents of the University of Michigan**. The Navy and the National Science Foundation obligated **$2,748,684** across three research projects.

<span class="wire-anchor" id="cite-grant-notes"></span>

Did any of that money pay for the spam? The records don’t price the file or even break out the cost of the paper. I found no payment to Cloudflare in those awards. I’ve put the [grant records and the $1.49 million discrepancy](#grant-notes) in the file drawer.

### Two Michigans

There’s another piece of paper with *Michigan*, *Unspam* and *Matthew Prince* all on the same page. [Change notice 2 to contract 071B5200320](https://www.michigan.gov/dtmb/-/media/Project/Websites/dtmb/Procurement/Contracts/009/5200320.pdf#page=24) names Unspam Registry Services, Inc. The customer was the State of Michigan. The job was the Child Protection Registry.

Different customer. Different job. Nothing in that notice connects the registry money to the university’s spam research.

### The other set of books

Work on Cloudflare began in March 2009. On [November 12, 2009](https://blog.cloudflare.com/taking-cloudflare-to-the-next-level/), Cloudflare co-founder Michelle Zatlyn announced a financing round from Venrock and UV Partners, later called Pelion. Then she told the Project Honey Pot volunteers to watch for their beta invitations.

<span class="wire-anchor" id="cite-financing-notes"></span>

A [Delaware court opinion, pages 13–14](https://www.courts.delaware.gov/opinions/download.aspx?id=402230#page=14) puts that round at $2.05 million, nearly half from Pelion. The next round brought in about $20 million, led by New Enterprise Associates. That puts early venture financing at **about $22.05 million**. I found no evidence in those records of an intelligence agency directing the investment or purchasing access to traffic. [See the financing dates and filings.](#financing-notes)

But I kept thinking about the fellow on the message board. The one who said you could pay for a feed with software.

He’d even given an example.

<h2 id="handoff">04 / THE MAN IN BOTH FILES</h2>

His name was **John Graham-Cumming**.

In [July 2006](https://www.projecthoneypot.org/board/read.php?f=4&i=325&t=204), Prince described working with Graham-Cumming to sort the incoming junk mail. In the [August exchange](https://www.projecthoneypot.org/board/read.php?f=8&i=81&t=81) he mentioned Graham-Cumming’s software, Polymail, while explaining how people traded services for information.

Six years later that name turned up over a [Cloudflare product announcement](https://blog.cloudflare.com/scrapeshield-the-scaled-up-deep-intelligence/).

By then the early company had been quite open about its head start. In [September 2010](https://blog.cloudflare.com/introducing-igor-alex-phil-isla-and-vera-five/), Prince wrote that the team had access to data from Project Honey Pot and other partners. In [April 2011](https://www.pr.com/press-release/313818), hosting company PacificHost described Cloudflare using those data to recognize malicious traffic. PacificHost was selling the service. I wanted to hear from the guy building it.

On April 11, 2012, Graham-Cumming explained how a new product called ScrapeShield could recognize automated visitors that copied the contents of a site. A machine that goes from page to page collecting email addresses has a certain family resemblance to a machine that steals the whole page. Cloudflare, he wrote, had **eight years** of bot intelligence to draw on.

Count backward from 2012.

<h3 id="directory-assistance">Directory assistance</h3>

On [March 30, 2016](https://blog.cloudflare.com/the-trouble-with-tor/), Cloudflare published a graph showing how many Tor exit addresses Project Honey Pot had listed for comment spam. [The Tor Project disputed Cloudflare’s analysis](https://blog.torproject.org/trouble-cloudflare/). How much can you tell about a caller when a whole town shares the phone?

I was interested in the call to directory assistance.

Cloudflare linked the program it said it used to make the graph. I read it. To ask about an address, the program puts that address in the question. Whoever answers can learn which number you’re curious about.

There’s a catch. You could have made that graph with the Belfry unplugged. The list of Tor exits was public. You didn’t need the name of a single caller or a record of which board he dialed. And [Project Honey Pot describes a way to keep the directory locally](https://www.projecthoneypot.org/httpbl.php). A cached answer can also save a trip. I found no log of which questions, if any, reached Unspam.

Graham-Cumming went on to become Cloudflare’s CTO and [moved to its board in 2025](https://blog.cloudflare.com/three-chapters-at-cloudflare-programmer-to-cto-to-board-of-directors/). Cloudflare’s [2019 IPO filing](https://www.sec.gov/Archives/edgar/data/1477333/000119312519222176/d735023ds1.htm) and [2026 proxy statement](https://www.sec.gov/Archives/edgar/data/1477333/000119312526263809/d160227ddef14a.htm) both identify Prince as chair of Unspam Technologies.

**That’s the handoff I could document.** Volunteers became early users. A collaborator became a senior executive. Intelligence gathered by the project informed a commercial product.

The graph tells us how Cloudflare checked a list for one study. I couldn’t find the terms under which it used the project’s intelligence in its day-to-day business. Did any of the old recipients get a right to the new company’s traffic?

To see why that missing clause matters, look at what changed at the other end of the line.

<h2 id="wire">05 / THE ORANGE WIRE</h2>

<span class="wire-anchor" id="01--follow-the-packets"></span>

In the old scheme, somebody had to pick up a planted address and send it mail. If you were an ordinary reader minding your own business, the trap had very little to do with you.

Now suppose you’re that reader. You’re looking for a back issue of a zine. The guy who keeps the archive has clicked a [little orange cloud][28] next to a DNS record.

His site is now proxied. Here’s an ordinary HTTPS request that reaches the original server in Cloudflare’s Full (strict) mode.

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

[Full (strict)][1] encrypts both legs and validates the origin certificate. Both sessions have an end at Cloudflare. There, the proxy can read the HTTP request. If it has a cached copy of the zine, the second phone never rings.

That last bit is worth the price of the call. You got the file. The machine in the middle handled the request. The sysop’s own web server can have a perfectly accurate access log with no entry for your visit.

A DNS-only record leaves the web connection out of that proxy path. Separate application encryption can keep a message opaque to the intermediary. Other products have their own rules. [Access][31] can record authentication events. [Gateway][30] documents what’s required to inspect HTTPS. WARP alone doesn’t establish that inspection took place.

<h3 id="03--the-log-file-is-a-map">The log file is a map</h3>

Here’s a **fictional** entry assembled from Cloudflare’s [HTTP request logging fields][7].

```json
{
  "ClientIP": "192.0.2.42",
  "ClientRequestHost": "belfry.example",
  "ClientRequestURI": "/archive/issue-07.txt",
  "ClientRequestMethod": "GET",
  "ClientSSLProtocol": "TLSv1.3",
  "EdgeResponseStatus": 200,
  "RayID": "fictional-example"
}
```

The URI field can include the query string. Site operators can also select [headers and cookies][8] for logging. A schema tells you what a record *can* contain. It won’t tell you which fields anyone saved, how long they lasted or which ones went into a government return.

And there’s that shared telephone. An IP address might belong to a household, an office or a VPN exit used by a thousand strangers. Even [Ray IDs][27], meant to help track requests, can repeat. There’s a long walk from an entry in that file to the name of the person reading the zine.

<h2 id="cost">06 / THE PRICE OF A FREE LINE</h2>

<span class="wire-anchor" id="07--why-would-anyone-give-this-away"></span>

Back in 1994, if the Belfry wanted a second line, the sysop had to explain the bill to somebody at the kitchen table.

Cloudflare will let him put a whole network in front of his archive for free. The company explains the bargain in its [2025 annual report][24]. Free sites bring scale, introduce developers to the platform and get the name in front of prospective customers and employees. The [financial results][21] show $2.168 billion in revenue that year, up 29.8%.

<h3 id="hosting-partner">The bill for a call that never rang</h3>

Suppose you rent the sysop his machine. You’d like a count of all the requests Cloudflare answered before they got to you. Your own log is about the worst place on earth to look.

One of the names on [Project Honey Pot’s sponsor list](https://www.projecthoneypot.org/sponsors.php) is **1&1 Internet**. On January 6, 2014, [Cloudflare announced a hosting partnership with 1&1](https://blog.cloudflare.com/welcome-1-1-internet-cloudflares-newest-optimized-partner/). [The next day 1&1 described the service](https://www.united-internet.de/investor-relations/publikationen/meldungen/meldungen-detail/news/11-web-hosting-takes-security-and-performance-to-a-new-level/).

In [July 2015](https://blog.cloudflare.com/introducing-partner-analytics/), Cloudflare published a chart for a real hosting partner. **234.8 terabytes** of bandwidth saved in thirty days. It had been sending hosts periodic summaries of bandwidth saved, threats blocked and domains protected. Now each host could see running totals across its own customers.

I went looking for the name at the top of that chart.

The example leaves it off. I couldn’t put that chart in 1&1’s hands or tie the reports to sponsorship of the spam traps. But there’s your answer to how a host can count calls that never rang. The phone company sends a statement.

<h3 id="02--the-size-of-the-wire">The size of the wire</h3>

On December 15, 2026, [W3Techs][2] detected Cloudflare’s reverse proxy on **31.3%** of the relevant sites in its survey. Restrict the count to sites with an identified reverse proxy and Cloudflare’s share becomes **87.1%**. Within the [top 1,000][23], its share among known proxy users was **61.2%**.

The [survey][4] covers more than 20 million sites. Several services can appear on the same site. A parish newsletter and a site that keeps a million people up all night each get a vote. Nobody weighed the traffic.

For traffic, you have to go to a different set of books. Cloudflare’s [December 2025 review][5] reported an average above 81 million HTTP requests per second and about 67 million DNS queries per second across its authoritative and recursive services combined. On [September 30, 2026][36], the company put its HTTP average at **115 million a second**, with peaks above 150 million. One reader can generate dozens of requests. A bot can make plenty with nobody in the room.

<span class="wire-anchor" id="the-view-from-the-routing-table"></span>

The [public routing table][6] gives yet another view. The December 15 snapshot for AS13335 listed 6,045 originated prefixes, 12,007 announced prefixes, 2,135 observed peers and 364 exchanges. The counts depend on what the collector sees. They can’t tell you who read a particular request.

<h3 id="06--three-failures-at-the-edge">Three failures at the edge</h3>

There’s a more visceral way to measure how many people share a machine. Wait for something to break.

**February 2017.** Cloudbleed let scraps of memory turn up in web responses. During the worst stretch, February 13–18, Cloudflare [estimated][16] that about one request in 3.3 million could have leaked memory. Its [follow-up][17] explains how material from an entirely different customer could land on the page.

Consider the sheer indignity of getting your encryption right only to have a scrap of somebody else’s conversation turn up in the mail.

**November 18, 2025.** [Duplicate entries swelled a bot-management configuration file][18]. [Cisco ThousandEyes][19] observed HTTP 500 errors across dependent services. The packets could get there. The machinery answering the door had fallen over.

**December 5, 2025.** A [change to request-body processing][20] caused about 25 minutes of disruption. Affected customers accounted for roughly 28% of Cloudflare’s HTTP traffic. The report doesn’t say what fraction of requests failed.

A leak tells you what can escape by accident. For the question of what leaves by arrangement, we need to go back to the paperwork.

<h2 id="confessional">07 / 1.1.1.1 AND THE CONFESSIONAL</h2>

<span class="wire-anchor" id="05--1111-and-the-confessional"></span>

First, separate two choices people tend to lump together. The sysop chose a web proxy for his archive. You might choose a DNS resolver to look up its address. You can make either choice without the other.

DNS over HTTPS or TLS encrypts the road to the resolver. Somebody at the far end still has to hear the question.

Cloudflare’s [public 1.1.1.1 policy][14] says it truncates source IP addresses and deletes the truncated addresses and ordinary resolver logs within 25 hours. Limited samples without those addresses contribute to aggregates that can persist indefinitely. A separate provision allows random diagnostic sampling of up to 0.05% of network packets across services. That percentage won’t tell you how many DNS queries can be tied to a person.

[KPMG’s examination][15], signed in March 2026, covered specified controls during 2024. They included truncating addresses, deleting the truncated addresses, limiting packet sampling and removing DNS payloads from sampled flow data. The opinion was favorable.

Underline *public resolver*. Now turn to a resolver somebody hired Cloudflare to run for a government.

<h2 id="government">08 / WHO GETS A COPY?</h2>

There’s a reasonable test for a story about a secret arrangement. Find a public one and see how much of it you can nail down. Who signed? What service? Who gets the data?

**Washington, 2021.** [Cloudflare announced](https://blog.cloudflare.com/helping-keep-governments-safe-and-secure/) that the Department of Homeland Security had selected it and Accenture Federal Services to provide protective DNS for federal offices. The design called for events from that service to go to Accenture’s analytics platform. The announcement also mentions NSA guidance on choosing protective DNS. Read it twice. The organization that helped write the guidance and the named recipient of the events are different.

**Washington, 2022.** For money the federal government actually paid Cloudflare, pull up [47QFRA23C0001](https://api.usaspending.gov/api/v2/awards/CONT_AWD_47QFRA23C0001_4732_-NONE-_-NONE-/). The General Services Administration awarded the contract with Homeland Security funding. It covers [the .gov registry and authoritative DNS](https://www.cloudflare.com/press/press-releases/2023/cloudflare-wins-cisa-contract-for-dns-services/). Think of the difference between keeping the directory and answering a caller who wants a number.

```text
  47QFRA23C0001       USD
  -----------------------
  Base + options 7,207,324
  Obligated      5,204,257
  Paid out       3,911,187
```

Rounded to the dollar. [Three views of one contract](https://www.usaspending.gov/federal-spending-guide). Don’t add them.

**US Treasury, 2024.** [Slide four of Treasury’s Project Fortress briefing](https://home.treasury.gov/system/files/311/Project%20Fortress%20-%20Cloud%20FACI%20Presentation%20-%20Sept%202024.pdf#page=4) names Cloudflare as a channel for getting threat indicators to financial institutions. Participating institutions can contribute information voluntarily. [Cloudflare names Treasury and Pacific Northwest National Laboratory](https://blog.cloudflare.com/threat-intelligence-custom-indicator-feeds-treasury-pnnl-partnerships) as partners. Here we can actually put names on a government threat-intelligence relationship and say which way the information moves.

**Britain, 2024.** The UK National Cyber Security Centre [is part of GCHQ](https://www.ncsc.gov.uk/section/about-ncsc/what-we-do). It [announced a three-year contract with Cloudflare](https://www.ncsc.gov.uk/news/ncsc-new-pdns-partnership), working with Accenture, to provide protective DNS from September 2024. The centre says [data from the service supports UK government incident response](https://www.ncsc.gov.uk/information/pdns).

There’s a documented contract with an arm of a signals intelligence agency. The scope is right there in the announcement. Nothing in it gives the NSA a feed of everyone reading a website behind an orange cloud.

There’s one more way to get a copy. You don’t have to buy a service. You can serve a piece of paper.

<h2 id="orders">09 / THE GAG THAT OUTLIVED THE LETTER</h2>

<span class="wire-anchor" id="04--the-letter-that-couldnt-be-discussed"></span>

Cloudflare [says the FBI served it][10] with National Security Letter NSL-12-358696 in February 2013. The company objected. According to [its account of the case][33], the FBI withdrew the demand in July and Cloudflare supplied no customer information under that letter.

The gag survived the demand by more than three years.

Here’s the [December 2016 FBI notice](https://www.eff.org/files/2017/01/09/16-16082_dkt_66.pdf#page=3) allowing disclosure of specified facts. One wrinkle in the [case history][11] is worth leaving in the file. The [Ninth Circuit’s amended opinion, pages 19 and 22–23](https://cdn.ca9.uscourts.gov/datastore/opinions/2022/05/11/16-16067.pdf#page=19), places two litigated Cloudflare letters in 2012. I couldn’t reconcile the dates. February 2013 is Cloudflare’s date for service of the numbered letter.

<h3 id="order-counts">The columns in the book</h3>

<span class="wire-anchor" id="the-columns-in-the-book"></span>

That FBI letter and the orders we met on page nine came out of different legal processes. Here’s how [Cloudflare kept the books in 2025][12].

| US process | Jan–Jun | Jul–Dec |
|---|---:|---:|
| Criminal subpoenas received | 354 | 336 |
| Some data produced | 61% | 54% |
| With nondisclosure order | 62% | 65% |
| General criminal court orders | 46 | 70 |
| Some data produced | 70% | 76% |
| With nondisclosure order | 85% | 90% |
| **Pen register / trap and trace orders** | **26** | **50** |
| Some data produced | 88% | 96% |
| With nondisclosure order | 100% | 100% |
| Title III wiretap orders | 0 | 0 |
| National security demands received, NSL/FISA combined | 0–249 | 0–249 |
| National security demands answered, NSL/FISA combined | 0–249 | 0–249 |

Read down the pen register rows. Every order carried a gag. Cloudflare produced some data for 88% of the orders in the first half and 96% in the second. The report gives a visitor’s IP address as an example. It doesn’t say which fields went out in any particular case.

[18 USC § 3127](https://www.law.cornell.edu/uscode/text/18/3127) excludes communications content from the pen register and trap and trace definitions. Under [§ 3123](https://www.law.cornell.edu/uscode/text/18/3123), an order can run for up to sixty days. A court can grant extensions of up to sixty days each.

Suppose a judge signs an order in May and extends it in July for the same site. That puts one order in each half of the book. You could add them up and get two orders. You’d still have one site. You wouldn’t know how many people called.

Cloudflare says the 2025 count includes extensions on the same domains. [Page nine](https://cf-assets.www.cloudflare.com/slt3lc6tev37/zItVXCvbb4LZpYG4Uh10R/7b27bba39755f0a4344acb946977704d/2H_2025_Cloudflare_s_Transparency_Report_Legal-v2.pdf#page=9) lists 45 domains in the first half and 107 in the second. We can’t tell how many appear in both halves. The same problem applies to the 43 and 92 accounts.

So how fast is the order count growing?

| Year | Orders received |
|---|---:|
| [2022](https://assets.ctfassets.net/slt3lc6tev37/6g60HDCGGkpcsUyLYlLt72/53bbd3da918b5fdbba3a731e50672e14/2H_2023_Transparency_report.pdf#page=19) | 60 |
| [2023](https://assets.ctfassets.net/slt3lc6tev37/6g60HDCGGkpcsUyLYlLt72/53bbd3da918b5fdbba3a731e50672e14/2H_2023_Transparency_report.pdf#page=19) | 28 |
| [2024](https://cf-assets.www.cloudflare.com/slt3lc6tev37/2BmbjEkYKHyCBKwipz2Hjf/bed72e2328f2967941a17d773005a2d6/H2_2024_LegalRequestsforInformationTransparencyReport_AQFinal.pdf#page=8) | 22 |
| [2025](https://cf-assets.www.cloudflare.com/slt3lc6tev37/zItVXCvbb4LZpYG4Uh10R/7b27bba39755f0a4344acb946977704d/2H_2025_Cloudflare_s_Transparency_Report_Legal-v2.pdf#page=9) | 76 |

The count more than tripled from 2024 to 2025. Start in 2022 and the rise is about 27%. To see how often surveillance **began**, I’d ask Cloudflare to split first orders from extensions. To measure its reach, I’d want separate annual counts of distinct domains and accounts, with repeats removed. Even then I’d be counting switchboards. I still wouldn’t know how many callers had their numbers taken down.

<span class="wire-anchor" id="static-on-the-line"></span>

The national security rows have a different problem. Cloudflare combines National Security Letters and FISA orders, delays reporting by six months and publishes a range. On [page 11](https://cf-assets.www.cloudflare.com/slt3lc6tev37/zItVXCvbb4LZpYG4Uh10R/7b27bba39755f0a4344acb946977704d/2H_2025_Cloudflare_s_Transparency_Report_Legal-v2.pdf#page=11) the table says **0–249** for each half. The paragraph above it says 250 at the upper end. I’ve used the table.

Zero fits that range. So does 249. Identical ranges for demands received and answered can hide different counts. We can’t calculate a response rate or tell how many demands came through either process.

<h2 id="return">0A / THE HONEY POT PAPERS // THE RETURN PATH</h2>

<span class="wire-anchor" id="return-path"></span>
<span class="wire-anchor" id="09--evidence-ledger"></span>

The 2025 report tells us how often Cloudflare handed something over. It leaves us guessing what was in the envelope. For Michigan, I wanted to see inside the envelope.

Remember Xu and Hero? Their map started with spam caught in 2006. A decade later, a different Michigan team got close enough to hear a caller say hello.

<h3 id="second-michigan-team">May 2016 / The calls</h3>

Cloudflare’s Nick Sullivan and Michigan’s J. Alex Halderman were among the authors of a [2017 paper on HTTPS interception](https://files.research.cloudflare.com/publication/Durumeric2017.pdf#page=1).

From May 13 through 20, 2016, the team [took a random sample of 0.5% of the TLS connections](https://files.research.cloudflare.com/publication/Durumeric2017.pdf#page=6) on Cloudflare’s front end. One in two hundred. They recorded the opening handshake and the User-Agent string that identifies the browser. They wanted to know when the two introductions disagreed. A machine in the middle can give itself away by saying hello in the wrong accent.

Those were observations of real connections. The paper doesn’t tell me whether anyone shipped the raw records to Ann Arbor or worked on them inside Cloudflare.

<h3 id="michigan-receipt">July 2018 / The rules</h3>

Two years later, Sullivan and Halderman turned up together again. This time the question was what happened when you tried to read a website from the wrong country. On [page ten of *403 Forbidden*](https://files.research.cloudflare.com/publication/McDonald2018.pdf#page=10), the authors explain how they checked their work.

> Cloudflare provided us with data that confirmed our measurements and gave further insight into the practice of geoblocking.

What did Cloudflare hand over? A July 2018 snapshot of **all the active country rules its customers had set**. Five fields per rule.

<pre aria-label="Five fields described in the July 2018 snapshot of country rules"><code>   ACTION        block, allow or challenge
   COUNTRY       which country
   ZONES         how many zones affected
   PLAN          customer service tier
   DATE          when the rule took effect</code></pre>

Now look down the page at **North Korea**.

The researchers had no machine there on their measurement network. They couldn’t call out from North Korea to see who’d hang up on them. Yet there it is in Table 9, third on the list of countries Cloudflare customers blocked most often. First among enterprise customers.

They got an answer about a call they couldn’t make.

That’s the beauty of getting a look at the sysop’s list of forbidden area codes. It tells you who would have trouble getting in. It can’t tell you who tried.

The authors published aggregate results. [Page one](https://files.research.cloudflare.com/publication/McDonald2018.pdf#page=1) lists six researchers at Michigan, one at Penn and Nick Sullivan at Cloudflare. The paper establishes that Cloudflare furnished the team with the rules. It leaves open where the original data sat and which of those eight people could see individual records.

<span class="wire-anchor" id="cite-later-grants"></span>

I checked the names and the [grant numbers](#later-grants) against the spam study.

Put your finger on the [2017 credits](https://files.research.cloudflare.com/publication/Durumeric2017.pdf#page=13), slide it over to [2018](https://files.research.cloudflare.com/publication/McDonald2018.pdf#page=12) and the connection holds. Slide it back to [page 34 of the NSA magazine](https://web.eecs.umich.edu/~hero/Preprints/XuTNW10.pdf#page=9) and every author and every grant number changes.

The university name stays put. That’s how easy it is to wire two different research teams together on paper.

<h3 id="what-went-back">What went back up the wire?</h3>

I can put Project Honey Pot’s spam in Xu and Hero’s hands. I can put Cloudflare’s country rules in the later team’s study. I can’t put a copy of Cloudflare’s visitor traffic on Unspam’s desk. I found no delivery record tying Cloudflare to the Internet Law Group, Quova or Townsend Networks under the old exchange, either. Prince never named all the outfits on the other end of it.

The piece of paper I’d most like to see is probably dull enough to get thrown out on moving day. A transmittal slip. From whom, to whom, on what date, under which agreement. A list of the fields in the file. A reply from the other end saying it arrived.

Michigan’s [research office handles agreements even when no money changes hands](https://orsp.umich.edu/project-lifecycle/negotiate-and-accept/unfunded-agreement-types/). That’s where I’d look for the terms. For the second column I’d try the lab’s outgoing mail. Did anybody send back corrections, derived lists or reports? Did a copy go to a third party? A clause permitting it would still leave me looking for the receipt.

So, is Cloudflare an NSA honeypot?

**I found evidence that Cloudflare used intelligence from a real honeypot project. I found no evidence that the NSA created or directed Cloudflare, or that it inherited access to Cloudflare traffic through the project.**

In [June 2013](https://blog.cloudflare.com/cloudflare-prism-secure-ciphers), Prince said nobody had approached the company to join PRISM or a similar program. Cloudflare [says today][22] that it has never supplied law enforcement with a feed of customers’ **content** passing through its network. Those statements have dates and limits. The second one can coexist with all 76 orders on page nine.

The [2023 US oversight report on Section 702][13] documents how intelligence collection through providers worked. It doesn’t name Cloudflare as a participant. An article in an NSA magazine, a Navy grant to a university and a British government contract don’t fill in that blank.

The figure that still bothers me is the one I had before I opened a single grant file. Seventy-six orders. Every one under gag. You can get there with a judge’s signature and the way we’ve strung the wire.

<h2 id="records">0B / THE FILE DRAWER</h2>

<span class="wire-anchor" id="08--check-my-arithmetic"></span>
<span class="wire-anchor" id="0b--the-file-drawer"></span>

Six files come with this issue. The figures come from public records. No intercepted conversations or private customer logs went into this story.

- [**The Return Path · Evidence ledger**](/assets/data/return-path-evidence.csv) — 14 entries tracking who supplied what, who acknowledged it and what the sources leave open.
- [**The Michigan research records**](/assets/data/return-path-michigan-records.json) — three NSF award extracts, the publication entries that link the two later papers and SHA-256 digests of the five original downloads. Check the papers themselves for the full author lists.
- [**The Honey Pot Papers · Money and data ledger**](/assets/data/honey-pot-money-and-data.csv) — 19 entries with dates, recipients, amounts, evidence limits and source links. Blank amounts mean no price was established.
- [**Federal award extracts**](/assets/data/honey-pot-award-records.json) — selected fields from six federal records covering three grants and one procurement. Each digest covers the original downloaded response. The two NSF awards appear twice for comparison.
- [**The Orange Wire · Order book, 2013–2025**](/assets/data/orange-wire-orders.csv) — the received counts, with a page reference for every period. I used the [2023 historical table](https://assets.ctfassets.net/slt3lc6tev37/6g60HDCGGkpcsUyLYlLt72/53bbd3da918b5fdbba3a731e50672e14/2H_2023_Transparency_report.pdf#page=19) through 2023. The [original H2 2020 edition](https://www.cloudflare.com/resources/assets/slt3lc6tev37/7yVWG0hLy1d9627Ia6PoeJ/fb348cc38d32b88df51f72f4e100f5e6/Transparency-Report-H2-2020.pdf#page=12) says three for that half. [Later tables](https://assets.ctfassets.net/slt3lc6tev37/1gCW0y2wGFvYdSMXG4cRPK/02ee106a98df06ca686912663b8448ca/Transparency-Report-2H-2021.pdf#page=15) say four. I used four and couldn’t establish why the count changed.
- [**Original measurements and calculations**](/assets/data/orange-wire-telemetry.csv) — 43 rows of survey results, routing figures, operator disclosures and arithmetic. The [proxy share][3] rose from 81.6% on December 1, 2025 to 86.8% one year later. The file’s 5.5-point increase runs another fourteen days through December 15.

<h3 id="grant-notes">03 / The $1,490,904 difference <a class="wire-back" href="#cite-grant-notes">↑ Back to 03</a></h3>

| Sponsor and award | Research | Obligated |
|---|---|---:|
| [Navy 1065](https://api.usaspending.gov/api/v2/awards/ASST_NON_N000140811065_097/) | Discovering network structure | $140,000 |
| [NSF 0830490](https://api.nsf.gov/services/v1/awards/0830490.json) | Detecting anomalies across space and time | $683,154 |
| [NSF 0325571](https://api.nsf.gov/services/v1/awards/0325571.json) | Monitoring interconnected networks | $1,925,530 |
| **Total** | **Three whole projects** | **$2,748,684** |

[Item 38 on Hero’s grant list](https://web.eecs.umich.edu/~hero/cv_current.pdf#page=66) supplies the full Navy number, `N00014-08-1-1065`, and identifies the Office of Naval Research. The [NSF entry for 0830490](https://api.nsf.gov/services/v1/awards/0830490.json) has an especially nice detail. Search the field called `publicationResearch` for *spammers*. There’s the paper again, down to the volume of the NSA magazine.

The third grant nearly got me. [USAspending](https://api.usaspending.gov/api/v2/awards/ASST_NON_0325571_049/) shows $434,626. The [NSF record](https://api.nsf.gov/services/v1/awards/0325571.json) shows $1,925,530. Here’s what the foundation put on the books each fiscal year.

```text
  CCR-0325571        USD
  ----------------------
  FY03           278,336
  FY04           394,845
  FY05           402,801
  FY06           414,922
  FY07           434,626
               ---------
               1,925,530
```

The smaller number matches the last year to the dollar. The previous four entries explain the entire $1,490,904 difference. I used the foundation’s total once. I still don’t know why the federal views differ.

That $2.75 million covers the full research projects. There’s no line in these records for what this paper cost, what a copy of the spam was worth, or a payment to Cloudflare. An empty subaward list can’t settle those questions either. Both NSF awards predate the [first-tier reporting condition for new grants that took effect in October 2010](https://nsf-gov-resources.nsf.gov/pubs/gc1/oct10.pdf?VersionId=zm.RQNOfL_ICkWJZBSTinXadYzlgalhI#page=16).

<h3 id="financing-notes">03 / The financing dates <a class="wire-back" href="#cite-financing-notes">↑ Back to 03</a></h3>

The indexed [November 2009 Form D](https://www.sec.gov/Archives/edgar/data/1477333/000147733309000001/primary_doc.xml) lists a $2.05 million offering, zero in the amount-sold field and two investors already in. I couldn’t reconcile those fields. I used the court’s account of the capital raised and the company’s announcement for the investors’ names.

The Delaware opinion dates the second round to 2010. [Cloudflare announced it in July 2011](https://www.cloudflare.com/en-gb/press/press-releases/2011/cloudflare-raises-usd20-million-to-bring-performance-and-security-to-every/). Prince [explained why the announcement waited](https://blog.cloudflare.com/growing-cloudflare/).

<h3 id="later-grants">0A / The two later studies <a class="wire-back" href="#cite-later-grants">↑ Back to 0A</a></h3>

[NSF 1409505](https://api.nsf.gov/services/v1/awards/1409505.json) and [NSF 1518888](https://api.nsf.gov/services/v1/awards/1518888.json) list both the 2017 interception paper and the 2018 geoblocking paper. Together the awards put $1,197,701 on the books for two Michigan projects. A [third award](https://api.nsf.gov/services/v1/awards/1755841.json) lists the geoblocking paper. I found no price for a file in any of them.

<h2 id="last-call">0C / LAST CALL</h2>

<span class="wire-anchor" id="0a--last-call"></span>

Back at the Belfry, the sysop’s got a day job. He pays for the line out of his own pocket. He wrote that bit about caller logs because he figured the people who called his board deserved to know.

If you run a site today, follow one request all the way in. Find the machine where HTTPS ends. Find out who gets the logs, who has copies and when they go away. If even the intermediary has no business reading the message, give it encryption that ends with the recipient.

I’d leave the little green church alone. Took the poor bastard all night to draw it.

I’d give him three more words for the sign.

<pre aria-label="The Belfry’s amended promise. No caller logs kept on this machine. Who else is on the wire? No carrier. End of file."><code>.--- I C E B E R G / D E E P ---.
|  THE BELFRY BBS  /  LAST CALL |
|                               |
|      NO CALLER LOGS KEPT      |
|        ON THIS MACHINE        |
|                               |
|   [caller]---[wire]---[BBS]   |
|                |              |
|                ?              |
|    NO CARRIER           EOF   |
'-------------------------------'</code></pre>

[1]: https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/
[2]: https://w3techs.com/technologies/overview/proxy
[3]: https://w3techs.com/technologies/history_overview/proxy
[4]: https://w3techs.com/technologies
[5]: https://blog.cloudflare.com/radar-2025-year-in-review/
[6]: https://bgp.he.net/AS13335
[7]: https://developers.cloudflare.com/logs/logpush/logpush-job/datasets/zone/http_requests/
[8]: https://developers.cloudflare.com/logs/logpush/logpush-job/custom-fields/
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
