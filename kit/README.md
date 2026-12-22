# V10.1 supporting tables

- **figures.csv** supplies the counts behind all four figures. In Figure 2 lost means first run only and gained means second run only. In Figure 4 a companion is at least one filled target slot from that export and reader.
- **audit.csv** reconciles the 85 single-record rechecks. The claim arm is original ORCA, strict is Ontology Anything and lx is LangExtract. Ranges mean both through either reviewer.
- **calibration.csv** counts all 67 selected earlier displays by workflow, question type and transition. Letters are sorted within each pair. A combined label denotes one shared display.
- **inspection.csv** gives full inspection cross-tabs. Only groups longer than the three-item preview enter the denominator. Duplicate displays are counted for each configuration they represent. The votes are the individual reader’s labels. Logs are self-reported.
- **audit.json** holds the remaining aggregate sensitivity tables in appendix order. See the appendix for field descriptions, panel names and scoring definitions.

Run `python -B verify.py` here with Python 3.10+. See repeat_votes.csv for all paired positive grades, turnover.csv for the first two medium runs and lookup.csv for query results. The Python rules operate on the worked example. The JSON files and prompt text document extraction configurations.

These are derived tables from saved runs. The portable package does not include the original evaluation packets, raw model responses or source snapshots. No model was called to build this edition.

Use expanded_rules.evaluate for isolated results. historical_rules.py preserves the original mutable implementation for regression testing only. verify.py runs regression.py automatically.

## Reuse

See LICENSE.md, THIRD_PARTY.md and LICENSES in the repository root or the standalone distribution. MIT covers original Python code. CC BY 4.0 covers the original documentation, examples and data contributions listed in the guide. MIT covers orca-response-format.json and oa-schema.general.json. CC BY 4.0 covers orca-prompt.txt and example.json. Third-party excerpts are excluded. The generalized schema demonstrates the interface only. The original schema is absent and no scoring result was generated with the replacement. Study values come from [Bellafill labeling, page 14](https://www.accessdata.fda.gov/cdrh_docs/pdf2/P020012S009C.pdf#page=14).
