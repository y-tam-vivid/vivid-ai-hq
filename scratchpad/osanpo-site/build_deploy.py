#!/usr/bin/env python3
"""Vercel 確認用の一式を dist/ に作る。
  /v1/  第1版（build.py → site/）
  /v2/  第2版（build_v2.py → site_v2/）
  /gsites/  Googleサイト版の見本
  /review.js  画面下の切替バー（版・フォント・色）。各ページの<head>に差し込む
先に python3 build.py と python3 build_v2.py を流しておくこと。"""
from pathlib import Path
import shutil, re

ROOT = Path(__file__).parent
DIST = ROOT / "dist"
if DIST.exists():
    shutil.rmtree(DIST)
DIST.mkdir()

INJECT = '<script src="/review.js"></script>\n</head>'

def copy_site(src, dst):
    shutil.copytree(ROOT / src, DIST / dst)
    for h in (DIST / dst).glob("*.html"):
        s = h.read_text(encoding="utf-8").replace("</head>", INJECT, 1)
        s = s.replace('<meta charset="utf-8">', f'<meta charset="utf-8">\n<base href="/{dst}/">', 1)
        h.write_text(s, encoding="utf-8")

copy_site("site", "v1")
copy_site("site_v2", "v2")

# Googleサイト版：確認用1ファイルを、普通のHTMLの形に包み直す
gs = (ROOT / "googlesites" / "artifact_gs.html").read_text(encoding="utf-8")
title = re.search(r"<title>(.*?)</title>", gs).group(1)
gs = gs.replace(f"<title>{title}</title>", "")
(DIST / "gsites").mkdir()
(DIST / "gsites" / "index.html").write_text(
    f'<!doctype html>\n<html lang="ja">\n<head>\n<meta charset="utf-8">\n'
    f'<meta name="viewport" content="width=device-width,initial-scale=1">\n'
    f'<meta name="robots" content="noindex">\n<title>{title}</title>\n{INJECT}\n<body>\n{gs}\n</body>\n</html>\n',
    encoding="utf-8")

# 入口：第2版へ
(DIST / "index.html").write_text(
    '<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="robots" content="noindex">'
    '<meta http-equiv="refresh" content="0;url=/v2/"><title>おさんぽ日和 リニューアル案</title></head>'
    '<body><a href="/v2/">おさんぽ日和 リニューアル案へ</a></body></html>\n', encoding="utf-8")

(DIST / "review.js").write_text(r"""(function(){
var R=document.documentElement,K={font:'osp-font',color:'osp-color'};
function get(k,d){try{return localStorage.getItem(k)||d}catch(e){return d}}
function put(k,v){try{localStorage.setItem(k,v)}catch(e){}}
R.setAttribute('data-font',get(K.font,'A'));R.setAttribute('data-color',get(K.color,'std'));
var path=location.pathname, ver=path.indexOf('/v1/')===0?'v1':path.indexOf('/gsites/')===0?'gsites':'v2';
function sel(id,label,opts,val,on){var w=document.createElement('label');w.className='rv-item';w.htmlFor=id;
 w.innerHTML='<span>'+label+'</span>';var s=document.createElement('select');s.id=id;
 opts.forEach(function(o){var op=document.createElement('option');op.value=o[0];op.textContent=o[1];if(o[0]===val)op.selected=true;s.appendChild(op)});
 s.addEventListener('change',function(){on(s.value)});w.appendChild(s);return w}
document.addEventListener('DOMContentLoaded',function(){
 var st=document.createElement('style');st.textContent=
 '.rv-bar{position:fixed;left:50%;transform:translateX(-50%);bottom:calc(12px + env(safe-area-inset-bottom,0px));z-index:9999;display:flex;gap:6px;align-items:center;background:#2f2a2c;color:#fff;border-radius:14px;padding:6px 8px;box-shadow:0 8px 24px rgba(0,0,0,.28);font:12px/1.2 "Noto Sans JP",sans-serif;letter-spacing:0;max-width:calc(100% - 16px);flex-wrap:wrap;justify-content:center}'+
 '.rv-item{display:flex;align-items:center;gap:5px}.rv-item span{opacity:.75;white-space:nowrap}'+
 '.rv-item select{font:inherit;font-size:13px;color:#2f2a2c;background:#fff;border:0;border-radius:8px;padding:6px 6px;max-width:42vw}'+
 '.rv-title{padding:0 6px;opacity:.75;white-space:nowrap}@media(max-width:600px){.rv-title,.rv-item span{display:none}.rv-bar{flex-wrap:nowrap;gap:4px;padding:5px}.rv-item select{font-size:12px;max-width:31vw;padding:6px 2px}}'+
 '.sp-cta{bottom:calc(66px + env(safe-area-inset-bottom,0px))!important}.ft{padding-bottom:150px!important}footer{padding-bottom:110px}';
 document.head.appendChild(st);
 var bar=document.createElement('div');bar.className='rv-bar';bar.setAttribute('role','group');bar.setAttribute('aria-label','見本の切り替え');
 var t=document.createElement('span');t.className='rv-title';t.textContent='確認用';bar.appendChild(t);
 bar.appendChild(sel('rv-ver','版',[['v2','第2版'],['v1','第1版'],['gsites','Googleサイト版']],ver,function(v){location.href='/'+v+'/'}));
 if(ver!=='gsites'){
  bar.appendChild(sel('rv-font','フォント',[['A','字A LSU寄り'],['B','字B こどもS寄り'],['C','字C 今のサイト寄り']],R.getAttribute('data-font'),function(v){R.setAttribute('data-font',v);put(K.font,v)}));
  bar.appendChild(sel('rv-color','色',[['std','色 今のピンク'],['mute','色 くすみピンク']],R.getAttribute('data-color'),function(v){R.setAttribute('data-color',v);put(K.color,v)}));
 }
 document.body.appendChild(bar);
});
})();
""", encoding="utf-8")

(DIST / "vercel.json").write_text('{"cleanUrls":true,"headers":[{"source":"/(.*)","headers":[{"key":"X-Robots-Tag","value":"noindex, nofollow"}]}]}\n', encoding="utf-8")

n = sum(1 for _ in DIST.rglob("*") if _.is_file())
print("dist files:", n, "size KB:", sum(f.stat().st_size for f in DIST.rglob("*") if f.is_file()) // 1024)
