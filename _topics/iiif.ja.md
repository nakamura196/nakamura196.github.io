---
title: "IIIF"
lang: ja
order: 3
permalink: /ja/topics/iiif/
alt_url: /topics/iiif/
summary: "画像・音声・動画・3D を IIIF で共有する。ビューア Kasane と IIIF Annotator。"
projects: [Kasane, IIIF Annotator]
---

IIIF（International Image Interoperability Framework）は、画像などのメディアを公開するための共通の API の集まりです。これに沿って公開したコレクションは、ファイルを複製しなくても、どの IIIF ビューアでも開くことができ、ほかの機関の資料と並べて比べたり、第三者が注記を付けたりできます。これまでに構築したデジタルアーカイブの多くは、画像を IIIF で公開しています。あわせて、IIIF をより活かすための道具を作っています。

## Kasane

[IIIF Kasane](https://kasane.ldas.jp/)（重ね）は、IIIF マニフェストを開き、その中身を 1 つの画面に重ねて表示するビューアです。画像・音声・動画・3D モデル・注記を扱えます。IIIF Presentation API 3.0 はこれらをすべて扱えますが、多くのビューアは画像しか表示しません。Kasane は、資料の 3D 計測や、時刻付きの書き起こしを持つ録音のような、新しい種類の IIIF の資料のためのものです。オープンソースで公開しており（[GitHub](https://github.com/nakamura196/iiif-kasane)）、海外にも利用者がいます。姉妹の道具として、TEI の [Awase](/ja/topics/tei/)、Linked Data の [Musubi](/ja/topics/lod/) があります。

<figure>
  <img src="/images/topics/iiif-kasane-ja.jpg" alt="IIIF Kasane の表示画面。地球儀の 3D モデルの上に注記の印が重なり、右側にアノテーションの一覧が表示されている" loading="lazy">
  <figcaption markdown="span">IIIF Kasane で注記付きの 3D モデルを開いた画面。3D モデル上の地点と右側のアノテーション一覧を連動して閲覧できる。</figcaption>
</figure>

## IIIF Annotator

[IIIF Annotator](https://anno.ldas.jp/) は、IIIF の画像に注記（アノテーション）を付ける道具です。画像を開き、範囲を描いて、そこに注記を書きます。Annotorious v3 を使い、注記を保存して共有し、後から開き直せるようにしています（[GitHub](https://github.com/nakamura196/iiif-annotator)、[作品等](/ja/works/ldas-iiifAnnotator)）。

<figure>
  <img src="/images/topics/iiif-annotator-ja.jpg" alt="IIIF Annotator の編集画面。中央に『百鬼夜行図』の IIIF 画像、右側に矩形・多角形の描画ボタンとアノテーション詳細欄が表示されている" loading="lazy">
  <figcaption markdown="span">IIIF Annotator の編集画面。『百鬼夜行図』（東京大学デジタルアーカイブポータル）の IIIF 画像を開き、矩形や多角形で範囲を指定して注記・タグを付けられる。</figcaption>
</figure>

## 関連する論文

[デジタル人文学](/ja/topics/digital-humanities/#image)の頁にまとめています。
