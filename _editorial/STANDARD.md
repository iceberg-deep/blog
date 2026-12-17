# Iceberg-Deep editorial standard

Write down the question, the strongest answer the evidence allows, and the fact that would change your mind. If the answer fits only in a footnote, the story still needs work.

## Shape the story

* Open on something the reader can picture. Give them the price in the lawyer’s email or the phone bill downstairs. By the first section, say what is at stake and where the evidence points.
* In a feature, earn two turns. Start with the most plausible explanation. Show the detail it fails to explain. Then test the better explanation against the strongest counterexample. In The Deal Room, the clocks disagree, then the buyer turns out to have been invited inside. Never hide a qualification to manufacture suspense.
* A short dispatch can do this in three beats. What did I expect? What surprised me? What will I remember tomorrow? Keep active challenge details private. Review only public text.
* Use one ordinary image to carry the hardest idea. A cache is like the last requested issue on a librarian’s desk. Say what happens when the copy expires. Give the literal explanation alongside the image. Explain acronyms on first use. Split long paragraphs when the thought changes.
* Keep the underground zine voice. Let one physical detail do the gothic work. Aim the joke at vanity, institutional absurdity or your own assumptions. Leave victims alone. Silence earns its place in a serious story.
* End on the opening image with one fact changed. Give the reader a verdict, a remaining doubt or a consequence. Keep receipts, tables and revision notes easy to find after the story.
* Put short ASCII frames in fenced text blocks. Keep art readable on a phone. Supply a prose equivalent for meaningful diagrams. Posts tagged field-notes or til get both frames automatically. Set custom_frame to true when supplying both yourself.

## One scoring system

Use 0–10 in tenths. A 5 needs rebuilding, 7 works with gaps, 8.5 clears revision, 9.5 is exceptional and 10 needs a specific defense. Record a passage and a concrete edit for any score below 8.5. Recheck the edited passage. Preserve prior marks separately. A factual error, exposed private material or unsupported allegation blocks publication at any average.

| Category | What earns a high mark |
| --- | --- |
| Originality | A distinctive question or connection survives removal of the styling. |
| Investigative depth | The strongest alternative explanation gets a fair test. |
| Source discipline | A reader can follow each consequential claim to a dated record and reconcile discrepancies. |
| Technical accuracy | A competent reviewer checks terms, versions, limits and calculations against the evidence. |
| Legal precision | Jurisdiction, authority, dates, allegations and outcomes stay distinct. |
| Narrative pacing | Each section changes the reader’s understanding. Dense records have a separate home. |
| General accessibility | A newcomer can explain the central mechanism and where the analogy stops. |
| Gothic atmosphere | A concrete recurring image builds tension without obscuring the facts. |
| Dark humor | Restraint and timing make a pointed observation memorable. |
| Independent reporting | Original interviews, observations, measurements or document comparisons add verifiable knowledge. |
| Opening | A specific hook makes a promise and leads to the thesis. |
| Ending | The last beat pays off the first and respects the limits of the evidence. |

Calculate the unweighted mean once all applicable marks are in. Round once to one decimal. Aim for at least 9.5. Use N/A with a reason only when a category genuinely does not apply. Leave unverified work pending. Never count missing marks as zero or publish a partial average as a verdict.

## Before release

Run python3 _editorial/check.py from the root and redirect to a private CSV. It recognizes the current single-line metadata format and estimates prose lengths and framing from markup. A block is only a candidate. Inspect it. A long paragraph is a reading prompt. Link counts say nothing about reliability. Check the rendered cards, phone layout, section links, sources, disclosures and sign-off. Compare the live article to the saved revision. Keep score sheets outside the public site.

## Dates and previews

Use the original timestamp with its UTC offset in date. If Pages would display a different calendar day, add display_date as a quoted YYYY-MM-DD for the author’s local day. Preserve existing permalinks. Set last_modified_at to a real ISO 8601 revision timestamp when editing prose. Use imported_on only for a documented import.

Give a field note a short card_excerpt that raises a question without disclosing the answer. Writeup cards use the opening paragraph unless an explicit card_excerpt overrides it. Check the card and headline together at phone width.

For a reported number, link the original file or dated revision and state what one unit counts. Where a live dashboard disagrees with another record, name both versions, show the calculation and keep unresolved explanations open.
