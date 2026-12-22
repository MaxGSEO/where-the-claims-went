"""Frozen initial Bellafill rules. No I/O."""
import re
from collections import defaultdict

RATE = r"\d+\s*/\s*\d+\s*\(\d+(?:\.\d+)?%\)"
NUMBER = r"(?:\d+(?:\.\d+)?|\.\d+)"
GROUP = r"[A-Za-z][A-Za-z0-9 -]*?"
SINGLE = (
    rf"At (?P<month>\d+) months, the observed success rate "
    rf"(?:(?:in (?P<scope>unblinded|blinded) assessments) )?was "
    rf"(?P<rate>{RATE}) in the (?P<group>{GROUP}) group\.",
    rf"At (?P<month>\d+) months, the observed success rate "
    rf"in (?P<scope>unblinded|blinded) assessments for the (?P<group>{GROUP}) group "
    rf"was (?P<rate>{RATE})\.",
    rf"The observed success rate (?:in (?P<scope>unblinded|blinded) assessments )?"
    rf"at (?P<month>\d+) months (?:in|for) the (?P<group>{GROUP}) group "
    rf"was (?P<rate>{RATE})\.",
)
SERIES = (
    rf"(?P<scope>Unblinded|Blinded) assessments of the (?P<group>{GROUP}) group "
    rf"reported success rates of (?P<first>{RATE}) at (?P<month1>\d+) months and "
    rf"(?P<second>{RATE}) at (?P<month2>\d+) months\."
)
COMPARISON = (
    rf"At (?P<month>\d+) months, the observed success rate was (?P<first>{RATE}) "
    rf"in the (?P<group>{GROUP}) group, significantly higher than (?P<second>{RATE}) "
    rf"in the (?P<other>{GROUP}) group \(p\s*=\s*(?P<p>{NUMBER})\)\."
)

def normalized(value):
    return " ".join(value.casefold().split())

def group(value):
    return normalized(value).removesuffix(" group")

def pattern(regex, value):
    return re.fullmatch(regex, value, flags=re.IGNORECASE)

def month(value):
    match = pattern(r"(\d+) months?", value)
    return int(match[1]) if match else None

def scope(value):
    return normalized(value).removesuffix(" assessments")

def rate_key(who, when, assessment=""):
    return ("observed_success_rate", group(who), when, scope(assessment))

def compare_keys(who, other, when):
    suffix = (group(who), group(other), when)
    return ("higher_success_rate", *suffix), ("reported_p", *suffix)

class Index:
    def __init__(self):
        self.values = defaultdict(lambda: defaultdict(list))

    def add(self, key, value, pointer, rule):
        item = {"pointer": pointer, "rule": rule}
        if item not in self.values[key][value]:
            self.values[key][value].append(item)

    def rate(self, who, when, assessment, value, pointer, rule):
        if who and when is not None and pattern(RATE, value):
            self.add(rate_key(who, when, assessment), value, pointer, rule)

    def comparison(self, who, other, when, pvalue, pointer, rule):
        if who and other and when is not None:
            comparison, p_key = compare_keys(who, other, when)
            self.add(comparison, "higher", pointer, rule)
            if pattern(NUMBER, pvalue):
                self.add(p_key, pvalue, pointer, rule)

    def answer(self, query):
        answer = {}
        for label, key in query.items():
            candidates = self.values.get(key, {})
            if len(candidates) == 1:
                value, pointers = next(iter(candidates.items()))
                answer[label] = {"value": value, "evidence": pointers}
            else:
                answer[label] = {"value": None, "candidates": candidates}
        return answer

def aws_row(index, row, pointer):
    by_subject = defaultdict(lambda: defaultdict(set))
    for fact in row["facts"]:
        target = fact.get("object") or fact.get("complement")
        if target:
            by_subject[fact["subject"]["value"]][fact["predicate"]["value"]].add(target["value"])
    for who, facts in by_subject.items():
        def one(predicate):
            values = facts.get(predicate, ())
            return next(iter(values)) if len(values) == 1 else ""
        when = month(one("HAS TIME POINT"))
        assessments = facts.get("HAS ASSESSMENT TYPE", set()) or {""}
        if len(assessments) == 1:
            for literal in sorted(facts.get("HAS SUCCESS RATE", ())):
                index.rate(who, when, next(iter(assessments)), literal, pointer, "AWS facts")
        comparators = facts.get("HAS HIGHER SUCCESS RATE THAN", set())
        if len(comparators) == 1:
            index.comparison(who, next(iter(comparators)), when, one("HAS P VALUE"), pointer, "AWS facts")

def lx_row(index, row, pointer, parse):
    a = row["attributes"]
    relation = normalized(a.get("relation", ""))
    who = a.get("subject", "")
    when = month(a.get("timing", ""))
    literal = a.get("object", "")
    other = a.get("comparator", "")
    if relation in {
        "had observed success rate", "had observed success rate in unblinded assessments",
        "had observed success rate in blinded assessments",
    }:
        assessment = a.get("scope", "")
        index.rate(who, when, assessment, literal, pointer + "/attributes", "claim attributes")
    if relation == "had significantly higher observed success rate than":
        p = pattern(rf"p\s*=\s*({NUMBER})", a.get("statistical_significance", ""))
        index.comparison(who, other, when, p[1] if p else "", pointer + "/attributes", "claim attributes")
        attached = pattern(rf"([^:]+):\s*({RATE})", literal)
        if parse and other and attached and group(attached[1]) == group(other):
            index.rate(other, when, "", attached[2], pointer + "/attributes/object", "comparator-labelled literal")

def assertion(index, raw, pointer):
    value = " ".join(raw.split())
    for regex in SINGLE:
        if match := pattern(regex, value):
            index.rate(match["group"], int(match["month"]), match["scope"] or "",
                       match["rate"], pointer, "single dated rate")
            return
    if match := pattern(SERIES, value):
        for value_key, month_key in (("first", "month1"), ("second", "month2")):
            index.rate(match["group"], int(match[month_key]), match["scope"],
                       match[value_key], pointer, "explicit dated series")
    if match := pattern(COMPARISON, value):
        when = int(match["month"])
        index.rate(match["group"], when, "", match["first"], pointer, "dated comparison statement")
        index.rate(match["other"], when, "", match["second"], pointer, "dated comparison statement")
        index.comparison(match["group"], match["other"], when, match["p"], pointer, "dated comparison statement")

def phase_queries():
    higher, pvalue = compare_keys("Bellafill", "Control", 6)
    reversed_higher, reversed_p = compare_keys("Control", "Bellafill", 6)
    return {
        "H07": {
            "Bellafill at 6 months": rate_key("Bellafill", 6),
            "Control at 6 months": rate_key("Control", 6),
            "Bellafill versus Control at 6 months": higher,
            "Reported comparison p-value": pvalue,
        },
        "H08": {
            f"Bellafill at {m} months, unblinded": rate_key("Bellafill", m, "unblinded")
            for m in (9, 12)
        },
    }, {
        "later_control": {
            f"Control at {m} months, unblinded": rate_key("Control", m, "unblinded")
            for m in (9, 12)
        },
        "later_blinded": {
            f"Bellafill at {m} months, blinded": rate_key("Bellafill", m, "blinded")
            for m in (9, 12)
        },
        "unreported_time": {"Bellafill at 18 months": rate_key("Bellafill", 18)},
        "reversed": {"Control higher at 6 months": reversed_higher, "reported p": reversed_p},
    }

