---
title: "Minimal Computing"
lang: en
order: 2
permalink: /topics/minimal-computing/
alt_url: /ja/topics/minimal-computing/
summary: "Static sites that need no server and keep working for years: CollectionBuilder and the Endings Principles."
projects: [CollectionBuilder, Endings Project]
---

Minimal computing means building digital projects with as few moving parts as possible: plain HTML files instead of a database and server, few external libraries, and data kept in open formats next to the site. Such sites cost almost nothing to host, can be copied anywhere, and keep working when the project's funding ends. Many digital archives in Japan run on servers that need constant upkeep, and close when that upkeep stops. I move sites to this model where I can.

## CollectionBuilder

[CollectionBuilder](https://collectionbuilder.github.io/) (University of Idaho Library) builds a digital collection site from a spreadsheet of metadata and a folder of files, using Jekyll. It works well for English collections, but its built-in search does not work well for Chinese, Japanese or Korean, which do not put spaces between words. I wrote add-ons to fill this gap:

- [cjk_index](https://rubygems.org/gems/cjk_index): dictionary-free full-text search for Chinese, Japanese and Korean, in pure Ruby and in the browser, and its [CollectionBuilder add-on](https://github.com/nakamura196/cjk-search_cb-add-on)
- [Static IIIF add-on](https://github.com/nakamura196/static-iiif_cb-add-on): generates IIIF manifests at build time and shows them in Universal Viewer
- [Museum theme](https://github.com/nakamura196/cb-museum-theme): modern and museum looks with a light/dark switch

## Endings Project

The [Endings Project](https://endings.uvic.ca/) (University of Victoria) set out [principles](https://endings.uvic.ca/principles.html) for digital editions that should outlive their funding: no server-side processing, no external dependencies, every page usable on its own and without JavaScript, stable URLs, and a version and date on each page. I use them as a checklist when I build or rework sites. The [Kōi Genji Monogatari Text Database](https://kouigenjimonogatari.github.io/) was reworked along these lines: libraries that were loaded from CDNs are now bundled, the volume list and the 795 waka poems are written out as static HTML, and HTML validation and link checks run on every change.

## Sites built this way

- [Kōi Genji Monogatari Text Database](https://kouigenjimonogatari.github.io/): the TEI of all 54 chapters of *The Tale of Genji*, as static pages that follow the Endings Principles (see above)
- [This website](https://nakamura196.github.io/): a static Jekyll site on GitHub Pages; the list of publications, talks and works is kept as JSON files in the [repository](https://github.com/nakamura196/nakamura196.github.io) and checked against researchmap every day
- [Toyo Bunko Paper Analysis Database](https://toyobunko-lab.jp/paper/): rebuilt from Omeka S into a static CollectionBuilder site at the same URL
- Yanaka–Nezu–Sendagi Magazine Archive: issues 1–10 of the local magazine *Yanaka, Nezu, Sendagi* (1984–) with IIIF images; menus and transcripts work without JavaScript, and changes are announced through ResourceSync
- [CollectionBuilder CJK template](https://nakamura196.github.io/cb-cjk-template/): a ready-to-use template with CJK search, static IIIF and the museum theme (see also the [Japanese demo](https://nakamura196.github.io/cb-ja-demo/) with 34 items from the UTokyo Agricultural Library)
