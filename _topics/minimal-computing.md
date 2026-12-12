---
title: "Minimal Computing"
lang: en
order: 2
permalink: /topics/minimal-computing/
alt_url: /ja/topics/minimal-computing/
summary: "Static sites that need no server and keep working for years: CollectionBuilder and the Endings Principles."
projects: [CollectionBuilder, archives-lite, Endings Project]
---

Minimal computing is a way of making and keeping digital work with only what is really needed, under limits of money, hardware, connectivity and staff. It has been discussed since around 2015, mainly in a [working group](https://go-dh.github.io/mincomp/) of GO::DH (Gil 2015; Sayers 2016; Risam and Gil 2022). In practice it often means plain HTML files instead of a database and server, few external libraries, and data kept in open formats next to the site. Such sites cost almost nothing to host, can be copied anywhere, and keep working when the project's funding ends. Many digital archives in Japan run on servers that need constant upkeep, and close when that upkeep stops. I move sites to this model where I can.

## CollectionBuilder

[CollectionBuilder](https://collectionbuilder.github.io/) (University of Idaho Library) builds a digital collection site from a spreadsheet of metadata and a folder of files, using Jekyll. It works well for English collections, but its built-in search does not work well for Chinese, Japanese or Korean, which do not put spaces between words. I wrote add-ons to fill this gap:

- [cjk_index](https://rubygems.org/gems/cjk_index): dictionary-free full-text search for Chinese, Japanese and Korean, in pure Ruby and in the browser, and its [CollectionBuilder add-on](https://github.com/nakamura196/cjk-search_cb-add-on)
- [static_iiif](https://github.com/nakamura196/static_iiif): IIIF level 0 image files (tiles only for large images) and Presentation 3 manifests, generated with the site, and its [CollectionBuilder add-on](https://github.com/nakamura196/static-iiif_cb-add-on), which shows them in Universal Viewer
- [Museum theme](https://github.com/nakamura196/cb-museum-theme): modern and museum looks with a light/dark switch
- [CB-multilingual](https://nakamura196.github.io/cb-multilingual/): a template for collections in more than one language, where every word of the interface comes from one file per language
- [CollectionBuilder documentation in Japanese](https://cb.ldas.jp/ja/): a translation of the official documentation, with an added walkthrough for building a Japanese collection with the CJK search add-on

<figure>
  <img src="/images/topics/mc-cjk-search.jpg" alt="Table comparing search results of the original CollectionBuilder search and the CJK search" loading="lazy">
  <figcaption markdown="span">The same 58 records searched in two ways. The original CollectionBuilder search finds nothing for 鳥瞰図 (bird's-eye view), because it drops kanji in preprocessing; the cjk_index search finds 2. It also matches old and new character forms (圖/図). ([Try it](https://nakamura196.github.io/cb-ja-demo/compare.html))</figcaption>
</figure>

{% include video.html id="me46kC3JU8Q" title="cjk_index — Japanese, Chinese and Korean Search for CollectionBuilder" caption="A short demo of cjk_index in CollectionBuilder ([Article](https://tech.ldas.jp/en/posts/collectionbuilder-cjk-index-search/))" %}

## archives-lite

[archives-lite](https://github.com/nakamura196/archives-lite) is a lightweight system for publishing archival finding aids. It covers the core of ArchivesSpace with a static site built from a single CSV file: hierarchical description with ISAD(G) fields, Japanese full-text search that runs in the browser, IIIF images, and EAD3 export. An admin app for entering descriptions is included, but the public site needs no server.

- [Documentation](https://nakamura196.github.io/archives-lite/)
- [Demo](https://nakamura196.github.io/archives-lite-demo/): a finding-aid site for 28,074 records in four collections of the National Archives of Japan (Daijōkan and Cabinet records), built from their CC0 catalogue data in one CSV file

## Endings Project

The [Endings Project](https://endings.uvic.ca/) (University of Victoria) set out [principles](https://endings.uvic.ca/principles.html) for digital editions that should outlive their funding: no server-side processing, no external dependencies, every page usable on its own and without JavaScript, stable URLs, and a version and date on each page. I use them as a checklist when I build or rework sites. The [Kōi Genji Monogatari Text Database](https://kouigenjimonogatari.github.io/) was reworked along these lines: libraries that were loaded from CDNs are now bundled, the volume list and the 795 waka poems are written out as static HTML, and HTML validation and link checks run on every change.

<figure>
  <img src="/images/topics/mc-koui.jpg" alt="List of chapters, each with buttons for HTML, TEI/XML, LOD, DTS, PDF and EPUB" loading="lazy">
  <figcaption markdown="span">The Kōi Genji Monogatari Text Database: every chapter is offered as static HTML, TEI/XML, LOD, DTS, PDF and EPUB, all generated in advance. ([Open the site](https://kouigenjimonogatari.github.io/))</figcaption>
</figure>

Texts can also be offered as an API without a server. Digital Engishiki and Digital Suikoden write their [DTS](/topics/tei/#distributed-text-services-dts) responses out as static JSON files. I am also measuring how often public Omeka S collections actually change, to see where a static site would be enough (paper in preparation).

## Sites built this way

- [Kōi Genji Monogatari Text Database](https://kouigenjimonogatari.github.io/): the TEI of all 54 chapters of *The Tale of Genji*, as static pages that follow the Endings Principles (see above)
- [This website](https://nakamura196.github.io/): a static Jekyll site on GitHub Pages; the list of publications, talks and works is kept as JSON files in the [repository](https://github.com/nakamura196/nakamura196.github.io) and checked against researchmap every day
- [Toyo Bunko Paper Analysis Database](https://toyobunko-lab.jp/paper/): rebuilt from Omeka S into a static CollectionBuilder site at the same URL
- Yanaka–Nezu–Sendagi Magazine Archive: issues 1–10 of the local magazine *Yanaka, Nezu, Sendagi* (1984–) with IIIF images; menus and transcripts work without JavaScript, and changes are announced through ResourceSync
- [CollectionBuilder demo with East Asian materials](https://nakamura196.github.io/cb-ja-demo/): 58 items from the University of Tokyo Digital Archives (botanical books from the Agricultural Library, volumes of the *Joseon Veritable Records* in classical Chinese, and Korean books), built from the CB-multilingual template with CJK search, static IIIF and the museum theme, in Japanese and English
- [Non-text pages in 714 classical Japanese books](https://nakamura196.github.io/shohon-nontext-cb/): a CollectionBuilder site for checking a dataset of 76,381 page images (with or without text, rulers, colour charts, illustrations), using IIIF and cjk_index

<figure>
  <img src="/images/topics/mc-shohon-nontext.jpg" alt="Browse page with facets for text presence, page type and photographic aids" loading="lazy">
  <figcaption markdown="span">Browsing the non-text pages dataset: facets for text presence, page type (cover, endpaper, blank, illustration…), rulers and colour charts, and how each label was checked. ([Open the list](https://nakamura196.github.io/shohon-nontext-cb/browse.html))</figcaption>
</figure>


<figure>
  <img src="/images/topics/mc-toyo-paper.jpg" alt="Top page of the Toyo Bunko Paper Analysis Database with a search box" loading="lazy">
  <figcaption markdown="span">The Toyo Bunko Paper Analysis Database after the move from Omeka S to CollectionBuilder. Search runs in the browser. ([Open the site](https://toyobunko-lab.jp/paper/))</figcaption>
</figure>

## References

- Gil, Alex. 2015. “[The User, the Learner and the Machines We Make](https://go-dh.github.io/mincomp/thoughts/2015/05/21/user-vs-learner/).” *Minimal Computing* (GO::DH).
- Sayers, Jentery. 2016. “[Minimal Definitions](https://go-dh.github.io/mincomp/thoughts/2016/10/02/minimal-definitions/).” *Minimal Computing* (GO::DH).
- Risam, Roopika, and Alex Gil. 2022. “[Introduction: The Questions of Minimal Computing](https://dhq.digitalhumanities.org/vol/16/2/000646/000646.html).” *Digital Humanities Quarterly* 16 (2). https://doi.org/10.63744/b49fzhuz9hhz
- Pelletier, Briar Rose. 2025. “[The MAPS Online Archive & Repository: Creating a Digital Twin of Community-Based Cultural Heritage with CollectionBuilder](https://doi.org/10.17928/jjadh.8.1_27).” *Journal of the Japanese Association for Digital Humanities* 8 (1): 27–40.
- The Endings Project. 2023. “[Principles](https://endings.uvic.ca/principles.html).” Version 2.2.1, 2023-03-03.
- Yokoyama, Setsuko. 2022. “[Mochitsu motaretsu OA](https://www.dhii.jp/DHM/dhm134-1)” (in Japanese). *Digital Humanities Monthly* 134 (part 1).
- Murata, Yuna. 2025. “[E2826: Report on Digital Humanities 2025](https://current.ndl.go.jp/e2826)” (in Japanese). *Current Awareness-E* 509.
