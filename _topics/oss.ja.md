---
title: "オープンソースソフトウェア"
lang: ja
order: 6
permalink: /ja/topics/oss/
alt_url: /topics/oss/
summary: "海外のオープンソースの資料公開ソフトを日本の資料に合わせる。Omeka S と ArchivesSpace。"
projects: [Omeka S, ArchivesSpace]
---

デジタルアーカイブの多くは、国際的なコミュニティが開発するオープンソースソフトウェアの上に作られています。こうした道具は英語を前提に作られていることが多く、日本語の検索がうまく動かない、画面の翻訳が一部しか無い、IIIF に対応していない、といった問題が起こります。これらの道具でアーカイブを構築し、その隙間を埋めるために書いたモジュール・テーマ・設定を公開して、日本のほかの機関も使えるようにしています。

## Omeka S

[Omeka S](https://omeka.org/s/)（ロイ・ローゼンツワイグ歴史・ニューメディアセンター／Digital Scholar）は、コレクションと展示をウェブで公開するためのプラットフォームです。構築を担当した東京大学学術資産等アーカイブズプラットフォームや東洋文庫 画像公開リポジトリの土台になっています。主に次のものを公開しています。

- [IiifViewers](https://github.com/nakamura196/Omeka-S-module-IiifViewers): IIIF マニフェストへのリンクを示し、資料を IIIF ビューアで開く
- [FixCjkSearch](https://github.com/nakamura196/Omeka-S-module-FixCjkSearch): 中国語・日本語・韓国語の全文検索を直す
- [Bootstrap 5 テーマ](https://github.com/nakamura196/Omeka-S-theme-Bootstrap5): ライト・ダーク、配色の設定、引用、共有、IIIF のリンク
- [Omeka S Themes](https://omeka.ldas.jp/): Omeka S のテーマを見た目で一覧できるページ
- [omeka-s-docker](https://github.com/nakamura196/omeka-s-docker): IIIF に対応した Omeka S の Docker 構成

## ArchivesSpace

[ArchivesSpace](https://archivesspace.org/) は、アーカイブズの記述と管理のためのオープンソースのシステムです。[archivesspace-ja](https://github.com/nakamura196/archivesspace-ja) は、ArchivesSpace 4.2.1 を日本語で使うためのプラグインと Solr の設定をまとめたものです。画面の翻訳の修正、旧字・新字をまたいだ検索、日本語の文字バイグラムによる索引、IIIF の画像を表示するプラグインを含みます。
