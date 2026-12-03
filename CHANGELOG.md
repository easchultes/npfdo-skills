<!--
AUTHOR: Erik Schultes (ORCID: 0000-0001-8888-635X)
SESSION: Making MAC FAIR/Dec 9 webinar preparations
DATE: 2026-12-02
URL: https://claude.ai/chat/24d3d469-5ca3-4442-8c01-1029a773c888
CREATED_AT: P07/R07
DESCRIPTION: Changes to npfdo-mint, with the source of each change: the upstream nanopub skill, the npfdo Chat D acceptance ledger (F-01 to F-15), and the author's decisions.
-->

# Changelog

## npfdo-mint 0.1.1 (2 December 2026)

### Upstream changes (nanopub skill `fac74eb` → `60203d8`)

| ID | Upstream change | Effect on v0.1.0 | Disposition in v0.1.1 |
|---|---|---|---|
| U1 | `check-nanopub-conformance.py` removed (26 Nov); replaced by `check-template`, which checks all three graphs (nanopub-java ≥ 1.98.1) | Dependency broken | Step 4.3 uses `check-template`; findings reported, not gating (decision D2) |
| U2 | `udtime` before every `sign` | Step 2 timestamp superseded | Step 5 runs `udtime` then `sign`; step 2 writes any timestamp |
| U3 | Jar kept in `~/.nanopub/lib/` | Conflicted with hard rule 2 as worded | Hard rule 2 reworded: key files and `profile.yaml` are never read; running the jar from `~/.nanopub/lib/` is permitted |
| U4 | Supersede only on the network the predecessor is on; choose the network before signing | Conflicted with "test registry by default" for supersessions | Hard rule 6 and step 8.4: rehearsal on test only after the predecessor's signed file is republished there, with approval |
| U5 | `check --network` (≥ 1.98.0) checks links, including the supersedes target | Not used | Step 5: required exit 0, notes reported |

### Chat D acceptance findings (28 September 2026)

| ID | Finding | Severity | Disposition in v0.1.1 |
|---|---|---|---|
| F-01 | Jar origin and tested version not stated | minor | `pinned.md` §0; dependency versions in `SKILL.md` |
| F-02 | `pinned.md` cites local paths | moderate | All sources are Trusty URIs or public repository files |
| F-03 | #1 is the root exception to the pubinfo pattern, not named | minor | Named in `pinned.md` §1 |
| F-04 | Which activity `prov:wasGeneratedBy` denotes in a re-minted record is unsettled | moderate | Step 2: the minting of this record |
| F-05 | Expected findings for term records omit `rdfs:isDefinedBy`, `rdfs:seeAlso` | minor | Superseded: term records are validated by the term-record shape; template findings are explained, not listed in advance |
| F-06 | No log key for superseding records | minor | Step 7: `N (v2)` |
| F-07 | Type-specific slot list neither shipped nor pinned (major) | major | Step 1: the type's community shape (query R2) is the slot list; otherwise the starter slot list in npfdo-core; otherwise ask. Shapes for each type are published as needed (v0.2) |
| F-08 | `find-things` query fails; duplicate check incomplete | moderate | Step 0: query R1 as the fallback (`reference/queries.md`) |
| F-09 | Template #2's licence statement is non-repeatable and restricted | moderate | Licences are repeatable per materialisation (step 1); template #2 is replaced by assertion template v0.2 (#13); template findings do not gate |
| F-10 | Claude Code offers a blanket outside-read permission for the dependency | moderate | README: grant read access to the skills folder only |
| F-11 | Numbering beyond the §9 corpus undefined | minor | Step 7: next integer in npfdo-core; other corpora use their own prefix |
| F-12 | No same-key check compatible with hard rule 2 | moderate | Step 5: compare `npx:hasPublicKey` of the signed file with the predecessor's; discard on mismatch |
| F-13 | Chain-head resolution before superseding not referenced | minor | Step 8.1 and query R3 |
| F-14 | `pinned.md` stale after supersession; lacks #9 to #11 | minor | `pinned.md` §1 lists current heads, #5 (v2) to #11, and pending #12 to #17 |
| F-15 | Spec §9 presupposes a DOI deposit for #9 | minor (spec) | Deferred to np-FDO core v0.2 (name both routes in §9) |

### Decisions taken into the skill

| ID | Decision | Date | Where |
|---|---|---|---|
| D1 | `dct:conformsTo` repeatable: one specification-record value (C6), further values are shape records | 1 Dec | Step 2 |
| D2 | Types are open; profiles (shapes) validate; templates are construction aids and gate nothing | 2 Dec | Dependency, step 1, step 4 |
| D3 | Every record is validated against the root shape before signing | 1 Dec | Step 4.2, step 5 |
| D4 | Dependency ordering of batches belongs in npfdo-mint | 1 Dec | Step 9 |
| D5 | Access statements of core §5.4 on materialisations (`dct:accessRights`, `odrl:hasPolicy`, `dcat:accessService`) | 2 Dec | Step 1 |
| D6 | Shape IRIs under `https://w3id.org/npfdo/shapes/` | 2 Dec | `pinned.md` §4 |

### Fixes found by the static acceptance run

| ID | Finding | Test | Fix |
|---|---|---|---|
| A-01 | With two linked referents (a C5 violation), the harness applied the assertion shapes to both, so a single mutation also produced C1 and C2 findings on an IRI the assertion graph does not describe | S5, mutation C5b | `npfdo_validate.py`: when more than one referent is linked, the assertion shapes target only the linked IRIs the assertion graph describes (all of them if it describes none). Findings stay at their root cause; the verdict is unchanged (non-conformant on C5) |

| A-04 | The creation-date pubinfo template `RALmzq…`, linked in v0.1 and in the pinned list, types its timestamp as a string; `check-template` then reports every `xsd:dateTime` timestamp as an ERROR (block 1, steps 8a and 8c) | O4 | Removed from `reference/pinned.md` §2 and `reference/record-skeleton.trig`; the upstream default list names "License" and "Creator" only. With the link removed, all four O4 variants comply (block 1 step 8c, second run) |

### Files

- `skills/npfdo-mint/SKILL.md`: rewritten for the above.
- `skills/npfdo-mint/reference/pinned.md`: current heads, pending keys, template links by phase, shapes.
- `skills/npfdo-mint/reference/queries.md`: new (R1 to R3).
- `skills/npfdo-mint/reference/acceptance.md`: new.
- `skills/npfdo-mint/reference/shapes/`: new (root, term-record, operation-definition; `SHA256SUMS`).
- `skills/npfdo-mint/reference/record-skeleton.trig`: repeatable `dct:conformsTo`, access statements, `udtime`.
- `skills/npfdo-mint/scripts/npfdo_validate.py`: new (the shape harness of core §6); A-01 applied.
- `skills/npfdo-mint/scripts/npfdo-gate-publish.sh`: gate 0 (no placeholder); optional gate d (shapes).

## npfdo-mint 0.1.0 (28 September 2026)

First release (npfdo Chat B2); acceptance-tested in npfdo Chat D.
