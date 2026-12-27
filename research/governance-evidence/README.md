# GOV-02 — Governance evidence taxonomy and portable report schema

Documentation-only, offline, fictional. Issue: Solizardking/Crust #824 (0.25 SOL, deadline 2027-01-06).
Research context named by the issue: the isolated Percolator x Crust PR #41 advisory model.
No real wallet or authority was inspected. No transaction, key, deployment, signing,
authority change, or live protocol inspection was performed.

## 1. Taxonomy

Every governance statement in a report must carry exactly one class. The class is a
statement about the evidence behind the sentence, not about how confident the author feels.

| Class | One-line test | Required evidence | Does NOT establish |
|---|---|---|---|
| `VERIFIED_CLAIM` | A named checker reproduced it from a pinned source with a recorded command and result. | Pinned source (repo + commit + file), command, expected, actual, checker, date. | Anything outside the pinned source or the exact command run. |
| `SCOPED_PROOF` | A proof/checker accepted it inside an explicitly stated model, input domain, and assumption set. | Model + assumptions + domain + checker output hash. | Behaviour of any deployed program, real account, or input outside the domain. |
| `DOCUMENTED` | Public official documentation states it, cited by URL and access date. | URL, access date, short paraphrase (no long quotation). | That any live account is configured that way, or that the fictional model matches it. |
| `UNVERIFIED_ASSERTION` | Someone asserts it, but no pinned reproduction or proof is attached. | Attribution of who asserts it. | Truth. It must never be upgraded by repetition. |
| `FICTIONAL_FIXTURE` | It is true by construction inside an invented example. | Fixture definition in the report itself. | Anything about a real system, person, or account. |
| `UNKNOWN` | The available evidence does not settle it. | What was checked and what is missing. | Either the claim or its negation. |

Upgrade rule: a statement may move to a stronger class only when the required evidence
for that class is added to the report. Downgrade rule: if a pin, hash, or command cannot
be re-checked, the statement drops to `UNVERIFIED_ASSERTION` or `UNKNOWN` immediately.

## 2. Advisory model vs human-managed multisig boundary

| Step | Advisory model (fictional) | Human-managed external multisig (documented) |
|---|---|---|
| Recommendation | Model emits a recommendation with its evidence class. | A human member decides whether to create a proposal. |
| Approval | No approval exists inside the model. | Members approve/reject; execution needs the configured threshold of approvals. |
| Execution | Nothing executes. | A separate execute step runs only after threshold (and any time lock) is satisfied. |
| Authority | The model holds no authority. | Authority sits with the multisig configuration, not with the model or this report. |

Public official Squads documentation describes signer permissions
(initiate / vote / execute), threshold rules (greater than zero, not exceeding the
number of voting signers), and time locks between approval and execution:
https://developers.squads.so/squads-api/api-reference/v1/policies (accessed 2026-12-27).
That is `DOCUMENTED` evidence about documented behaviour only. It does not verify any
live Squads account, member set, threshold, or authority, and none was inspected.

## 3. Portable report schema

`report.schema.json` (JSON Schema 2020-12) defines one report: metadata, pinned sources,
and entries. Each entry requires: `claim_id`, `statement`, `class`, `evidence`,
`does_not_establish`, and `status` (`passed` / `failed` / `not_run`).
`example-report.json` is a wholly fictional worked example.
`validate_report.py` is a stdlib-only validator (no network):

    python3 validate_report.py example-report.json
    python3 validate_report.py --self-test

The self-test runs three negative controls that must be rejected:
(1) an `UNVERIFIED_ASSERTION` with `status: passed` and no evidence,
(2) a `SCOPED_PROOF` missing its assumption set,
(3) an entry with an empty `does_not_establish` field.

## 4. Limitations

- The exact pinned commit of the PR #41 research context is recorded as `UNKNOWN`
  in the example rather than guessed; pin it before any claim about that model is
  upgraded above `UNVERIFIED_ASSERTION`.
- Documentation citations describe documented behaviour at access date; docs change.
- This taxonomy classifies evidence; it does not audit, certify, or approve anything.

## 5. License and disclosure

Original documentation and code in this directory, offered under Apache-2.0.
AI assistance disclosed: drafted with AI assistance and human review; every command
output claimed here was reproduced locally. DCO sign-off is on the commit.
