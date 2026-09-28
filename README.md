<!--
AUTHOR: Erik Schultes (ORCID: 0000-0001-8888-635X)
SESSION: Making MAC FAIR/npfdo Chat B2
DATE: 2026-09-28
URL: https://claude.ai/chat/06e46b23-6173-46d6-a59e-5b7fb629498f
CREATED_AT: P04/R04 (revised P12/R12, P22/R22)
DESCRIPTION: Repository readme for the np-FDO minting skill: purpose, install, licence split.
-->

# npfdo-skills

Skills for minting **np-FDO records**: metadata records of FAIR Digital Objects, published as
nanopublications conforming to the np-FDO core specification v0.1.

## What the skill does

`skills/npfdo-mint` guides the authoring of one np-FDO record at a time. A record types, labels and
attributes exactly one referent, states the conditions of use of any materialisation, declares the
specification version it conforms to, and is marked `npfdo:FDORecord`. Optional **FAIA** (FAIR AI
Attribution) statements can be attached to the referent, to the description activity, or to the
record itself.

The skill adds only the np-FDO layer. It **depends on the Knowledge Pixels `nanopub` skill** and
defers to it for the four-graph TriG structure, validation, signing, publishing, retraction,
conformance checking and fetching. The upstream profile check is not used: the user declares their ORCID, and the skill verifies npx:signedBy against it after signing, because it never reads ~/.nanopub/. It never publishes: it ends with a signed, verified
file and prints a one-line gate command for a human to run in a separate terminal. It never reads
or writes the signing key store under `~/.nanopub/`.

## Contents

```
skills/npfdo-mint/
  SKILL.md                     the skill: dependency, hard rules, procedure
  scripts/npfdo-gate-publish.sh gate-then-publish helper for the human (test registry by default)
  reference/pinned.md          Trusty URIs, template links, term IRIs, FAIA predicates, with sources
  reference/record-skeleton.trig a non-normative record skeleton
```

## Install

1. Install the Knowledge Pixels `nanopub` skill first; this skill will stop without it.
2. Copy `skills/npfdo-mint/` into your agent's skills directory (for Claude Code, e.g.
   `~/.claude/skills/npfdo-mint/`), or point your client's skill loader at this repository.
3. Ensure a Java 21 runtime and the `nanopub` jar are available, and that `NP_JAR` names the jar,
   as the `nanopub` skill describes. Publishing is done by the human with
   `scripts/npfdo-gate-publish.sh`, never by the skill.

## Releases

Each release carries exactly one uploaded asset, `npfdo-mint-<version>.zip`, which unpacks to a
single folder `npfdo-mint/`. Install it by unzipping it into `~/.claude/skills/`. Released assets
are never replaced; a correction is a new version.

## Requirements

- The `nanopub` skill (Knowledge Pixels), for all network mechanics.
- Java 21 and the `nanopub` jar.
- A nanopub profile with the user's ORCID and signing key, as set up by the `nanopub` skill.

## Licence

This repository is dual-licensed:

- **Code** (the `scripts/`, and any code added later) is under the **Apache License 2.0**; see
  [`LICENSE`](LICENSE).
- **Documentation** (`README.md`, `SKILL.md`, the `reference/` files, and other prose) is under
  **Creative Commons Attribution 4.0 International (CC BY 4.0)**; see [`LICENSE-docs`](LICENSE-docs).

The licence of each np-FDO record produced with this skill is elicited from the user like any other
declaration and set in that record's own pubinfo; the skill proposes CC BY 4.0 (which every
published v0.1 record uses) but does not hard-code it. That per-record licence is independent of the
licences on this repository.
