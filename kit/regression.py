import copy
import initial_rules as initial
import expanded_rules as fixed
import historical_rules as old

def check():
    sentence="In unblinded assessments, the observed success rates for the Bellafill group were 48/78 (61.5%) at 9 months and 58/82 (70.7%) at 12 months."
    idx=initial.Index()
    fixed.bounded(idx,sentence,"one")
    a,b=old.evaluate(idx),fixed.evaluate(idx)
    assert a==b and b["exact_slots"]["H08"]==2
    saved=copy.deepcopy(b)
    fixed.bounded(idx,sentence,"two")
    assert a!=saved and b==saved
    fresh=fixed.evaluate(idx)
    assert fresh==old.evaluate(idx) and fresh!=saved
    for slot in fresh["targets"]["H08"].values():
        assert [e["pointer"] for e in slot["evidence"]]==["one","two"]
        slot["evidence"].clear()
    assert fixed.evaluate(idx)==old.evaluate(idx)==a
    print("Historical mutation reproduced. Snapshot isolation and reverse mutation checks passed.")
