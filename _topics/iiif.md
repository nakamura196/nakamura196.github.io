---
title: "IIIF"
lang: en
order: 3
permalink: /topics/iiif/
alt_url: /ja/topics/iiif/
summary: "Sharing images, audio, video and 3D through the International Image Interoperability Framework: the Kasane viewer and IIIF Annotator."
projects: [Kasane, IIIF Annotator]
---

The International Image Interoperability Framework (IIIF) is a set of shared APIs for publishing images and other media. A collection that follows it can be opened in any IIIF viewer, compared with items held elsewhere, and annotated by others, without copying the files. Most of the digital archives I have built publish their images through IIIF, and I have worked on tools that make more of it.

## Kasane

[IIIF Kasane](https://kasane.ldas.jp/) (重ね, "layering") is a viewer that opens a IIIF Manifest and layers what it contains: images, audio, video, 3D models and annotations, on one screen. IIIF Presentation API 3.0 allows all of these, but most viewers show only images. Kasane is meant for the newer kinds of IIIF content, such as 3D scans of objects and recordings with time-coded transcripts. It is open source ([GitHub](https://github.com/nakamura196/iiif-kasane)) and has users outside Japan. Its sister tools are [Awase](/topics/tei/) for TEI and [Musubi](/topics/lod/) for Linked Data.

<figure>
  <img src="/images/topics/iiif-kasane-en.jpg" alt="IIIF Kasane displaying a 3D globe model with annotation markers and an annotations list on the right" loading="lazy">
  <figcaption markdown="span">IIIF Kasane displaying an annotated 3D model, linking markers on the object with the annotation panel on the right.</figcaption>
</figure>

## IIIF Annotator

[IIIF Annotator](https://anno.ldas.jp/) is a tool for adding annotations to IIIF images: you open an image, draw a region and write a note on it. It uses Annotorious v3, and saves the annotations so that they can be shared and reopened ([GitHub](https://github.com/nakamura196/iiif-annotator), [Works](/works/ldas-iiifAnnotator)).

<figure>
  <img src="/images/topics/iiif-annotator-en.jpg" alt="IIIF Annotator showing a IIIF image of Hyakki Yagyo with rectangle and polygon drawing tools and annotation details on the right" loading="lazy">
  <figcaption markdown="span">IIIF Annotator displaying a IIIF image of *Hyakki Yagyō-zu* (UTokyo Digital Archives Portal), with rectangle/polygon tools and annotation fields on the right.</figcaption>
</figure>

## Related papers

See [Digital Humanities](/topics/digital-humanities/#image).
