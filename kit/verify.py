"""Run with Python 3.10+ in the unmodified extracted data directory."""
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Run without -O to enable checks")
for line in (root / "SHA256SUMS").read_text().splitlines():
    digest, name = line.split("  ", 1)
    assert hashlib.sha256((root / name).read_bytes()).hexdigest() == digest, name

def config(name):
    return json.loads((root / name).read_text(encoding="utf8"))


schema = config("oa-schema.general.json")
types = {item["name"] for item in schema["entity_types"]}
relations = {r["name"]: (r["source"], r["target"]) for r in schema["relation_types"]}
assert len(types) == len(schema["entity_types"]) == 12
assert len(relations) == len(schema["relation_types"]) == 19
assert all(a in types and b in types for a, b in relations.values())
example = config("example.json")
nodes = example["entities"]
assert set(nodes.values()) <= types and example["edges"]
for a, predicate, b in example["edges"]:
    assert relations[predicate] == (nodes[a], nodes[b])
response = config("orca-response-format.json")["json_schema"]
assert response["strict"] is True
record = response["schema"]["properties"]["claims"]["items"]
claim = example["orca_response"]["claims"][0]
assert set(claim) == set(record["required"]) == set(record["properties"])
for field, rule in record["properties"].items():
    if "enum" in rule:
        assert claim[field] in rule["enum"]
assert claim["quotes"] and all(q in example["text"] for q in claim["quotes"])
print("Verified generic schema, edge directions, ORCA example fields and quote.")

import initial_rules as initial
import expanded_rules as expanded


def read(name):
    with (root / (name + ".csv")).open(encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


votes = read("repeat_votes")
figures = read("figures")
assert [(int(r["count"]),int(r["denominator"])) for r in figures if r["figure"]=="1"] == [(247,730),(591,620)]
expected = dict(oa_none=[9,8,15,3], oa_medium=[18,18,17,10], lx_one=[35,36,33,33],
                lx_three=[34,33,34,31], aws=[35,36,36,35], orca=[35,36,34,34])
assert len(votes) == 228
changes = read("turnover")
assert len(changes) == 38
for arm, counts in expected.items():
    pool = [r for r in votes if r["workflow"] == arm]
    assert len(set(r["question"] for r in pool)) == len(pool) == 38
    hits = [{r["question"] for r in pool if len(r[k]) == 2 and set(r[k]) <= set("SE")}
            for k in ("run1","run2","run3")]
    result = [len(h) for h in hits] + [len(set.intersection(*hits))]
    print(arm, result)
    assert result == counts
    histogram = Counter(sum(r["question"] in h for h in hits) for r in pool)
    assert [histogram[i] for i in range(4)] == [int(r["count"]) for r in figures
                                               if r["figure"] == "3" and r["series"] == arm]
    if arm == "oa_medium":
        for r in changes:
            for i in range(2):
                assert (r["run"+str(i+1)] == "credited") == (r["question"] in hits[i])
            assert r["set"] == ("neither","lost","gained","both")[
                int(r["question"] in hits[0]) + 2 * int(r["question"] in hits[1])]
assert Counter(r["set"] for r in changes) == dict(both=11,lost=7,gained=7,neither=13)
assert {r["measure"]:int(r["count"]) for r in figures if r["figure"]=="2"} == Counter(r["set"] for r in changes)
assert sum(not {"length","no graph"}.intersection(r.values()) for r in changes)==23
for label, split in [("lost",[2,3,2]),("gained",[5,2,0])]:
    assert [sum(r["set"] == label and k in (r["run1"],r["run2"]) for r in changes)
            for k in ("not credited","length","no graph")] == split
lookup = read("lookup")
assert len({(r["export"],r["mode"]) for r in lookup}) == len(lookup) == 45
assert all(int(r["negative_checks"]) == 7 and int(r["unwanted_returns"]) == 0 for r in lookup)
for mode, counts in [("direct",[9,7,0,1]),("existing",[18,35,0,5]),("bounded",[18,49,1,7])]:
    fields = [(int(r["six_month_fields"]),int(r["later_fields"])) for r in lookup if r["mode"] == mode]
    assert [len(fields), 7*sum(any(f) for f in fields), sum(a==4 for a,b in fields),
            sum(b==2 for a,b in fields)] == counts
    assert [int(r["count"]) for r in figures if r["figure"]=="4" and r["series"]==mode] == [counts[1],7*len(fields)-counts[1]]
assert sum(int(r["count"]) for r in read("calibration")) == 67
assert sum(int(r["singles_before"]) for r in read("audit")) == 85
idx = initial.Index()
before = json.loads(json.dumps(expanded.evaluate(idx)))
expanded.bounded(idx, "In unblinded assessments, the observed success rates for the Bellafill group were 48/78 (61.5%) at 9 months and 58/82 (70.7%) at 12 months.", "demo")
after = expanded.evaluate(idx)
assert before["exact_slots"]["H08"] == 0 and after["exact_slots"]["H08"] == 2
assert after["negative_candidates"] == after["negative_returns"] == after["wrong_slots"] == 0
print("Verified hashes, votes, turnover, lookup totals, audit sizes and parser example.")

from regression import check
check()
