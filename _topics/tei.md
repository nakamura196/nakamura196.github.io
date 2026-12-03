---
title: "TEI"
lang: en
order: 4
permalink: /topics/tei/
alt_url: /ja/topics/tei/
summary: "Encoding historical texts with the Text Encoding Initiative Guidelines: Awase, the Digital Tale of Genji, Digital Engishiki and Digital Suikoden."
projects: [Awase, TEI/OCR Editor, TEI Genetic Editions Viewer, Digital Tale of Genji, Digital Engishiki, Digital Suikoden]
---

The Text Encoding Initiative (TEI) Guidelines are the common way to encode texts for research in XML: not only the words, but variant readings between manuscripts, people and places, speakers, and links to page images. A TEI text can be reused, searched and displayed in many ways long after the first website is gone. I have encoded Japanese and Chinese classics in TEI and built tools to read them.

## Awase

[Awase](https://awase.ldas.jp/) (合せ, "putting together") is a viewer that brings the parts of a TEI document together on one screen: the text in vertical or horizontal writing, IIIF page images, parallel translations, variant readings, named entities, speakers, maps and timelines. It also offers display styles written in XSLT, a side-by-side comparison of two IIIF manifests with their transcriptions, and a browser for Distributed Text Services (DTS) collections. It runs as a static web application ([GitHub](https://github.com/nakamura196/awase)).

## TEI/OCR Editor

The [TEI/OCR Editor](https://tei-editor.ldas.jp/) is a web editor for transcribing digitized materials in TEI/XML. It shows the IIIF page image next to the text, runs OCR in the browser, and lets you draw and correct the zones and lines that tie each part of the transcription to its place on the page.

## TEI Genetic Editions Viewer

The [TEI Genetic Editions Viewer](https://ge-viewer.ldas.jp/) is a prototype digital critical edition of Jean-Jacques Rousseau's Geneva manuscript. A genetic edition records how a text was written: deletions, additions and rewritings on the page. The viewer shows these layers of revision, encoded in TEI, together with the manuscript images.

## Digital Tale of Genji

The [Digital Tale of Genji](https://genji.dl.itc.u-tokyo.ac.jp/) is a research platform for *The Tale of Genji* that links the text of the *Kōi Genji Monogatari* edition, encoded in TEI, to IIIF images of manuscripts and printed editions. The [Kōi Genji Monogatari Text Database](https://kouigenjimonogatari.github.io/) publishes the TEI of all 54 chapters, with LOD and a DTS API. See [Projects](/projects/#digital-genji) for my role.

## Digital Engishiki

[Digital Engishiki](https://khirin-t.rekihaku.ac.jp/engishiki/), with the National Museum of Japanese History, encodes the *Engishiki* (a 10th-century code of procedures) in TEI and shows it with IIIF images of the original. I structured the text and built the viewer.

## Digital Suikoden

[Digital Suikoden](https://suikoden.ldas.jp/) publishes TEI transcriptions of Ming-period printed editions of *Shuihu zhuan* (*Water Margin*). Readers can compare text and page images side by side, and follow annotated people and places through the story.
