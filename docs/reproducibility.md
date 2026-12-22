# Where the claims went · Reproducibility supplement

[Project overview](../README.md) · [Technical appendix](appendix.md) · [Audit kit instructions](../kit/README.md)

## Verification

Start with a question that an aggregate score hides. Which answers disappeared when the total stayed at eighteen? In `turnover.csv`, filter for `lost`. Two questions still had an export in both runs. Three hit an output limit and two shared a missing graph. The seven gains tell a different story. Five had two available exports and two regained coverage after a length failure. These are question counts. A single failed job can affect several rows.

Unzip the audit kit, open the folder containing `verify.py` and run the following with Python 3.10 or later. The script uses the standard library and reads local files only.

```sh
python -B verify.py
```

Each printed row gives three positive recovery totals followed by the size of their intersection. The script verifies file digests, reconstructs the distribution in Figure 3, checks the question transitions in Figure 2 against paired grades, recomputes lookup counts and runs a parser example. A digest checks consistency with the included manifest. It cannot establish the origin of an observation.

The [figure data](../kit/figures.csv) also include the locator counts and negative checks. For Figure 1 the denominator changes because some claims have no supporting passage. The underlying strings and offsets are outside this kit. For Figure 4 a companion means that the same method filled at least one target field in that export. There were 91 such checks out of 315. Even a partial answer qualifies.

## Extraction materials

In the three fresh rounds, 31 source blocks went through six configurations. For each of the 186 block and configuration pairs we compared the first serialized request digests across the three rounds. All matched within their own triplet. Later requests can depend on model output. Matching first requests leaves provider behavior, retry paths and downstream parsing free to vary.

- **LangExtract.** [Prompt description and examples](../kit/langextract.json) give the two example sets. Each example uses its entire text as the claim. The instruction requests a supporting passage separately. This is the input to the library’s prompt builder.
- **AWS GraphRAG Toolkit.** The [pinned templates](https://github.com/awslabs/graphrag-toolkit/blob/194fabd35f54bee5c78e3a62c1298d6c4916b5ce/lexical-graph/src/graphrag_toolkit/lexical_graph/indexing/prompts.py) correspond to [these SHA-256 digests](../kit/aws-template-digests.json) of the evaluated UTF-8 template strings. Format the proposition template with the block as `text` and empty `source_info`. Join unique nonempty proposition lines with newlines for the topic template’s `text`. Leave `preferred_topics` and `preferred_entity_classifications` empty.
- **Ontology Anything.** We supplied a study-specific schema to the [archived revision](https://github.com/gogoymh/ontology-anything/tree/abd5a8a4afcd0ad53085abc88f11e487be537783) using `grounded_v17`. The benchmark schema contained 13 entity types and 142 relation types. It is withheld. The [generalized example](../kit/oa-schema.general.json) defines 12 entity types and 19 relation types for other domains. Its use would constitute a new experiment. The reported counts come from the original runs. Strict verification ran in the extraction workflow. The provider did not enforce a strict schema for this path. The bridge allowed up to three sends per job. The two repeat configurations varied reasoning effort.
- **ORCA.** The [claim instruction](../kit/orca-prompt.txt) and [response format](../kit/orca-response-format.json) preserve the requested fields. We reconstructed all 31 first requests for the first fresh round with the archived block text and matched the frozen digests. That check covers the later comparison. Earlier serialization tests concerned a separate set of admitted records.

See the [execution notes](appendix.md#execution-notes-and-evidence-limits) for version and failure details and the [methods](appendix.md#methods-and-disclosures) for historical cost estimates.

## What the readers could see

This is a reconstruction from packet structure, recorded votes and instructions that survive. We cannot certify the exact wording of every grading prompt or its identity across panels. Two separate AI sessions read anonymized displays. Output shape could reveal the workflow. Both readers shared a model family with the extractor. No human panel independently adjudicated these grades.

Readers could compare the question and source with ranked records and inspect more evidence. The initial panel previewed up to four records. C, G and I previewed three. In D and E, two sessions each handled 177 items across the main packet and a separate set of 25 assemblies with all supplied witnesses. In I each reader saw five successive batches, with identical displays within a question graded once. We cannot establish fresh context for each item. [Inspection counts](../kit/inspection.csv) rely on the readers’ own logs.

For a positive question, look for an answer preserving the requested subject, relation and material qualifiers. S means one record suffices. E allows a join through an explicit connection, such as the same identified study arm and visit. C requires surrounding context to supply a link. P leaves part unanswered, D changes the meaning and O omits the answer. For controls, E preserves the relevant restriction explicitly, Q stays silent and V makes the prohibited inference. P can record partial preservation of ambiguity.

In [the repeat votes](../kit/repeat_votes.csv), each pair records two positive grades without identifying the readers. Both must give S or E for credit. Missing exports count as misses in the planned denominator of 38. For the restricted comparison, use [the transition file](../kit/turnover.csv) to exclude rows with `length` or `no graph` in either run. This leaves 23 questions. It changes which questions enter the comparison.

## Query replay

The [initial rules](../kit/initial_rules.py) define the index, questions and text patterns. The [expanded rules](../kit/expanded_rules.py) add patterns and an evaluator. The rules are specific to the worked passage. The example in [verify.py](../kit/verify.py) starts with an empty index and exercises a two-visit sentence. A successful match shows precisely what that pattern accepts.

[Lookup results](../kit/lookup.csv) contain nine direct field evaluations for AWS and LangExtract and eighteen evaluations apiece for the original and expanded parsers. The two targets have four and two fields. Count a complete answer only when all its fields match. The seven negative checks reuse the same passage.

**Trace correction.** The original evaluator retained references to mutable evidence lists. In the third one-example LangExtract export, later parsing added pointers to the nine- and twelve-month entries in the earlier direct view. Those entries already held the correct values. We replayed all eighteen exports and serialized each view immediately before adding the next set of matches. The values, scores and negative results were unchanged. The distributed expanded_rules.py now returns a defensive copy. Its original implementation is preserved as historical_rules.py for comparison. The regression test repeats the lookup after adding another pointer and checks that only the historical view changes. If using the low-level initial_rules.Index directly, copy each answer before further writes.

## Limits of the archive

The kit includes derived votes and counts, the original ORCA instruction and response format, a substitute teaching schema and executable lookup logic. Exact replay of the original schema-guided extraction is unavailable. It omits source snapshots, complete provider responses and private review packets. The paired grades support recalculation of three-round positive recovery and the medium-effort transitions. The lookup rows support the field and companion counts. The locator, inspection, calibration and earlier audit tables support aggregate checks only. The kit lacks the individual records needed to rescore the earlier comparisons, the 96-record audit or the 20-page study. Independent regrading, reconstruction of every evidence pointer and fresh model runs require additional material. The offline checks measure consistency with the saved evidence. They cannot determine whether a medical assertion is true.
