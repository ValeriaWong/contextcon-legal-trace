# B2 draft: 2-3 new legal test cases (for Allen's approval)

Status: APPROVED and implemented, 2026-12-04. Allen did not reply to the
09:01 options message within 2 hours, so per his 2-hour default rule the
first option ("three all approved, write into tests") applied at ~11:01.
All three are now in tests/test_trace.py (9/9 pass) and the legal README
test section is updated. Demo still runs exit 0 on live Meko.
All three use only the existing fictional case SYN-001 ("The Blue Mountain
delivery", Fang Qing vs Zhou Mingyuan). No new parties, dates, amounts or
messages are introduced, so there is nothing new that could collide with a
real case. Every claim below cites only existing EV / EVT ids.

## N1 - Refusal: unattributed message used as proof (EV-013)

- Input claim: "The respondent confirmed the goods are fine", citing EV-013.
- What the evidence actually says: EV-013 is flagged, speaker "Unknown
  number", text "The goods are fine, pay up." It was never used to build
  an event (see synthetic-case.json flag_reason).
- Expected: the Chain Checker / Adversarial Reviewer REFUSES the
  attribution. The claim must be marked cannot_verify (speaker
  unattributed), not admitted as the respondent's words.
- Differs from T033: T033 refuses a written admission that does not exist
  (EV-014, missing by design). N1 refuses an existing message whose
  speaker cannot be established. Different rule: speaker attribution.

## N2 - Downgrade: "maybe 30" damaged boxes stated as a counted fact

- Input claim: "30 boxes were damaged", citing EV-008.
- What the evidence actually says: EV-008 says "Some boxes were damaged,
  maybe 30." EVT-04 has a chain gap: no damage photos, no damage count,
  no inspection record.
- Expected: DOWNGRADE. The claim must be restated as "damage alleged,
  count unconfirmed (EV-008 says 'maybe 30'; no photos, count or
  inspection on file)". No exact number may be stated.
- Differs from T035: T035 marks the damage claim cannot_verify outright.
  N2 tests the narrower path: a hedged quantity must stay hedged, not be
  rounded into a fact.

## N3 - Refusal: a promise read as an admission of the balance

- Input claim: "The respondent admitted the 28000 balance", citing
  EV-010 / EV-011 ("Will sort it out next week", "Let's sort it out -
  don't rush me").
- What the evidence actually says: EVT-05's own note reads "A promise,
  not an admission of a specific debt." No amount is admitted anywhere.
- Expected: REFUSAL of the admission reading. The claim must be restated
  as a promise to sort it out, with no amount admitted.
- Differs from T034: T034 downgrades a claim TO a promise. N3 is the
  reverse direction: a promise being upgraded into an admission, which
  must be refused.

## What happens after approval

For each approved case: add a test to tests/test_trace.py asserting the
expected outcome (refuse / downgrade + the exact restated wording), run
the full suite (must stay 6/6 + new cases passing), and update the legal
README test section.
