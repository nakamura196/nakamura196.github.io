---
title: "Data Spaces and Web3"
lang: en
order: 8
permalink: /topics/dataspace/
alt_url: /ja/topics/dataspace/
summary: "Sharing and using cultural heritage data while each holder keeps control of it: LDAS DataSpace and Clio-X."
projects: [LDAS DataSpace, Clio-X]
---

Not all cultural heritage data can be published openly. Newspapers, press photographs and local archives often carry rights or privacy conditions. A data space lets such data be found and used across institutions while each holder keeps it and decides the terms of use. Web3 technologies, such as decentralized identifiers, verifiable credentials, blockchains and compute-to-data, offer ways to prove who may use what, and to run analysis on data without handing the data over. I test these approaches on Japanese cultural heritage materials.

## LDAS DataSpace

[LDAS DataSpace](https://ds.ldas.jp/) is a portal for a cultural heritage and media data space. It lets users discover newspapers, press photographs, local archives and research corpora across providers, and use them under conditions, while each provider keeps control of its own data. It follows the Dataspace Protocol (DSP 2025-1), describes terms of use in ODRL 2.2, and checks users' credentials with OpenID for Verifiable Presentations (OID4VP 1.0).

## Clio-X

[Clio-X](https://cliox.ldas.jp/) is a portal for compute-to-data on archival and cultural materials, built on the Ocean Protocol marketplace. With compute-to-data, the data stays with its holder: a user sends an algorithm to the data, and receives only the result. I have tested it with [NDL Koten OCR-Lite packaged as a compute-to-data algorithm](https://github.com/nakamura196/ocean-c2d-ndlkotenocr-lite), so that page images can be read without being copied.

## Related experiments

- [id.ldas.jp](https://id.ldas.jp/): a learning project on decentralized identifiers and verifiable credentials (DID/VC), with sign-in through ORCID
- [genji-x](https://github.com/nakamura196/genji-x): a catalogue of the Kōi Genji Monogatari TEI/XML that is assembled directly from the Ethereum test network (Sepolia) and IPFS, without an index server
