# Where the claims went · Technical appendix

[Project overview](../README.md)

## How to use this appendix

[Reproducibility supplement](reproducibility.md) · [Supporting files](../kit/README.md)

The article follows one PDF passage. This appendix separates tests that used the same passage for different purposes. Use the first table in [Three fresh rounds](#three-fresh-rounds-on-unchanged-inputs) for the repeated comparison. The [chronological record](#how-to-read-the-original-experiments) preserves earlier scores, including ones we later questioned.

| Reader’s question | Where to look |
| --- | --- |
| Why do the original scores change? | [Reconciliation](#where-the-first-scores-changed) · [First comparison](#what-we-compared-in-the-first-round) |
| Did the quotation point to the right text? | [Character differences](#what-the-locator-missed) · [Original LangExtract test](#langextract-and-the-620-extra-records) |
| Did an empty result make the negatives look better? | [Query controls](#which-negative-checks-had-a-positive-result) · [Silent exports](#when-missing-exports-count) |
| Did readers look past the first three records? | [Logged access and disagreements](#what-the-readers-opened) |
| How often did the generated records contain errors? | [Sampling sensitivity](#how-the-sampling-unit-changes-the-picture) · [Examples](#what-if-we-start-with-the-output-instead-of-the-question) |
| Did ORCA need a bigger passage? | [Fresh-source witnesses](#which-records-needed-another-block) · [Repair and fallback](#how-we-arrived-at-claim-first-extraction-in-orca) |
| What could I reproduce? | [Execution notes](#execution-notes-and-evidence-limits) · [Reference checks](#what-the-reference-check-covered) · [Original methods](#methods-and-disclosures) |

**Reading the units.** A block is an input passage. A job processes one block with one configuration in one run. A job may need several model calls. A display presents one question with the records available from its source blocks. Identical displays were combined within each question in the later panels. The 38 positive questions, 14 negative controls and two ambiguity probes reuse passages. Counts across runs are repeated observations on these same questions.

**Reading the votes.** For positives, S means complete in one record, E requires an explicit join, C needs context, P is partial, D is distorted and O is omitted. For controls, E means an explicit protection or scope restriction, Q silence and V a prohibited inference. P can mean partial preservation of ambiguity. Two letters show both votes without indicating reader order. OA means Ontology Anything and LX means LangExtract.

**Reading the timeline.** The original comparison mixed archived and fresh outputs. A and B reopened joins and tested records and queries. C generated fresh exports. D and E checked earlier decisions. F changed settings. G rescored saved displays. H checked reference claims. I ran three new rounds. The supplementary analyses below reuse those outputs without new extraction or voting.

## Where the first scores changed

Two different questions drove the rechecks. Could an apparent join be made using explicit identities? Could a credited single identify its own subject? The first recheck considered all 31 cases where either original reader used a join. One OA case became a single. The next recheck considered the resulting 85 single credits. The first four numeric columns below describe the state after the join audit. The last three replace only the 85 decisions. All final counts use 38 planned positives. Ranges go from both readers to either reader.

| Workflow | Available | Single | Join only | Context only | Final single | With joins | With context |
| --- | --- | --- | --- | --- | --- | --- | --- |
| LangExtract | 38 | 24 | 5 | 4 | 17–21 | 23–26 | 33 |
| AWS | 38 | 23 | 12 | 1 | 21–23 | 34–35 | 35–36 |
| ORCA | 34 | 23 | 6 | 0 | 22–23 | 28–29 | 29 |
| OA strict | 33 | 15 | 1 | 1 | 12–14 | 14–16 | 17 |

Here are the replacement vote pairs for the 85 singles. Each row sums to the earlier single count.

| Workflow | SS | ES | CS | DS | EE | CC |
| --- | --- | --- | --- | --- | --- | --- |
| LangExtract | 17 | 1 | 3 | 0 | 0 | 3 |
| AWS | 21 | 1 | 0 | 1 | 0 | 0 |
| ORCA | 22 | 0 | 1 | 0 | 0 | 0 |
| OA strict | 12 | 0 | 2 | 0 | 1 | 0 |

The AWS drop from 36 to 35 at the lower contextual bound comes from question P10. One reviewer saw a distortion and the other a complete record. An ES split still counts when explicit joins are allowed. CS counts only at the contextual level for the lower bound. These scores combine panels. Nobody searched the original misses again. A reader with the source in view can also recognize an identity that a database cannot join.

## What the locator missed

The native character interval was left unchanged. For each returned text we compared its characters with the original slice. We assigned the first applicable category, preserving case. The counts below exclude exact matches and missing intervals.

| Returned text | Whitespace | Punctuation and spacing | One contains the other | Other | Total |
| --- | --- | --- | --- | --- | --- |
| Claim | 31 | 52 | 28 | 298 | 409 |
| Supporting passage | 18 | 2 | 3 | 6 | 29 |

Whitespace collapses runs of whitespace and strips outside whitespace. The second test removes Unicode punctuation and whitespace entirely. The third looks for literal containment after whitespace normalization. Remaining differences include possible paraphrases, different boundaries and unrelated matches. These tests cannot classify meaning. Among mismatches, one claim and two supporting passages occurred verbatim elsewhere in their blocks. We have no basis for moving the intervals automatically. The 74 claims without a reported interval remain separate.

The example showed one claim with attributes and no supporting-passage field. The separate prompt instruction asked for the passage verbatim. The 620 passages arose under that configuration. Only claims were eligible for the restarted review. Six hundred and twenty is a count of supporting records, not an estimate of duplicate facts across other LangExtract projects.

## Which negative checks had a positive result

Each export and lookup method yielded six requested slots and seven negative tests. Those seven were two later unblinded control rates, two later blinded Bellafill rates, an 18-month rate, a reversed six-month comparison and its p-value. All negative checks returned neither a candidate nor a value. We classified each lookup by whether it filled at least one requested slot before counting its seven checks.

| Experiment | Reader | Exports | Filled slots | Checks with ≥1 filled slot | Checks with none |
| --- | --- | --- | --- | --- | --- |
| Original | direct | 4 | 11 | 14 | 14 |
| Original | assisted | 4 | 18 | 21 | 7 |
| Expanded | direct | 8 | 0 | 0 | 56 |
| Expanded | existing | 8 | 2 | 7 | 49 |
| Expanded | bounded | 8 | 42 | 49 | 7 |
| Three rounds | direct | 9 | 3 | 7 | 56 |
| Three rounds | existing | 18 | 13 | 35 | 91 |
| Three rounds | bounded | 18 | 21 | 49 | 77 |

Direct uses known fields. Assisted and existing use the first prose rules. Bounded adds the patterns developed after inspecting the expanded sample. Expanded includes the repaired archive and seven fresh views, including both readings of the same LangExtract run. In the final three rounds the rules were frozen. Direct covered only AWS and both LangExtract configurations. There was no frozen field adapter for the repeated OA or ORCA representations. Earlier tests included empty field indexes, so direct-mode coverage differs. The nine unassessed combinations contribute no observations. The 45 eligible combinations comprise 9 direct, 18 existing and 18 bounded. Thus 91 of 315 checks had a positive companion, compared with 35 of 56 originally and 56 of 168 in the expanded exercise. The companion can be any of six fields. It need not be the converse of a given negative. Every check here reuses one passage.

## When missing exports count

For each pair of runs we compare distinct strings within the same block. We add the intersection sizes, then divide by the sum of the union sizes. The first estimate requires two returned exports. An empty completed export can therefore contribute zero shared strings against a nonempty one. The sensitivity column treats failure as an empty set. Two empty sets contribute zero to both sums. Neither convention establishes what a failed extraction would have produced.

| Configuration | Pairs used / planned | Shared / union | Available | With failures / union | Failure as empty |
| --- | --- | --- | --- | --- | --- |
| OA off | 93/93 | 318/2348 | 13.5% | 318/2348 | 13.5% |
| OA medium | 61/93 | 269/1902 | 14.1% | 269/2397 | 11.2% |
| LX one | 93/93 | 391/3861 | 10.1% | 391/3861 | 10.1% |
| LX three | 93/93 | 635/3417 | 18.6% | 635/3417 | 18.6% |
| AWS | 93/93 | 119/6131 | 1.9% | 119/6131 | 1.9% |
| ORCA | 93/93 | 94/2596 | 3.6% | 94/2596 | 3.6% |
| OA medium 16k | 22/24 | 121/1134 | 10.7% | 121/1169 | 10.4% |
| OA off 16k | 24/24 | 58/532 | 10.9% | 58/532 | 10.9% |

These are literal strings in the saved result arrays. AWS preserves each statement with attached facts and details. LX uses the rendered claim and its populated attributes. ORCA uses assertions with populated claim fields. OA includes active claim content and eligible relations between accepted endpoints. We removed duplicate strings within each block and run and applied no fuzzy matching or ID alignment. Comparing the percentages as if the record formats were identical would confound granularity with stability.

For OA, distinguish completed empty displays from nonempty displays that both readers judged silent on a negative question. Counts are per available question and run. A question can draw on multiple blocks.

| Panel | Setting | Available negatives | Silent with records | Silent and empty |
| --- | --- | --- | --- | --- |
| F | OA medium | 11 | 3 | 0 |
| F | OA off | 14 | 7 | 4 |
| I | OA medium | 36 | 11 | 0 |
| I | OA medium 16k | 9 | 0 | 0 |
| I | OA off | 42 | 11 | 12 |
| I | OA off 16k | 9 | 2 | 4 |

In the three rounds 23 positive questions had available exports in all six main OA attempts. The comparison below moves from reasoning off to medium. The last column counts gains where all required blocks returned zero eligible records with reasoning off.

| Run | Gained | Lost | Gains from empty displays |
| --- | --- | --- | --- |
| 1 | 6 | 0 | 2 |
| 2 | 12 | 1 | 7 |
| 3 | 6 | 2 | 0 |

This restriction removes failed jobs while leaving completed empty exports in scope. The all-planned comparison in the article is the relevant measure if the application must answer every question. The 16k diagnostic reused the eight blocks where medium failed in F. It does not estimate a population treatment effect.

## What the readers opened

G used one panel to revisit six saved configurations. I used a new panel for the three rounds and selected diagnostic. The preview showed three records. For each configuration we counted group sizes over available questions and logged requests for further inspection among groups with more than three records. A single display representing multiple configurations contributes once to each of them. In both panels, every display shared across configurations was empty. Collapsing those duplicates therefore leaves the inspection denominators unchanged. For G, OA and LX first are the earlier controls. OA off and LX one are the later controls.

| Panel | Workflow | Median size | Displays | Reader 1 | Reader 2 |
| --- | --- | --- | --- | --- | --- |
| G | LX first | 22.0 | 54 | 20/54 | 15/54 |
| G | LX one | 22.0 | 53 | 20/53 | 15/53 |
| G | LX three | 23.0 | 54 | 20/53 | 15/53 |
| G | OA | 16.0 | 54 | 31/40 | 28/40 |
| G | OA medium | 18.0 | 39 | 24/39 | 22/39 |
| G | OA off | 12.5 | 54 | 32/37 | 28/37 |
| I | AWS | 32.0 | 162 | 62/162 | 51/162 |
| I | LX one | 22.0 | 162 | 64/161 | 43/161 |
| I | LX three | 22.0 | 162 | 59/162 | 47/162 |
| I | OA medium | 17.0 | 129 | 74/128 | 70/128 |
| I | OA medium 16k | 26.0 | 42 | 24/42 | 23/42 |
| I | OA off | 14.0 | 162 | 83/117 | 80/117 |
| I | OA off 16k | 11.0 | 45 | 19/27 | 14/27 |
| I | ORCA | 14.0 | 162 | 42/162 | 38/162 |

The next table pools the same configuration appearances by each reader’s own verdict. Numerators give logged inspection beyond the preview. Denominators count eligible appearances receiving that verdict. The readers can have different denominators. The [full cross-tabulation](../kit/inspection.csv) separates workflow, question kind, vote and reader.

| Panel | Question and verdict | Reader 1 | Reader 2 |
| --- | --- | --- | --- |
| G | ambiguous E | 7/7 | 5/9 |
| G | ambiguous P | 3/3 | 1/1 |
| G | ambiguous Q | 1/1 | 1/1 |
| G | ambiguous V | 1/1 | 1/1 |
| G | negative E | 21/55 | 9/56 |
| G | negative Q | 13/14 | 12/13 |
| G | negative V | 3/3 | 3/3 |
| G | positive C | 37/37 | 33/33 |
| G | positive D | 3/3 | 3/3 |
| G | positive E | 10/25 | 11/20 |
| G | positive O | 15/15 | 15/17 |
| G | positive P | 26/26 | 21/21 |
| G | positive S | 7/86 | 8/98 |
| I | ambiguous E | 26/26 | 19/27 |
| I | ambiguous P | 7/7 | 6/6 |
| I | ambiguous V | 1/1 | 1/1 |
| I | negative E | 68/218 | 106/213 |
| I | negative Q | 24/24 | 28/29 |
| I | negative V | 5/5 | 5/5 |
| I | positive C | 42/42 | 41/41 |
| I | positive D | 5/5 | 2/3 |
| I | positive E | 120/144 | 55/148 |
| I | positive O | 1/1 | 0/1 |
| I | positive P | 92/92 | 89/90 |
| I | positive S | 36/396 | 14/397 |

Readers often looked further when the preview left an answer incomplete. A look at more records may also change a verdict. The logs are self-reports. We cannot estimate the effect of a longer preview from this association.

For C, systematic access logs are unavailable. We reconstructed group sizes from the packets and counted the two ambiguity tests separately. Both tests were available even for EDC. LX merged incorporates the second pass.

| C export | Displays | Over three | Median size | Ambiguities available | Vote pairs |
| --- | --- | --- | --- | --- | --- |
| AWS | 54 | 54 | 33.0 | 2 | EE, EE |
| claimify | 50 | 50 | 39.0 | 2 | EE, VV |
| edc | 29 | 29 | 30.0 | 2 | EE, VV |
| LX first | 54 | 54 | 22.0 | 2 | EE, EE |
| LX merged | 54 | 54 | 25.0 | 2 | EE, EE |
| OA | 54 | 40 | 16.0 | 2 | EE, QV |
| ORCA | 54 | 54 | 14.0 | 2 | EE, VV |

**Direction of the calibration changes.** E mixed 26 previously split C displays and 41 selected unanimous controls with other cases. The table omits 34 repeated unanimous decisions. A plus sign links identical displays. Pos, neg and amb indicate question kind. The transition shows the first panel’s votes followed by the second panel’s votes. The original scores remain frozen.

| Display | Splits resolved | Still split | Earlier agreement lost |
| --- | --- | --- | --- |
| aws | neg EV → VV, pos CD → EE, pos CP → CC, pos ES → SS | pos DS → DS, pos ES → ES | amb EE → EP, neg EE → EQ |
| claimify | neg EV → VV, pos CE → CC, pos CP → CC, pos ES → SS | — | amb EE → EP, neg EE → EV |
| lx1 | pos CE → EE, pos DS → SS | — | amb EE → EP |
| lx1+lx2 | pos CD → DD, pos CS → CC | — | — |
| lx2 | pos CE → EE, pos DS → SS | — | amb EE → EP |
| oa | pos DP → DD, pos OP → OO | amb QV → PV, neg EV → EQ, pos DP → CP, pos ES → ES, pos PS → CS, pos PS → PS | — |
| orca | pos CD → CC, pos CS → SS | — | amb VV → PV |

The second pair agreed on 18 of 26 disputes. For AWS question H13 their EE differed from both earlier labels. Seven of 41 selected controls lost agreement. The controls intentionally included uncommon labels. Extrapolating these rates to all questions would overstate what we know.

## How the sampling unit changes the picture

In the output-first audit we sampled one eligible record per workflow per shared nonempty block. The first two numeric columns show how many eligible records those 24 blocks represent within the original 31. As a sensitivity check we weighted each sampled verdict by the number of eligible records in its block for that workflow. The weighted columns are projections from just 24 inspected records per workflow. They are not counts of individually checked records.

| Workflow | Eligible in 24 | In all 31 | Support weight | Defect weight | Split weight | Weighted support |
| --- | --- | --- | --- | --- | --- | --- |
| OA strict | 371 | 419 | 289 | 30 | 52 | 77.9% |
| ORCA | 472 | 569 | 420 | 22 | 30 | 89.0% |
| AWS | 826 | 1076 | 671 | 155 | 0 | 81.2% |
| LangExtract | 590 | 730 | 543 | 19 | 28 | 92.0% |

The equal-block scores were 20/24 for both AWS and OA and 22/24 for both LX and ORCA. The weights break those ties. A large block can now move the estimate substantially on one sampled record. Seven blocks, including the empty original Bellafill export, remain outside this exercise. AWS records can contain several facts. Any material defect in any field was enough to fail the whole record.

The first question-led review reused the archived strict candidate groups. For this output-led audit we separately selected substantive active relations and claim content, excluding standalone names, evidence and graph wiring. ORCA contributed mapped claims after validation. Different admission rules, reasoning settings and units of output constrain both readings.

## Which records needed another block

We joined the 25 original witness lists from the 20-page follow-up to their opaque record IDs and counted distinct source blocks before consulting the later reviewer decisions. The block count refers to the original citation set, which can include unnecessary material.

| Blocks cited | Single record | Explicit join | Context needed |
| --- | --- | --- | --- |
| 1 | 0 | 19 | 2 |
| 2 | 2 | 0 | 1 |
| 3 | 1 | 0 | 0 |

The follow-up readers saw the original cited records. All 19 explicitly joined answers came from one block each. The three complete singles appeared in multi-block citation sets. Counting all 21 earlier single credits as valid would yield 21 + 3 + 19 = 43 of 49 at the explicit-or-single threshold. This conditional calculation leaves the original singles and the three original misses untouched.

Question identifiers start with P, A or H. They identify individual probes, independently of section numbers. The earlier source-first exercise used medium reasoning and a single question author who graded their own questions. The stored report identifies the role without documenting an independent human grader. Precision sampling ranked the emitted cards by a hash of a fixed prefix, source and opaque card ID, then took three per source. Its attribution, scope, citation and qualification flags can overlap. The separate 60-record audit and the 49-question recovery exercise have different denominators.

## Execution notes and evidence limits

**Versions and calls.** The C, F and I archives contain respectively 381, 534 and 899 provider receipts dated 20 December 2026 UTC. They requested the undated GPT-6 Luna alias. F and I explicitly restricted the serialized request keys, excluding temperature, top-p and seed, including on wrapped transports. The service chose the defaults. We tested ordinary variation under those conditions. We have no deterministic decoding control. In I, ORCA retained its strict provider schema. OA strict refers to a supplied ontology with local checks. Those are different constraints.

The pinned OA executable used by the bridge has SHA-256 `c6623af016526b9a5f389984564cd14e72c3e97fe1d820d9e70a73a07ede39ba`. The local fixes used a [later source base](https://github.com/gogoymh/ontology-anything/tree/7f6eedcb1da5a9fb4a8ee4c912292d7456b44f42). The archived run protocol ties that executable to [revision abd5a8a4](https://github.com/gogoymh/ontology-anything/tree/abd5a8a4afcd0ad53085abc88f11e487be537783). The AWS checkout identifier was `194fabd35f54bee5c78e3a62c1298d6c4916b5ce`. Dependency versions and the original cost estimates appear in [Methods and disclosures](#methods-and-disclosures).

**Adaptation details.** The smaller completion limits in the batched Claimify and EDC experiments were budget choices. We did not optimize those limits. In C, if the response failed JSON parsing, a local pass tried removing a single terminal suffix from this literal list, then trimming trailing whitespace.

```text
]    </final>    </final    </|assistant|>    】【。    恒一
```

It tried the remaining prefix, then the prefix plus one closing square bracket. It accepted only a nonempty array of arrays, then applied the normal row checks. It did not rewrite an assertion. F used an object format and the same local validation on the two settings within each adaptation. The C repair was absent. These are local adaptations. Their relation accuracy and parity with the reference implementations were outside the test.

**Who read what.** The original panel saw up to four ranked records initially. C, G and I used three. D and E shared two sessions across the 177 items per reader, with up to four records first for the main packet and all supplied witnesses in the separate 25-case packet. I used five successive batches per reader. We randomized display order and withheld keys and previous labels by procedure. We have no evidence of independent per-item context resets or a filesystem security boundary. Appearance can disclose the workflow. These were AI session judgments with no separately billed judge API calls. The shared model lineage can produce correlated errors.

**Scope of verification.** The portable edition includes aggregate tables and charts. Source snapshots, full model responses, keys, private local paths and ballots are excluded. The local analysis scripts read the historical archives and recompute the new counts. The chronological sections preserve original scores and point to the article for repeated examples. Settings F, common-panel G, literature H and fresh repeats I have separate protocols. G and H reused existing material. I was the final paid extraction series. The final analysis reused saved runs and judgments.

The [reproducibility supplement](reproducibility.md) distinguishes archived instructions from reconstructed grading criteria. Prompt identity across C, F, G and I is unverified. Successive judgments in a session could be influenced by earlier displays, even after randomization. We cannot isolate this effect from sampling or interpretation differences.

For the three fresh rounds, the cost calculation used USD 0.10 per million uncached input tokens, USD 0.01 per million cached input tokens and USD 0.50 per million output tokens, including reasoning. The receipt estimate is before tax. The $11.77 ceiling was a limit on that historical run.

## What the reference check covered

Two separate Sol medium AI sessions saw these nine statements with source links in shuffled order and four unsupported interpretations. Both accepted all nine and rejected all four. This was a check of the wording against the cited work.

| Source | Statement checked |
| --- | --- |
| [1](https://www.mdpi.com/2073-431X/15/3/178#abstract) | AEVS constrains triple extraction to source anchors with character positions, then uses restoration-based verification and a coverage supplement. |
| [2](https://aclanthology.org/2024.findings-emnlp.552/) | VeriScore evaluates the factuality of verifiable claims in long-form outputs that can contain both verifiable and unverifiable content. |
| [3](https://aclanthology.org/2020.bionlp-1.13/) | Evidence Inference 2.0 asks systems to infer how two treatments compare for a specified outcome from a trial article and identify supporting evidence. |
| [4](https://iswc2023.semanticweb.org/wp-content/uploads/2023/11/142660244.pdf#page=1) | Text2KGBench evaluates fact extraction, ontology conformance, and hallucination for KG generation guided by a given ontology. |
| [5](https://proceedings.neurips.cc/paper_files/paper/2025/file/2b368455e832d2b1a60bcad8c4c6481f-Paper-Conference.pdf#page=5) | In the NeurIPS paper, MINE-1 evaluates whether selected source facts can be recovered from an extracted KG, and MINE-2 evaluates KG-assisted retrieval and answer generation. |
| [6](https://www.w3.org/TR/2026/CRD-rdf12-concepts-20261116/) | RDF 1.2 triple terms can be objects of `rdf:reifies`, allowing a graph to describe a proposition without asserting it. |
| [7](https://www.w3.org/TR/prov-o/#description-starting-point-terms) | PROV-O describes provenance in OWL 2 using entities, activities, and agents and their relationships. |
| [8](https://ceur-ws.org/Vol-1747/IT605_ICBO2016.pdf#page=1) | SEPIO models scientific claims, their lines of evidence, and the data items and production context behind that evidence. |
| [9](https://academic.oup.com/database/article/doi/10.1093/database/baac035/6591806) | SSSOM standardizes sharing ontology mappings together with metadata that helps consumers interpret and apply them. |

The four rejected interpretations were that matching character positions validates every qualifier, that Evidence Inference requires guessing unspecified interventions, that reification automatically asserts the proposition, and that recording a mapping establishes clinical equivalence. These judgments concern the specific propositions above.

## Three fresh rounds on unchanged inputs

Six configurations ran three times each on 31 blocks. That gives 558 jobs. Another 48 jobs tested two reasoning settings with double the output allowance on eight earlier failures, also in triplicate. We interleaved the configurations and rounds within each block. The earlier controls are outside these totals. We matched the initial request digests across rounds. For the main six configurations they also matched the corresponding archived inputs. Later requests can change when earlier responses change.

All workflows used GPT-6 Luna Standard. The default completion allowance was 8,192 tokens per request. Ontology Anything (OA) used strict extraction with reasoning off or medium. LangExtract ran a single pass with one or three examples. AWS lexical extraction and ORCA claim-first used the same prompts and validators as the earlier fresh round, with reasoning off. ORCA used the whitespace repair and no fallback. In the selected diagnostic the OA completion allowance rose to 16,384 in both settings. The subset is selected for prior failure, so its effects cannot be projected onto all documents.

Two separate GPT-6.2 Sol medium sessions saw the same anonymous outputs in different orders across five batches. We hid keys and previous grades. Within a question an identical ranked display received one grade per reader. There were 1,000 distinct displays per reader. They agreed on 968 (96.8%). Readers saw a lexical top-three preview and could open the complete groups. On 961 groups exceeding three records, they logged additional inspections for 427 and 366 respectively. These logs are self-reported. Readers could recognize repeated records. Both belong to the same model family. Grades estimate document fidelity, with no human or clinical adjudication.

The 899 receipts include 20 incomplete calls. Recorded usage was 3,813,918 input tokens including 2,799,872 cached, and 2,434,723 output tokens including reasoning. At [Luna Standard rates](https://developers.openai.com/api/docs/models/gpt-6-luna), estimated extraction cost was $1.346765 before tax. No paid retries or paid judges. The budget includes the selected diagnostic.

Positive recovery requires both readers to see a complete single record or an explicit join. Missing exports and completed empty outputs earn no recovery credit. All frequency rows sum to 38. The earlier two-run controls have their own panel and remain separate.

### Which answers survived all three runs?

| Workflow | Run 1 | Run 2 | Run 3 | Never | Once | Twice | All three |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| OA off | 9 | 8 | 15 | 18 | 11 | 6 | 3 |
| OA medium | 18 | 18 | 17 | 10 | 13 | 5 | 10 |
| LangExtract 1 | 35 | 36 | 33 | 2 | 1 | 2 | 33 |
| LangExtract 3 | 34 | 33 | 34 | 2 | 2 | 3 | 31 |
| AWS | 35 | 36 | 36 | 2 | 0 | 1 | 35 |
| ORCA | 35 | 36 | 34 | 2 | 1 | 1 | 34 |

### What the readers had to do

| Workflow | Available | One record | With explicit joins | With context | Shared across runs | Always on shared |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| OA off | 38 / 38 / 38 | 7 / 7 / 12 | 9 / 8 / 15 | 17 / 20 / 23 | 38 | 3 |
| OA medium | 30 / 27 / 32 | 12 / 13 / 12 | 18 / 18 / 17 | 23 / 19 / 21 | 23 | 10 |
| LangExtract 1 | 38 / 38 / 38 | 23 / 24 / 24 | 35 / 36 / 33 | 35 / 36 / 34 | 38 | 33 |
| LangExtract 3 | 38 / 38 / 38 | 24 / 23 / 24 | 34 / 33 / 34 | 34 / 33 / 35 | 38 | 31 |
| AWS | 38 / 38 / 38 | 23 / 24 / 23 | 35 / 36 / 36 | 35 / 36 / 36 | 38 | 35 |
| ORCA | 38 / 38 / 38 | 31 / 29 / 30 | 35 / 36 / 34 | 35 / 36 / 34 | 38 | 34 |

Each sequence follows round order. The columns that allow more reading include the preceding levels. The last two columns restrict the comparison to questions available in all three runs for that setting.

### How often did a target change status?

| Comparison | Scope | Questions | Changed | Net |
| --- | ---: | ---: | ---: | ---: |
| OA off | all | 38 | 11 / 14 / 9 | -1 / 6 / 7 |
| OA off | shared | 23 | 6 / 5 / 5 | -2 / 1 / 3 |
| OA medium | all | 38 | 14 / 13 / 9 | 0 / -1 / -1 |
| OA medium | shared | 23 | 7 / 5 / 6 | 3 / -1 / -4 |
| OA change | all | 38 | 11 / 18 / 12 | 9 / 10 / 2 |
| OA change | shared | 23 | 6 / 13 / 8 | 6 / 11 / 4 |
| LangExtract 1 | all | 38 | 1 / 2 / 3 | 1 / -2 / -3 |
| LangExtract 1 | shared | 38 | 1 / 2 / 3 | 1 / -2 / -3 |
| LangExtract 3 | all | 38 | 3 / 4 / 3 | -1 / 0 / 1 |
| LangExtract 3 | shared | 38 | 3 / 4 / 3 | -1 / 0 / 1 |
| LangExtract change | all | 38 | 3 / 3 / 3 | -1 / -3 / 1 |
| LangExtract change | shared | 38 | 3 / 3 / 3 | -1 / -3 / 1 |

Changed counts the questions recovered on only one side. Net is the second count minus the first. Within a setting the comparisons are 1 vs 2, 1 vs 3 and 2 vs 3. Change rows compare reasoning off to medium or one example to three within each round. Shared restricts all contrasts for a workflow to the same questions available in all six views.

### Controls across three rounds

| Workflow | Both protected | Both silent | Negative flags | Ambiguity flags |
| --- | ---: | ---: | ---: | ---: |
| OA off | 17 | 23 | 0 of 42 | 0 of 6 |
| OA medium | 23 | 11 | 0 of 36 | 0 of 4 |
| LangExtract 1 | 42 | 0 | 0 of 42 | 0 of 6 |
| LangExtract 3 | 41 | 0 | 1 of 42 | 0 of 6 |
| AWS | 39 | 0 | 3 of 42 | 1 of 6 |
| ORCA | 40 | 0 | 1 of 42 | 0 of 6 |
| OA off, 16k | 2 | 6 | 0 of 9 | N/A |
| OA medium, 16k | 8 | 0 | 0 of 9 | N/A |

The denominator is available question–run pairs. There are 14 negatives and two ambiguity questions per main run. Both readers agreed on which cases to flag in this table, so each flag count is a single number. The first two columns describe negative questions only. Silence is distinct from explicit protection. The 16k rows cover only selected blocks.

### The eight previously unsuccessful blocks

| Setting | Available positives | Run 1 | Run 2 | Run 3 | All three | Blocks with assertions /24 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| OA off | 12 / 12 / 12 | 1 | 2 | 6 | 0 | 15 |
| OA off, 16k | 12 / 12 / 12 | 2 | 6 | 4 | 0 | 16 |
| OA medium | 8 / 5 / 8 | 5 | 4 | 3 | 0 | 12 |
| OA medium, 16k | 9 / 12 / 12 | 7 | 8 | 7 | 3 | 23 |

### What the extra tokens changed

| Run | Setting | Planned | Lost | Gained | Shared | Lost on shared | Gained on shared |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | OA off | 12 | 1 | 2 | 12 | 1 | 2 |
| 1 | OA medium | 12 | 2 | 4 | 5 | 0 | 1 |
| 2 | OA off | 12 | 0 | 4 | 12 | 0 | 4 |
| 2 | OA medium | 12 | 0 | 4 | 5 | 0 | 1 |
| 3 | OA off | 12 | 3 | 1 | 12 | 3 | 1 |
| 3 | OA medium | 12 | 0 | 4 | 8 | 0 | 3 |

Lost and gained compare 8,192 with 16,384 at the same effort. Shared means both configurations returned an output for all required blocks in that round. The historical failures selected the subset. No extra run replaces an original result.

### Execution across three rounds

| Workflow | Calls | Nonempty | Empty | Failed | Incomplete calls | USD | Exact overlap |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| OA off | 171 | 75 | 18 | 0 | 0 | 0.20092 | 13.5% |
| OA medium | 169 | 71 | 1 | 21 | 20 | 0.44614 | 14.1% |
| LangExtract 1 | 93 | 93 | 0 | 0 | 0 | 0.13382 | 10.1% |
| LangExtract 3 | 93 | 93 | 0 | 0 | 0 | 0.11946 | 18.6% |
| AWS | 186 | 93 | 0 | 0 | 0 | 0.16687 | 1.9% |
| ORCA | 93 | 93 | 0 | 0 | 0 | 0.08075 | 3.6% |
| OA medium, 16k | 51 | 23 | 0 | 1 | 0 | 0.14890 | 10.7% |
| OA off, 16k | 43 | 16 | 8 | 0 | 0 | 0.04990 | 10.9% |

Exact overlap pools the counts of identical rendered assertions divided by the union across blocks and round pairs. Missing pairs are excluded. Duplicate strings count once per block and run. Identical wording can still be wrong, and changed wording can preserve the answer. A failed block may involve more than one completed call. All 16k rows belong to the separate diagnostic.

### What the counts hide

The 1,026 available question and configuration pairs produced 1,000 distinct displays after collapsing duplicates within questions. The 32 disagreements are retained. Panels changed between earlier experiments and these rounds. In particular, the high number of credited joins here can reflect a different interpretation of what constitutes an explicit identity. Compare settings within this panel. A higher score than an earlier panel gave another draw cannot isolate an improvement to the extractor.

Both readers flagged the same device and procedure distinction (question A18) in all three AWS rounds, the third LangExtract three-example round and the second ORCA round. For instance, an ORCA record attached the device abbreviation to the resurfacing procedure. These five negative flags concern one recurring ambiguity in marketing language. They are judgments under our conservative rule for equivalence. The additional AWS ambiguity flag in round one concerned two CO2 labels (question A10). Quiet outputs in the OA rows often provided no evidence either way.

On the 12 positives covered by the eight selected passages, increasing the allowance at medium effort yielded 12 gains and two losses over 36 paired opportunities. Of these, 18 opportunities had exports at both limits. They accounted for five gains and no losses. The remaining net gain of five arose where availability differed. With reasoning off, both limits always returned an export on the subset. Seven gains and four losses left a net gain of three. These contrasts also include ordinary variation between draws.

### Where the jobs stopped

All 20 truncated calls hit the length limit in the main OA medium condition. One other job in that condition and one at the larger allowance returned no usable strict graph. These account for 22 failed jobs. An export that completed with zero assertions was counted separately. For medium reasoning, 14 questions changed status in runs 1 and 2. Five changes involved a length stop, two involved one separate graph failure and seven occurred among the 23 questions with both exports (five gains and two losses). Those same 23 questions had exports in all three medium runs. With reasoning off, OA returned 18 completed empty exports from 93 jobs. Seven of the 31 blocks alternated between empty and nonempty across rounds. A service that treats an empty extraction as an instruction to delete would be particularly sensitive to these transitions.

The full set of six settings cost about $1.15. The eight-block diagnostic added about $0.20. The $11.77 ceiling was a spending limit. The pre-run estimate at typical lengths was $1.69. These numbers cover model traffic only. They omit engineering, indexing, hosting and the time a person might spend reviewing a record.

### What the same query could still answer

We kept the earlier Bellafill queries and parsers unchanged. The six-month question required two rates including counts, the direction of comparison and its reported p-value. The later question required two rates bound to the unblinded assessment. Each row below pools three exports. The denominators count required fields.

| Workflow | Original parser, six months | Expanded parser, six months | Original parser, later | Expanded parser, later |
| --- | ---: | ---: | ---: | ---: |
| OA off | 0/12 | 0/12 | 0/6 | 0/6 |
| OA medium | 0/12 | 0/12 | 0/6 | 0/6 |
| LangExtract 1 | 3/12 | 3/12 | 6/6 | 6/6 |
| LangExtract 3 | 0/12 | 4/12 | 4/6 | 6/6 |
| AWS | 0/12 | 0/12 | 0/6 | 0/6 |
| ORCA | 0/12 | 0/12 | 0/6 | 2/6 |

A trace check found that two later-visit evidence lists gained subsequent text matches in the third one-example LX direct export. Freezing each stage immediately preserved all credited values and control results. See the [trace note](reproducibility.md#query-replay). The original parser completed the first question in 0/18 exports and the second in 5/18. Adding previously written rules raised those counts to 1/18 and 7/18. Only the second three-example LangExtract run completed both. Direct field lookup was assessed for AWS and LangExtract only. It populated one of 36 six-month fields and two of 18 later fields, all in the third one-example LangExtract export. All populated values matched. Seven negative checks across 45 eligible export and lookup combinations returned no candidates. These 315 related checks reuse one passage. They do not estimate a general error rate.

The AWS exports contained all six values in prose. Our parser missed forms such as “The observed six-month success rate was”. OA medium retained both later rates in all three runs. No OA wording matched the complete rules. A reader may still have to resolve which visit or arm owns a number. This is a test of the exported records together with our frozen lookup code.

## Earlier repeatability and reference checks

Two masked GPT-6.2 Sol medium sessions independently read six saved views across all 54 questions. Each saw 298 randomized displays after identical groups within a question were combined. The readers agreed on 268/298 labels. Of 276 displays with more than three records, they logged inspection beyond the preview on 147 and 123 respectively. These are self-reported file inspections. Record formatting could suggest the workflow. Neither reviewer saw the original verdicts or keys. We locked both ballots before decoding. For the negative controls we accepted explicit exclusion or scope unambiguously binding the qualifier to the correct entity. Merely omitting the tested inference counted as silence.

The literature check covered nine narrow statements and four deliberately unsupported interpretations. Two separate Sol medium AI sessions checked the cited publications in different orders, with reference identities visible and expected grades hidden. Both supported all nine summaries and rejected the four controls. We made no paid calls for either follow-up.

The first round, retrospective audits, settings experiment and common-panel reading used different review conditions. Preserve the historical counts when following the chronology. For repeated controls, use the common panel below. The twenty-page study has one original grader who also wrote the questions. The archived protocol does not establish an independent clinical review.

## What happens when the controls move?

The original panels credited 10, 5 and 10 explicit answers for the earlier OA control, the later OA control and the later medium run respectively. The corresponding LangExtract sequence was 25, 23 and 25. The initial requests for the repeated controls matched across all 31 blocks. The original panels credited three common OA answers and 21 common LangExtract answers across the two controls. The new readers used one rubric across all six outputs.

| Saved export | Positive questions available | Single | Explicit including joins | With context | Negative flags / available | Ambiguity flags / available |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Earlier OA none | 38 | 9 | 11 | 16 | 0/14 | 1/2 |
| Later OA none | 38 | 4 | 5 | 9 | 0–1/14 | 0/2 |
| Later OA medium | 26 | 10 | 11 | 14 | 1/11 | 0/2 |
| Earlier LangExtract one | 38 | 22 | 26 | 36 | 1/14 | 0/2 |
| Later LangExtract one | 37 | 20 | 28 | 36 | 0–1/14 | 0/2 |
| Later LangExtract three | 38 | 21 | 27 | 35 | 0/14 | 0/2 |

Positive columns require agreement, with unavailable targets earning no credit out of 38. Flag ranges count both through either reader. For the 26 questions available to both settings in the later OA round, the explicit count moved from four to eleven. On the 37 common LangExtract questions it moved from 28 to 27. Earlier panels’ scores remain in the chronological record below.

## Which external tests would answer our questions?

| Question | Relevant work | What remains open here |
| --- | --- | --- |
| Which statements in a generated answer can we check? | [VeriScore](https://aclanthology.org/2024.findings-emnlp.552/) separates verifiable content for factuality evaluation. | Can we preserve the original speaker and conditions before generation? |
| Can a system find the evidence for a comparison in a trial report? | [Evidence Inference 2.0](https://aclanthology.org/2020.bionlp-1.13/) supplies a comparison and outcome. | Can an extractor discover and represent all the arms and visits without receiving the question? |
| Does an extracted fact fit a supplied ontology? | [Text2KGBench](https://iswc2023.semanticweb.org/wp-content/uploads/2023/11/142660244.pdf#page=1) evaluates extraction, conformance and hallucination. | Will a valid relation still preserve an exception or a disclaimer? |
| Can we recover source information from the graph? | [KGGen and MINE](https://proceedings.neurips.cc/paper_files/paper/2025/file/2b368455e832d2b1a60bcad8c4c6481f-Paper-Conference.pdf#page=5) evaluate recovery and downstream answering. MINE-2 also uses source chunks. | What can the exported fields answer on their own? |

These are related studies. We did not run our workflows on their datasets. The closest external follow-up for page 14 would be a frozen set of unseen trial comparisons with evidence spans, scored separately for locating the evidence, binding each result to the right arm and answering the query.

### Further reading

These five papers were checked against their abstracts for this edition. They were outside the original nine-statement panel.

- [Zheng et al.](https://arxiv.org/abs/2306.05685) investigate position, verbosity and self-enhancement effects in model judging. They do not measure the bias of our reviewers.
- [Loconte et al.](https://arxiv.org/abs/2605.29168) apply ontology-based corrections after extraction and canonicalization. Our whitespace replay is a narrower check.
- [Rasmussen et al.](https://arxiv.org/abs/2501.13956) describe a temporal graph for agent memory that maintains historical relationships.
- [Zaporojets et al.](https://arxiv.org/abs/2507.03617) use Wikipedia passages and Wikidata snapshots in EMERGE to evaluate edits to an existing graph.
- [Chen et al.](https://arxiv.org/abs/2510.11297) evaluate schema-free construction on CMW-Lit, drawn from paediatric mental well-being research. Its qualified relationships make it relevant to follow-up evaluation. We did not run these benchmarks.

## How to read the original experiments

The sections that follow preserve the order of the investigation. We show the earlier judgments even where the common-panel check above changed our interpretation. The six-month and later-visit questions appear in the article.

## What we compared in the first round

The [article](../README.md) gives the full initial comparison. Only AWS and LangExtract returned exports for all 38 positive questions. The original two AI readers could consult the source and use contextual connections. We then reopened joins and singles separately. See [the replacement counts](#where-the-first-scores-changed) before using a score. There was no independent human panel. The Bellafill follow-up used our own lookup code.

## AWS and the cost of taking a sentence apart

AWS also gave us a chance to inspect what disappeared inside the extractor. We counted 1,097 distinct nonempty lines across the first-pass blocks, including titles. The next pass returned 1,085 proposition labels. All twelve first-pass lines missing from the exact comparison were opening lines that looked like titles.

The native parser retained 1,076 statements with 2,749 attached facts. Seven of the nine dropped labels were again opening lines. The two others were more interesting. One told the reader to consult a separate set of instructions. The other recorded a speaker’s opinion. Both had empty relationship and attribute sections. The [parser keeps statements with facts or details](https://github.com/awslabs/graphrag-toolkit/blob/194fabd35f54bee5c78e3a62c1298d6c4916b5ce/lexical-graph/src/graphrag_toolkit/lexical_graph/indexing/utils/topic_utils.py).

Would I want those two statements in a knowledge base? If the reader is trying to find the applicable instructions or distinguish an opinion from a general rule, absolutely.

## LangExtract and the 620 extra records

The worked example contained only a claim. The instruction separately requested a verbatim supporting passage. [The character audit](#what-the-locator-missed) separates the returned fields. The first review was discarded and the restarted panel saw only claims as candidate assertions.

| Text we checked | Exact match | Different text at the interval | No interval |
| --- | ---: | ---: | ---: |
| Claim wording, all 730 claims | 247 | 409 | 74 |
| Supporting passage, where supplied | 591 | 29 | 0 |
| Prefer the passage, otherwise use the claim | 637 | 90 | 3 |

The last row is a rule we tried after seeing the output. Eight of those 637 exact matches contained wording that occurred more than once in the source block. Even a character-perfect match can point to the wrong occurrence.

Back on our troublesome PDF passage, LangExtract produced 28 claims. Only **one** matched its source interval word for word. **Twenty-seven of the 28 supporting passages** matched exactly.

LangExtract had its own exclusive win. On a scar-revision page it preserved that Excel V was an example of a vascular laser used by the practice for discoloration. AWS retained the use and the broader category, but the reviewers couldn’t establish the membership link.

That small word *example* is exactly the kind of thing I used to assume a graph would make obvious.

## Ontology Anything gave us the best answer on that page the first time

Our ontology allowed full sentences as claim names. It did not require a numeric field per observation. In the original export all 14 entities had only a name property. Five were claim nodes. [The original query comparison](../README.md) yielded 56 empty negative checks, of which 35 had at least one populated positive field.

### Which questions dropped out of the four-way comparison?

We had results from all four pipelines for 29 of the 38 positive targets. We kept completed runs with empty mapped output in the denominator. That keeps our own PDF failure visible. These numbers use the follow-up verdicts on the 31 candidate joins and retain the original decisions elsewhere.

| Same 29 targets | One record | Including explicit joins | Also allowing contextual reconstruction |
| --- | ---: | ---: | ---: |
| Original ORCA | 19 | 24 | 24 |
| Google LangExtract | 18 | 23 | 26 |
| AWS GraphRAG Toolkit | 18 | 28 | 29 |
| Ontology Anything strict | 14 | 15 | 16 |

The second panel found a single complete record for one Ontology Anything case where the first reviewers had split between one record and a join. The other recovered answers in that row needed one explicit connection and one contextual inference.

The 29 shared questions made both new systems look better. On the other nine, AWS and LangExtract each recovered seven with reviewer assistance. **Both AWS misses disappeared when we restricted the comparison to the shared set.**

In the archive, two requests from our pipeline returned HTTP 429, removing four positive targets. HTTP 403 failures in the strict run affected five other positives and one negative. Under the mixed review protocol above, counting unavailable cases as misses gives ORCA 29/38 and Ontology Anything 16/38 with explicit links. On available questions those become 29/34 and 16/33. Allow context and the latter rises to 17/38 overall or 17/33 available. The strict run’s failures tell us about those requests, not the quality of the answers it might have produced.

I wouldn’t take the contextual 16/29 as a reason to dismiss Ontology Anything. It did something valuable precisely where our implementation failed. I also wouldn’t take two good answers from one paragraph as sufficient evidence to run a second extractor on every document.

## What if we start with the output instead of the question?

Here is a line I would have waved through on a quick read of an AWS statement.

> A consultation should explain what each proposed treatment addresses.

Two of the attached relationships, shown here in the form the reviewers saw, were less reassuring.

```text
consultation EXPLAINS proposed treatment
consultation SHOULD EXPLAIN What each proposed treatment addresses
```

One describes an expectation. The other makes it sound as if we know what the consultation covers. Which one will a downstream application use? A check that stopped at the sentence would have missed the problem.

To find examples like this without starting from our favorite questions, we drew one random record per system from each of the 24 blocks where all four systems had emitted something usable. The draw included mapped ORCA claims, LangExtract claims with their attributes, AWS statements with attached facts and details, and active Ontology Anything claim names or substantive edges. We excluded bare concept names, evidence passages and links used only to connect a claim to its evidence or subject. That gave us 96 records across 14 documents. Two AI reviewers saw the same records in different random orders, alongside their source blocks. A single materially unsupported field was enough to flag the whole record.

The 24 eligible blocks contained 472 mapped ORCA claims, 371 strict assertions or edges, 826 AWS statements and 590 LangExtract claims. Two ORCA requests and four strict runs were unavailable. Our empty PDF export excluded a seventh block.

| 24 records per system | Both supported | Both flagged a defect | Split |
| --- | ---: | ---: | ---: |
| Google LangExtract | 22 | 1 | 1 |
| Original ORCA | 22 | 1 | 1 |
| Ontology Anything strict | 20 | 2 | 2 |
| AWS | 20 | 4 | 0 |

Our own example stung. A biography described a physician’s credentials and approach. We named the physician as the person making the statement. Being the subject of a sentence doesn’t make you its speaker.

LangExtract turned materials used at one stage of a procedure into a definition of the whole procedure. One Ontology Anything relationship treated a positive test response as the condition the test targeted. In each case the reviewer could recognize the words from the source. The error was in what we said connected them.

The reviewers agreed on 92 of 96 judgments. I wouldn’t rank the systems by those small differences. A statement with several attached facts has more opportunities for a defect than a single edge. The sample weights blocks equally, regardless of output volume. It also leaves out the PDF block where our original export was empty. That failure belongs in the coverage numbers. There was no record to draw for a precision check.

## How we arrived at claim-first extraction in ORCA

We initially spent a lot of time on the schema. We wanted a short list of permitted relationships and clear rules for the kinds of things each relationship could connect. I still want those rules. I changed my mind about when to apply them.

### We learned to count the conditions we lost

In an earlier extraction study we compared Semantica 0.7.0 with our OneKE-based baseline on 222 target assertions from 21 synthetic transcript sources, with both workflows capped at 16,384 output tokens. We repeated the extraction three times over the same targets.

| Measure | OneKE-based baseline | Semantica |
| --- | --- | --- |
| Assertions recovered in each run | 113, 112, 94 | 138, 142, 142 |
| Critical-condition loss flags in each run | 7, 9, 5 | 16, 16, 12 |

Semantica recovered more on every run. It also lost more critical conditions on every run. I could make the case for switching engines or keeping the existing one just by choosing which row to put on a slide.

We recorded critical-condition flags separately. Subtracting them from the recovery count would assume that each flag belonged to a different recovered assertion. We did not establish that.

The fix was to decide in advance which details made each answer usable. For the PDF comparison we required both groups, the time, the rates and the reported significance. A record with a correct number could still earn partial credit only.

This comparison ran on 28 November 2026. Both workflows used GPT-6 Luna via OpenRouter, with OpenAI as the provider. The frozen automatic scorer matched outputs to 222 reference assertions in 21 synthetic transcripts. The separate G3 rule flagged a lost critical condition on a matched reference when it was absent both as a bound field and inside the value. Polarity was scored separately. This run made 189 calls over three passes. Its archived protocol does not establish a numerical reasoning budget, so we leave that setting unspecified. The synthetic references were provisional. This is historical context and uses different grading from the document panels.

### What survived graph mapping

All 569 admitted claims retained their fields when serialized with the accompanying claim metadata and read back. A narrower domain projection omitted some fields. The round trip verifies preservation of the input values. See the [response schema and prompt](reproducibility.md#extraction-materials) for the exact fields in the later claim-first comparison.

### Evidence repair and fallback

The original run proposed 601 claims. Our exact-match check admitted 569 and held 32.

We replayed the saved responses. First we looked for a unique literal match. If there was none, we allowed whitespace differences only, and only when the result pointed to a unique span in the original text. When a claim cited multiple passages, every passage had to resolve.

All 569 previously admitted claims survived the replay. We recovered **22 of the 32 held claims**, taking us to 591. Six still had missing quotations and four had repeated matches. We left those ten for review.

| Earlier ORCA replay on all 38 positives | One record | Including reviewer joins |
| --- | ---: | ---: |
| Original configuration | 24 | 30 |
| After the whitespace repair | 28 | 34 |
| After adding selective strict fallback | 29 | 36 |

The repair restored four complete single-record answers, including both PDF questions. The fallback then added two recoveries, one complete in a single record. The router could respond to a failed call, an unusable response or a block where no candidate passed the evidence check. Both activations replayed archived Ontology Anything strict results for blocks where the primary request returned HTTP 429. At that point we had no primary retry for comparison. We later reissued both requests under different service conditions. The two extra answers measure recovery after an outage. They give us no estimate of the advantage of switching extractors.

The baseline comes from the earlier internal evaluation (EXP-08). The engineering replay (EXP-09) kept its frozen grades for unchanged groups and assessed changed cases after inspection. That baseline credited 24 single records and 30 answers including joins. The anonymous four-workflow panel described at the start of this appendix subsequently scored the same archived output at 23 and 29 and graded both ambiguity probes as partial. The 14 negative and two uncertainty outcomes stayed unchanged across the three replay configurations, including one unsupported resolution of an ambiguity. Comparing the final 36 in this table directly with AWS’s 36 would mix two scoring procedures.

### Fresh-source audit

On 20 separate public HTML pages, including practice pages, FDA communications and primary studies, our pipeline recovered **21 of 49** positive targets in a single record. Allow a reviewer to join records and the number climbed to **46 of 49**.

That leaves 25 answers whose ingredients were in the output but whose assembly was somebody else’s job. We traced every record used to assemble them. **For 21 of the 25 answers, all the records the reviewer cited came from a single input block.** Three answers drew on two blocks and one drew on three.

We later gave two separate AI reviewer sessions from the same model family the cited records for all 25 assemblies, with the earlier decisions removed. They agreed on every case. **Nineteen had an explicit connection, three depended on context, and three already had a complete answer in one record.** In one of the contextual cases, a record defined a study endpoint. Another said that two physicians were blinded. It took the study paragraph to establish that they were assessing that endpoint. We left the other 24 questions in that study untouched.

That finding changes where I’d look first. A longer input window could help when the evidence straddles a boundary. For those 21 answers the extractor had already seen the relevant material together. What would keep it together after extraction?

Our fallback fired just once in 145 blocks. It ran on a location footer and recovered nothing. A block can produce twenty usable claims and still be missing the one qualification the reader needs. The whitespace repair mattered less here, too. Only one of 2,232 accepted evidence spans needed it.

The pages in this study were HTML, and capture collapsed whitespace within elements. The original sample included a line-broken PDF. A difference in repair frequency across those inputs tells us little about the quality of the extractor.

One reviewer wrote the questions and evaluated this entire fresh-source study. The reviewer credited explicit protection on all 21 negative tests. I would hesitate to compare that perfect score with the six unanimous protections in 14 tests from our original two-reader panel. The questions, readers and review procedure all changed. Of 20 cases intended to preserve uncertainty, 18 kept the limitation, one was partial and one asserted too much.

We also sampled three records per source from 2,176 emitted records using a fixed hash order. The reviewer supported 45, marked 13 for correction and referred two for closer reading. Ten records had an attribution problem. Scope was flagged seven times, citation sufficiency three times and qualifications twice. Those categories overlap.

This 60-record sample gives each source the same weight. The four-system audit above gives equal weight to each shared input block. The two samples answer different questions.

This is where our approach stands. We preserve the source and the proposed claim, retain the evidence that links them, and let a reviewer see what was lost or changed during mapping. We treat an unresolved identity as a review decision. And we want a downstream answer to be able to point back to the records it used.

## We ran the same passages again. The best example changed.

The fresh comparison changed the OA reasoning setting and filename. ORCA had our whitespace repair and a strict provider schema. No strict fallback augmented the claim-first results. The following tables contain the full C results, including the paper adaptations.

### What another pass bought us

We ran all four workflows afresh on the same 31 blocks with GPT-6 Luna. We also tried block-level adaptations of [Claimify](https://aclanthology.org/2025.acl-long.348/) and [EDC](https://aclanthology.org/2024.emnlp-main.548/). The first asks which statements are worth keeping, resolves references and then breaks statements into claims. The second extracts triples, defines the relations and tries to map them to a common vocabulary. We batched those steps to keep the experiment small. The two rows measure our implementations.

Two new AI reviewers read independently shuffled groups with the names removed. Read **34–35** as “both reviewers accepted 34 answers and at least one accepted 35.” Each column allows a little more work from the reader. An explicit join needs a shared identity in the records. A contextual join lets the reader infer the connection. These are judgments about what someone could recover by reading. The earlier database queries ran on the earlier exports.

ORCA alone used a provider-enforced strict schema in this round. Output limits were 4,096 tokens for Claimify, 6,144 for EDC and 8,192 for the others. All used reasoning effort set to none.

| Workflow | Available /38 | One record | Explicit, including joins | Including context | Explicit on shared 19 |
| --- | ---: | ---: | ---: | ---: | ---: |
| LangExtract, first pass | 38 | 23–25 | 25–28 | 35–37 | 14 |
| LangExtract, both passes merged | 38 | 23–25 | 25–28 | 35–37 | 14 |
| AWS lexical graph | 38 | 21–24 | 34–35 | 35–38 | 17–18 |
| Ontology Anything strict | 38 | 8–11 | 10–12 | 16–18 | 7–8 |
| ORCA claim-first | 38 | 30–31 | 35–36 | 36–37 | 19 |
| Claimify adaptation | 35 | 14–15 | 27–28 | 34–35 | 16 |
| EDC adaptation | 20 | 11 | 19 | 20 | 18 |

We had developed ORCA’s whitespace repair on this very material. We kept the external extractors at their pinned revisions, including the unpatched Ontology Anything build. That gave our own pipeline an advantage on familiar failures. Treat the table as a diagnosis of these configurations on known questions.

We paid about 4.5 cents for a second LangExtract pass. The merged export grew from 713 records to 818. **Across all 54 questions, neither reviewer’s label changed once.** We showed identical groups only once. The extra records may answer questions we didn’t ask. On the ones we did ask, letting a reader supply context made a far bigger difference than paying for another pass.

The EDC row illustrates how easily a benchmark can flatter its author. I could report that both readers found 18 explicit answers on the 19 questions every workflow completed. I could also report 19 out of 38 on the original assignment. Both numbers are right. Our implementation failed to deliver usable output for 18 of the positive questions.

Format errors mattered even before we got that far. Our initial parsers accepted only three EDC blocks and 18 Claimify blocks end to end. We recovered malformed array endings locally, kept the contents unchanged and ran only the remaining stages. That brought us to 17 and 28 blocks respectively. Exclude everything that needed that repair and the common comparison shrinks to **one** positive question.

### Three answers we would have missed

I expected to spend most of my time comparing ORCA’s 35 explicit answers with AWS’s 34. The more useful number was 31. That’s how many they had in common at the stricter, two-vote threshold.

AWS picked up three that ORCA missed at that threshold, including the full set of four conditions in a consultation. ORCA picked up four that AWS missed, including the distinction between declining to promise an outcome and ruling it out. Between them there was an acceptable answer to every positive question. We had the answer key when we worked that out. A production system would have to know when to ask for a second reading and which version to trust.

One of those three AWS recoveries was the expansion of the initials TRL. The very same passage gave us a reason to be wary of turning the answer into a graph edge. The speaker uses the name while talking about a procedure and describes a tunable laser. Both reviewers flagged our pipeline and LangExtract for treating the name as the procedure’s identity. They split on AWS. You can preserve the speaker’s words and still make a bad decision about which two things to merge.

Our own qualifiers caused trouble too. The source paired two CO2 laser names, DeepFX and ActiveFX. ORCA classified both as devices. Both reviewers thought that settled a question the passage had left open. AWS and LangExtract kept the paired wording. I’d let a search for either name find that passage and leave the question of how many devices it describes open for review.

### What the expanded query tested

The [main article](../README.md) reports all six field lookups on eight exports. Of 168 negative checks, 56 accompanied a populated target field. The extra grammar was written after seeing these exports. Only the three later rounds kept it fixed.

## What if we had just picked the wrong settings?

F tested two pairs of native settings and two pairs of adapted pipelines. The comparison below includes missing jobs. The next comparison restricts each pair to available exports.

We scored the same 38 positive questions throughout. Unavailable blocks earn no credit. An empty graph counts as completed. Ranges give the counts accepted by both reviewers and by at least one. The bottom four rows are our block-level adaptations. “Enforced” means the provider also enforced the JSON Schema that both variants saw in the prompt.

A local JSON parsing error excluded one block from the one-example LangExtract run. The second setting kept the original example and added a negated loan extension and an attributed comparison of two latches.

| Configuration | Completed blocks /31 | Available positives /38 | One record /38 | Including explicit links /38 |
| --- | ---: | ---: | ---: | ---: |
| Ontology Anything · none | 31 | 38 | 4 | 5 |
| Ontology Anything · medium | 23 | 26 | 7–9 | 10 |
| LangExtract · one example | 30 | 37 | 16–19 | 23–25 |
| LangExtract · three examples | 31 | 38 | 20–22 | 25–26 |
| Claimify · prompt only | 29 | 36 | 16–18 | 26–27 |
| Claimify · enforced | 31 | 38 | 21–22 | 32–33 |
| EDC · prompt only | 25 | 29 | 18–19 | 26–27 |
| EDC · enforced | 27 | 33 | 21–23 | 26–28 |

Across both EDC configurations, 170 of 171 responses were valid JSON. Enforcing the schema moved us from 25 to 27 usable blocks. Two of the remaining failures involved that empty object and two selected a relation outside the allowed candidates. The Claimify adaptation returned valid JSON on all 186 calls across both settings. Two prompt-only blocks failed our assertion checks. All 31 constrained blocks completed.

### Which gains survived a like-for-like comparison?

I counted a recovery when both readers found a self-contained answer or could join records through an explicit identity. On the 26 positive questions where both Ontology Anything settings produced a completed export, medium recovered ten against four. It picked up seven answers and lost one. Across all 38 questions the score went from five to ten. Medium cost about 15 cents against seven cents for none. This result depends on the completion budget we gave it.

With three examples instead of one, LangExtract gained three explicit answers and lost one on the 37 questions both runs completed. On the six-month Bellafill question, both reviewers went from needing a join to finding a complete record. They still needed a join for the later observations.

Claimify showed the largest net gain on the full assignment, from 26 to 32. Two of those six additional answers came from newly available questions. On the 36 both runs completed it gained six and lost two. But both readers flagged the constrained output for equating the laser and the procedure on the TRL question. Both had accepted the boundary in the prompt-only version.

EDC finished with 26 explicit answers either way. Six questions came in and six went out. Restrict the comparison to the 25 available to both and the score actually fell from 23 to 20. The six additions all came from questions the first run couldn’t deliver. The location of the failures mattered as much as the count.

### Did the settings change what the systems asserted?

These are the 14 negative tests and two questions about ambiguity from the same run. A flag means the reader found an inference that went beyond the passage. A range runs from both readers to either reader. I’ve kept the number of available tests beside each count because an extractor can avoid a mistake by returning nothing at all.

| Setting | Both saw explicit protection on negatives | Negative flags / available | Ambiguity flags / available |
| --- | ---: | ---: | ---: |
| Ontology Anything · none | 2 | 0–1/14 | 0–1/2 |
| Ontology Anything · medium | 6 | 0–1/11 | 0–1/2 |
| LangExtract · either setting | 12 | 1/14 | 0/2 |
| Claimify · prompt only | 12 | 0/13 | 0/2 |
| Claimify · enforced | 12 | 1/14 | 0/2 |
| EDC · prompt only | 10 | 1/12 | 0/2 |
| EDC · enforced | 9 | 0–1/11 | 1/2 |

All the negative flags concerned the same laser name. The two readers also agreed that the constrained EDC variant went too far in classifying the CO2 names. The samples are small enough that one repeated naming problem can shape an entire column.

### What if we had simply asked again?

We also repeated the two original ORCA requests that had hit a rate limit, then applied our current evidence checks. Both returned records. We hid those records alongside the earlier strict fallback in the review.

On four questions the primary replay gave us two unanimous single-record answers and a third that needed context. Allowing context, the archived fallback gave us two. On the remaining question both readers thought our new answer had turned a practitioner’s qualified personal estimate into a definite outcome. I’d rather catch that change than celebrate the extra answer.

We could reconstruct the requests. We couldn’t recreate the outage. A comparison this small leaves the retry policy open.

## What the first negative tests caught

A system can stay silent and avoid a wrong answer. We wanted to tell that apart from explicitly preserving a limitation. Here is what both original reviewers saw on 14 questions where a particular inference would be unwarranted.

| Output | Both saw an explicit limitation | Both saw silence | Split on limitation vs silence | Both flagged | Flag vs silence | Unavailable |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| AWS | 6 | 3 | 4 | 1 | 0 | 0 |
| LangExtract | 6 | 3 | 4 | 0 | 1 | 0 |
| Original ORCA | 6 | 3 | 5 | 0 | 0 | 0 |
| Ontology Anything strict | 3 | 6 | 4 | 0 | 0 | 1 |

The flags concern a device and the procedure performed with it. Both reviewers saw AWS equate the two. One flagged LangExtract on the same question. On two additional tests of uncertainty, AWS partially preserved one and resolved the other without sufficient support. LangExtract and our original pipeline had two partial results each. Ontology Anything had one partial and one silence.

On 18 of 55 available negative judgments the readers disagreed. Seventeen splits concerned the difference between a record that preserves the tested boundary and a record that simply says nothing about it. A disclaimer that the practice makes no promise preserves a boundary. An unrelated description of treatment technique is silence. With that much disagreement I wouldn’t rank systems by a difference of one or two protections.

### What happened on the second pass through the controls?

| Fresh export | Negative tests available | Both saw protection | Both saw silence | Flags on negatives | Ambiguity flags / available |
| --- | ---: | ---: | ---: | ---: | ---: |
| LangExtract, either view | 14 | 13 | 0 | 1 | 0/2 |
| AWS | 14 | 13 | 0 | 0–1 | 0/2 |
| Ontology Anything strict | 14 | 5 | 8 | 0–1 | 0–1/2 |
| ORCA | 14 | 13 | 0 | 1 | 1/2 |
| Claimify adaptation | 13 | 12 | 0 | 0–1 | 1/2 |
| EDC adaptation | 7 | 7 | 0 | 0 | 1/2 |

Flags run from both reviewers to either reviewer. All negative flags concerned TRL. EDC lacked that passage. Every ambiguity flag concerned the two CO2 names. Eight unanimous silences help explain why counting errors alone would flatter the strict extractor.

AWS and LangExtract rose from six to thirteen unanimous protections on the same fourteen questions. The same seven cases changed for both. On one, both panels recognized that a figure applied to fat grafts. The first treated the absence of a corresponding filler figure as silence. The second credited the restriction to grafts as protection. We can’t separate a change in how readers applied the rule from changes in the exports. I wouldn’t describe this jump as improved safety.

### What the first three records left out

The two reviewers of the fresh runs disagreed on 26 of 324 groups. Four splits concerned one record versus an explicit join. Five concerned direct or explicitly linked recovery versus context. Three pitted a complete single answer against a distortion. Ten involved other positive labels. Three concerned protection versus a prohibited inference and one concerned silence versus a prohibited inference.

We mixed all 26 with 41 cases where both had agreed, sampling across question types and verdicts. Two new readers saw the cases in different orders without knowing which were disputed. They agreed on 18 of the 26 and repeated the old verdict together on 34 of the 41 controls.

The new readers repeated all 23 positive controls, nine of eleven negative controls and two of seven ambiguity controls. The seven remaining cases split. None reversed unanimously. The seven ambiguity displays cover only two underlying questions.

The most interesting answer was one neither original reader had chosen. A practice offered two consultation prices with three limits on applying the fee as credit. The first three AWS records spelled out all three limits. The prices were in **records 9 and 16**. Both new readers found them and accepted an explicit join. One earlier reader had objected that “within 30 days” had become a requirement to undergo treatment within that window. Finding the prices doesn’t settle that objection. I’d still ask the practice what the deadline applies to.

Both earlier reviewers also cited records 9 and 16. One needed context to connect the prices to the policy. The disagreement persisted after retrieval. This example belongs to the disputed set and doesn’t prove that preview length caused the disagreement.

The AWS example also changes how I read our 38 out of 38. We counted the answers against a particular pair of judgments. A different pair could change which workflow appears to rescue a question. We kept the original scores frozen.

All 54 groups for AWS, first-pass LangExtract and ORCA exceeded the three-record preview. Their median sizes were 33, 22 and 14 respectively. For Ontology Anything, 40 of 54 exceeded the preview and the median was 16.

## Methods and disclosures

These notes cover the article experiments through phase F. See [execution notes](#execution-notes-and-evidence-limits), [the reference check](#what-the-reference-check-covered), [three fresh rounds](#three-fresh-rounds-on-unchanged-inputs) and [the common panel](#earlier-repeatability-and-reference-checks) for the later work. The three rounds alone added an estimated $1.35 across 899 receipts. The [Semantica comparison](#how-we-arrived-at-claim-first-extraction-in-orca) used a separate historical protocol.

- **Scope.** Ten tools were exercised in separate studies. The original four-way comparison uses archived text and two new extraction runs on a deliberately difficult sample. Eight of the 31 blocks formed an earlier holdout. We had already seen them when designing this comparison. Results describe these documents and configurations.
- **First comparison.** LangExtract 1.7.2 used one worked example, one pass and our requested claim attributes. AWS lexical graph 3.21.0 used its proposition and topic prompts and native parser. Ontology Anything used the archived `grounded_v17` strict path with our study-specific schema. The [public example](../kit/oa-schema.general.json) uses a different vocabulary and did not generate these results. We used the same model family across the comparison. We did not test the vendors’ default hosted stacks or provide identical prompts.
- **Review.** Two separate GPT-6.2 Sol medium sessions judged 206 anonymous groups each, including the historical controls. Up to four records appeared first, ranked by word overlap with the target and source excerpt, giving extra weight to rarer terms and the target wording, with a length adjustment. Full groups and source blocks remained available. Record structure could reveal a system. We locked the judgments before matching them to names. The two AI reviewers agreed on 187/206 labels and every positive decision about complete recovery with joins. They share a model family. No clinician adjudicated these results.
- **Disagreements.** Seventeen of the original 19 disagreements concerned an explicit limitation versus silence. One concerned an unsupported inference versus silence and one concerned a single record versus a join. We kept both votes.
- **New audits.** Two fresh GPT-6.2 Sol medium sessions received separately shuffled packets without tool labels or prior judgments. Both inspected the joins, the sampled records and the two query results per arm. Record shape and repeated examples could give away the system. These are paired AI judgments, with no independent human review. The original comparison and the follow-up use different rubrics.
- **Original extraction cost.** The 31 LangExtract calls cost an estimated $0.0451 and the 62 AWS extraction calls $0.0583, based on recorded token usage and [Luna list prices](https://developers.openai.com/api/docs/models/gpt-6-luna). The combined $0.1034 covers the original LangExtract and AWS model calls. The follow-up audits used the archives with no additional paid API calls. The estimate excludes historical runs, engineering, review and production infrastructure.
- **Fresh extraction round.** Two separate GPT-6.2 Sol medium sessions agreed on 298 of 324 anonymous group labels. We offered the three highest-ranked records first, with full groups and sources available. We locked votes before decoding. Seven views came from six workflows, since the two LangExtract views share a first pass. Missing outputs earn zero on the full set. The 19 shared positives include successful empty exports. We assessed the final wording of the EDC adaptation, leaving canonical ID accuracy untested. We reused known questions throughout.
- **Fresh extraction cost.** The 381 calls added an estimated $0.3018 at the same published rates, including cached input discounts. This covers all six workflows, including stages that produced unusable output. We made no additional paid calls for evaluation.
- **Fresh extraction parameters.** Luna ran with reasoning effort set to none and no explicitly set temperature, top-p or seed. Output limits were 8,192 tokens per call except for Claimify (4,096) and EDC (6,144). ORCA used strict JSON Schema. Ontology Anything used a supplied ontology and local verification with the API schema’s strict flag off. AWS, LangExtract and both adaptations used no provider-enforced schema. We cannot assign the adaptations’ formatting failures to a single setting.
- **Separate 20-page study.** Luna ran at medium effort with an 8,192-token cap on 145 blocks and one routed request. One reviewer designed the questions and graded the responses. The later review of joins used only the originally cited records.
- **Review access and calibration.** The previews were navigation aids. Readers could open local files with the full groups. We have no complete log of how often they did so. Overlap ranking can favor wording similar to the question. Two additional GPT-6.2 Sol medium sessions each read 177 cases, including the 85 singles, the 25 assemblies and the 67 calibration cases. They saw up to four records first for the archived comparisons and all cited records for the 25 assemblies. We locked both ballots before matching identities. The 41 controls deliberately represent rare labels. Agreement measures consistency within one model family. Human accuracy remains unmeasured.
- **Paired settings test.** Two separate GPT-6.2 Sol medium sessions each read 402 anonymous groups (394 setting comparisons and eight primary or fallback groups) in two separately shuffled packets. They agreed on 358 labels. We locked their votes before matching names. Reviewers could open the full local groups alongside a top-three preview. Empty completed graphs stayed in the analysis. We used one run per setting, so a difference between runs can reflect sampling variation. The sources and questions were familiar. The 534 calls added an estimated $0.4733, including seven incomplete responses. We made no paid retries.
- **Our interest.** We build ORCA and designed the claim-first workflow. We also prepared two proposed fixes for Ontology Anything. The comparison used an earlier unpatched revision.
