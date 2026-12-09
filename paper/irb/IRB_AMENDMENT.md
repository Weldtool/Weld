# IRB amendment request (DRAFT)

**Protocol:** IRB-2026-111, *The effect of AI agent context scope on productivity
and trust in an integrated developer workspace*
**PI:** Dr. Jie Wu **Student investigator:** Andrew Sadler
**Request type:** amendment to an [approved / exempt] protocol, before the start
of data collection under the revised plan
[Adapt to the IRB's own form; the sections below give the content.]

## 1. Summary of the change
We request approval to (a) pay each participant who completes the session a
US$5 gift card, (b) recruit during the academic term through course lists,
department channels and developer communities, and (c) clarify data handling
and personnel. The study design, tasks, risks, and data collected are otherwise
unchanged.

## 2. Reason
A first recruitment round with no compensation, run outside the academic term,
produced no completed sessions. No outcome data from that round are analysed.

## 3. Table of changes
| Area | Current (v1.2) | Requested (v1.3) |
|---|---|---|
| Compensation | None | US$5 gift card on completing the full session; flat; not tied to speed, accuracy, or assistant use; none if the session is not completed |
| Use of email | Linking results to the participant | Also sending the access code and gift card; stored separately, never exported |
| Recruitment | [as filed] | In the academic term; course lists, department channels, developer communities; optional, no credit or penalty (text attached) |
| Access | [as filed] | Single-use access code per recruited person, issued after eligibility screening |
| Eligibility | 18 or older (consent) | 18 or older, 1+ year programming, familiar with issue trackers, chat and GitHub (self-reported at screening) |
| Data collected | Actions, technical info, messages, assistant use, survey | Same, plus the consent now states that tab visibility and time away are logged |
| Who views data | Research team | Research team and up to three trained coders, blind to condition and identity |
| Server logs | Not stated | [Host logs may include IP addresses for up to N days; not used in analysis] |
| Collection window | [as filed] | January-February 2027, extendable to the end of spring 2027, and if the minimum is unmet, fall 2027 to 31 October 2027 |
| Consent | v1.2 | v1.3 (attached) |

## 4. Payment procedures
- Amount: US$5 gift card per completer. Delivery: by email, within [N] business
  days. Vendor: [vendor].
- Payment is conditional on completion only. Someone who stops early is not paid
  and is told so before they start.
- Per MTU's Procedures for Human Subject Research Compensation (effective
  05/21/2026): a payment log is kept with study title, IRB number, dates, amounts
  and names (plus M-numbers for MTU-affiliated people), stored separately from
  study responses and linked only by participant code. Because total payment is
  under $100 per person, the dates, amounts and names are reported to Financial
  Services and Operations (FSO) at study completion and at each calendar year end
  while ongoing. The consent includes the required FSO sentence.
- Participants known to be nonresidents for tax purposes can only be paid by
  university check with a W-8BEN and 30% withholding. [Decide and state how this
  is handled for a US$5 payment; see open items.]
- Single-use access codes prevent repeat sessions and double payment.

## 5. Coercion and undue influence
Participation is optional and unconnected to any course. The recruitment text
asks instructors not to offer credit or penalties and not to ask who took part.
US$5 is small relative to an hour of time and is not conditional on
performance. Participants are not told which assistant condition they have,
which is disclosed in the consent.

## 6. Risks and benefits
Unchanged: minimal risk, no direct benefit. No real code, accounts or projects
are used.

## 7. Privacy and data protection
- Pseudonymous participant codes; email and institution stored separately and
  never exported.
- No keystrokes, mouse traces, screen or camera recordings, or other-tab data.
- Assistant messages and practice-project content go to a third-party model
  provider (OpenAI) under API terms that exclude training use. The provider and
  a pinned model snapshot stay fixed; if the snapshot is withdrawn, a successor
  from the same provider is used and the consent is unchanged. A change of
  provider would be submitted as a further amendment.
- De-identified data may be retained indefinitely and released publicly;
  free-text content is reviewed for identifying details before release.
  [State how.]

## 8. Personnel
Dr. Jie Wu (PI); Andrew Sadler (student investigator). Add: up to [N] coders
and an independent adjudicator, who see de-identified, condition-blind
transcripts and workspace state only. [Names, training, CITI status.]

## 9. Timeline
Collection January-February 2027, extendable as in section 3. Confirm the
approval period covers the full window, including the possible fall 2027
extension, or note the renewal date: [date].

## 10. Attachments
1. Consent text v1.3 (`CONSENT_v1.3.md`)
2. Recruitment text (`RECRUITMENT.md`)
3. Screening questions (in `RECRUITMENT.md`, section 5)
4. Redline of v1.2 to v1.3 (generate from the diff of the two consent texts)

## Open items for you
- Confirm whether the protocol is approved or exempt, and that the exempt
  category still applies once payment and identifiable email linkage are added.
- Confirm the correct contact emails.
- Gift-card vendor and delivery time.
- How nonresident-for-tax participants are paid (check only, W-8BEN, 30%
  withholding under MTU policy), and whether to ask residency at sign-up.
- Server-log retention (IP addresses).
- Coder names and training.
