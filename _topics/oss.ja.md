---
title: "オープンソースソフトウェア"
lang: ja
order: 6
permalink: /ja/topics/oss/
alt_url: /topics/oss/
summary: "海外のオープンソースの資料公開ソフトを日本の資料に合わせる。Omeka S と ArchivesSpace。ほかに試したソフトの紹介動画も。"
projects: [Omeka S, ArchivesSpace, Drupal, ResourceSpace, Archivematica]
---

デジタルアーカイブの多くは、国際的なコミュニティが開発するオープンソースソフトウェアの上に作られています。こうした道具は英語を前提に作られていることが多く、日本語の検索がうまく動かない、画面の翻訳が一部しか無い、IIIF に対応していない、といった問題が起こります。これらの道具でアーカイブを構築し、その隙間を埋めるために書いたモジュール・テーマ・設定を公開して、日本のほかの機関も使えるようにしています。

## Omeka S

[Omeka S](https://omeka.org/s/)（ロイ・ローゼンツワイグ歴史・ニューメディアセンター／Digital Scholar）は、コレクションと展示をウェブで公開するためのプラットフォームです。構築を担当した東京大学学術資産等アーカイブズプラットフォームや東洋文庫 画像公開リポジトリの土台になっています。主に次のものを公開しています。

- [IiifViewers](https://github.com/nakamura196/Omeka-S-module-IiifViewers): IIIF マニフェストへのリンクを示し、資料を IIIF ビューアで開く
- [FixCjkSearch](https://github.com/nakamura196/Omeka-S-module-FixCjkSearch): 中国語・日本語・韓国語の全文検索を直す
- [Bootstrap 5 テーマ](https://github.com/nakamura196/Omeka-S-theme-Bootstrap5): ライト・ダーク、配色の設定、引用、共有、IIIF のリンク
- [Omeka S Themes](https://omeka.ldas.jp/): Omeka S のテーマを見た目で一覧できるページ
- [omeka-s-docker](https://github.com/nakamura196/omeka-s-docker): IIIF に対応した Omeka S の Docker 構成

{% include video.html id="6Z9ITi5O4Ww" title="Omeka S 4.2.1 — インストールから公開まで" caption="Omeka S 4.2.1 — インストールから公開まで（[解説ページ](https://tech.ldas.jp/ja/tutorials/omeka-s-install/)）" %}

## ArchivesSpace

[ArchivesSpace](https://archivesspace.org/) は、アーカイブズの記述と管理のためのオープンソースのシステムです。[archivesspace-ja](https://github.com/nakamura196/archivesspace-ja) は、ArchivesSpace 4.2.1 を日本語で使うためのプラグインと Solr の設定をまとめたものです。画面の翻訳の修正、旧字・新字をまたいだ検索、日本語の文字バイグラムによる索引、IIIF の画像を表示するプラグインを含みます。

{% include video.html id="X68bzUbqTD4" title="ArchivesSpace — 職員用・閲覧者向けの画面と日本語表示" caption="ArchivesSpace — 職員用・閲覧者向けの画面と日本語表示（[解説ページ](https://tech.ldas.jp/ja/tutorials/archivesspace-staff-ui/)）" %}

## 資料の管理と公開

ここから下は、実際に導入したり動かしたりして確かめたソフトです。動画の音声は音声合成です。

### Drupal

[Drupal](https://www.drupal.org/) は、汎用のコンテンツ管理システムです。資料の種類ごとに項目を設計でき、登録したデータを API で外へ渡せます。

{% include video.html id="10tFgtqdOYc" title="Drupal 11 — Docker での起動から基本的な使い方まで" caption="Drupal 11 — Docker での起動から基本的な使い方まで（[解説ページ](https://tech.ldas.jp/ja/tutorials/drupal-docker/)）" %}

### ResourceSpace

[ResourceSpace](https://www.resourcespace.com/) は、写真や映像などのファイルをメタデータと一緒に管理するデジタル資産管理システムです。日本語の検索が 0 件になる問題は、原因を調べ、[小さなプラグインで直す方法](https://tech.ldas.jp/ja/posts/resourcespace-japanese-search/)を記事にまとめました。

{% include video.html id="TUHm5BHpz2E" title="ResourceSpace — 公式 Docker での起動から基本的な使い方まで" caption="ResourceSpace — 公式 Docker での起動から基本的な使い方まで（[解説ページ](https://tech.ldas.jp/ja/tutorials/resourcespace-docker/)）" %}

### CollectionSpace

[CollectionSpace](https://collectionspace.org/) は、博物館の収蔵品の管理システムです。

{% include video.html id="w5V8qhxcmTw" title="CollectionSpace 9.0 — Docker での構築から基本的な使い方まで" caption="CollectionSpace 9.0 — Docker での構築から基本的な使い方まで（[解説ページ](https://tech.ldas.jp/ja/tutorials/collectionspace-docker/)）" %}

### Piwigo

[Piwigo](https://piwigo.org/) は、写真をアルバムに分けて管理し、公開するソフトです。

{% include video.html id="7Yg4UoYm5uA" title="Piwigo — Docker での導入からアルバム・一括編集・権限まで" caption="Piwigo — Docker での導入からアルバム・一括編集・権限まで（[解説ページ](https://tech.ldas.jp/ja/tutorials/piwigo-docker/)）" %}

### Spotlight

[Spotlight](https://github.com/projectblacklight/spotlight) は、検索画面の仕組み Blacklight の上で、デジタル展示を組み立てるソフトです。

{% include video.html id="7BXd_Q1Bw-o" title="Spotlight — Blacklight ベースのデジタル展示プラットフォーム" caption="Spotlight — Blacklight ベースのデジタル展示プラットフォーム（[記事](https://tech.ldas.jp/ja/posts/spotlight-iiif-exhibit-local-verification/)）" %}

## 長期保存

### Archivematica

[Archivematica](https://www.archivematica.org/) は、デジタル資料を長期保存用のパッケージ（AIP）にまとめるシステムです。

{% include video.html id="iEqrqLqH6Mc" title="Archivematica のバックログで評価選別（Appraisal）" caption="Archivematica のバックログで評価選別（Appraisal）（[記事](https://tech.ldas.jp/ja/posts/archivematica-backlog-appraisal/)）" %}

### a3m

[a3m](https://github.com/artefactual-labs/a3m) は、Archivematica から AIP を作る機能を取り出した軽量版です。

{% include video.html id="mCIbIru2Dk4" title="a3m — Docker で AIP を作って中身を確かめる" caption="a3m — Docker で AIP を作って中身を確かめる（[解説ページ](https://tech.ldas.jp/ja/tutorials/a3m-docker/)）" %}

## 注釈と分析

### IMMARKUS

[IMMARKUS](https://immarkus.xmarkus.org/) は、画像に構造化した注釈を付けるツールです。ブラウザの中で動き、IIIF の画像も扱えます。

{% include video.html id="53tkBVQGfNE" title="IMMARKUS — IIIF 画像に注釈をつける" caption="IMMARKUS — IIIF 画像に注釈をつける（[解説ページ](https://tech.ldas.jp/ja/tutorials/immarkus/)）" %}

### Voyant Tools

[Voyant Tools](https://voyant-tools.org/) は、ブラウザで使えるテキスト分析の環境です。

{% include video.html id="Hy0xZQ3T0MY" title="Voyant Tools でテキスト分析 — 日記コーパスを可視化" caption="Voyant Tools でテキスト分析 — 日記コーパスを可視化（[記事](https://tech.ldas.jp/ja/posts/dh-tool-voyant-tools/)）" %}

### RAWGraphs

[RAWGraphs](https://www.rawgraphs.io/) は、表形式のデータから図を作るツールです。

{% include video.html id="Csrc0kQw28s" title="RAWGraphs — CSV から可視化を作る" caption="RAWGraphs — CSV から可視化を作る（[記事](https://tech.ldas.jp/ja/posts/dh-tool-rawgraphs/)）" %}

## ほかに試したソフト

試した記録を記事にしています。

- [AtoM](https://tech.ldas.jp/ja/posts/8c2b1671063611/): アーカイブズの目録の作成と公開
- [Alfresco](https://tech.ldas.jp/ja/posts/761338a117acae/): 文書管理とレコード管理
- [Dataverse](https://tech.ldas.jp/ja/posts/5868ec4975eb42/): 研究データの公開
- [Nextcloud](https://tech.ldas.jp/ja/posts/nextcloud-iiif-ocr-content-search/): ファイル共有。IIIF の配信と OCR の全文検索を組み込む試作
- [Strapi](https://tech.ldas.jp/ja/posts/8620bce8ebe340/): API を中心にしたコンテンツ管理
- [Cantaloupe](https://tech.ldas.jp/ja/posts/a4d0b95ab20e1e/): IIIF の画像サーバ
- [TEI Publisher](https://tech.ldas.jp/ja/posts/5d51f566275da7/): TEI のデジタル・エディションの公開
- [Recogito](https://tech.ldas.jp/ja/posts/80c2d905eee8f1/): テキストと画像への注釈
- [Tropy](https://tech.ldas.jp/ja/posts/15fadee412c96d/): 研究用に撮った資料写真の整理
- [Wikibase](https://tech.ldas.jp/ja/posts/50a911a3a90fab/): リンクトデータの知識ベース（wikibase.cloud を使用）
- [Peripleo](https://tech.ldas.jp/ja/posts/7e9b4a6fa21a72/): 場所に関わるデータの地図表示
- [Zotero](https://tech.ldas.jp/ja/posts/7f6f68aab4d312/): 文献管理
