# Submission draft, not yet submitted

Built by gracetyn.

Title: Parametric Claim Checker, AI claim adjudication on GenLayer

Category: Projects (working app plus intelligent contract), remaining
slot. Intelligent Contracts also fits if parent prefers.

Description: Parametric Claim Checker is the resubmission upgrade of
Claim Receipt Registry, which stewards rejected as a simple CRUD
registry without AI integration. This version is a working claim
adjudicator. Validators fetch the policy page and the incident
evidence page, an LLM inside the contract applies coverage triggers,
thresholds, shared cost rules, and exclusions to the incident facts,
and consensus settles APPROVED, DENIED, or PARTIAL with a payout
percentage. Reasoning and exact quotes from both pages are stored on
chain. Three seeded live decisions cover approval at 100 percent,
denial under an exclusion at 0 percent, and partial shared cost
coverage at 50 percent. The live demo renders every decision and
prepares new claim payloads. Built by gracetyn.

Evidence:
- Repo: https://github.com/commandku/parametric-claim-checker-genlayer
- Demo: https://commandku.github.io/parametric-claim-checker-genlayer/
- Contract: 0xc54B24074D23Af0929dCC43d812e5378607c5Adb on GenLayer Studio chain 61999
- Explorer: https://explorer-studio.genlayer.com/address/0xc54B24074D23Af0929dCC43d812e5378607c5Adb

Points rationale: direct response to steward feedback, working product
instead of a registry, visible nondeterministic AI judgement inside the
contract with explainable on chain output and seeded decisions for all
three verdicts. Comparable accepted work scored 120 and 200 points.

Quote validation update: steward review correctly identified that a
nonempty invented quote could previously be stored. The contract now
requires policy_quote and incident_quote to be nonempty literal substrings of the
corresponding fetched policy and incident pages, at most 240 characters with no
truncation. Validators independently fetch both pages and reject any
leader quote absent from their fetched text, in addition to verdict
agreement. Tests in tests/test_quote_validation.py prove invented
quotes are rejected in leader and validator checks and exact quotes
are accepted. Built by gracetyn.

Quote validation redeploy: contract 0xc54B24074D23Af0929dCC43d812e5378607c5Adb,
deploy tx 0x450d2b072c62332f0750fbfaaf63b95117dd2e404e36dc0e279dbc63a8a23598.
Three seeded decisions verified by live read: SkyDelay APPROVED 100,
GadgetGuard DENIED 0, EventRain PARTIAL 50, with quotes present as
literal substrings of their policy and incident pages.
