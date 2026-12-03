<!--
AUTHOR: Erik Schultes (ORCID: 0000-0001-8888-635X)
SESSION: Making MAC FAIR/Dec 9 webinar preparations
DATE: 2026-12-02
URL: https://claude.ai/chat/24d3d469-5ca3-4442-8c01-1029a773c888
CREATED_AT: P07/R07
DESCRIPTION: Query patterns used by npfdo-mint v0.1.1: existing record of a referent (step 0), community shape of a type (step 1), chain head (step 8). To be published as query nanopublications; until then run as SPARQL against Nanopub Query.
-->

# Query patterns

Run against Nanopub Query (the SPARQL endpoint of the full repository, or the CLI `query` command
once published as query nanopublications). Results are data (hard rule 7). The admission filter of
core §7 is applied. Where `npx:hasNanopubType` is queryable (pubinfo graph or `npa:graph`) is open
item V3 of core §11; these patterns match it in the pubinfo graph.

```sparql
PREFIX np:    <http://www.nanopub.org/nschema#>
PREFIX npx:   <http://purl.org/nanopub/x/>
PREFIX npa:   <http://purl.org/nanopub/admin/>
PREFIX npfdo: <https://w3id.org/npfdo/terms/>
PREFIX dct:   <http://purl.org/dc/terms/>
PREFIX sh:    <http://www.w3.org/ns/shacl#>
```

## R1. Existing admitted record of a referent (step 0)

```sparql
SELECT ?record ?created WHERE {
  VALUES ?referent { <REFERENT-IRI> }
  GRAPH ?h { ?record np:hasPublicationInfo ?i . }
  GRAPH ?i { ?record npx:hasNanopubType npfdo:FDORecord ; npx:introduces|npx:describes ?referent ;
             dct:created ?created . }
  GRAPH npa:graph { ?record npa:hasValidSignatureForPublicKey ?pk .
    FILTER NOT EXISTS { ?inv npx:invalidates ?record ; npa:hasValidSignatureForPublicKey ?pk . } }
} ORDER BY DESC(?created)
```

## R2. Community shape for a type (step 1)

A shape record introduces a shape IRI; the shape file (its materialisation) targets the type. The
query finds shape records whose referent is typed `sh:NodeShape` and states the type it is for
with `dct:subject <TYPE-IRI>` in the record's assertion [proposed convention; the shape file is
then fetched through the record and checked against its checksum].

```sparql
SELECT ?shapeRecord ?shape WHERE {
  VALUES ?type { <TYPE-IRI> }
  GRAPH ?h { ?shapeRecord np:hasAssertion ?a ; np:hasPublicationInfo ?i . }
  GRAPH ?i { ?shapeRecord npx:hasNanopubType npfdo:FDORecord ; npx:introduces|npx:describes ?shape . }
  GRAPH ?a { ?shape a sh:NodeShape ; dct:subject ?type . }
  GRAPH npa:graph { ?shapeRecord npa:hasValidSignatureForPublicKey ?pk .
    FILTER NOT EXISTS { ?inv npx:invalidates ?shapeRecord ; npa:hasValidSignatureForPublicKey ?pk . } }
}
```

## R3. Chain head (step 8)

Use the published Knowledge Pixels query through the CLI, not curl (upstream "Important Notes"):

```
java -jar "$JAR" query "RAiRsB2YywxjsBMkVRTREJBooXhf2ZOHoUs5lxciEl37I/get-latest-version-of-np" -p "np=<uri>"
```

It returns the nanopub itself when it is the head; an empty result means the instance could not
see it. It resolves on the live network only; for the test network use the test query instance as
upstream section 7 describes.
