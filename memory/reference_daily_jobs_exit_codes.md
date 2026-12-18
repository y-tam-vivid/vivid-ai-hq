---
name: reference-daily-jobs-exit-codes
description: daily_jobs の終了コードの意味。75は promote_minutes が「一時エラー・再試行して」で使用中＝新しい意味に転用しない
metadata:
  type: reference
---

- daily_jobs.sh（mini・vivid-sync.sh の */15 から呼ばれる）は rc=0 で `.done`、それ以外は恒久／一時エラーで判定する。
- ★rc=75（EX_TEMPFAIL）は `~/.vivid-relay/promote_minutes.py` 523行が「二重起動で鍵が取れない＝次のサイクルで再試行して」の意味で返している（conf 86行 08:15）。
- ★2026-12-18 次の一手の改修で 75 を「対象外の日（.skipday）」に転用しかけ、ステラが検査で止めた。転用すると promote_minutes の再試行が黙って消える。
- 新しい終了コードの意味を足すときは、conf に載る全ジョブを grep して空き番号を確かめる。できれば決まった文字列の出力と二重条件にする。
- 関連：[[project-sales-minutes-integration]]
