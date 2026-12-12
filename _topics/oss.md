---
title: "Open-Source Software"
lang: en
order: 6
permalink: /topics/oss/
alt_url: /ja/topics/oss/
summary: "Adapting open-source collection software for Japanese materials: Omeka S and ArchivesSpace. With video walkthroughs of other software I have tried."
projects: [Omeka S, ArchivesSpace, Drupal, ResourceSpace, Archivematica]
---

Many digital archives are built on open-source software developed by the international community. These tools are often designed with English in mind: Japanese search breaks, the interface is partly translated, or IIIF support is missing. I build archives with these tools, and publish the modules, themes and settings I write to fill these gaps, so that other Japanese institutions can use them too.

## Omeka S

[Omeka S](https://omeka.org/s/) (Roy Rosenzweig Center for History and New Media / Digital Scholar) is a platform for publishing collections and exhibitions on the web. It is the base of the UTokyo Academic Archives Platform and the Toyo Bunko Media Repository, which I built. My contributions include:

- [IiifViewers](https://github.com/nakamura196/Omeka-S-module-IiifViewers): shows the IIIF manifest link and opens items in IIIF viewers
- [FixCjkSearch](https://github.com/nakamura196/Omeka-S-module-FixCjkSearch): fixes full-text search for Chinese, Japanese and Korean
- [Bootstrap 5 theme](https://github.com/nakamura196/Omeka-S-theme-Bootstrap5): light/dark mode, colour settings, citation, sharing and IIIF links
- [Omeka S Themes](https://omeka.ldas.jp/): a visual list of available Omeka S themes
- [omeka-s-docker](https://github.com/nakamura196/omeka-s-docker): a Docker setup for Omeka S with IIIF support

{% include video.html id="QqPMm4diJN0" title="Omeka S 4.2.1 — From Installation to a Published Site" caption="Omeka S 4.2.1 — From Installation to a Published Site ([Tutorial page](https://tech.ldas.jp/en/tutorials/omeka-s-install/))" %}

## ArchivesSpace

[ArchivesSpace](https://archivesspace.org/) is an open-source system for describing and managing archives. [archivesspace-ja](https://github.com/nakamura196/archivesspace-ja) collects plugins and Solr settings for using ArchivesSpace 4.2.1 in Japanese: fixes to the interface translation, search that matches old and new forms of kanji, character-bigram indexing for Japanese text, and a plugin for showing IIIF images.

{% include video.html id="pu3TFAQRVxU" title="ArchivesSpace — The Staff and Public Interfaces in Japanese" caption="ArchivesSpace — The Staff and Public Interfaces in Japanese ([Tutorial page](https://tech.ldas.jp/en/tutorials/archivesspace-staff-ui/))" %}

## Managing and publishing collections

The software from here on is what I have installed or run to see how it works. The narration in the videos is synthesized speech.

### Drupal

[Drupal](https://www.drupal.org/) is a general-purpose content management system. Fields can be designed for each type of material, and the data can be served through an API.

{% include video.html id="Q-cpx9yScjY" title="Drupal 11 — From Docker Startup to Basic Use" caption="Drupal 11 — From Docker Startup to Basic Use ([Tutorial page](https://tech.ldas.jp/en/tutorials/drupal-docker/))" %}

### ResourceSpace

[ResourceSpace](https://www.resourcespace.com/) is a digital asset management system for photographs, video and other files with their metadata. Japanese searches returned no results; I traced the cause and described [a small plugin that fixes it](https://tech.ldas.jp/en/posts/resourcespace-japanese-search/).

{% include video.html id="pKazknREcoQ" title="ResourceSpace — From the Official Docker Setup to Basic Use" caption="ResourceSpace — From the Official Docker Setup to Basic Use ([Tutorial page](https://tech.ldas.jp/en/tutorials/resourcespace-docker/))" %}

### CollectionSpace

[CollectionSpace](https://collectionspace.org/) is a collections management system for museums.

{% include video.html id="XwLz-uwzj7I" title="CollectionSpace 9.0 — From Docker Build to Basic Use" caption="CollectionSpace 9.0 — From Docker Build to Basic Use ([Tutorial page](https://tech.ldas.jp/en/tutorials/collectionspace-docker/))" %}

### Piwigo

[Piwigo](https://piwigo.org/) manages photographs in albums and publishes them on the web.

{% include video.html id="OSe1doRlaL8" title="Piwigo — From Docker Setup to Albums, Batch Editing and Permissions" caption="Piwigo — From Docker Setup to Albums, Batch Editing and Permissions ([Tutorial page](https://tech.ldas.jp/en/tutorials/piwigo-docker/))" %}

### Spotlight

[Spotlight](https://github.com/projectblacklight/spotlight) builds digital exhibits on top of the Blacklight search interface.

{% include video.html id="n06NdEi7qfc" title="Spotlight — Blacklight-based Digital Exhibits Platform" caption="Spotlight — Blacklight-based Digital Exhibits Platform ([Article](https://tech.ldas.jp/en/posts/spotlight-iiif-exhibit-local-verification/))" %}

## Digital preservation

### Archivematica

[Archivematica](https://www.archivematica.org/) turns digital material into packages for long-term preservation (AIPs). The video is in Japanese.

{% include video.html id="iEqrqLqH6Mc" title="Appraisal in the Archivematica backlog (in Japanese)" caption="Appraisal in the Archivematica backlog (in Japanese) ([Article](https://tech.ldas.jp/en/posts/archivematica-backlog-appraisal/))" %}

### a3m

[a3m](https://github.com/artefactual-labs/a3m) is a lightweight version of Archivematica that focuses on creating AIPs.

{% include video.html id="9TK0vtbeQLw" title="a3m — Create an AIP with Docker and Look Inside" caption="a3m — Create an AIP with Docker and Look Inside ([Tutorial page](https://tech.ldas.jp/en/tutorials/a3m-docker/))" %}

## Annotation and analysis

### IMMARKUS

[IMMARKUS](https://immarkus.xmarkus.org/) adds structured annotations to images. It runs in the browser and can open IIIF images.

{% include video.html id="8JKT1UdZXjM" title="IMMARKUS — Add semantic annotations to IIIF images" caption="IMMARKUS — Add semantic annotations to IIIF images ([Tutorial page](https://tech.ldas.jp/en/tutorials/immarkus/))" %}

### Voyant Tools

[Voyant Tools](https://voyant-tools.org/) is a text analysis environment that runs in the browser.

{% include video.html id="Wa2h5C1cU9I" title="Text Analysis with Voyant Tools — Visualize a TEI Diary Corpus" caption="Text Analysis with Voyant Tools — Visualize a TEI Diary Corpus ([Article](https://tech.ldas.jp/en/posts/dh-tool-voyant-tools/))" %}

### RAWGraphs

[RAWGraphs](https://www.rawgraphs.io/) makes charts from tabular data.

{% include video.html id="mpXNhnT511s" title="RAWGraphs — Create data visualizations from CSV in your browser" caption="RAWGraphs — Create data visualizations from CSV in your browser ([Article](https://tech.ldas.jp/en/posts/dh-tool-rawgraphs/))" %}

## Other software I have tried

Each link goes to my notes on the software.

- [AtoM](https://tech.ldas.jp/en/posts/8c2b1671063611/): archival description and access
- [Alfresco](https://tech.ldas.jp/en/posts/761338a117acae/): document and records management
- [Dataverse](https://tech.ldas.jp/en/posts/5868ec4975eb42/): research data repository
- [Nextcloud](https://tech.ldas.jp/en/posts/nextcloud-iiif-ocr-content-search/): file sharing; a prototype that adds IIIF delivery and OCR full-text search
- [Strapi](https://tech.ldas.jp/en/posts/8620bce8ebe340/): API-first content management
- [Cantaloupe](https://tech.ldas.jp/en/posts/a4d0b95ab20e1e/): IIIF image server
- [TEI Publisher](https://tech.ldas.jp/en/posts/5d51f566275da7/): publishing TEI digital editions
- [Recogito](https://tech.ldas.jp/en/posts/80c2d905eee8f1/): text and image annotation
- [Tropy](https://tech.ldas.jp/en/posts/15fadee412c96d/): organizing research photographs
- [Wikibase](https://tech.ldas.jp/en/posts/50a911a3a90fab/): linked-data knowledge base (on wikibase.cloud)
- [Peripleo](https://tech.ldas.jp/en/posts/7e9b4a6fa21a72/): mapping data related to place
- [Zotero](https://tech.ldas.jp/en/posts/7f6f68aab4d312/): reference management
