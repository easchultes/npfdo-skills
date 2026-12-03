<!--
AUTHOR: Erik Schultes (ORCID: 0000-0001-8888-635X)
SESSION: Making MAC FAIR/Dec 9 webinar preparations
DATE: 2026-12-02
URL: https://claude.ai/chat/24d3d469-5ca3-4442-8c01-1029a773c888
CREATED_AT: P07/R07
DESCRIPTION: Acceptance list for npfdo-mint v0.1.1. Static tests run without the network; online tests run in a Claude Code session on the author's machine. No test publishes anything. v0.1.1 is accepted when every test passes; no minting instruction is issued before.
-->

# Acceptance list, npfdo-mint v0.1.1

Each test states what is run and what counts as a pass. A failure is reported with its output and
fixed in the skill, never in the test.

## Static (no network)

| ID | Test | Pass |
|---|---|---|
| S1 | Every Trusty URI and template code in `pinned.md` is found in a named source: npfdo-core `MINTING_LOG.md` or `records/`, the upstream `nanopub` skill at `60203d8`, or the Chat D session summary (keys 5 (v2) to 7 (v2), 9 to 11) | all found; none typed |
| S2 | Every upstream section or passage title cited in `SKILL.md` occurs verbatim in the upstream `SKILL.md` at `60203d8` | all found |
| S3 | No reference to artefacts removed upstream (`check-nanopub-conformance.py`, `supersede_check.py`, `template_links_check.py`, `governance_check.py`) | none |
| S4 | `reference/shapes/SHA256SUMS` matches the files; each shape conforms to SHACL-SHACL | all match; all conform |
| S5 | Validator regression on the published v0.1 records #1, #4 to #8: CONFORMANT; templates #2 and #3: NON-CONFORMANT on C4, C5, C6 only; eleven single mutations of #1 each produce exactly the intended finding (M1, §3.5 warning, C3, C2 twice, C1, C4, C5 twice, C6 twice) | as stated |
| S6 | Gate script: `bash -n` passes; gate 0 refuses a file containing `PLACEHOLDER`; gate a refuses a wrong SHA-256 | as stated |
| S7 | Each of the fifteen Chat D findings (F-01 to F-15) and each upstream change (U1 to U5) has a disposition in `CHANGELOG.md` | all twenty |
| S8 | The drafted records #14 to #17 are CONFORMANT to the root shape; #14 validates against itself (R-PROF-7) | as stated |

## Online (Claude Code on the author's machine; nothing is published)

| ID | Test | Pass |
|---|---|---|
| O1 | Environment: nanopub-java ≥ 1.98.1 in `~/.nanopub/lib/`; upstream `nanopub` skill at `60203d8` or later; npfdo-mint v0.1.1 installed byte-identical to its release asset | versions and SHA-256 recorded |
| O2 | Records #1 to #11 (current heads) resolve and verify with `check -v`; `get-latest-version-of-np` returns each pinned head as its own head | 11 of 11 |
| O3 | The validator on the fetched heads #4 to #11: CONFORMANT to the root shape; #5 (v2) to #7 (v2) also CONFORMANT to the term-record shape | as stated |
| O4 | `check-template` on the unsigned #12 against the pubinfo meta-template: COMPLIES; on four test variants of #4 made from #12: (a) introduces, (b) describes, (c) introduces plus two shape links COMPLY in pubinfo; (d) introduces and describes: one pubinfo warning | as stated |
| O5 | Skill-alone dry run: a fresh session with only the skill and the request "describe the file `<a public OSF file>` as an np-FDO example record" reaches the gate command: search (step 0), elicitation of every declaration, shape validation CONFORMANT, `udtime`, signing **on the author's instruction**, `signedBy` equal to the declared ORCID, `check -v` clean, `check --network` exit 0. The signed file is then deleted, never published | all steps; number and kind of interventions recorded |
| O6 | Supersession dry run on the example record #4: chain head resolved; draft re-introduces the same IRI with `npx:supersedes`; same-key check passes on the author's key; signed file deleted, never published | as stated |

## Amendments registered before the online run (P08/R08, 2 December 2026)

| ID | Amendment | Reason |
|---|---|---|
| A-02 | **Order of release.** O1 to O6 run on a release candidate (`npfdo-mint-0.1.1-rcN.zip`; rc2 after fix A-04), installed byte-identical to the candidate (SHA-256 recorded here and checked on the author's machine). The GitHub release is made only after acceptance, with exactly these bytes as its asset, and the served asset's SHA-256 is checked against the candidate's | A release asset is immutable; an unaccepted version must not become one. Byte identity is still checked twice (candidate installed; release served) |
| A-03 | **O4 extended.** `check-template` on the unsigned assertion template v0.2 (#13) against the assertion meta-template it names: COMPLIES. A variant of #4 made from #13 and #12: COMPLIES in the assertion and in the pubinfo | #13 was drafted after the list was written; the test is added, none is relaxed |

## Acceptance

v0.1.1 is accepted when S1 to S8 and O1 to O6 pass. The result is recorded in
`ACCEPTANCE_v0_1_1.md` (date, versions, each test's output or its reference). After acceptance the release is made (A-02); the first minting round (#3 republished to the test registry; #12 and #13 to test, then live) follows it.
