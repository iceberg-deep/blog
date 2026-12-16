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

In 2025, Cloudflare received **76 court orders for real-time metadata**, including extensions of earlier orders. All 76 came with gag orders, the usual rule under [federal law](#order-counts). Turn one page in [the same report](https://cf-assets.www.cloudflare.com/slt3lc6tev37/zItVXCvbb4LZpYG4Uh10R/7b27bba39755f0a4344acb946977704d/2H_2025_Cloudflare_s_Transparency_Report_Legal-v2.pdf#page=9) and the Title III wiretap count is **zero**.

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

It’s 1994. Two in the morning. The monitor is the color of radioactive pond water. You’ve spent forty minutes getting a busy signal from a one-line bulletin board three counties over.

Downstairs, the telephone bill is quietly assembling the evidence against you.

The modem quits screaming. Up comes a little green church, drawn one miserable character at a time. Welcome to the Belfry.

*NO CALLER LOGS KEPT.*

The fellow running the board is the system operator. Everybody calls him the sysop.

I believe the sysop.

I have a few questions for the phone company.

Open Cloudflare’s transparency report to [page ten](https://cf-assets.www.cloudflare.com/slt3lc6tev37/zItVXCvbb4LZpYG4Uh10R/7b27bba39755f0a4344acb946977704d/2H_2025_Cloudflare_s_Transparency_Report_Legal-v2.pdf#page=10). A Title III wiretap would require the company to turn over the contents of communications in real time. Cloudflare says it has never received one.

Now hit *Page Up*.

The previous page counts **pen register and trap and trace orders**. Twenty-six in the first half of 2025. Fifty in the second. Cloudflare says it supplies limited information about traffic as it comes in. One example is the IP address of a visitor to a website.

The word that kept me up was *forward-looking*.

You can spend all night arguing with a sysop about what he did with last Tuesday’s caller log. The order on page nine can get there **before the caller does**.

There’s a nastier question about Cloudflare’s origins. **Did the National Security Agency inherit access to web traffic through a project built to catch spammers?**

I could trace spam data from that project into academic research and bot intelligence into a commercial product. I found no evidence of an NSA feed through that project. The simpler route is right there on page nine.

The first clue was a twenty-year-old message board argument about who paid for the coffee.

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
.article .wire-note{margin:14px 0 20px;border-block:1px solid var(--border);overflow-wrap:anywhere}
.article .wire-note summary{cursor:pointer;color:var(--accent);font:14px/1.55 var(--mono);padding:11px 0}
.article .wire-note summary:hover,.article .wire-note summary:focus-visible{text-decoration:underline;color:var(--text)}
.article .wire-note[open] summary{margin-bottom:8px}
.article .wire-note>h3:first-of-type{margin-top:8px}
.article p:has(>.wire-anchor){margin:0}
.article .wire-note pre{white-space:pre-wrap;overflow-wrap:anywhere}
.article table :is(th,td){overflow-wrap:anywhere}
@media print{.wire-note::details-content,.belfry-menu::details-content{content-visibility:visible}}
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
<a href="#defense"><b>06A</b>In defense of the devil</a>
<a href="#confessional"><b>07</b>The confessional</a>
<a href="#government"><b>08</b>Who gets a copy?</a>
<a href="#orders"><b>09</b>The gag that outlived the letter</a>
<a href="#return"><b>0A</b>The Honey Pot Papers // The Return Path</a>
<a href="#autopsy"><b>0A</b>What survived the autopsy</a>
<a href="#records"><b>0B</b>Download the records</a>
<a href="#last-call"><b>0C</b>Last call</a>
</nav>
</details>

<span class="wire-anchor" id="timeline"></span>

<details class="wire-note" markdown="block">
<summary>The dates on the wire · 2006–2026</summary>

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

</details>

<h2 id="spam-trap">01 / THE DEAD LETTER OFFICE</h2>

Picture a telephone with an unlisted number in a locked room. You give the number to exactly one person. Six months later a stranger calls to sell you a time-share in Boca Raton.

Now you know something about your friend. At the very least, you know where to start asking questions.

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

Somewhere between the Navy grant and the NSA masthead I could hear thumbtacks going into a corkboard.

Then I turned back to [Figure 3](https://web.eecs.umich.edu/~hero/Preprints/XuTNW10.pdf#page=6). Read the date.

**October 2006.**

The researchers were drawing a map of spammers who used the same mail servers. They’d already described the period in [an earlier conference paper](https://web.eecs.umich.edu/~hero/Preprints/SpamICC2009Final.pdf#page=4). The [original Cloudflare beta announcement](https://www.projecthoneypot.org/cloudflare_beta.html) dates the start of work on Cloudflare to March 2009.

That graph has an alibi. The traffic in it predates Cloudflare by more than two years.

<details class="wire-note" markdown="block">
<summary>Trace the two paths out of Project Honey Pot</summary>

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

</details>

The [journal’s masthead](https://www.nsa.gov/portals/75/documents/resources/everyone/digital-media-center/publications/the-next-wave/TNW-18-3.pdf#page=2) explains that the authors speak for themselves. The acknowledgments tell us who supplied data to the university. They don’t tell us that the university forwarded the underlying mail to the NSA. For that I’d want the submission inventory or a delivery receipt.

Keep **Xu** and **Hero** in the margin. We’ll check both names against [the Michigan team that studied Cloudflare connections](#second-michigan-team).

The authors also left three grant numbers. I followed the money.

<h2 id="money">03 / FOLLOW THE MONEY</h2>

All three awards went to the **University of Michigan**. The Navy and the National Science Foundation obligated $2,748,684 across three entire projects. The awards don’t price the spam collection. I found no payment to Cloudflare in them.

<span class="wire-anchor" id="cite-grant-notes"></span>

One federal database appeared to have mislaid a million and a half dollars. Four years of entries in the other one accounted for [every last dollar](#grant-notes).

<span class="wire-anchor" id="cite-financing-notes"></span>

Cloudflare’s early financing came from venture investors. A [Delaware court opinion, pages 13–14](https://www.courts.delaware.gov/opinions/download.aspx?id=402230#page=14) puts the first two rounds at about $22 million. [Check the dates and filings](#financing-notes).

<details class="wire-note" markdown="block">
<summary>Two Michigans and a beta invitation · contracts and investors</summary>

### Two Michigans

There’s another piece of paper with *Michigan*, *Unspam* and *Matthew Prince* all on the same page. [Change notice 2 to contract 071B5200320](https://www.michigan.gov/dtmb/-/media/Project/Websites/dtmb/Procurement/Contracts/009/5200320.pdf#page=24) names Unspam Registry Services, Inc. The customer was the State of Michigan. The job was the Child Protection Registry.

Different customer. Different job. Nothing in that notice connects the registry money to the university’s spam research.

### The other set of books

Work on Cloudflare began in March 2009. On [November 12, 2009](https://blog.cloudflare.com/taking-cloudflare-to-the-next-level/), Cloudflare co-founder Michelle Zatlyn announced a financing round from Venrock and UV Partners, later called Pelion. Then she told the Project Honey Pot volunteers to watch for their beta invitations.

</details>

Then I remembered what Prince had said on the message board. You could pay for a feed with software.

He’d even given an example.

<h2 id="handoff">04 / THE MAN IN BOTH FILES</h2>

His name was **John Graham-Cumming**.

In [July 2006](https://www.projecthoneypot.org/board/read.php?f=4&i=325&t=204), Prince described working with Graham-Cumming to sort the incoming junk mail. In the [August exchange](https://www.projecthoneypot.org/board/read.php?f=8&i=81&t=81) he mentioned Graham-Cumming’s software, Polymail, while explaining how people traded services for information.

Six years later that name turned up over a [Cloudflare product announcement](https://blog.cloudflare.com/scrapeshield-the-scaled-up-deep-intelligence/).

On April 11, 2012, Graham-Cumming credited Project Honey Pot with **eight years** of intelligence behind ScrapeShield, a product that could recognize automated visitors copying a site.

Count backward from 2012. You land in 2004, five years before anybody started work on Cloudflare.

<details class="wire-note" markdown="block">
<summary>What the early partners said about the data</summary>

By then the early company had been quite open about its head start. In [September 2010](https://blog.cloudflare.com/introducing-igor-alex-phil-isla-and-vera-five/), Prince wrote that the team had access to data from Project Honey Pot and other partners. In [April 2011](https://www.pr.com/press-release/313818), hosting company PacificHost described Cloudflare using those data to recognize malicious traffic. PacificHost was selling the service. I wanted to hear from the guy building it.

Graham-Cumming went on to become Cloudflare’s CTO and [moved to its board in 2025](https://blog.cloudflare.com/three-chapters-at-cloudflare-programmer-to-cto-to-board-of-directors/). Cloudflare’s [2019 IPO filing](https://www.sec.gov/Archives/edgar/data/1477333/000119312519222176/d735023ds1.htm) and [2026 proxy statement](https://www.sec.gov/Archives/edgar/data/1477333/000119312526263809/d160227ddef14a.htm) both identify Prince as chair of Unspam Technologies.

</details>

<h3 id="directory-assistance">Directory assistance</h3>

On [March 30, 2016](https://blog.cloudflare.com/the-trouble-with-tor/), Cloudflare published a graph showing how many Tor exit addresses Project Honey Pot had listed for comment spam. [The Tor Project disputed Cloudflare’s analysis](https://blog.torproject.org/trouble-cloudflare/). How much can you tell about a caller when a whole town shares the phone?

Imagine the phone company looking up a number in somebody else’s directory. The directory operator might learn which number interested the phone company. Did that happen here?

<details class="wire-note" markdown="block">
<summary>The Tor graph · what the lookup could disclose</summary>

Cloudflare linked the program it said it used to make the graph. I read it. To ask about an address, the program puts that address in the question. Whoever answers can learn which number you’re curious about.

There’s a catch. You could have made that graph with the Belfry unplugged. The list of Tor exits was public. You didn’t need the name of a single caller or a record of which board he dialed. And [Project Honey Pot describes a way to keep the directory locally](https://www.projecthoneypot.org/httpbl.php). A cached answer can also save a trip. I found no log of which questions, if any, reached Unspam.

</details>

Cloudflare could start with the public list of Tor exits and check it against spam listings. Nobody needed your history of visits to the Belfry.

I could document how old spam intelligence helped the new company. Did anyone at the other end of those old exchanges get a look at the new company’s traffic?

First you have to see how an ordinary reader got onto the wire.

<h2 id="wire">05 / THE ORANGE WIRE</h2>

<span class="wire-anchor" id="01--follow-the-packets"></span>

Our sysop has put the Belfry’s back issues on the web. You want issue seven.

He’s clicked a [little orange cloud][28] beside the archive’s address in his domain settings. That makes Cloudflare the **reverse proxy**, the machine that answers your browser on behalf of his site.

Suppose you’re the second reader tonight. A minute ago the first reader asked for issue seven. The nearest Cloudflare server had no copy handy. It had to fetch the issue from the sysop’s server. In Full (strict) mode that took two encrypted connections, each using a protocol called TLS.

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

[Full (strict)][1] encrypts both connections and checks the certificate on the sysop’s server. Both connections end at Cloudflare, so it can read the web request between them.

Now it’s your turn. Picture a librarian keeping the last issue someone requested on the desk. That’s a cache. If the copy is still fresh, Cloudflare can hand it straight to you. The second phone never rings.

That last bit is worth the price of the call. You got the file. The machine in the middle handled the request. The sysop’s own web server can have a perfectly accurate access log with no entry for your visit.

<details class="wire-note" markdown="block">
<summary>When the orange cloud is off · DNS, Access, Gateway and WARP</summary>

A DNS-only record leaves the web connection out of that proxy path. Separate application encryption can keep a message opaque to the intermediary. Other products have their own rules. [Access][31] can record authentication events. [Gateway][30] documents what’s required to inspect HTTPS. WARP alone doesn’t establish that inspection took place.

</details>

<h3 id="03--the-log-file-is-a-map">The log file is a map</h3>

A log at the proxy could record the file you asked for, the time and the Internet address you came from. A log format tells me which boxes exist. It can’t tell me which ones somebody filled in or handed over.

<details class="wire-note" markdown="block">
<summary>Open a fictional request log for issue seven</summary>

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

The URI field can include the query string. Site operators can also select [headers and cookies][8] for logging. These fields describe logging options. A pen register order excludes communications content.

</details>

And there’s that shared telephone. An IP address might belong to a household, an office or a VPN exit used by a thousand strangers. Even [Ray IDs][27], meant to help track requests, can repeat. There’s a long walk from an entry in that file to the name of the person reading the zine.

<h2 id="cost">06 / THE PRICE OF A FREE LINE</h2>

<span class="wire-anchor" id="07--why-would-anyone-give-this-away"></span>

Back in 1994, if the Belfry wanted a second line, the sysop had to explain the bill to somebody at the kitchen table.

Cloudflare will let him put a whole network in front of his archive for free. The company explains the bargain in its [2025 annual report][24]. Free sites bring scale, introduce developers to the platform and get the name in front of prospective customers and employees. The [financial results][21] show $2.168 billion in revenue that year, up 29.8%.

<h3 id="defense">06A / In defense of the devil</h3>

Be fair to the man who clicked the orange cloud. It’s Sunday. The archive is down again. He has a funeral to attend and the server has decided to join the procession.

A service that absorbs abusive traffic and hands out cached copies might keep the Belfry online. A small operator can also keep appalling records. Imagine eleven years of visitor logs on a secondhand disk with a label that says *TEMP*.

If I were running the place, I might click it too.

That’s how you get a thousand little parishes hiring the same locksmith. Each had a perfectly good reason. Now count the doors he can open.

<span class="wire-anchor" id="hosting-partner"></span>

<details class="wire-note" markdown="block">
<summary>The bill for a call that never rang · 1&amp;1 and the unnamed host</summary>

Suppose you rent the sysop his machine. You’d like a measure of the traffic Cloudflare answered before they got to you. Your own log is about the worst place on earth to look.

One of the names on [Project Honey Pot’s sponsor list](https://www.projecthoneypot.org/sponsors.php) is **1&1 Internet**. On January 6, 2014, [Cloudflare announced a hosting partnership with 1&1](https://blog.cloudflare.com/welcome-1-1-internet-cloudflares-newest-optimized-partner/). [The next day 1&1 described the service](https://www.united-internet.de/investor-relations/publikationen/meldungen/meldungen-detail/news/11-web-hosting-takes-security-and-performance-to-a-new-level/).

In [July 2015](https://blog.cloudflare.com/introducing-partner-analytics/), Cloudflare published a chart for a real hosting partner. **234.8 terabytes** of bandwidth saved in thirty days. It had been sending hosts periodic summaries of bandwidth saved, threats blocked and domains protected. Now each host could see running totals across its own customers.

I went looking for the name at the top of that chart.

The example leaves it off. I couldn’t put that chart in 1&1’s hands or tie the reports to sponsorship of the spam traps. But there’s your answer to how a host can measure bandwidth saved. The phone company sends a statement.

</details>

<h3 id="02--the-size-of-the-wire">The size of the wire</h3>

On December 15, 2026, [W3Techs][2] detected Cloudflare’s reverse proxy on **31.3%** of the relevant sites in its survey. Restrict the count to sites with an identified reverse proxy and Cloudflare’s share becomes **87.1%**. Within the [top 1,000][23], its share among known proxy users was **61.2%**.

The [survey][4] covers more than 20 million sites. Several services can appear on the same site. A parish newsletter and a site that keeps a million people up all night each get a vote. Nobody weighed the traffic.

<span class="wire-anchor" id="the-view-from-the-routing-table"></span>

<details class="wire-note" markdown="block">
<summary>Traffic, network routes and the limits of a head count</summary>

For traffic, you have to go to a different set of books. Cloudflare’s [December 2025 review][5] reported an average above 81 million HTTP requests per second and about 67 million DNS queries per second across its authoritative and recursive services combined. On [September 30, 2026][36], the company put its HTTP average at **115 million a second**, with peaks above 150 million. One reader can generate dozens of requests. A bot can make plenty with nobody in the room.

The [public routing table][6] gives yet another view. The December 15 snapshot for AS13335 listed 6,045 originated prefixes, 12,007 announced prefixes, 2,135 observed peers and 364 exchanges. The counts depend on what the collector sees. They can’t tell you who read a particular request.

</details>

<span class="wire-anchor" id="06--three-failures-at-the-edge"></span>

<details class="wire-note" markdown="block">
<summary>Three failures at the edge · one leak and two outages</summary>

There’s a more visceral way to measure how many people share a machine. Wait for something to break.

**February 2017.** Cloudbleed let scraps of memory turn up in web responses. During the worst stretch, February 13–18, Cloudflare [estimated][16] that about one request in 3.3 million could have leaked memory. Its [follow-up][17] explains how material from an entirely different customer could land on the page.

Consider the sheer indignity of getting your encryption right only to have a scrap of somebody else’s conversation turn up in the mail.

**November 18, 2025.** [Duplicate entries swelled a bot-management configuration file][18]. [Cisco ThousandEyes][19] observed HTTP 500 errors across dependent services. The packets could get there. The machinery answering the door had fallen over.

**December 5, 2025.** A [change to request-body processing][20] caused about 25 minutes of disruption. Affected customers accounted for roughly 28% of Cloudflare’s HTTP traffic. The report doesn’t say what fraction of requests failed.

</details>

A web proxy gets to see your request. There’s another machine that might hear from you before the web connection even starts.

<h2 id="confessional">07 / 1.1.1.1 AND THE CONFESSIONAL</h2>

<span class="wire-anchor" id="05--1111-and-the-confessional"></span>

The sysop picked the web proxy. You or your network operator pick a **DNS resolver**, the directory service your device asks for a site’s address. You can use Cloudflare for either job, both or neither.

Imagine asking where `belfry.example` lives. The resolver hears the name. The part about `/archive/issue-07.txt` belongs to the later web request. Even an encrypted call to directory assistance has somebody answering at the far end.

Cloudflare’s [public resolver policy][14] says it shortens the caller’s IP address and deletes that shortened address and ordinary resolver logs within 25 hours. Keep reading. There’s a second name on the confessional door.

**APNIC.** The Asia Pacific Network Information Centre supplied the 1.1.1.1 address. Under a research agreement, Cloudflare says APNIC can query anonymized data including the names requested, query types and resolver locations. Cloudflare explicitly excludes the client IP address from that access.

That’s the permission. I went looking for the receipt.

In [May 2026, APNIC’s Geoff Huston described the experiment](https://blog.apnic.net/2026/05/28/centrality-in-the-internets-names/). His team took a 24-hour snapshot of queries arriving at Cloudflare’s resolver. They grouped the names, worked out which networks served them and discarded the names along the way. They were studying how concentrated the business of answering DNS queries had become.

They counted questions **as they came in**, before the resolver checked its cache. A question counted even if the resolver knew the answer and never called anybody else.

That makes two places a call can stop. The resolver can answer without asking the Belfry’s name server. The proxy can serve issue seven without asking the Belfry’s web server.

A DNS lookup alone can’t tell APNIC that you read the zine. Your software could have looked up the name before you clicked a thing.

<details class="wire-note" markdown="block">
<summary>The 25-hour pledge · exceptions and the scope of the examination</summary>

Cloudflare’s [public 1.1.1.1 policy][14] says it truncates source IP addresses and deletes the truncated addresses and ordinary resolver logs within 25 hours. Limited samples without those addresses contribute to aggregates that can persist indefinitely. A separate provision allows random diagnostic sampling of up to 0.05% of network packets across services. That percentage won’t tell you how many DNS queries can be tied to a person.

[KPMG’s examination][15], signed in March 2026, covered specified controls during 2024. They included truncating addresses, deleting the truncated addresses, limiting packet sampling and removing DNS payloads from sampled flow data. The opinion was favorable.

</details>

That agreement covers the public resolver. What happens when a government hires Cloudflare to run one?

<h2 id="government">08 / WHO GETS A COPY?</h2>

Protective DNS checks the name you ask for against known threats and can block the lookup. Somebody has to decide where the records of those checks go.

**Washington, 2021.** [Cloudflare announced](https://blog.cloudflare.com/helping-keep-governments-safe-and-secure/) that the Department of Homeland Security had selected it and Accenture Federal Services to provide protective DNS for federal offices. The design called for events from that service to go to Accenture’s analytics platform. The announcement also mentions NSA guidance on choosing protective DNS. Read it twice. The organization that helped write the guidance and the named recipient of the events are different.

<details class="wire-note" markdown="block">
<summary>The .gov contract and Treasury’s Project Fortress</summary>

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

</details>

**Britain, 2024.** The UK National Cyber Security Centre [is part of GCHQ](https://www.ncsc.gov.uk/section/about-ncsc/what-we-do). It [announced a three-year contract with Cloudflare](https://www.ncsc.gov.uk/news/ncsc-new-pdns-partnership), working with Accenture, to provide protective DNS from September 2024. The centre says [data from the service supports UK government incident response](https://www.ncsc.gov.uk/information/pdns).

The British contract puts an intelligence agency in the story. Its stated scope is protective DNS for participating organizations. It gives me no evidence of NSA access to people reading the Belfry.

There’s one more way to get a copy. You don’t have to buy a service. You can serve a piece of paper.

<h2 id="orders">09 / THE GAG THAT OUTLIVED THE LETTER</h2>

<span class="wire-anchor" id="04--the-letter-that-couldnt-be-discussed"></span>

Cloudflare [says the FBI served it][10] with National Security Letter NSL-12-358696 in February 2013. The company objected. According to [its account of the case][33], the FBI withdrew the demand in July and Cloudflare supplied no customer information under that letter.

The gag survived the demand by more than three years.

<details class="wire-note" markdown="block">
<summary>The date discrepancy · 2012 or 2013?</summary>

Here’s the [December 2016 FBI notice](https://www.eff.org/files/2017/01/09/16-16082_dkt_66.pdf#page=3) allowing disclosure of specified facts. One wrinkle in the [case history][11] is worth leaving in the file. The [Ninth Circuit’s amended opinion, pages 19 and 22–23](https://cdn.ca9.uscourts.gov/datastore/opinions/2022/05/11/16-16067.pdf#page=19) places two litigated Cloudflare letters in 2012. I couldn’t reconcile the dates. February 2013 is Cloudflare’s date for service of the numbered letter.

</details>

<h3 id="order-counts">The columns in the book</h3>

<span class="wire-anchor" id="the-columns-in-the-book"></span>

Now back to the 76 orders. Different paperwork. Under [18 USC § 3123](https://www.law.cornell.edu/uscode/text/18/3123), the government’s lawyer in a federal criminal case certifies that the information sought is relevant to an ongoing investigation. The court checks for that certification. [Section 3127](https://www.law.cornell.edu/uscode/text/18/3127) excludes the contents of communications.

And that 100% gag rate? Read [§ 3123(d)](https://www.law.cornell.edu/uscode/text/18/3123#d). The order stays sealed and the assisting provider must keep quiet unless the court says otherwise. Congress supplied the silence. Cloudflare supplied the numbers.

| [US requests in 2025][12] | Jan–Jun | Jul–Dec |
|---|---:|---:|
| Real-time metadata orders | 26 | 50 |
| Orders producing some data | 88% | 96% |
| With nondisclosure | 100% | 100% |
| Live content wiretaps (Title III) | 0 | 0 |

Zero wiretaps leaves another question. What if somebody came looking for something already stored?

On [page ten](https://cf-assets.www.cloudflare.com/slt3lc6tev37/zItVXCvbb4LZpYG4Uh10R/7b27bba39755f0a4344acb946977704d/2H_2025_Cloudflare_s_Transparency_Report_Legal-v2.pdf#page=10), Cloudflare says it had no customer content to hand over for **68 warrants** involving services that pass traffic through. For its stored-content category, **two warrants** came in. Both produced some data. The table doesn’t identify the files or fields.

A federal criminal pen register order can last up to 60 days. A judge can extend it for up to 60 days at a time.

Suppose a judge signs an order in May and extends it in July for the same site. That puts one order in each half of the book. You could add them up and get two orders. You’d still have one site. You wouldn’t know how many people called.

I added up the *orders received* column in [the order book](/assets/data/orange-wire-orders.csv). From 2013 through 2021, I get **44**. In the last six months of 2025 alone, **50**. For the full 2013–2025 series, 76 of 230 orders came in the final year.

The 2025 total includes extensions for the same domains. To count new orders I’d need the renewals broken out. To count callers I’d need a column nobody published.

<span class="wire-anchor" id="static-on-the-line"></span>

<details class="wire-note" markdown="block">
<summary>Check the totals · warrants, extensions and the national security ranges</summary>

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
| Pass-through search warrants | 32 | 36 |
| Stored-content search warrants | 1 | 1 |
| Some data produced on stored-content warrants | 100% | 100% |
| Title III wiretap orders | 0 | 0 |
| National security demands received, NSL/FISA combined | 0–249 | 0–249 |
| National security demands answered, NSL/FISA combined | 0–249 | 0–249 |

Cloudflare says the 2025 count includes extensions on the same domains. [Page nine](https://cf-assets.www.cloudflare.com/slt3lc6tev37/zItVXCvbb4LZpYG4Uh10R/7b27bba39755f0a4344acb946977704d/2H_2025_Cloudflare_s_Transparency_Report_Legal-v2.pdf#page=9) lists 45 domains in the first half and 107 in the second. We can’t tell how many appear in both halves. The same problem applies to the 43 and 92 accounts.

| Year | Orders received |
|---|---:|
| [2022](https://assets.ctfassets.net/slt3lc6tev37/6g60HDCGGkpcsUyLYlLt72/53bbd3da918b5fdbba3a731e50672e14/2H_2023_Transparency_report.pdf#page=19) | 60 |
| [2023](https://assets.ctfassets.net/slt3lc6tev37/6g60HDCGGkpcsUyLYlLt72/53bbd3da918b5fdbba3a731e50672e14/2H_2023_Transparency_report.pdf#page=19) | 28 |
| [2024](https://cf-assets.www.cloudflare.com/slt3lc6tev37/2BmbjEkYKHyCBKwipz2Hjf/bed72e2328f2967941a17d773005a2d6/H2_2024_LegalRequestsforInformationTransparencyReport_AQFinal.pdf#page=8) | 22 |
| [2025](https://cf-assets.www.cloudflare.com/slt3lc6tev37/zItVXCvbb4LZpYG4Uh10R/7b27bba39755f0a4344acb946977704d/2H_2025_Cloudflare_s_Transparency_Report_Legal-v2.pdf#page=9) | 76 |


The count more than tripled from 2024 to 2025. Compared with 2022 the increase was about 27%. The earlier baseline makes quite a difference.

The national security rows have a different problem. Cloudflare combines National Security Letters and FISA orders and describes a six-month delay. On [page 11](https://cf-assets.www.cloudflare.com/slt3lc6tev37/zItVXCvbb4LZpYG4Uh10R/7b27bba39755f0a4344acb946977704d/2H_2025_Cloudflare_s_Transparency_Report_Legal-v2.pdf#page=11) the table says **0–249** for each half. The paragraph above it says 250 at the upper end. I’ve used the table.

[50 USC § 1874(a)(3) and (b)(2)](https://www.law.cornell.edu/uscode/text/50/1874) permits this combined format alongside other reporting options. For that format the statute specifies the previous 180 days of data. Cloudflare’s description of a delay is its own. I haven’t assumed another six months on top of the reporting period.

Zero fits that range. So does 249. Identical ranges for demands received and answered can hide different counts. We can’t calculate a response rate or tell how many demands came through either process.

</details>

<h2 id="return">0A / THE HONEY POT PAPERS // THE RETURN PATH</h2>

<span class="wire-anchor" id="return-path"></span>
<span class="wire-anchor" id="09--evidence-ledger"></span>

Cloudflare described what APNIC could see. Huston described what he used. Could I do that for the Michigan researchers?

Remember Xu and Hero? The university turns up again. The names change.

<h3 id="second-michigan-team">May 2016 / The calls</h3>

Cloudflare’s Nick Sullivan and Michigan’s J. Alex Halderman were among the authors of a [2017 paper on HTTPS interception](https://files.research.cloudflare.com/publication/Durumeric2017.pdf#page=1).

From May 13 through 20, 2016, the team [took a random sample of 0.5% of the TLS connections](https://files.research.cloudflare.com/publication/Durumeric2017.pdf#page=6) on Cloudflare’s front end. One in two hundred. They recorded the browser’s opening TLS message (ClientHello) and the User-Agent string, which says what browser it claims to be. They wanted to know when the two introductions disagreed. A machine in the middle can give itself away by saying hello in the wrong accent.

Those were observations of real connections. The paper doesn’t tell me whether anyone shipped the raw records to Ann Arbor or worked on them inside Cloudflare.

<h3 id="michigan-receipt">July 2018 / The rules</h3>

Two years later, Sullivan and Halderman turned up together again. This time the question was what happened when you tried to read a website from the wrong country. On [page ten of *403 Forbidden*](https://files.research.cloudflare.com/publication/McDonald2018.pdf#page=10), the authors explain how they checked their work.

Cloudflare supplied a July 2018 snapshot of its customers’ active rules for handling visitors by country. For each rule, the researchers got the country, how many sites or groups of sites it covered (called zones), the customer’s plan, the activation date and the action. The four actions were `block`, `whitelist`, `challenge` and `js_challenge`.
Now look down the page at **North Korea**.

The researchers had no machine there on their measurement network. They couldn’t call out from North Korea to see who’d hang up on them. Yet there it is in Table 9, third on the list of countries Cloudflare customers blocked most often. First among enterprise customers.

They got an answer about a call they couldn’t make.

That’s the beauty of getting a look at the sysop’s list of forbidden area codes. It tells you who would have trouble getting in. It can’t tell you who tried.

The authors published aggregate results. [Page one](https://files.research.cloudflare.com/publication/McDonald2018.pdf#page=1) lists six researchers at Michigan, one at Penn and Nick Sullivan at Cloudflare. The paper leaves open which of the eight could see individual records.

<span class="wire-anchor" id="cite-later-grants"></span>

I checked the names and [grant numbers](#later-grants) against the spam study.

Put your finger on the [2017 credits](https://files.research.cloudflare.com/publication/Durumeric2017.pdf#page=13), slide it over to [2018](https://files.research.cloudflare.com/publication/McDonald2018.pdf#page=12) and the connection holds. Slide it back to [page 34 of the NSA magazine](https://web.eecs.umich.edu/~hero/Preprints/XuTNW10.pdf#page=9) and every author and every grant number changes.

The university name stays put. That’s how easy it is to wire two different research teams together on paper.

<h3 id="what-went-back">What went back up the wire?</h3>

I can put the spam in Xu and Hero’s hands. I can put the country rules in the later study. I can’t put Cloudflare visitor records on Unspam’s desk.

I’d settle for a transmittal slip. Who sent what, on which date, under which agreement? Did anybody acknowledge delivery?

Michigan’s [research office handles agreements even when no money changes hands](https://orsp.umich.edu/project-lifecycle/negotiate-and-accept/unfunded-agreement-types/). That’s where I’d look for the terms. For proof of delivery I’d try the lab’s outgoing mail. Did anybody send back corrections, derived lists or reports? Did a copy go to a third party? A clause permitting it would still leave me looking for the receipt.

So, is Cloudflare an NSA honeypot?

**I found evidence that Cloudflare used intelligence from a real spam trap. I found no evidence that the NSA created or directed Cloudflare, or inherited access to its traffic through Project Honey Pot.**

In [June 2013](https://blog.cloudflare.com/cloudflare-prism-secure-ciphers), Prince said nobody had approached the company to join PRISM or a similar program. Cloudflare [says today][22] that it has never supplied law enforcement with a feed of customers’ **content** passing through its network. Those statements have dates and limits. The second one can coexist with all 76 orders on page nine.

The [2023 US oversight report on Section 702][13] documents how intelligence collection through providers worked. It doesn’t name Cloudflare as a participant. An article in an NSA magazine, a Navy grant to a university and a British government contract don’t fill in that blank.

<h3 id="autopsy">What survived the autopsy</h3>

| What went over the wire? | Where the evidence ends |
|---|---|
| [Spam collected in 2006](#honey-pot-papers) | Xu and Hero credit Unspam. The NSA published their paper. Delivery of the raw mail to the agency remains unverified. |
| [Bot history](#handoff) | Cloudflare credits Project Honey Pot. I found no reciprocal right to visitor traffic. |
| [2016 connection sample](#second-michigan-team) | A joint team studied real connections. The paper leaves custody of the raw records open. |
| [2018 country rules](#michigan-receipt) | Researchers saw settings. A rule can exist even if nobody tries to visit. |
| [Public DNS research](#confessional) | APNIC describes using query names. Cloudflare excludes client IPs from that access. |
| [Court orders](#order-counts) | Cloudflare reports real-time disclosures. We don’t have a count of unique visitors. |

I went hunting for a twenty-year-old arrangement. The piece of paper that could matter to the next caller is the one a judge can sign this afternoon.

<h2 id="records">0B / THE FILE DRAWER</h2>

<span class="wire-anchor" id="08--check-my-arithmetic"></span>
<span class="wire-anchor" id="0b--the-file-drawer"></span>

**Reporting note · December 16, 2026.** I compared public records, including accounts from both sides of the DNS research agreement. I checked 25 rows of order counts against three editions of Cloudflare’s report. I had no private logs, interviews or intercepted conversations. The Belfry is fictional.

[Evidence ledger](/assets/data/return-path-evidence.csv) · [Order book](/assets/data/orange-wire-orders.csv) · [Measurements](/assets/data/orange-wire-telemetry.csv)

<details class="wire-note" markdown="block">
<summary>All six downloads · methods and source limits</summary>

- [**The Return Path · Evidence ledger**](/assets/data/return-path-evidence.csv) — 15 entries tracking who supplied what, who acknowledged it and what the sources leave open.
- [**The Michigan research records**](/assets/data/return-path-michigan-records.json) — three NSF award extracts, the publication entries that link the two later papers and SHA-256 digests of the five original downloads. Check the papers themselves for the full author lists.
- [**The Honey Pot Papers · Money and data ledger**](/assets/data/honey-pot-money-and-data.csv) — 19 entries with dates, recipients, amounts, evidence limits and source links. Blank amounts mean no price was established.
- [**Federal award extracts**](/assets/data/honey-pot-award-records.json) — selected fields from six federal records covering three grants and one procurement. Each digest covers the original downloaded response. The two NSF awards appear twice for comparison.
- [**The Orange Wire · Order book, 2013–2025**](/assets/data/orange-wire-orders.csv) — 25 reporting periods with page references and SHA-256 hashes of the three source PDFs. For order totals, sum only `orders_received`. I used the [2023 historical table](https://assets.ctfassets.net/slt3lc6tev37/6g60HDCGGkpcsUyLYlLt72/53bbd3da918b5fdbba3a731e50672e14/2H_2023_Transparency_report.pdf#page=19) through 2023. The [original H2 2020 edition](https://www.cloudflare.com/resources/assets/slt3lc6tev37/7yVWG0hLy1d9627Ia6PoeJ/fb348cc38d32b88df51f72f4e100f5e6/Transparency-Report-H2-2020.pdf#page=12) says three for that half. [Later tables](https://assets.ctfassets.net/slt3lc6tev37/1gCW0y2wGFvYdSMXG4cRPK/02ee106a98df06ca686912663b8448ca/Transparency-Report-2H-2021.pdf#page=15) say four. I used four and couldn’t establish why the count changed.
- [**Original measurements and calculations**](/assets/data/orange-wire-telemetry.csv) — 43 rows of survey results, routing figures, operator disclosures and arithmetic. The [proxy share][3] rose from 81.6% on December 1, 2025 to 86.8% one year later. The file’s 5.5-point increase runs another fourteen days through December 15. The W3Techs and routing pages change over time. These rows preserve the recorded observations, not independent archives of those pages.

</details>

<details class="wire-note" markdown="block">
<summary>Grant arithmetic and filing discrepancies · sections 03 and 0A</summary>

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

</details>

<h2 id="last-call">0C / LAST CALL</h2>

<span class="wire-anchor" id="0a--last-call"></span>

Back at the Belfry, it’s nearly dawn. The sysop has work in the morning. The modem is warm. The coffee has been dead for hours.

If you run a site, pick one file and follow a reader’s request for it. Who answers the directory lookup? Who opens the encrypted connection? Who can serve the file without waking your machine? Then ask each of them what they keep.

I believe the sysop. I always did.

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
