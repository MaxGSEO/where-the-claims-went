# Rights and provenance inventory

Scope is the local v1.0.0 reproducibility kit for article edition 10.1. Framework names identify experiments. No framework source tree, dependency distribution, executable, model weights, vendor template text or proposed upstream patch is bundled.

## External frameworks

| Material checked | What is present | Basis |
| --- | --- | --- |
| Google LangExtract 1.7.2 | The prompt description, three synthetic scenarios and example attributes in `kit/langextract.json` came from the experiment scripts. The local parser reads field names. | Installed release metadata and LICENSE identify Apache-2.0. [Release](https://pypi.org/project/langextract/1.7.2/) |
| AWS GraphRAG Toolkit lexical graph 3.21.0 | Two template fingerprints, field labels, output examples and local parsing logic. The template digests match the pinned strings. The upstream NOTICE credits Amazon.com, Inc. or its affiliates. | [Apache-2.0](https://github.com/awslabs/graphrag-toolkit/blob/194fabd35f54bee5c78e3a62c1298d6c4916b5ce/LICENSE) and [NOTICE](https://github.com/awslabs/graphrag-toolkit/blob/194fabd35f54bee5c78e3a62c1298d6c4916b5ce/NOTICE) |
| Ontology Anything | Custom input schema, observations and links. The public example uses a new domain-neutral vocabulary. | Apache-2.0 at the [benchmark revision](https://github.com/gogoymh/ontology-anything/blob/abd5a8a4afcd0ad53085abc88f11e487be537783/LICENSE) and [later patch base](https://github.com/gogoymh/ontology-anything/blob/7f6eedcb1da5a9fb4a8ee4c912292d7456b44f42/LICENSE) |
| OneKE, Semantica, Claimify and EDC | Results, identifiers and discussion of experimental adaptations only. | No upstream implementation or paper is distributed. No upstream license is asserted for those projects here. |

The upstream Apache licenses apply to the respective works. If adding code, templates or binaries, reassess [section 4](https://www.apache.org/licenses/LICENSE-2.0#redistribution) including applicable notices, attribution and changes before distribution.

## Project configurations

- The [ORCA instruction](kit/orca-prompt.txt) is supplied under CC BY 4.0. The [structured response format](kit/orca-response-format.json) is supplied under MIT. Both match the archived kit byte for byte.
- The [generalized schema](kit/oa-schema.general.json) is a new MIT-licensed teaching example in the Ontology Anything input format. It preserves the distinction between intended objectives, reported observations and evidence. The original domain vocabulary and contract are absent.
- The [archive example](kit/example.json) is synthetic and covered by CC BY 4.0. It shows two views of the same sentence. Neither view is a measured model output.

## Evidence and references

The test data use the study values on [page 14 of the FDA-hosted Bellafill labeling, P020012S009C](https://www.accessdata.fda.gov/cdrh_docs/pdf2/P020012S009C.pdf#page=14). The verifier and regression fixture use an adapted sentence with those values. The PDF and source corpus are absent. Hosting by a public agency does not establish ownership of third-party labeling.

The appendix identifies short output examples for analysis, including the consultation statement and two relationships in the record audit, parser wording and a timing phrase. These examples may contain source language. No separate grant is made for those excerpts. The paired grades are derived observations. Full provider responses and original ballots are absent. Literature links and paraphrases in the reference matrix do not convey rights in the cited works. No trademark license or endorsement is implied.
