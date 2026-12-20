"""Check the early examples and one exact spacing example, using integers."""
import json
from pathlib import Path
from verify100 import check, verify, turns
from sparse import construct

rows = json.loads(Path(__file__).with_name("history.json").read_text(encoding="utf-8"))
check([r["n"] for r in rows] == [77, 85, 87, 89, 91, 93, 95])
for r in rows:
    n, p = r["n"], int(r["p"])
    w = verify(n, p)
    check(len(w) == r["length"] and max(w) == r["H"] == 5)
    prefix = ""
    for block in r["pattern"].split(","):
        digit, _, count = block.partition("*")
        prefix += digit*int(count or "1")
    check(prefix == r["prefix"] and "".join(map(str,w)).startswith(prefix))
    print(n, len(w), max(w), turns(p,7**n), r["pattern"])
_, w = construct(415)
positions = [i+1 for i, x in enumerate(w) if x == 6]
check(len(w) == 1310 and positions == [163,327,492,655,819,984,1148])
print("PASS: 7 early examples, exact spacing at 415")
