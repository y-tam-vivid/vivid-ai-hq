#!/usr/bin/env python3
"""Googleサイト版の見本を、独自ドメイン版（第1版 site/・第2版 site_v2/）から作る。
  出力: gs_v1/ と gs_v2/（ページ構成・リンク・文章・写真は同じ）
Googleサイトで再現できないものは外す／置き換える：
  - 好きなフォント → Googleサイトの標準に近い書体（Noto Sans JP）だけ
  - 枠線・影・角丸の細かい調整、カードの浮き上がり、スマホ下の追従ボタン、PCの追従する依頼欄 → 外す
  - 表 → 文字の行に（Googleサイトは表を直接作れない）
  - ナビ：上部のタブ、スマホは「≡」メニュー（Googleサイトの標準の動き）
  - 区画の背景画像（和紙など）は Googleサイトでも設定できるので残す
先に build.py と build_v2.py を流しておくこと。"""
from pathlib import Path
import re, shutil

ROOT = Path(__file__).parent

GS_CSS = """
/* ===== Googleサイトで組んだ場合の見え方 ===== */
:root,html[data-font]{--f-body:"Noto Sans JP","Hiragino Sans",sans-serif;--f-head:"Noto Sans JP","Hiragino Sans",sans-serif;--f-hand:"Noto Sans JP",sans-serif;--head-w:500;--head-ls:.02em;--body-ls:.01em}
body{font-size:15px}
.gs-note{background:#202124;color:#e8eaed;font:12.5px/1.6 "Noto Sans JP",sans-serif;text-align:center;padding:8px 16px}
.gs-note b{color:#fff}
/* 上部ナビ（Googleサイトの標準：サイト名＋タブ、スマホは≡） */
.hd .wrap{min-height:60px}
.gs-nav{display:flex;gap:0;align-items:stretch;height:60px}
.gs-nav a{display:flex;align-items:center;color:#fff;text-decoration:none;font-size:14px;padding:0 14px;border-bottom:3px solid transparent}
.gs-nav a.on{border-bottom-color:#fff;font-weight:700}
.gs-menu{display:none;position:relative}
.gs-menu summary{list-style:none;cursor:pointer;color:#fff;font-size:26px;line-height:1;padding:8px 10px}
.gs-menu summary::-webkit-details-marker{display:none}
.gs-menu nav{position:absolute;right:0;top:46px;background:#fff;box-shadow:0 4px 16px rgba(0,0,0,.2);min-width:220px;padding:8px 0;z-index:30}
.gs-menu nav a{display:block;color:#202124;text-decoration:none;padding:12px 20px;font-size:15px}
.gs-menu nav a.on{color:var(--pink-d);font-weight:700}
@media (max-width:760px){.gs-nav{display:none}.gs-menu{display:block}}
html[data-bg="kinari"] .gs-nav a,html[data-bg="kinari"] .gs-menu summary{color:var(--ink)}
html[data-bg="kinari"] .gs-nav a.on{border-bottom-color:var(--pink)}
/* ボタン：Googleサイトのボタン（角丸小さめ・影なし） */
.btn,.btn-big{border-radius:4px;box-shadow:none;min-height:46px;font-size:15px;padding:10px 24px;letter-spacing:.02em}
.more{border-bottom:0;text-decoration:underline}
/* 枠・影・浮き上がりは作れない → 面の色で区切る */
.box,.box-main,.box-corp,.card,.trial,.cta-band,.host{border:0!important;box-shadow:none!important;border-radius:0!important}
.box,.card,.trial{background:#fff}
.box-main{padding-top:32px}.box-main .flag{position:static;display:inline-block;margin-bottom:10px;border-radius:0}
.card:hover{border-color:transparent}
.card .app-shot img{border:0;border-radius:0}
.phone{border:0;border-radius:0;box-shadow:none;aspect-ratio:auto;background:none}
.row img,.worry img,.profile img,.card img,.box img{border-radius:0}
.host img{border-radius:0}
/* 細かい飾りは標準の箇条書きに */
.checks li{padding-left:0;border-bottom:0}.checks li::before{content:"・";position:static;border:0;transform:none;width:auto;height:auto;color:var(--pink-d);margin-right:2px}
.h2::before{display:none}
.row .who{border:0;padding:0}
/* 表 → 行 */
table.years th,table.years td,table.info th,table.info td,table.legal th,table.legal td{display:block;border:0;padding:2px 0;width:auto}
table.years tr,table.info tr,table.legal tr{display:block;padding:8px 0}
table.info th,table.legal th{color:var(--pink-d);font-weight:700}
/* Googleサイトにない動き */
.sp-cta,.req-aside{display:none!important}
@media (min-width:1024px){.req-layout{display:block;max-width:var(--max)}.req-layout .prose{max-width:780px;margin:0 auto}}
.ph2 img{border-radius:0}
.voices p{border:0!important}
/* 下部の Googleサイト共通の帯 */
.gs-foot{background:#fff;color:#5f6368;font:12px/1.6 "Noto Sans JP",sans-serif;padding:14px 16px 90px;display:flex;gap:18px;justify-content:center;flex-wrap:wrap;border-top:1px solid #e0e0e0}
"""

def gs_header(html, current):
    links = re.findall(r'<nav class="nav"[^>]*>(.*?)</nav>', html, re.S)[0]
    items = re.findall(r'<a (?:class="([^"]*)" )?href="([^"]+)"[^>]*>(.*?)</a>', links, re.S)
    tabs = [("index.html", "ホーム")]
    for cls, href, label in items:
        if "ico" in (cls or "") or "cta" in (cls or "") or "#" in href:
            continue
        tabs.append((href, re.sub("<[^>]+>", "", label).strip()))
    tabs.append(("tokushoho.html", "特商法"))
    def a(h, l): return f'<a href="{h}"{" class=\"on\"" if h == current else ""}>{l}</a>'
    tab_html = "".join(a(h, l) for h, l in tabs)
    logo = re.search(r'(<a class="logo".*?</a>)', html, re.S).group(1)
    return (f'<header class="hd"><div class="wrap">{logo}'
            f'<nav class="gs-nav" aria-label="メニュー">{tab_html}</nav>'
            f'<details class="gs-menu"><summary aria-label="メニュー">≡</summary><nav>{tab_html}</nav></details>'
            f'</div></header>')

NOTE = ('<div class="gs-note"><b>Googleサイトで組んだ場合の見本</b>　Googleサイトでは作れない部分'
        '（好きなフォント、枠線や影、スマホ下の申込ボタン、表など）を外しています</div>')
FOOT = '<div class="gs-foot"><span>Google サイト</span><span>不正行為を報告</span><span>ページの詳細</span></div>'

def build(src, dst):
    s_dir, d_dir = ROOT / src, ROOT / dst
    if d_dir.exists():
        shutil.rmtree(d_dir)
    shutil.copytree(s_dir / "img", d_dir / "img")
    (d_dir / "style.css").write_text((s_dir / "style.css").read_text(encoding="utf-8") + GS_CSS, encoding="utf-8")
    for h in s_dir.glob("*.html"):
        html = h.read_text(encoding="utf-8")
        html = re.sub(r'<header class="hd">.*?</header>', lambda m: NOTE + gs_header(html, h.name), html, count=1, flags=re.S)
        html = re.sub(r'<a class="sp-cta"[^>]*>.*?</a>', "", html)
        html = html.replace("</footer>", "</footer>\n" + FOOT, 1)
        html = re.sub(r'<link href="https://fonts.googleapis.com/css2\?[^"]+" rel="stylesheet">',
                      '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700&display=swap" rel="stylesheet">', html)
        html = re.sub(r"<title>(.*?)</title>", r"<title>\1（Googleサイト版）</title>", html, count=1)
        (d_dir / h.name).write_text(html, encoding="utf-8")
    print("wrote", dst, len(list(d_dir.glob('*.html'))), "pages")

build("site", "gs_v1")
build("site_v2", "gs_v2")
