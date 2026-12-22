"""Check the archived analysis and all display tables offline."""
import csv
from pathlib import Path
import re
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parent
subprocess.run([sys.executable, "-B", "verify.py"], cwd=root/"kit", check=True)
source = (root/"docs/appendix.md").read_text(encoding="utf8")
sections = {re.sub("[^a-z0-9 -]", "", h.lower()).replace(" ", "-"): f"A{i:02}"
            for i,h in enumerate(re.findall("^## (.+)",source,re.M),1)}

def label(m):
    text, target = m.groups()
    return (sections[target[1:]]+" · " if target.startswith("#") else "") + text

tables = re.findall(r"(?m)(?:^\|.*\|\n)+",source)
assert len(tables)==len(list((root/"tables").glob("T*.csv")))==35
total=0
for i,table in enumerate(tables,1):
    expected=[[re.sub(r"\[([^\]]+)\]\(([^)]+)\)",label,x.strip()).replace("**","").replace(chr(96),"")
               for x in line.strip("|").split("|")] for line in table.splitlines()]
    del expected[1]
    with (root/f"tables/T{i:02}.csv").open(encoding="utf8",newline="") as f:
        actual=list(csv.reader(f))
    assert actual==expected and all(len(r)==len(actual[0]) for r in actual),i
    total+=len(actual)-1
print(f"Verified 35 tables with {total} data rows.")
