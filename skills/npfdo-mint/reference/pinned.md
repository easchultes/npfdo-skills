<!--
AUTHOR: Erik Schultes (ORCID: 0000-0001-8888-635X)
SESSION: Making MAC FAIR/Dec 9 webinar preparations
DATE: 2026-12-02
URL: https://claude.ai/chat/24d3d469-5ca3-4442-8c01-1029a773c888
CREATED_AT: P07/R07 (v0.1.0 from npfdo Chat B2, P04/R04, revised P12/R12, P22/R22)
DESCRIPTION: Pinned inputs for npfdo-mint v0.1.1: corpus records (current heads), template links, term IRIs, shape records, FAIA predicates, the jar; each with its source. Values are copied from sources, never typed from memory.
-->

# Pinned inputs, npfdo-mint v0.1.1

Every value below is copied from a named source. Sources are Trusty URIs on the network or files in
the public `easchultes/npfdo-core` repository, never local paths. Before relying on a value, resolve
it (`curl -fsSL -H "Accept: application/trig" https://w3id.org/np/<code>`) and check it with
`java -jar "$JAR" check -v`. When a record is superseded, its successor replaces it below; the
specification record #1 is stable for v0.1.

## 0. The jar

nanopub-java, the `nanopub-<version>-jar-with-dependencies.jar` from Maven Central
(`https://repo1.maven.org/maven2/org/nanopub/nanopub/`), downloaded into `~/.nanopub/lib/` as
upstream step 4 shows. **Minimum 1.98.1** (`check-template` fetching templates named by their node).
v0.1.0 was tested with 1.94.0; v0.1.1 is tested with the version recorded in its acceptance run.

## 1. The npfdo-core corpus: current heads

| Key | Object | Trusty URI (current head) | Source |
|---|---|---|---|
| 1 | Specification record (the C6 value). **Root exception:** it conforms to itself (`dct:conformsTo this:`), so its pubinfo differs from every other record's | `https://w3id.org/np/RAYTT7oW0dbPdx3PqIA1m9XBLRGYVqmAhzLY7vLTMG1GI` | npfdo-core `MINTING_LOG.md` |
| 2 | Assertion template (legacy; type restricted to five classes) | `https://w3id.org/np/RA5OrG1-PCAa3Z4kTLKTxq8lhgNAsopAtQM5h0-xj3MSA` | `MINTING_LOG.md` |
| 3 | Publication-information template (legacy) | `https://w3id.org/np/RAQV2LjRzG8BQ8wXb6Kbyytc8vVAUeS4pFdoOkG2WA_yI` | `MINTING_LOG.md` |
| 4 | Example record | `https://w3id.org/np/RAE8Y_jz4pP3qZrKg1_zdkD-KvuVraVyfgpTrmaCgnIFQ` | `MINTING_LOG.md` |
| 5 (v2) | Term record: FDORecord (supersedes `RAHgOMpNZQIyaymvafdq-qYruOFyMyYqTY2uVantrBDFE`) | `https://w3id.org/np/RAuMVooxAx5HODlj7jCjP1RyA_I-spO5f9hdHoQxXFrJQ` | npfdo Chat D session summary, 28 Sep 2026 [not yet in `MINTING_LOG.md`] |
| 6 (v2) | Term record: SlideDeck (supersedes `RAIST6Eo_gng7uaCjnOPbRbDUX67FnGVxW01_bYHjLOqM`) | `https://w3id.org/np/RAMYZAjX-E2HEj_3a9OgssY_l4xotscCfs76Ee1TedVmI` | as above |
| 7 (v2) | Term record: Skill (supersedes `RAxQWlDwrGKz4fKCVGX23WHCMlZjDHEGXu7JcMOBv85t0`) | `https://w3id.org/np/RATvgMiFNNW1FHeWIDQNQS8Pj2rfU95o592p4YwtiCl5g` | as above |
| 8 | Conference record (Fraunhofer SCAI symposium) | `https://w3id.org/np/RAwBRuyJaw0ogGwUTxl8woy3nHPcFvDGCXBUXSQJfhZVc` | `MINTING_LOG.md` |
| 9 | Slide deck "FAIR-Ready AI" v1.0 (two materialisations; `dct:replaces` #11's referent) | `https://w3id.org/np/RA3oaWWB1i3QAUXo9tcZk17eb6xvrUhtbuzEI9xZn_-24` | Chat D session summary [not yet in the log] |
| 10 | Skill npfdo-mint v0.1.0 | `https://w3id.org/np/RACO5VQyaDSUgzTuGmgdUTh6lklXKBMYo6rnPuxadRZUI` | as above |
| 11 | Slide deck draft v0.2 (skill-alone test) | `https://w3id.org/np/RA1Ull3Z7SzOE0H1RJGw3jY9rlvdMKjYfLl815pArjCsU` | as above |

**Pending (drafted, not signed), keys 12 to 17.** Replace each placeholder with the Trusty URI the
human reports after publication.

| Key | Object | Placeholder |
|---|---|---|
| 12 | Publication-information template v0.2 (supersedes #3) | `https://w3id.org/np/PLACEHOLDER-12-pubinfo-template-v0_2` |
| 13 | Assertion template v0.2 (open type; access statements) | `https://w3id.org/np/PLACEHOLDER-13-assertion-template-v0_2` |
| 14 | Root shape record | `https://w3id.org/np/PLACEHOLDER-14-root-shape-record` |
| 15 | SHACL-SHACL wrapper record | `https://w3id.org/np/PLACEHOLDER-15-shacl-shacl-record` |
| 16 | Term-record shape record | `https://w3id.org/np/PLACEHOLDER-16-term-record-shape-record` |
| 17 | Operation-definition shape record | `https://w3id.org/np/PLACEHOLDER-17-operation-definition-shape-record` |

## 2. Template links for pubinfo

Copy verbatim. Templates with embedded identity are cited by their node IRI.

| Predicate | Value | When |
|---|---|---|
| `nt:wasCreatedFromTemplate` | `https://w3id.org/np/RA5OrG1-PCAa3Z4kTLKTxq8lhgNAsopAtQM5h0-xj3MSA/template` (#2) | until #13 is published |
| `nt:wasCreatedFromTemplate` | `<Trusty URI of #13>/templateVersion` | after #13 is published |
| `nt:wasCreatedFromProvenanceTemplate` | `https://w3id.org/np/RA7lSq6MuK_TIC6JMSHvLtee3lpLoZDOqLJCLXevnrPoU` | always |
| `nt:wasCreatedFromPubinfoTemplate` | `https://w3id.org/np/RAQV2LjRzG8BQ8wXb6Kbyytc8vVAUeS4pFdoOkG2WA_yI/template` (#3) | until #12 is published |
| `nt:wasCreatedFromPubinfoTemplate` | `<Trusty URI of #12>/templateVersion` | after #12 is published |
| `nt:wasCreatedFromPubinfoTemplate` | `https://w3id.org/np/RA-N4_kFxcruvBTlo1yJv29E4SLOXsx5KO_th69PprMrA` (Creator) | always |
| `nt:wasCreatedFromPubinfoTemplate` | `https://w3id.org/np/RACJ58Gvyn91LqCKIO9zu1eijDQIeEff28iyDrJgjSJF8` (License) | always |
| `nt:wasCreatedFromPubinfoTemplate` | `https://w3id.org/np/RAoTD7udB2KtUuOuAe74tJi1t3VzK0DyWS7rYVAq1GRvw` ("Supersedes previous version") | when the record supersedes |

Sources: the pubinfo of record #8 (provenance, Creator, License); the upstream `nanopub`
skill at commit `60203d8`, section "3. Create the TriG file" ("Supersedes previous version"; its default list names
"License" and "Creator" only). The creation-date template `RALmzq…`, used in v0.1, is not linked: its timestamp field is
typed as a string, so `check-template` reports every `xsd:dateTime` timestamp as an error (fix A-04, block 1 step 8c).

## 3. The np-FDO term IRIs

Base `https://w3id.org/npfdo/terms/`. Source: records #5 to #7 (v2), their `npx:introduces` object.

| Term | Full IRI | Used as |
|---|---|---|
| FDO record | `https://w3id.org/npfdo/terms/FDORecord` | object of `npx:hasNanopubType` on the record |
| Slide deck | `https://w3id.org/npfdo/terms/SlideDeck` | `rdf:type` of a referent |
| Skill | `https://w3id.org/npfdo/terms/Skill` | `rdf:type` of a referent |

## 4. Shapes

Shape IRIs live under `https://w3id.org/npfdo/shapes/` (decision of 2 December 2026). Until the
shape records are published, use the local copies in `reference/shapes/`, whose SHA-256 sums are in
`reference/shapes/SHA256SUMS` and equal the checksums written into the drafted records. After
publication, fetch each shape through its record's `dcat:downloadURL` and compare the checksum.

| Shape IRI | Record | File |
|---|---|---|
| `https://w3id.org/npfdo/shapes/root` | #14 (pending) | `reference/shapes/root.ttl` |
| `https://w3id.org/npfdo/shapes/term-record` | #16 (pending) | `reference/shapes/term-record.ttl` |
| `https://w3id.org/npfdo/shapes/operation-definition` | #17 (pending) | `reference/shapes/operation-definition.ttl` |

## 5. FAIA predicates and values

Ontology `https://w3id.org/faia-framework/faia_ont/` (version 0.6.0) and vocabulary
`https://w3id.org/faia-framework/faia_vocab/` (version 0.7.0). File SHA-256 of the versions used:

| File | SHA-256 |
|---|---|
| `faia_vocab_0.7.0.ttl` | `d9f350363a1a6fc95c8b5006475b39400d593fb73451722fbf7dda0c07483c9d` |
| `faia_ont_0.6.0.ttl` | `e9ce0b913df39e4d7d2dfd18a2492021a1679847ebb7e333a78f3dad820e1998` |

Predicates (`faia_ont:`), each with `rdfs:domain <https://w3id.org/liccium/ont/Declaration>`:

| Predicate | `rdfs:range` | Literal form |
|---|---|---|
| `faia_ont:faiaFlag` | `xsd:anyURI` | `"<IRI>"^^xsd:anyURI` |
| `faia_ont:activityCode` | `xsd:anyURI` | `"<IRI>"^^xsd:anyURI` |
| `faia_ont:systemAttribution` | `xsd:string` | plain literal |
| `faia_ont:systemVersion` | `xsd:string` | plain literal |

Flags: `faia_vocab:HCC` (human-created), `faia_vocab:AAC` (AI-assisted), `faia_vocab:AIG`
(AI-generated). Core activity codes: `Co-Creation`, `Contribution`, `Enhancement`, `Refinement`,
`Transformation`, `Analysis`; eight `STM-*` codes also exist. Use only the value the user declares.
Any subject carrying one of the four predicates is entailed to be a `liccium:Declaration`; this is
expected.
