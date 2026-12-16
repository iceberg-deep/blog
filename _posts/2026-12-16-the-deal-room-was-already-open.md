---
layout: post
title: "The Deal Room Was Already Open"
subtitle: "Seven minutes, 7,500 shares and a law firm’s inbox."
date: 2026-12-16
description: "Stolen merger information, a rival bid and an attempted sale. Six ways private information can pay, and the missing evidence for a buyer commissioning an intrusion."
image: /assets/og/the-deal-room-was-already-open.png
card_excerpt: "Prosecutors traced stolen merger information to stock trades. Could I trace a stolen file into the price a buyer offered for a company?"
tags: [research, cybercrime, corporate-espionage, mergers, acquisitions]
---



<style>
.article .deal-notes{margin:12px 0 20px;border-block:1px solid var(--border)}
.article .deal-notes summary{padding:12px 0;cursor:pointer;font:14px/1.5 var(--mono);color:var(--accent)}
.article .deal-notes summary:hover,.article .deal-notes summary:focus-visible{color:var(--text);text-decoration:underline}
.article .deal-notes summary::marker{color:var(--accent-dim)}
.article p:has(> .deal-anchor){margin:0}
@media print{.deal-notes::details-content{content-visibility:visible}}
@media(max-width:640px){.article .post-title{font-size:26px}.article h2{font-size:19px}.article .post-subtitle{font-size:17px}}
.article [id^="0x"], .article .deal-anchor {scroll-margin-top:82px}
.article .deal-anchor {display:block;height:0}
.article table:not(.deal-ledger) :is(th,td){padding:6px;overflow-wrap:anywhere}
.article .deal-ledger th:first-child {width:22%}
.article .deal-ledger th:nth-child(2) {width:41%}
@media(max-width:640px){
.article .deal-ledger thead {position:absolute;clip-path:inset(100%);width:1px;height:1px;overflow:hidden}
.article .deal-ledger,.article .deal-ledger tbody,.article .deal-ledger tr,.article .deal-ledger td {display:block}
.article .deal-ledger tr {margin-bottom:14px;border:1px solid var(--border)}
.article .deal-ledger td {border:0;padding:6px 12px}
.article .deal-ledger td:first-child {background:rgba(194,247,97,.07);font-family:var(--mono)}
.article .deal-ledger td:last-child {padding-bottom:12px}
.article .deal-ledger td:nth-child(2)::before {content:"Evidence  /  ";color:var(--accent)}
.article .deal-ledger td:nth-child(3)::before {content:"Limit  /  ";color:var(--accent)}
}
</style>

## 0x00 · the price before the announcement

At about **1:06 p.m.** on August 13, 2014, Iat Hong finished buying 7,500 shares of a biotech company called InterMune, according to [federal prosecutors][trades].

At about **1:13 p.m.**, a financial newspaper reported that InterMune was weighing its options.

Seven minutes.

Go back one entry in the indictment. Prosecutors say Hong and two others had access to the mail server of a New York law firm advising a potential buyer.

Wall Street calls it getting in early.

I wanted to know what happened on the other side of the deal. **Has a buyer ever commissioned a break-in to find out what a company was worth?** A trader leaves a trail of orders. A buyer might leave one altered cell in a spreadsheet.

## 0x01 · the ledger under the floorboards

Imagine a clause buried on page 80 of a customer contract. If the company changes hands, its biggest customer can walk.

To a bidder, that sentence could knock millions off the price. To a rival, it's a date to call the customer. To an extortion crew, it's a lovely week to introduce themselves.

[Verizon's 2026 breach report][dbir] puts financial gain at **88%** across 18,175 breaches with a classified motive. All three people standing around that mailbox could tick the box marked *financial*.

Back to the guy who bought the stock.

<span class="deal-anchor" id="0x02--two-law-firms-one-trading-desk"></span>

## 0x02 · two law firms and 18,000 shares

In 2016 the [SEC charged three traders][sec] with trading on information stolen from two New York law firms. Prosecutors say the intruders copied more than 40 gigabytes from one firm's mail server over at least eight days.

According to [the indictment][ind], nobody had bought InterMune through those accounts before August 13.

| August 2014 | What prosecutors described | Shares held |
|---|---|---:|
| 13, before the news report | Hong buys 7,500 shares | 7,500 |
| 13, later that day | Hong buys another 1,000 | 8,500 |
| 18–21 | Hong and Bo Zheng buy 9,500 more | 18,000 |
| 25 | Hong and Zheng sell the position | 0 |

On Sunday, August 24, [Roche announced a deal to buy InterMune][roche]. On Monday, Hong and Zheng sold for [about **$380,000** in profit][sale], prosecutors say.

**Roche wasn't the buyer those lawyers were advising.** Their deal died. The trade paid out.

The [SEC obtained civil default judgments][civil] in 2017. I couldn't verify a final criminal disposition. And I found no payment from a buyer to the intruders in either set of filings.

<details class="deal-notes">
<summary>Open the court file · two profit figures and an extradition attempt</summary>
<p>The SEC reported nearly $3 million in illegal profits. The <a href="https://www.justice.gov/usao-sdny/pr/manhattan-us-attorney-announces-arrest-macau-resident-and-unsealing-charges-against">Justice Department</a> put the figure above $4 million. Alongside InterMune, Intel–Altera and Pitney Bowes–Borderfree, <a href="https://www.justice.gov/archives/opa/press-release/file/921041/dl?inline=#page=15">paragraph 39</a> alleges trading tied to at least ten other transactions. I couldn't reconcile the two totals trade by trade.</p>
<p>On May 5, 2017, a federal judge entered <a href="https://www.sec.gov/files/Judg16-cv-09947Hong.pdf">default judgments</a> against Iat Hong, Bo Zheng and Hung Chin. They hadn't answered the SEC complaint. There was no contested civil trial.</p>
<p>In the criminal case, <i>United States v. Hong et al.</i>, S.D.N.Y. 16 Cr. 360, the Justice Department reported Hong's arrest in December 2016. A later account in <a href="https://www.hk-lawyer.org/content/%E2%80%9Cno-more-special-treatment%E2%80%9D-likely-legal-effects-hong-kong%E2%80%99s-loss-preferred-trading-status">Hong Kong Lawyer</a> says the effort to extradite him failed in October 2017.</p>
</details>

<span class="deal-anchor" id="0x03--the-men-in-the-adjoining-rooms"></span>

## 0x03 · the other readers of the deal

Ever wonder how many copies of a secret exist by the time everybody's signed the nondisclosure agreement?

In 2014, FireEye reported that a group it called FIN4 had targeted more than 100 organizations. Sometimes the intruders went after several parties to one deal. FireEye could see the targeting. What anybody traded afterward was another matter. Look at the punctuation on [*Hacking the Street?*][fin]

Another group collected mail from executives and merger teams. In one environment, [Mandiant found][apt] they'd been there for at least **18 months**. In November 2022, Mandiant attributed the activity it had tracked as UNC3524 to APT29. Still no trading ledger.

Extortionists are more forthcoming about their revenue model.

From January through May 2026, [Mandiant tracked UNC3753][ext] targeting US law firms and other businesses. The crew stole legal agreements, financial records and personal information for extortion. A firm can hold tomorrow's merger announcement and get robbed for entirely different paperwork.

<span class="deal-anchor" id="0x04--intrusion-at-the-table"></span>

## 0x04 · the commercial value of knowing first

### The buyer was the victim

The closest I got to the story I was chasing came from [FireEye investigator Jen Weedon in 2014][fire]. A company was negotiating to acquire a Chinese subsidiary. A China-based group got into the negotiators' email accounts. Shortly after the theft, Weedon said, the Chinese government ended the talks.

FireEye *believed* the information had reached Chinese decision makers. Her account leaves open which messages anyone read and why the talks ended.

And the people whose mailboxes got raided? **They were trying to buy the company.**

### The 35-hour clock

In March 2017 a US communications company sued a China-based competitor over trade secrets. Roughly **35 hours later**, prosecutors allege, someone took the company's own research on that competitor. One report was downloaded four times.

The [indictment against Jia Wei][jia], unsealed in 2024, also describes a wider haul of roughly 1,094 documents taken March 16–23. The clock tells me when. It can't tell me whether the competitor ordered the job or ever saw the files.

### A bid that actually changed

In 2019, three companies were bidding to build a power plant. An insider passed confidential rival bid information to Siemens employees. They studied the numbers. An account manager recommended cutting the price to underbid GE. Siemens did, and won.

[Siemens Energy pleaded guilty in September 2024][siemens]. What caught my eye was the account manager's recommendation. There, in the record of a power plant bid, was the thing I wanted from a merger file.

Somebody wrote down what to do with the stolen number.

### The seller's side of the ledger

[Oilpro founder David Kent pleaded guilty][oilpro] in December 2016 to unauthorized computer access. He admitted stealing a competitor's customer data to make Oilpro more valuable.

Then he tried to sell Oilpro.

To the competitor.

Must've saved a fortune on introductions.

Kent wanted to raise the value of the business he owned. I was still looking for a buyer trying to price somebody else's.

<span class="deal-anchor" id="0x05--five-ways-to-cash-the-same-file"></span>

<h2 id="evidence-ledger">0x05 · six ways private information can pay</h2>

Trade, negotiate, compete, raise the sale price, extort. I could put a case beside each verb, though the negotiation story rests on an inference. The sixth line in my ledger still reads `VALUE A TARGET ........ ?`

<details class="deal-notes">
<summary>Compare all six routes · what the evidence supports</summary>

<table class="deal-ledger">
<thead><tr><th scope="col">Route</th><th scope="col">Evidence</th><th scope="col">Where it stops</th></tr></thead>
<tbody>
<tr><td>01 / Trade</td><td>Hong and co-defendants. Civil default judgments and criminal allegations of trading.</td><td>No evidence in the filings of a buyer commissioning the theft.</td></tr>
<tr><td>02 / Negotiate</td><td>FireEye reported access to negotiators' accounts.</td><td>Delivery and influence on the talks remain inferred.</td></tr>
<tr><td>03 / Compete</td><td>Siemens Energy pleaded guilty. A rival's figures informed a lower bid.</td><td>The company bid for a contract.</td></tr>
<tr><td>04 / Raise the sale price</td><td>Kent admitted stealing data to boost Oilpro's value.</td><td>The record doesn't quantify any increase in value.</td></tr>
<tr><td>05 / Extort</td><td>Mandiant documented theft for extortion by UNC3753.</td><td>No specific merger objective established.</td></tr>
<tr><td>06 / Value a target</td><td>A hypothesis about a buyer commissioning theft to set a price.</td><td>No case reviewed connects a commission, a stolen file and a valuation.</td></tr>
</tbody></table>
</details>

[Download the evidence ledger (CSV)](/assets/data/deal-room-evidence.csv) · 13 entries with sources and limits.

## 0x06 · the proof that would change the headline

Remember the customer who could walk? Let's give that fictional deal a bad week.

**Thursday.** Somebody steals a spreadsheet showing how much revenue goes out the door with that customer.

**Friday.** The bidder cuts its offer by $12 million.

Did the buyer get the file? Had the seller already shared it during ordinary due diligence? I'd check the copies against the deal room's download log. Then I'd look for instructions, a payment or a witness connecting the buyer to the theft. Receiving an unsolicited attachment is a long way from ordering a break-in.

But the first thing I'd ask for is **Wednesday's spreadsheet**.

If the bidder had already taken that $12 million out of its valuation, Thursday's theft can't explain the cut.

## 0x07 · preserve the wire

Every deal has a little graveyard of spreadsheets. Somewhere in there lies a file called `FINAL_v7_revised.xlsx`. For once in its miserable life, it may be the most useful thing on the server.

The incident responder wants mailbox access records, rule changes and provider logs before they expire. [FireEye documented mailbox rules][rules] that could hide warnings from victims. The [APT10 advisory][msp] and [Mandiant's BRICKSTORM report][brick] show why some of the relevant records may sit outside the company laptop.

The deal team has the other half. Keep the list of who received what, the bid drafts, the valuation history and the notes explaining each change. Keep the time zones, too. Friday afternoon in New York is already Saturday in Hong Kong.

## 0x08 · carrier lost

The headline was easy to write.

*The buyer read the company before buying it.*

I went looking for the paperwork. The closest I got was a buyer with somebody reading over its shoulder.

Follow the money. Keep the question mark until you find the receipt.

`CARRIER LOST.`

---

**File note · December 16, 2026.** I reviewed public filings, agency statements and published reports. I didn't interview the investigators or affected companies, inspect forensic images or review private deal records. I found no case in these sources establishing that an acquirer commissioned an intrusion to value a target. The customer clause, $12 million example and spreadsheet filename are illustrations.

[doj]: https://www.justice.gov/usao-sdny/pr/manhattan-us-attorney-announces-arrest-macau-resident-and-unsealing-charges-against
[dbir]: https://www.verizon.com/business/resources/Td30/reports/2026-dbir-data-breach-investigations-report.pdf#page=24
[sec]: https://www.sec.gov/news/press-release/2016-280
[judgment]: https://www.sec.gov/files/Judg16-cv-09947Hong.pdf
[fin]: https://www.williamsnyder.net/wp-content/uploads/2014/12/FireEye-Report-Hacking-the-Street.pdf
[apt]: https://cloud.google.com/blog/topics/threat-intelligence/unc3524-eye-spy-email/?hl=en
[ext]: https://cloud.google.com/blog/topics/threat-intelligence/targeted-campaign-us-law-firms?hl=en
[fire]: https://www.securityweek.com/corporate-mergers-make-attractive-time-attackers-fireeye/
[jia]: https://www.justice.gov/d9/2024-09/jia_wei_unsealed_superseding_indictment.pdf#page=3
[siemens]: https://www.justice.gov/usao-edva/pr/siemens-energy-inc-pleads-guilty-stealing-confidential-competitor-information-104m
[oilpro]: https://www.justice.gov/usao-sdny/pr/oilprocom-founder-pleads-guilty-manhattan-federal-court-hacking-competitor-s-computer
[msp]: https://www.ncsc.gov.uk/files/APT10%20advisory%20v2.pdf
[brick]: https://cloud.google.com/blog/topics/threat-intelligence/brickstorm-espionage-campaign
[ind]: https://www.justice.gov/archives/opa/press-release/file/921041/dl?inline=
[roche]: https://assets.roche.com/imported/en/med-cor-2014-08-24-e.pdf
[civil]: https://www.sec.gov/enforcement-litigation/litigation-releases/lr-23826
[hk]: https://www.hk-lawyer.org/content/%E2%80%9Cno-more-special-treatment%E2%80%9D-likely-legal-effects-hong-kong%E2%80%99s-loss-preferred-trading-status
[trades]: https://www.justice.gov/archives/opa/press-release/file/921041/dl?inline=#page=8
[sale]: https://www.justice.gov/archives/opa/press-release/file/921041/dl?inline=#page=10
[other]: https://www.justice.gov/archives/opa/press-release/file/921041/dl?inline=#page=15
[rules]: https://www.williamsnyder.net/wp-content/uploads/2014/12/FireEye-Report-Hacking-the-Street.pdf#page=10
