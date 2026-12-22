# Where the claims went

Reproducibility materials for *My AI extracted ten claims. My knowledge graph got zero.* Article edition 10.1.

Two runs answered 18 of 38 questions each. Only eleven answers persisted. Start with [the transition rows](kit/turnover.csv) to see which seven answers disappeared and which seven appeared. The two sets include cases affected by missing exports.

## Verify offline

From the repository root, use Python 3.10 or newer with assertions enabled. No additional packages, model credentials or network access are required.

```sh
python -B verify.py
```

The first six lines report recoveries in three runs followed by the intersection for each workflow. The script checks the frozen kit, exercises the evidence-list regression test and verifies the 35 presentation tables. A failed check stops execution.

## Read the evidence

- [Technical appendix](docs/appendix.md) covers scoring changes, inspection logs and sensitivity analyses.
- [Reproducibility supplement](docs/reproducibility.md) explains which observations and prompts survive.
- [Audit kit](kit/README.md) contains the grades, query implementation, configurations and aggregate checks. Run its own verifier from that directory if using only the standalone ZIP.
- [Table index](tables/README.md) links the 35 display tables. These are transcriptions of published tables. Rechecking them against the appendix tests consistency only.

## Scope

The materials allow analysis of derived observations. Source snapshots, private evaluation packets, complete provider outputs and credentials are excluded. No independent human clinical validation was performed. The query rules concern one worked passage. Model comparisons apply to the tested configurations.

The fixed evaluator isolates each snapshot. The historical evaluator is included to demonstrate the regression. Use kit/expanded_rules.py for new analysis.

## Extraction materials

The [ORCA prompt](kit/orca-prompt.txt) and [response format](kit/orca-response-format.json) are the original inputs. The [generalized Ontology Anything schema](kit/oa-schema.general.json) is illustrative. It cannot reproduce the original schema-constrained extraction. Offline scoring uses archived observations and does not run a model.

In the [synthetic example](kit/example.json), a team reports a review of twelve folders. The ORCA response records the speaker, scope and quotation. The illustrative graph links the claim and the observation to the same passage and identifies the document containing it. The graph is a hand-authored type and direction check, independent of the ORCA response format.

## Rights

The [file-by-file license guide](LICENSE.md) assigns MIT to original software and CC BY 4.0 to original documentation and data contributions. MIT covers both operational schemas. CC BY 4.0 covers the prompt text and synthetic example. The [rights inventory](THIRD_PARTY.md) explains exclusions and attribution.
