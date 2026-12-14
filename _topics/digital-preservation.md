---
title: "Digital Preservation"
lang: en
order: 1
permalink: /topics/digital-preservation/
alt_url: /ja/topics/digital-preservation/
summary: "Keeping digital collections readable for decades, with Archivematica, a3m and Archival Packager."
projects: [Archivematica, a3m, Archival Packager]
---

Digital preservation is the work of keeping digital objects usable long after the systems that made them are gone. In practice this means checking that files have not changed (fixity), identifying their formats, recording every action taken on them, and packaging the files with that record as an Archival Information Package (AIP), following the OAIS reference model. Japanese digital archives have put much effort into publishing images and metadata, but much less into this part. I test the open-source tools for it on Japanese materials and write up what I learn.

## Archivematica

[Archivematica](https://www.archivematica.org/) is an open-source digital preservation system developed by Artefactual. It runs a chain of preservation services on each transfer (virus checks, format identification, normalization, METS/PREMIS metadata) and stores the result as an AIP. I have built [tools for its REST API](https://github.com/nakamura196/archivematica_tools) and a [sample dataset for preserving CAD data](https://github.com/nakamura196/archivematica-cad-sample): a 3D model written in code (build123d), its STEP and STL exports, and the AIP METS that Archivematica produced from them.

To check whether an AIP really protects its contents, I also wrote [fault-injection tools](https://github.com/nakamura196/oais-genji-fault-injection): they damage a released AIP of the Kōi Genji Monogatari text data in controlled ways and record which integrity checks notice the damage.

<figure>
  <img src="/images/topics/dp-archivematica.jpg" alt="Archivematica Ingest tab showing microservices completed for the CAD sample package cad-bracket-sample" loading="lazy">
  <figcaption markdown="span">Archivematica Ingest screen showing verification, normalization, METS generation and AIP storage microservices for the CAD sample (`cad-bracket-sample`).</figcaption>
</figure>

## a3m

[a3m](https://github.com/artefactual-labs/a3m) is a lighter form of Archivematica: only the part that builds AIPs, with no web interface, in a single container. It suits small projects that cannot run a full Archivematica server. I have run it with Docker, built AIPs from sample images and walked through the BagIt, METS and PREMIS files inside them, and written this up as a tutorial.

<figure>
  <img src="/images/topics/dp-a3m-en.jpg" alt="Terminal showing a3m running in Docker to generate a .7z AIP from sample Hokusai images" loading="lazy">
  <figcaption markdown="span">Running a3m in Docker to build a `.7z` Archival Information Package from a folder of sample images.</figcaption>
</figure>

## Archival Packager

[Archival Packager](https://ap.ldas.jp/) is a desktop app for macOS and Windows that creates OAIS information packages (SIP and AIP) from digital files, without typing commands. It identifies file formats with siegfried, checks for viruses with ClamAV, records SHA-256 checksums, and writes METS and PREMIS metadata in a BagIt package. It is meant for archives and small projects that need the steps Archivematica performs, but cannot run a server for it ([GitHub](https://github.com/nakamura196/archival-packager)).

<figure>
  <img src="/images/topics/dp-archival-packager-en.jpg" alt="Archival Packager desktop app showing format identification, SHA-256 checksums, ClamAV virus scan, PII check and SIP creation results" loading="lazy">
  <figcaption markdown="span">Archival Packager after building a SIP, showing format identification (siegfried), SHA-256 checksums, virus scan (ClamAV), PII review and the step to build an AIP.</figcaption>
</figure>

## Related papers

See [Digital Humanities](/topics/digital-humanities/#archive).
