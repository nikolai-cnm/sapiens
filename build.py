#!/usr/bin/env python3
"""Bygger index.html ud fra data/k*.json og skabelon.html. Stopper ved fejl i data."""
import json, pathlib, sys

rod = pathlib.Path(__file__).parent
SLAGS = {"Historie", "Eksempel", "Taktik"}
fejl, kapitler = [], []
for f in sorted((rod / "data").glob("k*.json")):
    k = json.loads(f.read_text(encoding="utf-8"))
    kapitler.append(k)
    for felt in ("nr", "t", "orig", "essence", "forklaring", "items"):
        if not k.get(felt) and k.get(felt) != 0:
            fejl.append(f"{f.name}: mangler {felt}")
    raa = json.dumps(k, ensure_ascii=False)
    for tegn in "—–<>":
        if tegn in raa:
            fejl.append(f"{f.name}: indeholder {tegn}")
    for i in k["items"]:
        if i.get("k") not in SLAGS or not i.get("t") or not i.get("text"):
            fejl.append(f"{f.name}: ugyldig post {i.get('t')}")
        if i.get("k") == "Taktik" and not (i.get("trin") and i.get("citat")):
            fejl.append(f"{f.name}: taktik uden trin eller citat: {i.get('t')}")
if fejl:
    sys.exit("\n".join(fejl))
kapitler.sort(key=lambda k: k["nr"])
data = json.dumps(kapitler, ensure_ascii=False, indent=1)
html = (rod / "skabelon.html").read_text(encoding="utf-8").replace("/*DATA*/[]", data)
(rod / "index.html").write_text(html, encoding="utf-8")
n = lambda t: sum(1 for k in kapitler for i in k["items"] if i["k"] == t)
print(f"{len(kapitler)} kapitler, {n('Historie')} historier, {n('Eksempel')} eksempler, {n('Taktik')} taktikker")
