#!/usr/bin/env python3
"""運営指導書類の月次ストック：点検（読み取りのみ・試作v0.1 2026-12-19）
使い方: monthly_filing_check.py YYYY-MM [--config PATH] [--out DIR]
 YYYY-MM = 請求月。置き場のファイル名だけを読む（中身・PDF本文は読まない／書き換えない／移動しない）。
 出力は件数・不足・要判断のみ。個人名は扱わない（管理番号は出す）。
"""
import os, re, sys, json, unicodedata, argparse, datetime
N = lambda s: unicodedata.normalize('NFC', s)
ap = argparse.ArgumentParser()
ap.add_argument('month'); ap.add_argument('--config'); ap.add_argument('--out')
a = ap.parse_args()
here = os.path.dirname(os.path.abspath(__file__))
cfgp = a.config or os.path.join(here, '..', '.claude/skills/monthly-filing-check/config/mikke-house.json')
cfg = json.load(open(cfgp, encoding='utf-8'))
import glob
_g = sorted(glob.glob(os.path.expanduser(cfg['root_parent'])))
base = _g[0] if _g else sys.exit('Driveが見つからない')
root = next((os.path.join(base, n) for n in os.listdir(base) if cfg['root_name_contains'] in N(n)), None)
if not root: sys.exit('置き場が見つからない')
M = a.month
rx = re.compile(r'^(\d{4}-\d{2})【(.+?)】.*?_提供(\d{4}-\d{2})(?:〜((?:\d{4}-)?\d{2}))?')
office, shien = [], {}
for r, ds, fs in os.walk(root):
    rn = N(r)
    for f in fs:
        fn = N(f)
        if fn.startswith('.') or fn.endswith('.gdoc'): continue
        m = rx.match(fn)
        if m and ('/05_請求/' in rn):
            office.append(dict(bill=m[1], type=m[2], p1=m[3], p2=m[4], path=rn[len(N(root)):]+'/'+fn, hold='/データ' in rn))
        m2 = re.match(r'^(\d{6})_(\d{4}-\d{2})_支援経過', fn)
        if m2: shien.setdefault(m2[1], set()).add(m2[2])
def prev(ym):
    y, mo = map(int, ym.split('-')); mo -= 1
    if mo == 0: y, mo = y-1, 12
    return f'{y}-{mo:02d}'
lines, flags = [], []
ok = lambda s: lines.append(s)
ok(f'# 運営指導書類 月次点検（請求月 {M}・試作v0.1・読み取りのみ）')
ok(f'実行 {datetime.datetime.now():%Y-%m-%d %H:%M}／対象フォルダのファイル名のみ照合（PDF本文は未読）\n')
ok('## 事業所単位（期待＝5種）')
for d in [x for x in cfg['documents'] if x['kind']=='office']:
    hit = [o for o in office if o['bill']==M and o['type']==d['label'] and not o['hold']]
    n = len(hit)
    status = '✅' if n==1 else ('❌不足' if n==0 else f'⚠重複{n}')
    if n!=1: flags.append(f"{d['label']}: {status}")
    mixed = [o for o in hit if o['p2']]
    extra = f"／提供{hit[0]['p1']}" + (f"〜{hit[0]['p2']}（2か月分1ファイル＝月の持ち方を要確認）" if mixed else '') if hit else ''
    if mixed: flags.append(f"{d['label']}: 提供が複数月")
    ok(f"- {d['label']}: {status}{extra}")
for o in cfg['optional_documents']:
    ok(f"- {o['label']}: 置き場に該当なし（任意・要判断）")
ok('\n## 支援経過（利用者別・管理番号ごと）')
have = sorted(k for k,v in shien.items() if M in v)
cand = sorted(k for k,v in shien.items() if prev(M) in v and M not in v)
ok(f'- {M}分あり: {len(have)}件（管理番号フォルダ{len(shien)}）')
ok(f"- 前月はあるが{M}が無い: {len(cand)}件" + (f" → 管理番号 {', '.join(cand)}（退所・休止か未保存かを要確認）" if cand else ''))
exp = next(d['expected_count'] for d in cfg['documents'] if d['key']=='shien_keika')
ok(f"- 期待件数: {exp if exp is not None else '未設定（在籍人数待ち）'}")
if cand: flags.append(f'支援経過 前月あり当月なし {len(cand)}件')
if exp is None: flags.append('支援経過の期待件数が未設定')
ok('\n## 月の抜け（年度内・事業所単位PDF）')
pm = prev(M)  # 置き場の年度フォルダは提供月で切る（実測180/180一致）
fy = int(pm[:4]) if int(pm[5:])>=4 else int(pm[:4])-1
for d in [x for x in cfg['documents'] if x['kind']=='office']:
    months = sorted({o['bill'] for o in office if o['type']==d['label'] and not o['hold'] and o['bill']<=M and o['bill']>=f'{fy}-05'})
    allm=[]; y,mo=fy,5
    while f'{y}-{mo:02d}'<=M:
        allm.append(f'{y}-{mo:02d}'); mo+=1
        if mo==13:y,mo=y+1,1
    miss=[x for x in allm if x not in months]
    ok(f"- {d['label']}: 抜け {len(miss)}件" + (f"（{', '.join(miss)}）" if miss else ''))
    if miss: flags.append(f"{d['label']}: {fy}年度（提供月基準）の抜け{len(miss)}件")
ok('\n## 保留・動かさない')
for h in cfg['hold_not_moved']:
    c=sum(1 for o in office if o['hold'])
    ok(f"- {h['path']}: 動かさない（{h['reason']}）／ファイル名規則に合う{c}件を確認")
ok('\n## 要判断・不足（まとめ）')
for f in flags: ok(f'- {f}')
if not flags: ok('- なし')
txt='\n'.join(lines)
out = a.out or os.path.join(here,'..','scratchpad','monthly_filing')
os.makedirs(out, exist_ok=True)
p=os.path.join(out, f'点検結果_{M}.md')
if os.path.exists(p): os.replace(p, p+'.bak_'+datetime.datetime.now().strftime('%H%M%S'))
open(p,'w',encoding='utf-8').write(txt+'\n')
print(txt); print('\n→', os.path.abspath(p))
