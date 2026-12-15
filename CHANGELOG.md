# Changelog

## 0.1.1

Quote validation steward fix. Leader quotes must now be nonempty
literal substrings of the corresponding fetched pages, at most 240
characters and never truncated. Validators independently fetch both
pages and reject leader quotes absent from their fetched text, in
addition to verdict agreement. Added tests proving invented quotes
are rejected and exact quotes accepted.

## v0.1.0

First release. Parametric claim checker contract with AI consensus
verdicts APPROVED, DENIED, and PARTIAL, payout percentage, exact quote
evidence from policy and incident pages, live demo, and three seeded
decisions covering all verdicts.
