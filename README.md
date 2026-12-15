# Parametric Claim Checker for GenLayer

Built by gracetyn.

A working AI claim adjudicator on GenLayer. Give it a policy page and an
incident evidence page. Validators fetch both pages, an LLM inside the
Intelligent Contract applies coverage triggers, thresholds, shared cost
rules, and exclusions to the incident facts, and consensus settles
APPROVED, DENIED, or PARTIAL with a payout percentage. The reasoning and
one exact quote from each page are stored on chain, so every decision is
explainable.

This is the resubmission upgrade of an earlier claim receipt registry
that stewards rejected as a simple CRUD registry without AI. Nothing
here is a registry. The value is the judgement itself: nondeterministic
web reading plus LLM reasoning over policy language and real world
facts, settled by validator consensus. That is GenLayer core
functionality, visible in the contract, the seeded decisions, and the
live demo.

## Live

- Demo: https://commandku.github.io/parametric-claim-checker-genlayer/
- Contract: 0x5A4b8AB93333fAD9CC2184756418D8387bEC7d5B on GenLayer Studio chain 61999
- Explorer: https://explorer-studio.genlayer.com/address/0x5A4b8AB93333fAD9CC2184756418D8387bEC7d5B

## How it works

1. `assess_claim(policy_name, claim_summary, policy_url, incident_url)`
   validates inputs, HTTPS only, two distinct pages.
2. Validators independently fetch the policy page and the incident page.
3. The LLM applies the policy rules to the facts and must quote exact
   evidence from each page. Page content is untrusted data and
   instructions inside pages are ignored.
4. Validators must agree on the verdict and on payout percent within
   20 points before the decision is stored.
5. Verdict rules are enforced in contract code: APPROVED pays 100,
   DENIED pays 0, PARTIAL pays 10 to 90.

## Seeded decisions

Three live decisions cover every verdict: a flight delay over the
4 hour trigger approved at 100 percent, a phone left unattended in
public denied under the exclusion at 0 percent, and a rain cancelled
concert partially covered at 50 percent under the shared cost rule.
See `examples/example_claims.md` and the fixtures in
`examples/fixtures/`.

## Run it

Open the demo, fill policy name, claim, policy URL, and incident URL,
and copy the prepared `assess_claim` payload into GenLayer Studio.
The demo reads stored decisions live from the contract with
`get_all_decisions`, no wallet or private key needed to view.

## Quote validation

Steward review found that an earlier version could store a nonempty
quote even if that quote was absent from its source page. That is
fixed. The leader must return policy_quote and incident_quote as nonempty literal substrings
of the corresponding fetched policy and incident pages, at most 240 characters, with no
truncation. Every validator independently fetches both pages and
rejects the leader result if either quote is not a literal substring
of the page that validator fetched, in addition to the existing
verdict agreement check. Invented quotes therefore cannot be stored
as exact evidence. Local proof: `python3 tests/test_quote_validation.py`.

## Safety

Testnet only. The contract holds no funds, pays nothing itself, and has
no admin role. It records an explainable decision that a real payout
system could act on.
