<!--
AUTHOR: Erik Schultes (ORCID: 0000-0001-8888-635X)
SESSION: Making MAC FAIR/Dec 9 webinar preparations
DATE: 2026-12-02
URL: https://claude.ai/chat/24d3d469-5ca3-4442-8c01-1029a773c888
CREATED_AT: P07/R07
DESCRIPTION: Acceptance record for npfdo-mint v0.1.1 against reference/acceptance.md. Static part (S1 to S8) complete; online part (O1 to O6) pending, to be run in Claude Code on the author's machine.
-->

# Acceptance record, npfdo-mint v0.1.1

**Status.** Static tests S1 to S8: **pass** (one fix, A-01, applied to the skill during the run). Online
tests O1 to O6: **pending**. v0.1.1 is not accepted until O1 to O6 pass; no minting instruction is
issued before.

## Static run

| Item | Value |
|---|---|
| Date | 2026-12-02 |
| Where | Claude.ai workspace (no network to w3id, registries, OSF or Maven) |
| Tools | Python 3, pySHACL 0.40.2, rdflib 7.6.0, GNU bash |
| Sources | npfdo-core at `bff8cd8` (records #1 to #8, `MINTING_LOG.md`); upstream `nanopub` skill at `60203d8`; npfdo Chat D transcript (source extract `chatD_gate_lines.txt`) |
| Working copy | `npfdo-skills`, branch `v0.1.1`, uncommitted |

| ID | Result | Evidence |
|---|---|---|
| S1 | **pass.** All 19 Trusty URIs in `pinned.md` found in a named source: 13 in npfdo-core (`MINTING_LOG.md` or `records/`) or the upstream skill, 6 (Chat D heads #5 (v2) to #7 (v2), #9 to #11) in the plain-terminal gate output pasted in Chat D. The three further codes in the drafts (`RA4o9JqS…`, `RAKc76yH…`, `RAiRsB2Y…`) are found in the upstream skill | `chatD_gate_lines.txt`; script output in the session |
| S2 | **pass.** Eight cited upstream titles and the cited step numbers (4, 7) occur verbatim in the upstream `SKILL.md`; the pinned passage "Supersedes previous version" occurs twice | as above |
| S3 | **pass.** The four removed artefacts are named only in `acceptance.md` (the test itself) and in the `CHANGELOG.md` disposition of U1; no operative reference | as above |
| S4 | **pass.** `sha256sum -c SHA256SUMS`: three files OK. Each shape conforms to SHACL-SHACL (pySHACL `meta_shacl`); a negative control (`sh:minCount "x"`) is rejected | as above |
| S5 | **pass after fix A-01.** Records #1, #4 to #8 CONFORMANT; templates #2 and #3 NON-CONFORMANT on C4, C5, C6 only; eleven mutations of #1 each give exactly the intended finding. First run: mutation C5b (a second referent by `npx:describes`) also gave C1 and C2 on the undescribed IRI. Fixed in the validator (A-01, `CHANGELOG.md`); the test was not changed | `s5_regression.py`; 20 PASS lines |
| S6 | **pass.** `bash -n` clean; gate 0 refuses draft #14 (line 64, placeholder for #12); gate a refuses a wrong SHA-256; with the right SHA-256, gate b refuses a file the jar cannot verify; an unknown target is refused | as above |
| S7 | **pass.** U1 to U5 and F-01 to F-15 each have a disposition in `CHANGELOG.md` (20 of 20) | as above |
| S8 | **pass.** Drafts #14 to #17 CONFORMANT to the root shape; #15 carries one warning, its SHA-256 still being a placeholder. #14 materialises `root.ttl` (checksum `f78fb6f2…739d`, equal to `SHA256SUMS`) and conforms to it (R-PROF-7). Informative: the v1 term records #5 to #7 also conform to the term-record shape | as above |

## Online run (pending)

O1 (versions half), O2, O3 and O4 are steps 0, 2b, 3b, 5 and 8c of Claude Code block 1 v0.2, which is
read-only. O1 (install half), O5 and O6 need the v0.1.1 release and the author's signing key; they form
block 2, issued after block 1 has returned.
