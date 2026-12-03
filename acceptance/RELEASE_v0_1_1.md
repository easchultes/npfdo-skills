<!--
AUTHOR: Erik Schultes (ORCID: 0000-0001-8888-635X)
SESSION: Making MAC FAIR/Dec 9 webinar preparations
DATE: 2026-12-03
URL: https://claude.ai/chat/24d3d469-5ca3-4442-8c01-1029a773c888
CREATED_AT: P137/R137 (tag target confirmed at P138/R138)
DESCRIPTION: Release record for npfdo-mint v0.1.1: tag, commit, release asset and the byte-identity checks required by amendment A-02.
-->

# Release record, npfdo-mint v0.1.1

This record is kept separate from `ACCEPTANCE_v0_1_1.md` on purpose. The acceptance record at tag `v0.1.1` stays exactly as it was when the release was accepted. This record documents what was released afterwards, and it is committed after the tag.

## Identifiers

| Item | Value | Source |
|---|---|---|
| Repository | `https://github.com/easchultes/npfdo-skills` | |
| Commit | `aef56a4b6ae7efb515f361105047493de63ffec2` | `git rev-parse`, author's Mac, 2026-12-03 |
| Tag | `v0.1.1` (annotated), tag object `5f208256339ad80d2338f3a1875d22ca4d86f497` | `git ls-remote --tags origin v0.1.1`, 2026-12-03 |
| Tag target | `object aef56a4b6ae7efb515f361105047493de63ffec2` (the tag object pushed is the local object `5f208256…`, so local and remote tags are identical) | `git rev-parse refs/tags/v0.1.1` and `git cat-file -p` on the tag object, 2026-12-03 |
| Release | `https://github.com/easchultes/npfdo-skills/releases/tag/v0.1.1` | `gh release create`, 2026-12-03 |
| Asset | `npfdo-mint-0.1.1.zip` | |

## Byte identity (amendment A-02)

The release asset must be the accepted release candidate rc2, byte for byte. Checked twice:

| Check | SHA-256 | Bytes |
|---|---|---|
| Accepted candidate (rc2), as recorded in `ACCEPTANCE_v0_1_1.md` | `830bd6f64acdb3b5d1f8bae4bed2bebb41d6da1c03e3221c0507589d5b79db76` | 26794 |
| 1. Local copy uploaded (`/tmp/npfdo-mint-0.1.1.zip`, copied from `npfdo-mint-0.1.1-rc2.zip`) | `830bd6f64acdb3b5d1f8bae4bed2bebb41d6da1c03e3221c0507589d5b79db76` | |
| 2. Asset as served by GitHub (`releases/download/v0.1.1/npfdo-mint-0.1.1.zip`, fetched with `curl`) | `830bd6f64acdb3b5d1f8bae4bed2bebb41d6da1c03e3221c0507589d5b79db76` | 26794 |

**Result:** identical. The served asset is the accepted candidate.

## Notes

1. The first attempt to push the tag failed with `src refspec v0.1.1 matches more than one`. The cause was a local branch named `v0.1.1`, left over from fetching the review bundle. Before the branch was deleted, both the branch and the tag were confirmed to resolve to `aef56a4…`. Deleting the branch with `git branch -d` was safe because `main` already contained that commit. The tag was then pushed under its full name, `refs/tags/v0.1.1`. While the tag was absent, `gh release create --verify-tag` refused to create the release, so no release ever existed without its tag.
2. No signed record is part of the release or of this repository (see `evidence/EVIDENCE.md`).
