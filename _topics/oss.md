---
title: "Open-Source Software"
lang: en
order: 6
permalink: /topics/oss/
alt_url: /ja/topics/oss/
summary: "Adapting open-source collection software for Japanese materials: Omeka S and ArchivesSpace."
projects: [Omeka S, ArchivesSpace]
---

Many digital archives are built on open-source software developed by the international community. These tools are often designed with English in mind: Japanese search breaks, the interface is partly translated, or IIIF support is missing. I build archives with these tools, and publish the modules, themes and settings I write to fill these gaps, so that other Japanese institutions can use them too.

## Omeka S

[Omeka S](https://omeka.org/s/) (Roy Rosenzweig Center for History and New Media / Digital Scholar) is a platform for publishing collections and exhibitions on the web. It is the base of the UTokyo Academic Archives Platform and the Toyo Bunko Media Repository, which I built. My contributions include:

- [IiifViewers](https://github.com/nakamura196/Omeka-S-module-IiifViewers): shows the IIIF manifest link and opens items in IIIF viewers
- [FixCjkSearch](https://github.com/nakamura196/Omeka-S-module-FixCjkSearch): fixes full-text search for Chinese, Japanese and Korean
- [Bootstrap 5 theme](https://github.com/nakamura196/Omeka-S-theme-Bootstrap5): light/dark mode, colour settings, citation, sharing and IIIF links
- [Omeka S Themes](https://omeka.ldas.jp/): a visual list of available Omeka S themes
- [omeka-s-docker](https://github.com/nakamura196/omeka-s-docker): a Docker setup for Omeka S with IIIF support

## ArchivesSpace

[ArchivesSpace](https://archivesspace.org/) is an open-source system for describing and managing archives. [archivesspace-ja](https://github.com/nakamura196/archivesspace-ja) collects plugins and Solr settings for using ArchivesSpace 4.2.1 in Japanese: fixes to the interface translation, search that matches old and new forms of kanji, character-bigram indexing for Japanese text, and a plugin for showing IIIF images.
