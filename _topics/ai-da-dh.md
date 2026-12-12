---
title: "AI, Digital Archives and Digital Humanities"
lang: en
order: 7
permalink: /topics/ai-da-dh/
alt_url: /ja/topics/ai-da-dh/
summary: "Reading historical documents with AI on your own device, and a platform for publishing the results: KotenOCR, Local OCR and ArchiveBase."
projects: [ArchiveBase, KotenOCR, Local OCR, Digital Literary Map]
---

AI can now read historical documents (OCR of handwritten and printed text), transcribe recordings, and extract people, places and dates. For digital archives and the humanities, the question is how to publish the results so that they can be checked, cited and reused, and how to keep the work affordable for small projects. My recent work brings what I have learned from IIIF, TEI and digital preservation into one platform.

## ArchiveBase

[ArchiveBase](https://ab.ldas.jp/) is a hosting platform for publishing and running digital archives and libraries. One installation hosts many projects, each with IIIF images, transcribed texts in TEI/XML, full-text search and a DTS API. Everything can be registered through a REST API with an API key, so a library can be filled from the command line, or by an AI agent, without an admin screen. One example is the [Historical Audio search](https://ab.ldas.jp/na-kamura-1263/rekion), which makes recordings from the NDL's Rekion collection searchable through Whisper transcripts linked to IIIF.

<figure>
  <img src="/images/topics/ai-archivebase-en.jpg" alt="Three cards from the list of published sites on ArchiveBase, each with an image, a description and the number of items" loading="lazy">
  <figcaption markdown="span">Part of the list of sites published on ArchiveBase (all prototypes): Japan-related records of the Dutch East India Company, a search for facial and emotional expressions in NDL materials, and music scores in MEI. ([Open the list](https://ab.ldas.jp/en))</figcaption>
</figure>

## KotenOCR

[KotenOCR](https://kotenocr.ldas.jp/) is an app that turns photos of classical Japanese books, written in cursive *kuzushiji*, and of printed texts from the Meiji period onward into text. It uses the OCR models of the National Diet Library (NDL Koten OCR-Lite and NDL OCR-Lite), and all reading happens on the device, so images never leave it. It is available for iPhone and iPad; an Android version is in testing.

<figure>
  <img src="/images/topics/ai-kotenocr-en.jpg" alt="Three iPhone screens of KotenOCR: lines boxed on a page of cursive script, the numbered OCR result, and the start screen" loading="lazy">
  <figcaption markdown="span">KotenOCR on iPhone: each line of *The Tale of Genji* (University of Tokyo General Library, image modified) is boxed and numbered, and the text read from it is listed below. ([About the app](https://kotenocr.ldas.jp/))</figcaption>
</figure>

## Local OCR

[Local OCR](https://lo.ldas.jp/) reads text from images on your own computer (macOS and Windows) or iPhone. It offers several OCR engines (kuzushiji, modern Japanese and multilingual print) with downloadable models, takes images from IIIF, and writes the results as TEI/XML, so that they can go straight into the TEI tools above ([GitHub](https://github.com/nakamura196/local-ocr)).

<figure>
  <img src="/images/topics/ai-local-ocr-en.jpg" alt="Local OCR with a handwritten scroll on the left, its lines boxed, and the text of each line on the right" loading="lazy">
  <figcaption markdown="span">Local OCR on a Mac, reading *The Tale of the Bamboo Cutter* ([National Diet Library](https://dl.ndl.go.jp/pid/1287221)) with the NDL Koten OCR-Lite engine: the lines found on the image (left) and the text of each line, as read and before correction (right). ([About the app](https://lo.ldas.jp/))</figcaption>
</figure>

## Digital Literary Map of Japan (experimental)

The [Digital Literary Map — Experimental](https://dlm.ldas.jp/ja) is a set of experimental tools for the Digital Literary Map of Japan: placing literary works and materials on a map, and searching them with AI through retrieval-augmented generation (RAG), which answers questions from the project's own documents and cites them.
