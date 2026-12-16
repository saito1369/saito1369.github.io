# easy cure (Hugo + ox-hugo 移行プロジェクト)

`org-octopress` から Hugo (`theme = 'simple-frame'`) + Emacs `ox-hugo` へ移行するためのプロジェクト雛形です。
既存の `octopress` フォルダには一切手を加えず、公開中サイト (`https://saito1369.github.io/`) の URL 構造を維持したまま移行できるように構成しています。

## ディレクトリ構成

```text
hugo-blog/
├── hugo.toml                       # Hugo 設定 (simple-frame, パーマリンク, MathJax, /atom.xml)
├── content-org/                    # Emacs で編集する Org 記事ソース (1記事1ファイル)
│   ├── setupfile.org               # 共通 ox-hugo 設定・マクロ
│   └── *.org                       # 移行済み18記事
├── content/
│   ├── about/index.md              # /about/
│   ├── archives.md                 # /blog/archives/
│   └── blog/*.md                   # ox-hugo が自動出力する Markdown
├── static/blog/dat/img/            # 画像ファイル (68枚)
├── layouts/
│   ├── partials/mathjax.html       # MathJax v3 読み込み
│   └── page/archives.html          # /blog/archives/ 年別記事一覧レイアウト
├── themes/simple-frame/            # Hugo テーマ
├── scripts/
│   ├── migrate_org.py              # org-octopress -> ox-hugo 一括変換スクリプト
│   └── export_all.el               # 全 .org をバッチで Markdown エクスポート
└── .github/workflows/hugo.yml      # GitHub Pages 自動デプロイ (GitHub Actions)
```

## Emacs (`ox-hugo`) の設定

`ox-hugo` を MELPA からインストールし、`init.el` に以下を追加します。

```elisp
(use-package ox-hugo
  :ensure t
  :after ox)
```

### 日常の執筆ワークフロー

1. `content-org/` 以下に `YYYY-MM-DD-slug.org` を新規作成する。
2. 冒頭ヘッダの例：

```org
#+TITLE: 記事タイトル
#+DATE: 2026-12-15
#+EXPORT_FILE_NAME: 2026-12-15-my-post
#+HUGO_CATEGORIES: emacs org-mode
#+HUGO_CUSTOM_FRONT_MATTER: :url "/blog/2026-12-15-my-post.html" :archives '("2026/12")
#+SETUPFILE: ./setupfile.org
```

3. Emacs 上で `C-c C-e H H` (`org-hugo-export-to-md`) を実行すると、`content/blog/YYYY-MM-DD-slug.md` が生成されます。
   - 保存時に自動エクスポートしたい場合は、記事末尾に以下を追記するか `.dir-locals.el` で `org-hugo-auto-export-mode` を有効にします。
4. 画像は `static/blog/dat/img/` に配置し、Org 内では `[[file:../static/blog/dat/img/foo.png]]` と書くと、Emacs 上のインライン表示と Hugo 公開時の `/blog/dat/img/foo.png` の両方が機能します。

## ローカル確認・ビルド

```bash
cd hugo-blog

# ローカルプレビュー (http://localhost:1313/)
hugo server

# 本番ビルド (public/ に出力)
hugo --gc --minify
```

### 全 Org 記事の一括エクスポート

```bash
emacs --batch -Q -l scripts/export_all.el
```

## GitHub Pages への切り替え手順（本番移行時）

1. 本リポジトリの内容を `saito1369/saito1369.github.io` の `main` ブランチへ push する（現行の公開ブランチのバックアップを取った上で切り替え）。
2. GitHub リポジトリの **Settings → Pages → Build and deployment → Source** を **GitHub Actions** に変更する。
3. `.github/workflows/hugo.yml` が自動実行され、公開されます。
