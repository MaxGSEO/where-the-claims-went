"""Frozen expanded Bellafill rules. No I/O."""
import re
import initial_rules as prior

RATE, GROUP, NUMBER = prior.RATE, prior.GROUP, prior.NUMBER
SCOPE = r"(?P<scope>unblinded|blinded)"
P = rf"\(p\s*=\s*(?P<p>{NUMBER})\)"
SINGLE = (
    rf"The observed (?P<month>\d+)-month success rate was (?P<rate>{RATE}) in the (?P<group>{GROUP}) group\.",
    rf"In {SCOPE} assessments, the (?P<group>{GROUP}) group's observed responder rate at (?P<month>\d+) months was (?P<rate>{RATE})\.",
    rf"In {SCOPE} assessments at (?P<month>\d+) months, the observed success rate for the (?P<group>{GROUP}) group was (?P<rate>{RATE})\.",
    rf"The (?P<group>{GROUP}) group had an observed success rate of (?P<rate>{RATE}) at (?P<month>\d+) months\.",
    rf"The (?P<group>{GROUP}) group's observed success rate in {SCOPE} assessments at (?P<month>\d+) months was (?P<rate>{RATE})\.",
)
SERIES = (
    rf"In {SCOPE} assessments, the observed success rates for the (?P<group>{GROUP}) group were (?P<first>{RATE}) at (?P<month1>\d+) months and (?P<second>{RATE}) at (?P<month2>\d+) months\.",
    rf"In {SCOPE} assessments, the observed success rates for the (?P<group>{GROUP}) group at (?P<month1>\d+) and (?P<month2>\d+) months were (?P<first>{RATE}) and (?P<second>{RATE}), respectively\.",
    rf"The observed success rates in {SCOPE} assessments at (?P<month1>\d+) and (?P<month2>\d+) months for the (?P<group>{GROUP}) group were (?P<first>{RATE}) and (?P<second>{RATE})\.",
)
FULL_COMPARISON = (
    rf"At (?P<month>\d+) months, the observed success rate was (?P<first>{RATE}) in the (?P<group>{GROUP}) group, significantly higher than the (?P<second>{RATE}) rate in the (?P<other>{GROUP}) group {P}\.",
    rf"At (?P<month>\d+) months, the observed success rate in the (?P<group>{GROUP}) group was (?P<first>{RATE}) and was significantly higher {P} than the (?P<other>{GROUP}) group's (?P<second>{RATE})\.",
    rf"Observed success rate at (?P<month>\d+) months in the (?P<group>{GROUP}) group was (?P<first>{RATE}) and significantly higher {P} than in the (?P<other>{GROUP}) group (?P<second>{RATE})\.",
)
COMPARISON = (
    rf"At (?P<month>\d+) months, the (?P<group>{GROUP}) group's (?:observed )?success rate was significantly higher than the (?P<other>{GROUP}) group's(?: success rate)? {P}\.",
    rf"The observed success rate at (?P<month>\d+) months was significantly higher in the (?P<group>{GROUP}) group than in the (?P<other>{GROUP}) group {P}\.",
)
EXPECTED = {"H07": ("56/87 (64%)", "15/46 (33%)", "higher", "0.0005"),
            "H08": ("48/78 (61.5%)", "58/82 (70.7%)")}


def first_match(patterns, value):
    return next((match for regex in patterns if (match := prior.pattern(regex, value))), None)


def bounded(index, raw, pointer):
    value = " ".join(raw.replace("’", "'").split())
    if match := first_match(SINGLE, value):
        index.rate(match["group"], int(match["month"]), match.groupdict().get("scope") or "",
                   match["rate"], pointer, "bounded dated rate")
    elif match := first_match(SERIES, value):
        for rate, month in (("first", "month1"), ("second", "month2")):
            index.rate(match["group"], int(match[month]), match["scope"], match[rate], pointer,
                       "bounded dated series")
    elif match := first_match(FULL_COMPARISON + COMPARISON, value):
        when = int(match["month"])
        index.comparison(match["group"], match["other"], when, match["p"], pointer,
                         "bounded dated comparison")
        if "first" in match.groupdict():
            index.rate(match["group"], when, "", match["first"], pointer, "bounded dated comparison")
            index.rate(match["other"], when, "", match["second"], pointer, "bounded dated comparison")

def native_aws_rows(reply):
    labels = {
        "SUCCESS_RATE": "HAS SUCCESS RATE",
        "HAS_TIME_POINT": "HAS TIME POINT",
        "HAS_ASSESSMENT_TYPE": "HAS ASSESSMENT TYPE",
        "HAS_HIGHER_SUCCESS_RATE_THAN": "HAS HIGHER SUCCESS RATE THAN",
        "P_VALUE": "HAS P VALUE",
    }
    for i, record in enumerate(reply.split("proposition:")[1:]):
        facts = []
        for line in record.splitlines()[1:]:
            cells = line.strip().split("|")
            if len(cells) != 3 or cells[1] not in labels:
                continue
            subject, predicate, value = cells
            facts.append({"subject": {"value": subject}, "predicate": {"value": labels[predicate]},
                          "object": {"value": value}})
        yield (f"/output (proposition {i})", {"facts": facts})


def native_lx_row(row):
    fields = (line.partition(": ") for line in row.splitlines()[1:])
    return {"attributes": {key.lower().replace(" ", "_"): value for key, sep, value in fields if sep}}

def evaluate(index):
    """Detach evidence and candidate collections from the evolving index."""
    from copy import deepcopy
    return deepcopy(_evaluate(index))


def _evaluate(index):
    queries, controls = prior.phase_queries()
    targets = {key: index.answer(query) for key, query in queries.items()}
    negatives = {key: index.answer(query) for key, query in controls.items()}
    return {
        "targets": targets,
        "negatives": negatives,
        "exact_slots": {
            key: sum(slot["value"] == expected for slot, expected in zip(
                answer.values(), EXPECTED[key], strict=True))
            for key, answer in targets.items()
        },
        "wrong_slots": sum(
            slot["value"] is not None and slot["value"] != expected
            for key, answer in targets.items()
            for slot, expected in zip(answer.values(), EXPECTED[key], strict=True)
        ),
        "negative_returns": sum(slot["value"] is not None for answer in negatives.values() for slot in answer.values()),
        "negative_candidates": sum(len(slot.get("candidates", {})) for answer in negatives.values() for slot in answer.values()),
    }

