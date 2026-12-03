# AUTHOR: Erik Schultes (ORCID: 0000-0001-8888-635X)
# SESSION: Making MAC FAIR/Dec 9 webinar preparations
# DATE: 2026-12-02
# URL: https://claude.ai/chat/24d3d469-5ca3-4442-8c01-1029a773c888
# CREATED_AT: P07/R07
# DESCRIPTION: Acceptance test S5 for npfdo-mint v0.1.1: validator regression on the published v0.1 records and eleven single mutations of record #1.
# Usage: python3 -I s5_regression.py <npfdo-core/records> <validator.py> <root.ttl> <mutation-dir>
import sys, json, subprocess, pathlib, re
REC, VAL, ROOT, OUT = map(pathlib.Path, sys.argv[1:5])
def check(f):
    r = subprocess.run([sys.executable, "-I", str(VAL), str(f), str(ROOT), "--json"], capture_output=True, text=True)
    o = json.loads(r.stdout)
    tag = lambda m: (m or "").split(":")[0]
    return o["verdict"], sorted(tag(x["message"]) for x in o["findings"] if x["severity"].endswith("Violation")), \
           sorted(tag(x["message"]) for x in o["findings"] if x["severity"].endswith("Warning"))
ok = True
for n, exp in [("01-specification-record", "conformant"), ("04-example-record", "conformant"),
               ("05-term-FDORecord", "conformant"), ("06-term-SlideDeck", "conformant"),
               ("07-term-Skill", "conformant"), ("08-conference-record", "conformant"),
               ("02-assertion-template", "C4 C5 C6"), ("03-pubinfo-template", "C4 C5 C6")]:
    v, viol, warn = check(REC / f"{n}-signed.trig")
    got = v if exp == "conformant" else " ".join(sorted(set(viol)))
    good = (v == "conformant") if exp == "conformant" else (v != "conformant" and got == exp)
    ok &= good; print(f"{'PASS' if good else 'FAIL'}  {n:28s} expected {exp:12s} got {v} {viol} warnings={warn}")
src = (REC / "01-specification-record-signed.trig").read_text()
LIC = "    dct:license <https://creativecommons.org/licenses/by/4.0/>;\n    spdx:checksum"
muts = [
 ("M1",   "M1",   [], LIC, "    spdx:checksum"),
 ("W35",  None,   ["§3.5"], "    dcat:accessURL <https://github.com/easchultes/npfdo-core/blob/b400634b543f2205b6da411886a4cd2a76bc9053/npfdo_core_spec_v0_1_d8.md>;\n", ""),
 ("C3",   "C3",   [], "prov:wasAttributedTo orcid:0000-0001-8888-635X", 'prov:wasAttributedTo "Erik Schultes"'),
 ("C2a",  "C2",   [], '    rdfs:label "np-FDO core specification"@en;\n', ""),
 ("C2b",  "C2",   [], 'rdfs:label "np-FDO core specification"@en;', 'rdfs:label "np-FDO core specification"@en, "np-FDO core spec"@en;'),
 ("C1",   "C1",   [], "<https://w3id.org/npfdo/spec/core> a bibo:Specification;\n", "<https://w3id.org/npfdo/spec/core> "),
 ("C4",   "C4",   [], "npx:hasNanopubType npfdo:FDORecord;", "npx:hasNanopubType npfdo:Other;"),
 ("C5a",  "C5",   [], "    npx:introduces <https://w3id.org/npfdo/spec/core>;\n", ""),
 ("C5b",  "C5",   [], "    npx:introduces <https://w3id.org/npfdo/spec/core>;\n", "    npx:introduces <https://w3id.org/npfdo/spec/core>;\n    npx:describes <https://example.org/other>;\n"),
 ("C6a",  "C6",   [], "  this: dct:conformsTo this:;\n    dct:created", "  this: dct:created"),
 ("C6b",  "C6",   [], "this: dct:conformsTo this:;", "this: dct:conformsTo <https://example.org/not-a-spec>;"),
]
OUT.mkdir(exist_ok=True)
for mid, ev, ew, a, b in muts:
    assert src.count(a) == 1, mid
    f = OUT / f"01-mut-{mid}.trig"; f.write_text(src.replace(a, b))
    v, viol, warn = check(f)
    good = (set(viol) == ({ev} if ev else set())) and (sorted(set(warn)) == ew if ev is None else True) \
           and (v != "conformant") == (ev is not None)
    ok &= good; print(f"{'PASS' if good else 'FAIL'}  mutation {mid:4s} expected {ev or 'warning '+str(ew):18s} got {v} {viol} warnings={warn}")
print("S5", "PASS" if ok else "FAIL")
