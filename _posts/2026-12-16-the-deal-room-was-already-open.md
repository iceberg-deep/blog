---
layout: post
title: "The Deal Room Was Already Open"
subtitle: "The mail server knew the price before the market did."
date: 2026-12-16
description: "Stolen merger information, a rival bid and an attempted sale. Six ways private information can pay, and the missing evidence for a buyer commissioning an intrusion."
image: /assets/og/the-deal-room-was-already-open.png
card_excerpt: "Prosecutors traced stolen merger information to stock trades. Could I trace a stolen file into the price a buyer offered for a company?"
tags: [research, cybercrime, corporate-espionage, mergers, acquisitions]
---

```text
        I C E B E R G  /  D E E P
        =========================
        FILE:  THE DEAL ROOM WAS ALREADY OPEN
        DATE:  16 DEC 2026
        MODE:  FINANCIAL MOTIVE / EVIDENCE REVIEW

        [ target ] ---- [ counsel ] ---- [ bank ]
            |               |              |
            +-------- [ deal room ] --------+
                          |
                     who read it?
                          |
                     who got paid?
```


<style>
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

At about 1:06 p.m. on August 13, 2014, Iat Hong finished buying 7,500 shares of InterMune, according to [federal prosecutors][trades]. At about 1:13, a financial newspaper reported that the biotech company was weighing its options.

Seven minutes.

The interesting entry in the indictment comes before either timestamp. Prosecutors say Hong and two others had access to confidential email at a New York law firm advising a potential buyer.

No manifesto came out of the server. A position did.

I wanted to follow the money in the other direction. **Has a buyer ever commissioned a break-in to decide what a company was worth?** A trader can cash out after a headline. A bidder could put the information to work in a spreadsheet nobody outside the room ever sees.

I found a trail to trading accounts. I found a rival's confidential numbers in the hands of people who changed a bid. The closest acquisition case has a twist. The intruders got into the mailboxes of the company trying to make the acquisition.

[Jump to the six routes and their evidence](#evidence-ledger) · [Download the evidence ledger](/assets/data/deal-room-evidence.csv)

## 0x01 · the ledger under the floorboards

Money is a good first question. In [Figure 25 of Verizon's 2026 Data Breach Investigations Report][dbir], financial gain appears as a motive in **88%** of the 18,175 breaches for which motive was classified. Espionage appears in **13%** and ideology in **0.4%**. Categories can overlap. The chart covers breaches across industries. It can't tell me the odds that a particular bidder paid for a particular break-in.

A merger creates several kinds of secret at once. A trader wants the announcement date. A rival wants the pricing sheet. A bidder might want the list of customers who can cancel their contracts if the company changes hands. An extortion crew can use almost anything embarrassing enough to interrupt closing.

All four could be looking at one mailbox. Which one got paid?

<span class="deal-anchor" id="0x02--two-law-firms-one-trading-desk"></span>

## 0x02 · two law firms and 18,000 shares

In December 2016, the [SEC charged three traders][sec] with trading on information stolen from two New York law firms. The [criminal indictment][ind] gives the InterMune story an unusual ending. The deal the lawyers were working on never happened.

Here's the arithmetic in [paragraphs 18–23][trades]. Prosecutors alleged that the intruders copied more than 40 gigabytes from the firm's mail server over at least eight days. According to the indictment, the trading accounts in the case had never been used to buy InterMune before August 13.

| August 2014 | What prosecutors described | Shares held |
|---|---|---:|
| 13, before the news report | Hong buys 7,500 shares | 7,500 |
| 13, later that day | Hong buys another 1,000 | 8,500 |
| 18–21 | Hong and Bo Zheng buy 9,500 more | 18,000 |
| 25 | Hong and Zheng sell the position | 0 |

On Sunday, August 24, [Roche and InterMune announced their agreement][roche]. On Monday, prosecutors say, Hong and Zheng sold their shares for a [profit of about **$380,000**][sale]. Roche had come in as a different buyer. The bet still paid.

The [Justice Department][doj] also described trades involving Intel and Altera, and Pitney Bowes and Borderfree. [Paragraph 39][other] alleges trading tied to at least ten additional transactions, including deals that never closed.

The [SEC reported nearly **$3 million** in illegal profits][civil]. The Justice Department put the figure above **$4 million**. The criminal indictment describes a wider set of deals. I couldn't reconcile the totals trade by trade.

**Two proceedings, two different records.** On May 5, 2017, a federal judge entered [civil default judgments][judgment] against Iat Hong, Bo Zheng and Hung Chin. The defendants hadn't answered the complaint, so there was no contested civil trial.

The criminal case is *United States v. Hong et al.*, S.D.N.Y. 16 Cr. 360. The [December 2016 arrest announcement][doj] says Hong faced extradition proceedings in Hong Kong. A later account in [*Hong Kong Lawyer*][hk] reports that the extradition effort failed in October 2017. I couldn't verify a final criminal disposition for the three defendants.

Look at whose account is missing from the trading story. Nothing in those filings shows an acquirer paying the intruders.

<span class="deal-anchor" id="0x03--the-men-in-the-adjoining-rooms"></span>

## 0x03 · the other readers of the deal

In 2014, FireEye described a group it named FIN4. Its [investigation][fin] covered more than 100 targeted organizations, including public companies, law firms, investor-relations advisers and investment banks. Sometimes the group pursued several parties to one transaction.

FireEye could see the targeting. It couldn't see what FIN4 did with the information afterward. The report's title carried a question mark, *Hacking the Street?* Keep that question mark. It is doing honest work.

[Mandiant's account of UNC3524][apt] describes intruders collecting mail from executives and people working on corporate development, mergers and major transactions. In one environment they stayed for at least 18 months. The choice of inboxes suggested a possible financial motive. The patience suggested espionage. In November 2022, Mandiant folded UNC3524 into its APT29 attribution. That update tells me whom Mandiant thinks it saw. It supplies no trading record.

Then there's the crew that told its victims exactly how it expected to get paid.

From January through May 2026, [Mandiant tracked UNC3753][ext] targeting dozens of US organizations in professional, legal and financial services. The investigators describe theft of legal agreements, personal information and financial records for **extortion**. A law firm can hold the terms of a merger and still get robbed for entirely different paperwork.

<span class="deal-anchor" id="0x04--intrusion-at-the-table"></span>

## 0x04 · the commercial value of knowing first

### The buyer was the victim

In a [2014 account published by SecurityWeek][fire], FireEye investigator Jen Weedon described a company trying to acquire a Chinese subsidiary. A China-based group accessed the email accounts of employees involved in negotiations. The Chinese government terminated the talks shortly after the theft, according to Weedon.

FireEye *believed* the information reached Chinese decision makers. We know **whose mailboxes were accessed** only by the jobs those people held. It doesn't identify which messages anyone read, name the recipient of a particular file or establish why the talks ended. Even if the inference holds, the direction of travel matters. Someone got inside the prospective buyer.

### The 35-hour clock

In March 2017 a US communications company sued a China-based competitor over trade secrets. On [pages 3–4 of a superseding indictment unsealed in 2024][jia], prosecutors allege that Jia Wei and others transferred about **1,094 documents** between March 16 and March 23, 2017.

Paragraph 6 puts a much finer point on one part of that haul. Prosecutors say documents about the competitor were accessed and taken roughly **35 hours after the lawsuit was filed**. One competitive intelligence report was downloaded four times.

That clock starts with a lawsuit. The indictment alleges a benefit to entities in China. It doesn't establish that the defendant in the civil suit ordered the intrusion or received the files.

### A bid that actually changed

The [September 2024 Siemens Energy guilty plea][siemens] gets closer to the evidence I was looking for. In a 2019 power plant procurement, a customer insider supplied confidential rival bid information. Siemens employees analyzed it. An account manager recommended lowering the bid to undercut GE. Siemens lowered its bid and won.

There it is. A source, a recipient, an internal recommendation and a changed price. The catch is that this was a contract competition involving an insider. Nobody was buying a company.

### The seller's side of the ledger

In December 2016, [Oilpro founder David Kent pleaded guilty][oilpro] to unauthorized computer access. Prosecutors described his admission that he stole customer data to boost Oilpro's value. Then he tried to sell Oilpro to the very company he had hacked.

Put that beside the question I started with. Kent was trying to raise the value of the business he owned. I was looking for a buyer trying to calculate the value of somebody else's.

<span class="deal-anchor" id="0x05--five-ways-to-cash-the-same-file"></span>

<h2 id="evidence-ledger">0x05 · six ways private information can pay</h2>

Read across each row before moving down. A guilty plea in one row can't fill a hole in another.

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

[Download the evidence ledger (CSV)](/assets/data/deal-room-evidence.csv) with case dates, sources and limits. FIN4 and APT29 have their own entries because the mailbox evidence leaves the payoff open.

## 0x06 · the proof that would change the headline

Imagine a bidder cuts its offer by $12 million on Friday. On Thursday someone stole a spreadsheet showing that the target's biggest customer could walk. I made up both the number and the sequence. What would it take to connect them?

**First, identify the file.** Which version left the target? Did the buyer receive a copy through ordinary due diligence? A dated export from the authorized deal room might settle that question before lunch.

**Then find the handoff.** A matching attachment in a bidder's records could establish receipt. A dated instruction to obtain it, backed by payment records or testimony, could establish who ordered the theft. A buyer who received an unsolicited file and a buyer who commissioned the break-in are two different stories.

**Finally, open the model.** Find the first version of the valuation that changes the customer renewal assumption. Trace the change to a memo, a meeting or a message. Check the earlier drafts. If the adjustment was already there on Wednesday, the Thursday theft can't explain it.

That's why the Siemens recommendation matters. It's the piece of paper between learning a number and changing one.

## 0x07 · preserve the wire

For counsel and incident responders, the first useful document may be the distribution list. Who knew the numbers? Include the bank, outside counsel, consultants and the people running the document room. Ask each custodian what records exist and when they expire.

[FireEye's FIN4 report, page 10][rules], describes mailbox rules that could hide warnings from victims. Preserve rule changes alongside mailbox access records. Where providers manage part of the environment, include their logs and retention schedules. The [APT10 advisory][msp] and [Mandiant's BRICKSTORM investigation][brick] illustrate why the record can extend well beyond the company laptop.

Give the deal team a preservation list too. Keep the authorized disclosure log, bid drafts, valuation models with version history, meeting notes and the reasons recorded for each price change. Preserve timestamps with their time zones. A forensic timeline gets a lot more useful when somebody kept Wednesday's spreadsheet.

## 0x08 · carrier lost

The headline I wanted to investigate was easy enough to write.

*The buyer read the company before buying it.*

I went looking for the paperwork.

In the law-firm case, the money trail reaches the trading accounts. In the closest acquisition story, I found the buyer on the wrong end of the break-in.

Somewhere between the mailbox and the boardroom, the trail goes cold.

Follow the money. Keep the question mark until you find the receipt.

`CARRIER LOST.`

---

**File note · December 16, 2026.** I reviewed public filings, agency statements, incident reports and published accounts. I didn't interview the investigators or affected companies, inspect forensic images or review private deal records. I found no case in these sources establishing that an acquirer commissioned an intrusion to value a target. The example in 0x06 is fictional.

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
