#!/usr/bin/env python3
"""Convert org-octopress posts into ox-hugo format while preserving exact URLs."""

import glob
import os
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC_BLOG = ROOT.parent / "octopress" / "octopress" / "source" / "blog"
SRC_IMG = SRC_BLOG / "dat" / "img"
DST_ORG = ROOT / "content-org"
DST_IMG = ROOT / "static" / "blog" / "dat" / "img"

# 削除対象（org-octopress 固有または setupfile.org / hugo.toml に統合済みのヘッダ）
DROP_HEADER_PREFIXES = (
    "#+JEKYLL_LAYOUT:",
    "#+JEKYLL_PUBLISHED:",
    "#+JEKYLL_COMMENTS:",
    "#+HTML_HEAD:",
    "#+HTML_MATHJAX:",
    "#+EMAIL:",
)


def parse_categories(raw: str) -> list[str]:
    # "[python, R, julia]" -> ["python", "r", "julia"]
    cleaned = raw.strip().strip("[]")
    cats = [c.strip().lower() for c in re.split(r"[,\s]+", cleaned) if c.strip()]
    # preserve order, deduplicate
    seen = set()
    result = []
    for c in cats:
        if c not in seen:
            seen.add(c)
            result.append(c)
    return result


def convert_file(src_path: Path) -> dict:
    bn = src_path.name
    stem = src_path.stem
    m_stem = re.match(r"^(\d{4}-\d{2}-\d{2})-(.+)$", stem)
    if not m_stem:
        raise ValueError(f"Unexpected filename format: {bn}")
    fname_date, slug = m_stem.group(1), m_stem.group(2)

    text = src_path.read_text(encoding="utf-8")
    lines = text.splitlines()

    # メタデータ抽出
    post_date = fname_date
    lastmod = None
    categories: list[str] = []

    for line in lines[:40]:
        if m := re.match(r"^#\+DATE:\s*(\d{4}-\d{2}-\d{2})", line):
            post_date = m.group(1)
        elif m := re.match(r"^#\+Last Updated:\s*<(\d{4}-\d{2}-\d{2})", line):
            lastmod = m.group(1)
        elif m := re.match(r"^#\+JEKYLL_CATEGORIES:\s*(.+)$", line):
            categories = parse_categories(m.group(1))

    # 公開中の現行サイト sitemap.xml と完全一致させる URL
    exact_url = f"/blog/{post_date}-{slug}.html"
    archive_ym = post_date[:7].replace("-", "/")  # e.g. "2022/03"
    export_base = f"{post_date}-{slug}"

    out_lines: list[str] = []
    setupfile_inserted = False

    for line in lines:
        # 不要ヘッダの除去
        if any(line.startswith(p) for p in DROP_HEADER_PREFIXES):
            continue
        # 旧 SETUPFILE を相対パスへ置換
        if line.startswith("#+SETUPFILE:"):
            out_lines.append("#+SETUPFILE: ./setupfile.org")
            setupfile_inserted = True
            continue
        # カテゴリを ox-hugo 形式へ
        if line.startswith("#+JEKYLL_CATEGORIES:"):
            if categories:
                out_lines.append("#+HUGO_CATEGORIES: " + " ".join(categories))
            continue
        # File Created / Last Updated は Org コメント化して保持（元ファイルは本文に露出していた）
        if line.startswith("#+File Created:") or line.startswith("#+Last Updated:"):
            out_lines.append("# " + line[2:])
            continue
        # 個別記事の OPTIONS から \n:t が強制改行になりすぎるのを避けつつ TeX/subscripts は維持
        # 旧 Org の #+BEGIN_HTML / #+END_HTML を Org 9.x 正式記法へ変換
        if re.match(r"^(\s*)#\+BEGIN_HTML\s*$", line, re.IGNORECASE):
            indent = re.match(r"^(\s*)", line).group(1)
            out_lines.append(f"{indent}#+BEGIN_EXPORT html")
            continue
        if re.match(r"^(\s*)#\+END_HTML\s*$", line, re.IGNORECASE):
            indent = re.match(r"^(\s*)", line).group(1)
            out_lines.append(f"{indent}#+END_EXPORT")
            continue

        # 画像の相対パス dat/img/... -> file:../static/blog/dat/img/...
        # (Emacs のインライン画像表示と ox-hugo の /blog/dat/img/... 出力を両立)
        line = re.sub(
            r"\[\[(?:file:)?dat/img/([^\]]+)\](\[[^\]]*\])?\]",
            lambda m: f"[[file:../static/blog/dat/img/{m.group(1)}]{m.group(2) or ''}]",
            line,
        )
        out_lines.append(line)

    # ox-hugo 必須プロパティをヘッダ冒頭（#+TITLE の直後）に挿入
    hugo_header = [
        f"#+EXPORT_FILE_NAME: {export_base}",
        f'#+HUGO_CUSTOM_FRONT_MATTER: :url "{exact_url}" :archives \'("{archive_ym}")',
    ]
    if lastmod:
        hugo_header.append(f"#+HUGO_LASTMOD: {lastmod}")
    if not setupfile_inserted:
        hugo_header.append("#+SETUPFILE: ./setupfile.org")

    # #+TITLE: の直後に挿入
    insert_idx = 0
    for idx, l in enumerate(out_lines):
        if l.startswith("#+TITLE:"):
            insert_idx = idx + 1
            break

    final_lines = out_lines[:insert_idx] + hugo_header + out_lines[insert_idx:]
    dst_path = DST_ORG / bn
    dst_path.write_text("\n".join(final_lines) + "\n", encoding="utf-8")

    return {
        "src": bn,
        "export_file": f"{export_base}.md",
        "url": exact_url,
        "categories": categories,
        "archive": archive_ym,
    }


def main():
    DST_ORG.mkdir(parents=True, exist_ok=True)
    DST_IMG.mkdir(parents=True, exist_ok=True)

    # 画像コピー
    img_count = 0
    for img in sorted(SRC_IMG.iterdir()):
        if img.is_file():
            shutil.copy2(img, DST_IMG / img.name)
            img_count += 1
    print(f"Copied {img_count} images to {DST_IMG}")

    # 記事変換
    results = []
    for org_file in sorted(SRC_BLOG.glob("*.org")):
        info = convert_file(org_file)
        results.append(info)
        print(f"Converted {info['src']} -> {info['export_file']} ({info['url']})")

    print(f"\nTotal converted posts: {len(results)}")


if __name__ == "__main__":
    main()
