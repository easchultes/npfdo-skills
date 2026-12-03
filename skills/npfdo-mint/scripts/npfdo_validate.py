# AUTHOR: Erik Schultes (ORCID: 0000-0001-8888-635X)
# SESSION: Making MAC FAIR/Dec 9 webinar preparations
# DATE: 2026-12-01
# URL: https://claude.ai/chat/24d3d469-5ca3-4442-8c01-1029a773c888
# CREATED_AT: P02/R02 (revised P07/R07: assertion focus when C5 fails, acceptance test S5)
# DESCRIPTION: np-FDO validation harness (core §6): runs graph-specific SHACL node shapes on the three named graphs
#   of a record, the harness supplying graph and focus node. Shapes named <profile>#assertion, #provenance and
#   #pubinfo are targeted at the referent, the assertion-graph IRI and the nanopublication IRI respectively; shapes
#   with their own targets (materialisation, checksum) run on every graph. The shapes graph is itself validated
#   against SHACL-SHACL (pyshacl meta_shacl). Output: the endpoint's {verdict, findings} form.
# Usage: python3 -I npfdo_validate.py <record.trig> <shapes.ttl> [<shapes.ttl> ...] [--json]
import sys, json
from rdflib import Dataset, Graph, URIRef, Namespace, RDF
from pyshacl import validate

NP = Namespace("http://www.nanopub.org/nschema#")
NPX = Namespace("http://purl.org/nanopub/x/")
SH = Namespace("http://www.w3.org/ns/shacl#")

def load_record(path):
    ds = Dataset(); ds.parse(path, format="trig")
    graphs = {str(g.identifier): g for g in ds.graphs()}
    head = next((g for g in graphs.values() if (None, NP.hasAssertion, None) in g), None)
    if head is None: raise SystemExit(f"{path}: no head graph")
    np_iri = next(head.subjects(RDF.type, NP.Nanopublication))
    parts = {k: str(head.value(np_iri, p)) for k, p in
             (("assertion", NP.hasAssertion), ("provenance", NP.hasProvenance), ("pubinfo", NP.hasPublicationInfo))}
    return np_iri, {k: graphs[v] for k, v in parts.items()}, parts

def run(record, shape_files):
    np_iri, g, parts = load_record(record)
    shapes = Graph()
    for f in shape_files: shapes.parse(f, format="turtle")
    referents = set(g["pubinfo"].objects(np_iri, NPX.introduces)) | set(g["pubinfo"].objects(np_iri, NPX.describes))
    # C5 reports a referent count other than one. To keep findings at their root cause, the assertion shapes
    # then target only the linked IRIs that the assertion graph describes (all of them if it describes none).
    if len(referents) > 1:
        described = {r for r in referents if (r, None, None) in g["assertion"]}
        referents = described or referents
    focus = {"assertion": referents, "provenance": {URIRef(parts["assertion"])}, "pubinfo": {np_iri}}
    findings, verdict = [], "conformant"
    for part in ("assertion", "provenance", "pubinfo"):
        sg = Graph(); sg += shapes
        for s in set(shapes.subjects(RDF.type, SH.NodeShape)):
            if str(s).endswith("#" + part):
                for fnode in focus[part]: sg.add((s, SH.targetNode, fnode))
        data = Graph(); data += g[part]
        conforms, rg, _ = validate(data, shacl_graph=sg, meta_shacl=True, advanced=True, allow_warnings=True)
        for r in rg.subjects(RDF.type, SH.ValidationResult):
            sev = str(rg.value(r, SH.resultSeverity)).split("#")[-1]
            msg = rg.value(r, SH.resultMessage)
            findings.append({"graph": part, "severity": sev, "focus": str(rg.value(r, SH.focusNode)),
                             "path": str(rg.value(r, SH.resultPath)), "message": str(msg) if msg else "",
                             "shape": str(rg.value(r, SH.sourceShape))})
            if sev == "Violation": verdict = "non-conformant"
    return {"record": record, "nanopub": str(np_iri), "referents": [str(r) for r in referents],
            "verdict": verdict, "findings": findings}

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--json"]
    out = run(args[0], args[1:])
    if "--json" in sys.argv: print(json.dumps(out, indent=1)); sys.exit(0)
    v = sum(f["severity"] == "Violation" for f in out["findings"]); w = sum(f["severity"] == "Warning" for f in out["findings"])
    print(f"{out['verdict'].upper():15s} violations={v} warnings={w}  {out['record'].split('/')[-1]}")
    for f in out["findings"]:
        print(f"   [{f['severity']}] {f['graph']}: {f['message'] or f['shape']} (focus {f['focus'][-40:]})")
