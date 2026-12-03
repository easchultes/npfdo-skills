<!--
AUTHOR: Erik Schultes (ORCID: 0000-0001-8888-635X)
SESSION: Making MAC FAIR/Dec 9 webinar preparations
DATE: 2026-12-03
URL: https://claude.ai/chat/24d3d469-5ca3-4442-8c01-1029a773c888
CREATED_AT: P07/R07 (block 1 results at P77/R77; block 2 and verdict at P129/R129)
DESCRIPTION: Acceptance record for npfdo-mint v0.1.1 against reference/acceptance.md. Static part (S1 to S8) complete; online part O1 to O6 pass (blocks 1 and 2, 2 and 3 December). Verdict: accepted.
-->

# Acceptance record, npfdo-mint v0.1.1

**Status.** Static tests S1 to S8: **pass** (one fix, A-01, applied to the skill during the run). Online tests O1 to O6: **pass** (blocks 1 and 2). **v0.1.1 is accepted** (rc2 bytes). Minting instructions follow the release; no minting instruction is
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

## Online run, part 2 (block 2 v0.2, 3 December 2026, 09:07 to 09:55 UTC, author's Mac)

| Item | Value |
|---|---|
| Candidate | `npfdo-mint-0.1.1-rc2.zip`, SHA-256 `830bd6f6…db76`, 26 794 bytes (rc1 plus fix A-04) |
| Dependency | nanopub skill updated to upstream `60203d8`: `SKILL.md` `65aab452…f734`, tree manifest `df19a1dd…0bf5`, 1936 files; the September copy (`fac74eb`) kept in `out/` |
| Tools | nanopub-java 1.102.1; pySHACL 0.40.2 and rdflib 7.6.0 in a private environment |
| Evidence | `block02_out.zip` (19 files), verified in this chat; the O5 session transcript (`O5_transcript.txt`) |

| ID | Result | Evidence |
|---|---|---|
| O1 (install) | **pass.** Installed tree identical to rc2, file by file | `out/0b_rc2_sha.txt`, `out/0b_install.txt` |
| O4, A-03 | **pass.** Assertion meta-template head `RAsEoQ5Q…` (superseded `RAgeON_v…` on 2 December, backward compatible); #13 COMPLIES; a variant of #4 made from #13 and #12 COMPLIES in both graphs | `out/01_*.txt` |
| O6 | **pass.** Chain head of #4 resolved (itself); successor keeps the referent IRI, adds `npx:supersedes`, changes only the description; shapes CONFORMANT before and after `udtime`; `check-template` COMPLIES; signed only on the author's word; same key as #4 (SHA-256 of the `npx:hasPublicKey` statement `b0244502…f52e` in both, checked by the agent and independently); `check -v` clean; `check --network` exit 0; gate command printed, not run; signed file deleted. The agent itself found that #4 exists only on the live network and that a test-network supersession is impossible under the same-network rule, and asked rather than chose (local dry run) | `out/O6_signed_copy_for_inspection.trig.txt`, `o6/` |
| O5 | **pass.** Fresh session, empty folder, one-sentence request for "ms Dataset 1.docx". The agent searched for existing records on both networks (none); read the file; elicited every declaration, refusing to accept a licence on the author's behalf and proposing (not choosing) identity and FAIA; consulted records #4 and #9, the specification and the repository unprompted; wrote the access status from the EU table (core §5.4); shapes CONFORMANT; `udtime`; signed on the author's word; `signedBy`, `check -v` and `check --network` clean; gate command printed, not run; signed file deleted. Checksum in the record equals block 1's independent measurement. **Interventions:** permission 1 (download to Claude Code's scratch folder, granted); declarations 9; decision 1 (classification of template #2's closed type list as "unpublished template", already settled by decision D2); **knowledge 0** | `out/O5_*` |

**Evidence files** for both runs, with their SHA-256 and the reasons for what is withheld: `acceptance/evidence/EVIDENCE.md`.

**Verdict.** S1 to S8 and O1 to O6 pass. **npfdo-mint v0.1.1 is accepted** as the rc2 bytes (`830bd6f6…db76`). Under A-02 the release is made with exactly these bytes, and the served asset's SHA-256 is checked against them.

**Observations (not blocking; for v0.1.2).**
1. The skill should state its tested library versions (pySHACL 0.40.2, rdflib 7.6.0) and recommend a private environment: `python3 -I` ignores user-installed libraries (block 1).
2. Template #2's closed type list flags every open type until #13 is published; the skill classifies the finding correctly but leaves the decision to the author. Resolved by signing round 1.
3. The key fingerprint `fbdab8f2…` recorded in npfdo Chat D is the SHA-256 of the public-key statement without its `npx:` prefix; with the prefix it is `b0244502…`. Same key.
4. Block 2's independent key check contained a faulty `sed`; corrected in the block file. A fault of the instructions, not of the skill.
