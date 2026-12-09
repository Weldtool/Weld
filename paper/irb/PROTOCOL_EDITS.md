# Cayuse "Detailed Description" edits (DRAFT)

Field-by-field changes to the existing protocol text. "No change" means the
current text is still accurate. [BRACKETS] need your input.

## Objectives, Background
No change.

## Expected Numbers (replace)
> Minimum 24 completers (8 per condition); target 45 (15 per condition). Sessions
> are self-serve, so recruitment is not capped at the target; we request approval
> for up to [N, e.g. 100] participants in total, drawn from MTU students and
> professional developers. No prior study estimates the effect of interest, so
> we report sensitivity rather than a power analysis for an assumed effect: with
> 24 completers the study can detect only a large effect (about a 45% reduction
> in task time), and with 45 about 34%.

(The existing "10-25 students + 10-25 professionals" gives 20-50, which is
consistent with the 24 minimum but does not allow for uncapped recruitment.)

## Ages and Other Inclusion/Exclusion Criteria (replace)
> Adults aged 18 or older with at least one year of programming experience and
> basic familiarity with issue trackers or task boards, team chat, and GitHub,
> all self-reported at screening. Participants must read English. People under
> 18 and those who do not meet these criteria are excluded.

## Vulnerable populations
Included: none. Excluded: **Yes** (minors, by the age criterion).

## Recruitment Process (replace)
> Participants are recruited through (a) MTU course mailing lists and
> departmental channels, (b) professional-developer contacts in the researchers'
> networks, and (c) online developer communities. Recruitment uses a standard
> invitation (attached) giving the study's purpose, eligibility, time, payment
> and a link to a sign-up form. Interested people email the student investigator to request a single-use access
> code, then open the study link. Consent is obtained in the application first;
> eligibility screening, email and institution follow inside the application,
> and ineligible people have nothing stored.
>
> Measures against coercion and undue influence: recruitment is by general
> announcement and opt-in link only; participation is voluntary and unrelated
> to any course, grade, or standing; no course credit or other reward or
> penalty is attached; instructors forwarding the message are asked not to
> offer credit or ask who took part [DECIDE: confirm no instructor-of-record
> is recruiting their own students]. The payment is small and flat, and is
> not conditional on performance. No list of potential participants is kept
> other than the sign-up responses of people who request a code.

Note: the only data collected before consent is the email address of a person who writes to request an access code.

## Recruitment Documents
Upload `forms/WELD_PARTICIPANT_FLOW_v1.3` (it contains the recruitment email,
post, flyer, landing and screening copy) and delete the old
`WELD_PARTICIPANT_FLOW.pdf`. `RECRUITMENT.md` also holds the instructor note.

## Compensation
Select **Yes**. Compensation policy: MTU "Procedures For Human Subject Research
Compensation" (effective 05/21/2026).
> Participants who complete the whole session receive a US$5 gift card by
> email. Payment is flat and conditional on completion only. A payment log
> (study title, IRB number, dates, amounts, names, and M-numbers for
> MTU-affiliated people) is kept separately from study data and reported to
> Financial Services and Operations as required for payments of $100 or less.

## Detailed Study Design and Procedures (replace the Sequence and Participant groups)
> A single, self-administered online session of about one hour, completed where
> and when the participant chooses, in a web-based developer workspace
> ("Weld") provided by the research team. All "teammates" are fictional,
> pre-written content; no live interaction with other people occurs.
>
> Sequence: (1) sign-up and eligibility screening, with a single-use access code
> issued by email; (2) online consent; (3) brief demographics (bucketed
> categories); (4) orientation; (5) six manual baseline tasks without the AI
> assistant (about 4-5 minutes each); (6) a short NASA-TLX workload
> questionnaire; (7) random assignment to one of three conditions and six
> AI-assisted tasks with an effort rating (1-7) after each; (8) exit survey
> (NASA-TLX, trust items, System Usability Scale, four open-ended items);
> (9) completion screen; gift card sent by email.
>
> Conditions differ only in what the assistant can see and do: C1 chat only
> (advice only, no tools); C2 chat and task board; C3 chat, board, and
> GitHub issue and pull-request information. Participants are told that there
> are three conditions and not which one they have; every participant is also
> their own manual baseline (the six baseline tasks).
>
> Data gathered: in-application logs (task timings, actions on the board and
> chat, navigation, whether the study tab was visible and time away, and the
> assistant's inputs, outputs, tool actions and latency); survey responses;
> open-ended text; the final state of the practice workspace. No keystrokes,
> mouse movement, screen or camera recordings, or other-tab data. Participants
> never connect real accounts or repositories.
>
> Analysis: active task time is modelled on a log scale with a mixed-effects
> model (condition, task type, and the participant's own baseline time as
> covariate). Correctness is scored against a rubric by two coders blind to
> condition, with a third blind coder resolving disagreements. Surveys are
> scored conventionally; open-ended answers are analysed thematically; reliance
> behaviour is summarised descriptively.

Fixes to the old text: duration was "40-50 minutes" (consent and paper say about
an hour); "the two manual tasks" should be six; the post-baseline NASA-TLX was
not listed.

## Study Instruments
Replace the uploads so they include: the post-baseline NASA-TLX, the screening
questions, the exit survey (with the trust items, SUS and open-ended items) and
the current task scripts. Delete the older versions.

## Literacy and Translation
No change.

## Misleading Participants, or Withholding Information
Select **Yes**, with this explanation:
> Participants are told there are three conditions and that they will not be
> told which one they have during the session; the hypothesis is not stated.
> Details are given after data collection on request.

## FDA, Genetic Testing, Clinical Trial
No change (all No).

## Security (replace)
> Participants are identified by a pseudonymous code (e.g. P0012); the analysis
> dataset contains logs and survey responses keyed only by this code. Email and
> institution are stored separately, linked only by code, restricted to the
> research team, and never exported. A payment log (names, M-numbers where
> applicable, dates, amounts) is kept separately for MTU Financial Services and
> Operations as required. Email addresses are deleted [N months] after payment
> and any follow-up window; payment records are kept as MTU policy requires.
>
> Data are stored on a database accessible only to the research team and moved
> over encrypted channels. Messages to the AI assistant and the fictional
> project content it is given are sent to a third-party model provider (OpenAI)
> under API terms that exclude training use. Up to three trained coders, blind
> to condition and identity, see de-identified transcripts and workspace state.
> [Web host server logs may retain IP addresses for up to N days; they are not
> used in analysis.] Open-ended responses are screened for identifying content
> before any sharing.

## Sharing with Subjects
No change.

## Use in Future Research (replace the first paragraph)
> De-identified participant-level data (interaction-log summaries, survey
> responses, assistant conversations, and final workspace state), together with
> task materials and analysis code, may be retained indefinitely and deposited
> in a public repository (e.g. OSF or Zenodo). Shared data contain no
> identifiers; free text is screened first. Identifiable contact information is
> never shared.

## Benefits
No change (compensation is not listed here).

## Risks
- Physical, emotional: "No more than ordinary computer use; possible mild fatigue
  or frustration" (matches the consent).
- Privacy and confidentiality (replace the sentence about email):
> Email and institution are stored separately and are used to send the access
> code and gift card and to link a session to its participant. Assistant
> messages are processed by a third-party provider (see Security); participants
> are asked not to include personal information in them. See above for storage
> and access.

## Formal Monitoring
No change (No).

## Informed Consent Process
Add to the end of the Consent Process text:
> Eligibility is confirmed at sign-up and again in the consent statement. The
> consent states the US$5 payment, that it is paid only on completing the
> session, and the Financial Services and Operations reporting. The signature
> waiver justification is unchanged (minimal risk, no procedure for which
> written consent is normally required).

Upload `CONSENT_v1.3` as PDF or Word and delete `WELD_CONSENT_FORM.pdf`.
