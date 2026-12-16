---
layout: post
title: "The Deal Room Was Already Open"
subtitle: "The mail server knew the price before the market did."
date: 2026-12-16
description: "Court records and threat reports reveal the trade in stolen deal intelligence—and the evidence still needed to prove that a buyer commissioned an intrusion."
image: /assets/og/the-deal-room-was-already-open.png
card_excerpt: "Intruders read merger lawyers’ mail and traders bought before the announcement. Could the same intelligence shape an acquisition? Follow the money and the missing evidence."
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

## 0x00 · the price before the announcement

At a New York law firm, partners were handling a possible acquisition. The terms lived in their email. According to [federal prosecutors](https://www.justice.gov/usao-sdny/pr/manhattan-us-attorney-announces-arrest-macau-resident-and-unsealing-charges-against), intruders copied that mail and traders bought stock before the deal news reached the market.

No manifesto came out of the server. A position did. The secret was worth money because it had not yet become a headline.

That case proves a narrow route from deal-room theft to financial gain. It leaves a more difficult question: could an intruder carry the same kind of intelligence to a bidder or investor? Could unauthorized access become a secret form of due diligence, helping someone decide whether to buy a company or how much to offer?

The answer requires more than a suspiciously well-timed offer. We need to follow the file all the way from the compromised account to the person who used it.

## 0x01 · the ledger under the floorboards

Money is a better first question than ideology for many intrusions. In [Verizon's 2026 breach dataset](https://www.verizon.com/business/resources/Tac0/reports/2026-dbir-data-breach-investigations-report.pdf#page=24), financial gain appears as an actor motive in **88%** of the 18,175 breaches for which motive was classified. Espionage appears in **13%**; ideology in **0.4%**. Those categories can overlap. Those figures describe Verizon's investigated breaches, not every act of hacking on earth. They still make a poor foundation for a story that assumes the masked figure on the other end of the line is mainly making a political statement.

A merger creates several kinds of secret at once: the fact that talks exist, the price under discussion, the target's weaknesses, an unreleased clinical result, a product roadmap, a list of customers who may walk, a bid that has not yet been submitted. Each secret has a different buyer. A trader can use an announcement date. A competitor can use a pricing sheet. A bidder can use a private risk register. An extortion crew can use almost anything embarrassing enough to interrupt closing.

The same mailbox may serve all of them. An **APT** label describes a style of persistent intrusion; it is not a receipt showing who paid for the operation or what the operator did with the files.

## 0x02 · two law firms, one trading desk

Here the paper trail is stronger. In 2016, the [US Securities and Exchange Commission charged three traders](https://www.sec.gov/news/press-release/2016-280) with hacking two New York law firms and trading on stolen information about pending acquisitions. The [Justice Department's account of the indictment](https://www.justice.gov/usao-sdny/pr/manhattan-us-attorney-announces-arrest-macau-resident-and-unsealing-charges-against) describes the route through the wall: compromised access to a law firm's network, confidential email copied out, stock bought before a deal announcement.

The InterMune sequence is unusually concrete. Prosecutors alleged that a law firm was advising a possible acquirer; intruders took more than 40 gigabytes from its mail server over at least eight days. One defendant bought InterMune shares while the firm held private information about a possible offer. The particular contemplated transaction did not close, but Roche announced a deal instead. The defendants allegedly sold their shares after the announcement for about **$380,000** in profit. Prosecutors also described trading tied to the Intel–Altera and Pitney Bowes–Borderfree deals.

The SEC put the proceeds covered by its case at almost **$3 million**. The Justice Department described more than **$4 million** under its broader indictment. They are different figures from different pleadings. In 2017 a federal judge [entered a civil default judgment](https://www.sec.gov/files/Judg16-cv-09947Hong.pdf) in the SEC action; the defendants had not answered the complaint. That judgment is a legal outcome, but it is not a contested trial of the facts. The criminal press release reports allegations, and this article does not turn them into a conviction.

Most of all, this was hacking for trading. The public record does not show that an acquiring company hired the intruders. The distinction matters: the same stolen deal file can pay an outsider without ever reaching anyone at the negotiating table.

## 0x03 · the men in the adjoining rooms

In 2014, FireEye described a group it named FIN4. Its [investigation report](https://www.mandiant.com/sites/default/files/2021-09/rpt-fin4.pdf) said the group had targeted more than 100 organizations, including public companies, law firms, investor-relations advisers, and investment banks. It sometimes pursued multiple parties to the same transaction. One campaign code grouped executives and corporate-development staff together. The intruders did not need the whole enterprise; they wanted the people whose inboxes could move a share price.

FireEye could see network activity and stolen access. It **could not see what FIN4 did with the information afterward**. The report's title even carried a question mark: *Hacking the Street?* The possible market play was an assessment, not a trading ledger. Keep that question mark. It is doing honest work.

The same division between access and use appears in a later, more patient campaign. Mandiant reported that [UNC3524 targeted the mailboxes](https://cloud.google.com/blog/topics/threat-intelligence/unc3524-eye-spy-email/?hl=en) of executives and people working on corporate development, mergers, and major transactions. It found intruders dwelling in one environment for at least 18 months and using Exchange Web Services to collect mail. Mandiant later folded UNC3524 into its APT29 attribution. It noted that deal-team targeting could suggest a financial motive, while the long dwell time suggested an espionage mandate. The report does not show trades, a buyer, or a completed acquisition directed by the group.

The deal room is attractive to more ordinary thieves as well. In [a 2026 investigation of attacks on US law firms](https://cloud.google.com/blog/topics/threat-intelligence/targeted-campaign-us-law-firms?hl=en), Google and Mandiant described a financially motivated crew taking sensitive legal files and demanding payment. Law firms held transaction plans and trade secrets; the observed business model was **extortion**. Valuable files do not tell us their monetization path by themselves.

## 0x04 · was the bid already written?

There is a closer example of an intrusion during an acquisition, though its central conclusion remains an assessment. In [2014 reporting on FireEye investigator Jen Weedon's work](https://www.securityweek.com/corporate-mergers-make-attractive-time-attackers-fireeye/), SecurityWeek described a company trying to acquire a Chinese subsidiary. A China-based group compromised the company and accessed the email of employees involved in negotiations. FireEye believed the stolen material informed Chinese decision makers, citing the subsequent termination of talks.

That is a serious investigative finding about **which emails were read**. The claim that the contents were delivered to decision makers and changed their choice is weaker in the public account. It rests on FireEye's inference, with the victim and deal unnamed. It belongs in the story with the word *believed* attached.

Another business event produced a sharp intrusion timeline. A [federal indictment unsealed in 2024](https://www.justice.gov/d9/2024-09/jia_wei_unsealed_superseding_indictment.pdf) alleges that Jia Wei and others entered a US communications company's network shortly after it sued a China-based competitor over trade secrets. Prosecutors say the group copied about 1,094 documents, including product tests and the victim's own intelligence about that competitor, beginning roughly 35 hours after the suit. The indictment alleges a benefit to PRC-based entities. It does **not** establish that the sued competitor commissioned the intrusion or received the files. An indictment is an accusation, and an unnervingly precise timeline is still only part of the proof.

There is also a documented *allegation* of state-directed commercial collection outside an acquisition. In 2014 the [Justice Department charged five Chinese military officers](https://www.justice.gov/usao-wdpa/pr/us-charges-five-chinese-military-hackers-cyber-espionage-against-us-corporations-and) with stealing from US firms. Its indictment said one officer took Westinghouse technical files and internal communications about its strategy for dealing with a Chinese state-owned enterprise while business negotiations were under way. Those are charges, not a finding that the information changed a bid. They show why a state espionage mandate and an economic advantage can sit in the same file.

Other cases establish that corporate intelligence can affect a bid without proving acquisition-directed hacking. In 2024 [Siemens Energy pleaded guilty](https://www.justice.gov/usao-edva/pr/siemens-energy-inc-pleads-guilty-stealing-confidential-competitor-information-104m) in a case where improperly obtained rival bid information was circulated within the company; the firm lowered its bid and won a contract. That case involved theft through insiders, not an APT hacking an acquisition target. It shows why a competitor would value private pricing information.

Another inversion is almost too tidy. [Oilpro founder David Kent pleaded guilty](https://www.justice.gov/usao-sdny/pr/oilprocom-founder-pleads-guilty-manhattan-federal-court-hacking-competitor-s-computer) to unauthorized access to a competitor's database. Prosecutors said he used stolen customer information to grow Oilpro and then tried to sell Oilpro to the company he had hacked, misrepresenting how his membership grew. Here the person trying to sell a company used a hack to polish the asset. It was not a prospective buyer conducting secret diligence. But the motive was written in the balance sheet.

## 0x05 · five ways to cash the same file

The available cases point to several routes from private corporate data to financial benefit. They must not be collapsed into one conspiracy.

1. **Trade:** use stolen nonpublic merger information before the market learns it. The law-firm case provides the clearest public record here.
2. **Negotiate:** learn the other side's walk-away price, risks, or strategy. FireEye's acquisition case documents the mailbox access; the onward use remains inferred.
3. **Compete:** take research, prices, customer lists, or bids to shorten development or undercut a rival. The Siemens and Oilpro cases show different versions of this incentive.
4. **Extort:** threaten to publish deal files or client secrets. Google and Mandiant documented this path in 2026 law-firm intrusions.
5. **Value a target:** use internal financial and technical knowledge to decide whether, when, or how much to offer. This remains a hypothesis in the public cases reviewed here.

The fifth route is plausible because the first four show the price of private knowledge. Plausibility is enough to frame a question. It is not enough to name a culprit.

## 0x06 · the proof that would change the headline

What would it take to write *the buyer hacked the company* without crossing our fingers under the desk?

First, reconstruct the intrusion: reliable timestamps, accounts touched, documents opened, data copied. Next, trace the particular material out of the victim's network and into an identifiable recipient's hands. Then show direction or knowledge: messages, payments, contracts, witnesses, or findings connecting the buyer or its agents to the intruders. Finally, show use: a revised bid, a trading position, a valuation memo, a product decision. Test ordinary explanations for the same timing.

The reports reviewed here document intrusions into deal mailboxes and theft of commercially valuable files. They do not trace a stolen file into an identified acquirer's valuation process. Timing, shared geography, and the fact that an offer followed an intrusion can justify an investigation. They cannot identify who commissioned the intrusion. A buyer may have been preparing an offer long before anyone noticed the breach.

There is a defensive implication in that uncertainty. A deal's security perimeter extends beyond the target's firewall. It includes counsel, banks, consultants, cloud mailboxes, document rooms, and the devices of the few people who know the actual numbers. FireEye saw FIN4 pursue several participants in one transaction. Mandiant saw APT29's email collection aimed at corporate development. Defenders need an access history for that whole circle and a plan to preserve it when a deal turns suspicious. The record to save is who read which files, when, and through which account; a list of suspicious IP addresses alone will never answer the buyer question.

The recurring techniques in these case reports are less theatrical than the motive: convincing business lures, stolen credentials, access through trusted service providers, long residence on poorly monitored appliances, and systematic reading of mail and document stores. [APT10's MSP campaign](https://www.ncsc.gov.uk/files/APT10%20advisory%20v2.pdf) illustrates the provider route. [Mandiant's BRICKSTORM investigation](https://cloud.google.com/blog/topics/threat-intelligence/brickstorm-espionage-campaign) shows why an appliance without ordinary endpoint telemetry can matter. FIN4 even set mailbox rules to suppress messages warning about a hack. An investigation should preserve provider sessions, application permissions, mailbox-access and rule-change events, repository exports, and network egress. Those records can establish a path through the system. The business records must establish who benefited.

## 0x07 · carrier lost

The most tempting headline is easy to type: *The buyer read the company before buying it.* A compromised mailbox, a stolen product file, and an offer on the table can make that sentence feel inevitable. It still needs the missing handoff.

The records we have will support a harder one. Criminals have hacked merger advisers and used the information to trade. Threat groups have read the mail of people negotiating deals. A founder pleaded guilty after using a competitor's data to make his company more valuable before trying to sell it. A suspected espionage campaign sat quietly in transaction mailboxes. The incentives are real and the attack surface is exposed.

In the law-firm case, the money trail reaches trading accounts. In the acquisition reports, the public trail often stops at the mailbox. The missing hop between the stolen file and a decision maker is the investigation. Follow the money. Keep the question mark until you find the receipt.

---

**File note:** This article analyzes public court records and threat reports. I did not interview the investigators or affected companies, and I did not independently examine forensic images or nonpublic transaction records. No public source reviewed here proves that an acquirer commissioned an intrusion to value its target.
