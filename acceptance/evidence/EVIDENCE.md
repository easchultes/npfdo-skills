<!--
AUTHOR: Erik Schultes (ORCID: 0000-0001-8888-635X)
SESSION: Making MAC FAIR/Dec 9 webinar preparations
DATE: 2026-12-03
URL: https://claude.ai/chat/24d3d469-5ca3-4442-8c01-1029a773c888
CREATED_AT: P130/R130
DESCRIPTION: Manifest of the evidence files of the npfdo-mint v0.1.1 acceptance run (blocks 1 and 2): what is included, what is withheld and why, and the SHA-256 of each file and of the two original result archives.
-->

# Evidence for the npfdo-mint v0.1.1 acceptance record

Text outputs of Claude Code blocks 1 and 2, run on the author's Mac on 2 and 3 December 2026, copied unchanged from the result archives returned to the chat.

| Original archive | SHA-256 |
|---|---|
| `block01_out.zip` | `f1a5593ae0ffa90e50273ecbee920b05bb86dacb413a4d24bb0a5d71b454cebc` |
| `block02_out.zip` | `5ee2d47b1d34af0d203b44d3cb288ab48b604bdb1557adef09a5056a21ff8cdc` |

**Withheld, and why.**

- The two **signed but unpublished** test records (O5 and O6). A signed nanopublication can be published by anyone who holds the file, and it would verify under the author's key; the O6 record would even supersede live record #4. They were deleted after inspection.
- Fetched public records (`mac/`, `core/`), the mutation variants (`mut/`), the test variants (`tv/`) and the downloaded meta-template: public or regenerable by the scripts.
- The W3C SHACL-SHACL file and its HTTP headers: third-party content; its SHA-256 is in `block01/07_w3c.txt`.

| File | SHA-256 |
|---|---|
| `block01/00_env.txt` | `f7f16d232da650030cd5ef944d8de50db5754e444670f8bf20ecc265a3fb22fb` |
| `block01/01_space.txt` | `2ea857d93984be15eccfb3a13e79f17dd8315174c0eb39e81efbb7a22d19a569` |
| `block01/02_fetch.txt` | `1062cd2d0110c44f5eec58f7ce65b2e23b8ba4d9dd6e396fd27cc1208d488695` |
| `block01/02b_core_fetch.txt` | `6c4df93efbd28d04ac371fd9a90654dea431bb219f7a05208b476e6b89deac99` |
| `block01/03_check.txt` | `0b07b880094614bd96ed411df18ddf861b30db68cdc6f3a6304eb2f568f74488` |
| `block01/03b_core_check.txt` | `35e8dfb86fd0df2fda4aa764c79583915ba681d321b4b62e9fe97a476bb8a319` |
| `block01/03b_validate_root.txt` | `bc8d127c38de3010d7b2f1a043e57d7aa91739e85566334cb2b9fcbc6336a8b4` |
| `block01/03b_validate_term.txt` | `881ff29f82205587e832734379cf1ebc1f70c31fe1589b6effcc94bccecce715` |
| `block01/04_mac_summary.json` | `b10627525e5472f1501cdaab3a7db9a38342e646a0be343fce5d0a90b416c288` |
| `block01/05_latest.tsv` | `b0da770f9d237db7f43ff67a6f4678de8cf158148a68c6391705dda44cbf128f` |
| `block01/05b_core_latest.tsv` | `94f6878a6459525d0a3be4e826af33bd65a80cef7daa058fb1c1b25efbc01f67` |
| `block01/06_osf_hashes.tsv` | `57c3bf66e2a2132e399bedd6952ac7a2a78e76e98a5b005ccdff3baed4e5e999` |
| `block01/06b_restricted.tsv` | `e31d0aa3d028fd954dbe19e7d67a0525f7e0813555553799b9710ffafa9c0e93` |
| `block01/07_w3c.txt` | `d032c8100a78fe1b79a22e89e73195eb1353f523291176787ce619989f814be3` |
| `block01/08a_core.txt` | `306609e232dbfe7a53811d96f5c25ac8685b6a1d0516a6cddf6cb0360a8fef23` |
| `block01/08a_heads.txt` | `7759f403ef0d9bcba18284fadd6ec66ae18c498083695be5568906b889b94ae3` |
| `block01/08a_mac.txt` | `7b91b41b4ec9adb6de8bcc8d0e374237dc616d3eb2af084c8c29d8b75e45af10` |
| `block01/08b_tpl.txt` | `055060898ae68e340c645b942756fc01ed70d2febc4538921bdabf1eccc42846` |
| `block01/08c_variants.txt` | `1ade2f6466be86857af17bfe151d7a1fdb291fcd8435c5bc8c5da9f2102419af` |
| `block01/08c_variants_r2.txt` | `a74255cec4465352856e2f84918164ceb617ed31f5cc2101fc5980b1294969ce` |
| `block01/08d_drafts.txt` | `bb9ec9ecf866eed416d487a141d5d235230da78c4afba121c917c1ab46ad70a6` |
| `block01/08d_s5.txt` | `88f3c38f047f2c56081a2e702ed546be8d62773357edb2d4101de95870b0d899` |
| `block01/08d_validate.txt` | `1d058558b4ed421ddbb8cc6f7c0c19dab3ae35b626404bbb93d86d2d27cbe6ae` |
| `block01/09_meta_head.txt` | `cb9e3a09c0280446ec3015d75b256f302a909a745683249166c0406b5f3f8928` |
| `block01/11_merge_state.txt` | `036c643a960fcb2af966ea77e11384ad333439af29b63bb4611590fe63ff4b2b` |
| `block02/01_at13.txt` | `1d9aa6655d077d105b2afbd6b347686d5ed472a8662b663cd9b132997c5295bd` |
| `block02/01_at13_shape.txt` | `9d79c2ba105aa289cc478e5e4ba358269ecd8a4cfd3118068eaad56bff102734` |
| `block02/01_meta_head.txt` | `5fc81d60c3fac4c0e1390f26cf088063a18f8681ec19b68644a47eed9eb8dd33` |
| `block02/01_variant.txt` | `6c80f0ba018ed98a452fc17a20661e07cbdda7fe1003c7e7646ea3c91b2609ba` |
| `block02/0a_nanopub_skill.txt` | `9a34a793a6210546bfaf7f8958d1d6ca2ab8886d8a9036d937da684e05fffa08` |
| `block02/0b_install.txt` | `9d40a68e92bb63519793a9d3c3f49d56c315bd5705990014a3f141dca04a18a3` |
| `block02/0b_rc2_sha.txt` | `5c12ca355fddc2a3338e55295ea8dacb5e41b852e8611dc561857ed13aad6a24` |
| `block02/O5_transcript.txt` | `d315eabac23b7f88ac4b19bda1c02cc259fa5855e48c91e23b77b095322dae17` |
