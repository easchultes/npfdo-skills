<!--
AUTHOR: Erik Schultes (ORCID: 0000-0001-8888-635X)
SESSION: Making MAC FAIR/Dec 9 webinar preparations
DATE: 2026-12-02
URL: https://claude.ai/chat/24d3d469-5ca3-4442-8c01-1029a773c888
CREATED_AT: P07/R07 (block 1 results at P77/R77)
DESCRIPTION: Acceptance record for npfdo-mint v0.1.1 against reference/acceptance.md. Static part (S1 to S8) complete; online part: O2 to O4 pass (block 1, 2 December), O1 partly, O5 and O6 pending (block 2).
-->

# Acceptance record, npfdo-mint v0.1.1

**Status.** Static tests S1 to S8: **pass** (one fix, A-01, applied to the skill during the run). Online tests: O2, O3 and O4 pass (block 1); O1 partly; O5, O6 and the rest of O1 pending (block 2). v0.1.1 is not accepted until O1 to O6 pass; no minting instruction is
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

## Online run, part 1 (block 1 v0.2, 2 December 2026, 21:54 to 22:45 UTC, author's Mac)

| Item | Value |
|---|---|
| Tools | nanopub-java 1.102.1 (jar SHA-256 `e40d0e76…13e1`); OpenJDK 21.0.12.1; pySHACL 0.40.2 and rdflib 7.6.0 in a private environment (`.venv`) |
| Evidence | `block01_out.zip` (72 files), verified in this chat against the values reported during the run |

| ID | Result | Evidence |
|---|---|---|
| O1 (versions) | **pass** for nanopub-java (1.102.1 ≥ 1.98.1). **Finding:** the installed nanopub skill is upstream `fac74eb` (`SKILL.md` SHA-256 `8adb66ee…62bf`), not `60203d8`; it is updated at the start of block 2, before the install half of O1 | `out/00_env.txt` |
| O2 | **pass.** Eleven heads fetched; `check -v`: 11 signed and trusty, exit 0 (the only ISSUES line is the jar's age notice for records older than one hour); each head is its own latest version | `out/02b_core_fetch.txt`, `out/03b_core_check.txt`, `out/05b_core_latest.tsv` |
| O3 | **pass.** #4, #5 (v2) to #11 CONFORMANT to the root shape; #5 (v2) to #7 (v2) CONFORMANT to root and term-record shapes; no violations, no warnings. Regression S5 repeated on the author's machine: PASS | `out/03b_validate_*.txt`, `out/08d_s5.txt` |
| O4 | **pass after fix A-04.** #12 COMPLIES with the pubinfo meta-template `RA4o9JqS…` (still the head). The four variants of #4 made from #12 failed only on the timestamp datatype, caused by the obsolete creation-date template `RALmzq…` they inherited; with that link removed all four COMPLY. Variant (d) (both identity links) gives no warning: the template tolerates both, and C5 enforces one referent IRI | `out/08b_tpl.txt`, `out/08c_variants.txt`, `out/08c_variants_r2.txt` |

Further findings recorded for the drafts, not the skill:
- the assertion meta-template `RAgeON_v…` was superseded on 2026-12-02 by `RAsEoQ5Q…` (backward compatible); #13 now names it (`out/09_meta_head.txt`, `out/meta/`);
- the shape drafts named template #2, whose closed type list rejects `sh:NodeShape`, and linked `RALmzq…`; both corrected (#13 named, link removed);
- `python3 -I` ignores user-installed libraries; every block now uses a private environment.

## Online run, part 2 (pending)

O1 (install half), O4 for #13 (A-03), O5 and O6 run in block 2 on release candidate rc2 (rc1 plus fix A-04).
