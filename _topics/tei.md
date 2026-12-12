---
title: "TEI"
lang: en
order: 4
permalink: /topics/tei/
alt_url: /ja/topics/tei/
summary: "Encoding historical texts with the Text Encoding Initiative Guidelines: Awase, the Digital Tale of Genji, Digital Engishiki, Digital Suikoden, the Shibusawa Eiichi Diary, DTS APIs and CETEIcean."
projects: [Awase, Utsushi, TEI Genetic Editions Viewer, Digital Tale of Genji, Digital Engishiki, Digital Suikoden, Shibusawa Eiichi Diary]
---

The Text Encoding Initiative (TEI) Guidelines are the common way to encode texts for research in XML: not only the words, but variant readings between manuscripts, people and places, speakers, and links to page images. A TEI text can be reused, searched and displayed in many ways long after the first website is gone. I have encoded Japanese and Chinese classics in TEI and built tools to read them.

## Awase

[Awase](https://awase.ldas.jp/) (合せ, "putting together") is a viewer that brings the parts of a TEI document together on one screen: the text in vertical or horizontal writing, IIIF page images, parallel translations, variant readings, named entities, speakers, maps and timelines. It also offers display styles written in XSLT, a side-by-side comparison of two IIIF manifests with their transcriptions, and a browser for Distributed Text Services (DTS) collections. It runs as a static web application ([GitHub](https://github.com/nakamura196/awase)).

<figure>
  <img src="/images/topics/tei-awase.jpg" alt="Awase showing chapter 1 of the Tale of Genji in vertical writing, with the list of variant readings" loading="lazy">
  <figcaption markdown="span">Awase: chapter 1 ("Kiritsubo") of the *Kōi Genji Monogatari* in vertical writing. Dotted marks in the text show where manuscripts differ; the right pane lists the variant readings for each place. ([Open this view](https://awase.ldas.jp/en/viewer/?u=https%3A%2F%2Ftei-eaj.github.io%2Fkoui%2Fdata%2F01_with_wit_images.xml&dir=v))</figcaption>
</figure>

## Utsushi

[Utsushi](https://tei-editor.ldas.jp/) (写し, "a copy made by hand"; formerly the TEI/OCR Editor) is a web editor for transcribing digitized materials in TEI/XML. It shows the IIIF page image next to the text, runs OCR in the browser, and lets you draw and correct the zones and lines that tie each part of the transcription to its place on the page.

<figure>
  <img src="/images/topics/tei-utsushi.jpg" alt="Utsushi with transcribed lines on the left and the page image with numbered line zones on the right" loading="lazy">
  <figcaption markdown="span">Utsushi with its English sample: each transcribed line (left) is tied to a numbered zone on the page image (right). ([Open the sample](https://tei-editor.ldas.jp/en/editor?sample=english))</figcaption>
</figure>

## TEI Genetic Editions Viewer

The [TEI Genetic Editions Viewer](https://ge-viewer.ldas.jp/) is a prototype digital critical edition of Jean-Jacques Rousseau's Geneva manuscript. A genetic edition records how a text was written: deletions, additions and rewritings on the page. The viewer shows these layers of revision, encoded in TEI, together with the manuscript images.

<figure>
  <img src="/images/topics/tei-genetic-viewer.jpg" alt="Three panes: transcription, a timeline of revisions, and the manuscript facsimile" loading="lazy">
  <figcaption markdown="span">TEI Genetic Editions Viewer: a page of Rousseau's Geneva manuscript as transcription, as a timeline of revisions, and as the facsimile. ([Open the sample page](https://ge-viewer.ldas.jp/main))</figcaption>
</figure>

## Digital Tale of Genji

The [Digital Tale of Genji](https://genji.dl.itc.u-tokyo.ac.jp/) is a research platform for *The Tale of Genji* that links the text of the *Kōi Genji Monogatari* edition, encoded in TEI, to IIIF images of manuscripts and printed editions. The [Kōi Genji Monogatari Text Database](https://kouigenjimonogatari.github.io/) publishes the TEI of all 54 chapters, with LOD and a DTS API. See [Projects](/projects/#digital-genji) for my role.

<figure>
  <img src="/images/topics/tei-genji.jpg" alt="Top page of the Digital Tale of Genji" loading="lazy">
  <figcaption markdown="span">Top page of the [Digital Tale of Genji](https://genji.dl.itc.u-tokyo.ac.jp/). The menu leads to the text with images, the variant-reading tools and the TEI text database.</figcaption>
</figure>

## Digital Engishiki

[Digital Engishiki](https://khirin-t.rekihaku.ac.jp/engishiki/), with the National Museum of Japanese History, encodes the *Engishiki* (a 10th-century code of procedures) in TEI and shows it with IIIF images of the original. I structured the text and built the viewer.

<figure>
  <img src="/images/topics/tei-engishiki.jpg" alt="Engishiki viewer with the manuscript images on the left and the structured text on the right" loading="lazy">
  <figcaption markdown="span">Digital Engishiki: the manuscript (left) and the TEI text (right), with the articles numbered and the terms marked. ([Open this volume](https://khirin-t.rekihaku.ac.jp/engishiki/en/viewer/5))</figcaption>
</figure>

## Digital Suikoden

[Digital Suikoden](https://suikoden.ldas.jp/) publishes TEI transcriptions of Ming-period printed editions of *Shuihu zhuan* (*Water Margin*). Readers can compare text and page images side by side, and follow annotated people and places through the story.

<figure>
  <img src="/images/topics/tei-suikoden.jpg" alt="Suikoden viewer with vertical Chinese text on the left and the printed page on the right" loading="lazy">
  <figcaption markdown="span">Digital Suikoden: the opening of chapter 1 in the Liu Xingwo edition, text beside the printed page; names of people are highlighted in blue. ([Open this volume](https://suikoden.ldas.jp/data/%E5%8A%89%E8%88%88%E6%88%91%E6%9C%AC%E5%B7%BB%E4%B8%80.html))</figcaption>
</figure>

## Shibusawa Eiichi Diary

The [Shibusawa Eiichi Diary](https://shibusawa-dlab.github.io/app1/en/) publishes in TEI the diaries (1868–1930) and meeting notices of the entrepreneur Shibusawa Eiichi, from supplementary volumes 1 and 2 of the *Shibusawa Eiichi Denki Shiryō*. It is the result of a 2020 research project at the National Museum of Japanese History, carried out with the Shibusawa Eiichi Memorial Foundation. I extracted the dates from the text and built the site. It offers the text as TEI, HTML, PDF and EPUB, and views built from the encoding: a calendar, a map, a network of people and an Ngram viewer.

<figure>
  <img src="/images/topics/tei-shibusawa-calendar.jpg" alt="Calendar with a bar chart of diary entries per year and a grid of years and months" loading="lazy">
  <figcaption markdown="span">The calendar of the Shibusawa Eiichi Diary, built from the dates encoded in the TEI: entries per year (top) and per month (grid). ([Open the calendar](https://shibusawa-dlab.github.io/app1/calendar))</figcaption>
</figure>

## Distributed Text Services (DTS)

[DTS](https://dtsapi.org/) is an API for listing texts and retrieving their parts (a chapter, a poem, a line) in a standard way, so that one client can read texts from many projects. I publish DTS for the projects above and for others:

- Kōi Genji Monogatari Text Database: a [DTS 1.0 API](https://genji.ldas.jp/api/dts) served by an open-source TypeScript server ([GitHub](https://github.com/nakamura196/dts-typescript))
- Digital Engishiki and Digital Suikoden: the DTS responses are written out as static JSON files beside the site, so no server is needed ([Engishiki](https://khirin-t.rekihaku.ac.jp/engishiki/api/dts/index.json), [Suikoden](https://suikoden.ldas.jp/api/dts/collections.json))
- [U-Renja](https://u-renja.toyobunko-lab.jp/) (Toyo Bunko): OCR text of the Jiaxing-edition Buddhist canon in TEI, one document per volume, linked to the IIIF manifests ([DTS](https://u-renja.toyobunko-lab.jp/api/dts)). The site's own transcription viewer is a DTS client: it fetches each page of text from this API
- [Kanō Collection, University of Tokyo Library](https://kanokp.lib.u-tokyo.ac.jp/) ([DTS](https://kanokp.lib.u-tokyo.ac.jp/api/dts))
- [dip-s](https://dip-s.lab.hi.u-tokyo.ac.jp/): OCR text of the printed source collections of the Historiographical Institute, University of Tokyo ([DTS](https://dip-s.lab.hi.u-tokyo.ac.jp/api/dts))
- [MEI viewer](https://github.com/nakamura196/mei-viewer): music encoding (MEI) offered through a static DTS API on GitHub Pages ([DTS](https://nakamura196.github.io/mei-viewer/dts/index.json))

<figure>
  <img src="/images/topics/tei-urenja-viewer.jpg" alt="U-Renja viewer with vertical text on the left and the page image on the right" loading="lazy">
  <figcaption markdown="span">The U-Renja transcription viewer. The text on the left is fetched page by page from the site's DTS API and shown beside the IIIF image. ([Open this page](https://u-renja.toyobunko-lab.jp/api/tei-viewer/001-01?canvas=https%3A%2F%2Fu-renja.toyobunko-lab.jp%2Fapi%2Fiiif%2F2%2F001-01%2Fcanvas%2Fp6))</figcaption>
</figure>

For reading, [Awase](https://awase.ldas.jp/) opens any DTS entry point.

<figure>
  <img src="/images/topics/tei-dts-catalog.jpg" alt="Awase's DTS catalog with an entry box and a list of example endpoints" loading="lazy">
  <figcaption markdown="span">The DTS catalog in Awase. Paste any DTS entry point, or pick one of the examples: the Kōi Genji API above, and projects elsewhere such as DraCor, Alpheios and Perseus. ([Open the catalog](https://awase.ldas.jp/en/dts/))</figcaption>
</figure>

## CETEIcean

[CETEIcean](https://github.com/TEIC/CETEIcean) displays TEI in the browser by turning each TEI element into an HTML custom element of the same name, so the encoding stays available to CSS and scripts. I use it for small editions: [Goethe's signed letters](https://utda.github.io/goethe/) and Mori Ōgai's [*Von West nach Ost*](https://utda.github.io/ogai/) (University of Tokyo Digital Archives), and the [Domesday Book text viewer](https://gdb.ldas.jp/). It also shows the result in the [DOCX → TEI converter](https://toyo-bunko.github.io/tei-tools/) used in workshops at the Toyo Bunko. Awase's renderer follows the same idea, but builds the elements one by one without `innerHTML`, so a script inside a fetched TEI file never runs.


<figure>
  <img src="/images/topics/tei-ceteicean-goethe.jpg" alt="Goethe letter edition with metadata, the transcribed letter and the facsimile" loading="lazy">
  <figcaption markdown="span">A letter from Goethe, displayed with CETEIcean: TEI header (left), the text with the encoded words highlighted (centre), and the IIIF image (right). ([Open the edition](https://utda.github.io/goethe/en))</figcaption>
</figure>

## Related papers

See [Digital Humanities](/topics/digital-humanities/#tei).
