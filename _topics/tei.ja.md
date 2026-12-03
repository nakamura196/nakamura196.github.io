---
title: "TEI"
lang: ja
order: 4
permalink: /ja/topics/tei/
alt_url: /topics/tei/
summary: "TEI ガイドラインで古典のテキストを構造化する。Awase、デジタル源氏物語、デジタル延喜式、デジタル水滸伝。"
projects: [Awase, TEI/OCR Editor, TEI Genetic Editions Viewer, デジタル源氏物語, デジタル延喜式, デジタル水滸伝]
---

TEI（Text Encoding Initiative）ガイドラインは、研究のためのテキストを XML で記述する共通の方法です。本文の文字だけでなく、写本どうしの異同、人物や場所、話し手、頁の画像との対応も記述できます。TEI で記述したテキストは、最初のウェブサイトが無くなった後も、検索や表示、別の用途に使い続けられます。日本と中国の古典を TEI で記述し、それを読むための道具を作っています。

## Awase

[Awase](https://awase.ldas.jp/)（合せ）は、TEI 文書の要素を 1 つの画面にまとめて表示するビューアです。縦書き・横書きの本文、IIIF の頁の画像、対訳、異文、固有表現、話し手、地図、年表を並べて見ることができます。XSLT で書いた表示様式、2 つの IIIF マニフェストの画像と翻刻の比較、DTS（Distributed Text Services）のコレクションの閲覧も備えています。静的なウェブアプリケーションとして動きます（[GitHub](https://github.com/nakamura196/awase)）。

## TEI/OCR Editor

[TEI/OCR Editor](https://tei-editor.ldas.jp/) は、デジタル化した資料を TEI/XML で翻刻するためのウェブの編集画面です。IIIF の頁の画像を本文の隣に表示し、ブラウザの中で OCR を行い、翻刻の各部分を頁の上の位置と結び付ける領域（zone）と行を、描いたり直したりできます。

## TEI Genetic Editions Viewer

[TEI Genetic Editions Viewer](https://ge-viewer.ldas.jp/) は、ジャン＝ジャック・ルソーの『ジュネーヴ草稿』のデジタル校訂版の試作です。生成論的校訂版（genetic edition）は、本文がどのように書かれたか、つまり紙面上の削除・加筆・書き換えを記録します。TEI で記述したこれらの推敲の層を、草稿の画像とともに表示します。

## デジタル源氏物語

[デジタル源氏物語](https://genji.dl.itc.u-tokyo.ac.jp/)は、『校異源氏物語』の本文を TEI で記述し、写本・版本の IIIF の画像と結び付けた、『源氏物語』の研究のためのプラットフォームです。[校異源氏物語テキストDB](https://kouigenjimonogatari.github.io/) では、全 54 帖の TEI を、LOD・DTS API とともに公開しています。役割は[プロジェクト](/ja/projects/#digital-genji)の頁を参照してください。

## デジタル延喜式

[デジタル延喜式](https://khirin-t.rekihaku.ac.jp/engishiki/)は、国立歴史民俗博物館との共同研究で、『延喜式』（10 世紀の法典の施行細則）を TEI で記述し、原本の IIIF の画像とともに表示するものです。本文の構造化とビューアの構築を担当しました。

## デジタル水滸伝

[デジタル水滸伝](https://suikoden.ldas.jp/)は、明代刊本『水滸伝』諸本の翻刻を TEI で公開するものです。本文と画像を並べて比べ、注記した人名・地名を物語の中でたどることができます。
