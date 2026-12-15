# Architecture

One Intelligent Contract, `parametric_claim_checker.py`, on GenLayer
Studio chain 61999. No backend server, no admin key, no funds held.

Flow:

1. `assess_claim(policy_name, claim_summary, policy_url, incident_url)`
   validates inputs, HTTPS only, distinct pages.
2. Validators fetch the policy page and the incident evidence page with
   `gl.nondet.web.get`.
3. An LLM inside the contract applies coverage triggers, thresholds,
   shared cost rules, and exclusions to the incident facts with
   `gl.nondet.exec_prompt`.
4. `gl.vm.run_nondet` settles consensus. Validators must agree on the
   verdict and on payout percent within 20 points.
5. The decision, payout percent, reasoning, and one exact quote from
   each page are stored on chain and rendered by the static demo through
   a live `get_all_decisions` read.

Guardrails: both pages and the claim text are treated as untrusted data,
instructions inside them are ignored, quotes must be exact, verdict and
percent combinations are validated in contract code, page reads are
capped, and the contract never moves money.

## Quote validation guardrail

The leader validates each quote after stripping whitespace: nonempty,
at most 240 characters, never truncated, and present as a literal
substring of the exact page text it fetched. Validators do not trust
the leader quotes. Each validator independently fetches the
policy and incident pages and checks policy_quote and incident_quote against its own fetched text before
applying the existing verdict agreement check. A quote absent from
the corresponding fetched page makes the validator return false, so
unsupported quotes cannot reach storage as exact evidence.
