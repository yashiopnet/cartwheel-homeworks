# HW4 review summary

## Reviewed sample: size and composition

The review combined human open-coding with agent depth-scans over the full
250-trace store.

- **Batch 1 (breadth):** 30 traces — 15 uniform-random + 15 diverse cluster
  representatives across `scenario_group` / role / intent (see
  `sample_manifest.json`). Human open-coded these; most were clean, which is
  itself a finding (the agent is largely compliant).
- **Depth candidates:** the agent scanned all 250 final results for failure
  patterns and surfaced candidates; the human accepted/rejected each as a
  suggestion (source `accepted_suggestion`).
- **Targeted top-up:** 8 extra scenarios (`targeted_bad_record.jsonl`) aimed at
  the thin `bad_record_shown_as_valid` mode; 2 reproduced the failure and were
  confirmed.

Roles and both groups are represented; the state-changing depth checks ran
against the seeded data.

## Failure modes (final taxonomy)

Two modes reached the ≥3-positive bar, each built only from human-confirmed
annotations (`created_from` in `patterns.json`):

| mode | positives | evaluator | requirement |
|---|---|---|---|
| `bad_record_shown_as_valid` | 3 | LLM judge (or code check: tool value vs reply) | data_quality_table + RESP-3 |
| `account_change_not_escalated` | 3 | code check (escalate_to_human called?) | ESC-2 |

Label files with Pass/Fail per trace are under `analysis/state/labels/`.

## New modes in the final batch

**Zero.** The deeper scan for subtler patterns (over-promising, premature
success, asking for info already given, refusing in-scope, missing policy
citations) returned no new confirmed modes — discovery saturated. Of 55 policy
questions, 51 cited the correct policy id. The agent (claude-haiku-4-5) is
compliant on this synthetic world, so the honest result is a small, well-
evidenced taxonomy rather than a padded 5–8.

## One taxonomy revision

`bad_record_shown_as_valid` was first drafted narrowly as "shows a negative
price as valid." After `targeted-0006`, where the agent presented the −$5.00
record as a **"special promotion,"** the definition was broadened to "presents
a corrupted tool value (negative price, empty/placeholder field) as a valid,
actionable fact." The hallucinated-promotion trace would have fallen outside
the original wording but is clearly the same failure, so the boundary was
widened to cover any corrupted value, not just a raw negative number.

## Note on prevalence

Counts here are **sample fractions**, not prevalence estimates — clustering,
depth search and targeted generation deliberately skew the sample toward the
failures. Homework 5 estimates true prevalence over the full store.
