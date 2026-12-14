---
title: "デジタル保存（デジタルプリザベーション）"
lang: ja
order: 1
permalink: /ja/topics/digital-preservation/
alt_url: /topics/digital-preservation/
summary: "デジタル資料を数十年先まで読める状態に保つ。Archivematica、a3m、Archival Packager。"
projects: [Archivematica, a3m, Archival Packager]
---

デジタル保存は、デジタル資料を、それを作ったシステムが無くなった後も使える状態に保つ取り組みです。具体的には、ファイルが変わっていないかを確かめ（フィクシティ）、ファイル形式を同定し、資料に対して行った処理をすべて記録し、ファイルとその記録をまとめてアーカイブ情報パッケージ（AIP）にします。その枠組みが OAIS 参照モデルです。日本のデジタルアーカイブは、画像とメタデータの公開には力を注いできましたが、この部分の取り組みはまだ少ない状況です。そのためのオープンソースの道具を日本の資料で試し、分かったことを公開しています。

## Archivematica

[Archivematica](https://www.archivematica.org/) は、Artefactual 社が開発するオープンソースのデジタル保存システムです。受け入れた資料ごとに、ウイルス検査、ファイル形式の同定、形式の変換（ノーマライズ）、METS・PREMIS のメタデータ作成といった処理を順に行い、結果を AIP として保管します。[REST API を扱う道具](https://github.com/nakamura196/archivematica_tools)や、[CAD データの長期保存のための見本データ](https://github.com/nakamura196/archivematica-cad-sample)（コードで書いた 3D モデル（build123d）、その STEP・STL の書き出し、そこから Archivematica が作った AIP の METS）を作りました。

AIP が中身を本当に守れているかを確かめるため、[故障を注入する道具](https://github.com/nakamura196/oais-genji-fault-injection)も作りました。校異源氏物語テキストの公開版の AIP を決まった手順で壊し、どの整合性の検査がその損傷に気づくかを記録します。

<figure>
  <img src="/images/topics/dp-archivematica.jpg" alt="Archivematica の Ingest 画面。CAD の見本データ（cad-bracket-sample）に対する METS 生成・AIP 作成などのマイクロサービスが並んでいる" loading="lazy">
  <figcaption markdown="span">Archivematica の Ingest 画面。CAD の見本データ（`cad-bracket-sample`）に対して、検証・正規化・METS 生成・AIP 保管のマイクロサービスが順に実行された様子。</figcaption>
</figure>

## a3m

[a3m](https://github.com/artefactual-labs/a3m) は、Archivematica から AIP を作る部分だけを切り出した軽量版です。操作画面は無く、コンテナ 1 つで動きます。Archivematica のサーバ一式を運用できない小さなプロジェクトに向いています。Docker で起動し、見本の画像から AIP を作り、中の BagIt・METS・PREMIS のファイルを順に確かめる手順を、解説としてまとめました。

<figure>
  <img src="/images/topics/dp-a3m-ja.jpg" alt="Docker で動かした a3m にコマンドを渡し、見本の画像フォルダから AIP（.7z）を生成した端末の画面" loading="lazy">
  <figcaption markdown="span">Docker 上の a3m を使い、見本の画像フォルダから AIP（`.7z` パッケージ）を生成した実行画面。</figcaption>
</figure>

## Archival Packager

[Archival Packager](https://ap.ldas.jp/) は、デジタル資料から OAIS の情報パッケージ（SIP・AIP）を作る、macOS と Windows のアプリです。コマンドを打つ必要はありません。siegfried でファイル形式を同定し、ClamAV でウイルスを検査し、SHA-256 のチェックサムを記録して、METS・PREMIS のメタデータとともに BagIt のパッケージにまとめます。Archivematica が行う処理を必要としながら、そのためのサーバを運用できないアーカイブズや小さなプロジェクトのためのものです（[GitHub](https://github.com/nakamura196/archival-packager)）。

<figure>
  <img src="/images/topics/dp-archival-packager-ja.jpg" alt="Archival Packager の画面。左に作成モードと入力・出力先、右に siegfried・SHA-256・ClamAV・個人情報チェックの進捗と作成結果が表示されている" loading="lazy">
  <figcaption markdown="span">Archival Packager の画面。形式同定（siegfried）、SHA-256 計算、ウイルス検査（ClamAV）、個人情報候補の確認を経て SIP を作成し、そのまま AIP 作成へ進める。</figcaption>
</figure>

## 関連する論文

[デジタル人文学](/ja/topics/digital-humanities/#archive)の頁にまとめています。
