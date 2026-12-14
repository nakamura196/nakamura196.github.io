---
title: "データスペース・Web3"
lang: ja
order: 10
permalink: /ja/topics/dataspace/
alt_url: /topics/dataspace/
summary: "提供する機関がデータの管理を保ったまま、文化資源のデータを共有し利用する。LDAS DataSpace と Clio-X。"
projects: [LDAS DataSpace, Clio-X]
---

文化資源のデータは、すべてを公開できるわけではありません。新聞、報道写真、地域のアーカイブには、権利や個人情報の条件が付くことが多くあります。データスペースは、こうしたデータを各機関が手元に置き、利用の条件を自ら決めたまま、機関をまたいで発見し利用できるようにする仕組みです。提供者が自らのデータの扱いを決められることをデータ主権（data sovereignty）といい、欧州の IDSA（International Data Spaces Association）や Gaia-X が進めるデータスペースの中心にある考え方です。分散型識別子、検証可能な資格情報、ブロックチェーン、Compute-to-Data といった Web3 の技術は、誰が何を使ってよいかを証明する方法や、データを渡さずに分析を行う方法を与えます。これらの方法を、日本の文化資源で試しています。

## LDAS DataSpace

[LDAS DataSpace](https://ds.ldas.jp/) は、文化資源・メディアのデータスペースのポータルのプロトタイプで、実証運用をしています。新聞・報道写真・地域アーカイブ・学術コーパスを、各提供機関がデータの主権を保ったまま、横断して発見し、条件付きで利用できるようにします。Dataspace Protocol（DSP 2025-1）に従い、利用の条件を ODRL 2.2 で記述し、利用者の資格情報を OpenID for Verifiable Presentations（OID4VP 1.0）で確かめます。

<figure>
  <img src="/images/topics/dataspace-ds-ja.jpg" alt="LDAS DataSpace のトップページ。検索欄とお知らせの一覧" loading="lazy">
  <figcaption markdown="span">LDAS DataSpace のトップページ。複数の提供機関のデータカタログを横断して検索できる。</figcaption>
</figure>

## Clio-X

[Clio-X](https://cliox.ldas.jp/ja) は、アーカイブズ・文化資源のための Compute-to-Data のポータルのプロトタイプで、Ocean Protocol のマーケットプレイスを土台にしています。Ethereum のテストネット（Sepolia）の上で試行しています。Compute-to-Data では、データは提供者の手元に置いたまま、利用者がアルゴリズムをデータのほうへ送り、結果だけを受け取ります。[NDL古典籍OCR-Lite を Compute-to-Data のアルゴリズムにしたもの](https://github.com/nakamura196/ocean-c2d-ndlkotenocr-lite)で試し、頁の画像を複製させずに読み取れるようにしました。

<figure>
  <img src="/images/topics/dataspace-clio-x-ja.jpg" alt="Clio-X のトップページ。画面上部にテストネットでの試験版であることが表示されている" loading="lazy">
  <figcaption markdown="span">Clio-X のトップページ。画面の最上部に、Sepolia テストネットでの試験版であることを示している。</figcaption>
</figure>

## 関連する試み

- [id.ldas.jp](https://id.ldas.jp/): 分散型識別子と検証可能な資格情報（DID/VC）を使ったデジタル会員証（LDAS ID）のプロトタイプ。ORCID・GakuNin RDM・メールアドレスでサインインし、連携先のデータスペースやアプリで会員証を提示できる
- [genji-x](https://github.com/nakamura196/genji-x): 校異源氏物語の TEI/XML の目録を、Ethereum のテストネット（Sepolia）と IPFS から直接組み立てる。索引のサーバを使わない
