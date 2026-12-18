---
name: decision-report
description: Use when findings or proposals must be written up for a customer, client, or stakeholder outside the team to review and sign off, such as a discovery summary, a stack or vendor selection, or an architecture proposal; or when a write-up is asked for "for the customer", "for review", or "for sign-off".
---

# Decision report

Sources: Barbara Minto, *The Pyramid Principle* (2009), for the answer before the reasoning; ISO/IEC/IEEE 42010:2022, for writing to the reader's concerns.

A decision report lets a reader outside the team understand what is proposed, trust why, and sign off each decision. The reader did not take part in the work: write for them, not for the team.

## Input

The accepted or proposed results to report on, such as a problem statement, a stack shortlist, or ADR drafts, and who will sign off. Without knowing who signs off, ask.

## Structure, in order

1. **About this document.** What the reader asked for, in their words; what the document covers and in what order; that it is a proposal to review together. No findings yet.
2. **Recommendation at a glance.** One plain paragraph a non-technical reader can follow, then a short table: each part, the pick, the closest alternative.
3. **What we heard.** The requirements and constraints as the reader gave them, and every assumption the proposal rests on, each marked as an assumption.
4. **The proposal in detail.** One section per decision: the options weighed, the pick, and the reason each other option lost. Tables and scores from the work go here or in an appendix, not earlier.
5. **Cost, risks, and what we test first.** Each risk with its fallback.
6. **Decisions we need from you.** A numbered checklist. Each item: the question, the options, our recommendation, what happens if no answer comes, and by when.
7. **Sign-off.** Per decision: accepted, changed, or rejected; by whom; the date. Left blank for the reader.
8. **Sources,** with the date each was checked.

## Rules

- Open soft: never lead with a table, a score, or a verdict.
- Use the reader's words. Explain each technical term the first time, or leave it out.
- Say plainly how certain each fact is: checked on the source, taken from a summary, or assumed. Never present an unchecked price, licence, or date as fact.
- Every decision the reader must make appears in the checklist, even when it is also discussed above.
- A diagram must show wherever the reader opens the document: in a browser, on a phone, and in a PDF export. When the format only renders it in some places, use an image.
- Before handing it over, read the opening as the reader would: someone who skips to the end of section 2 still knows what is proposed and what is asked of them.
- Change nothing that was accepted; a report describes decisions, it does not make them. Only the reader's sign-off accepts one.
