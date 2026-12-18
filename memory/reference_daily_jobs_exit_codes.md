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
- ★2026-12-18 ドーベルマン実測：conf の行で `2>> 別ログ` にすると、未捕捉の例外（Traceback）が daily_jobs の JOB_OUT に入らず「恒久エラー」になり再試行されない。通知が指す vivid-daily-jobs.log にも原因が残らない。stderr は標準出力へ混ぜるか、通知にログの場所を書く。
- ★rc=0 で終われば止め札（STOP）で何もしなかった日も `.done` が付き、その日は再実行されない。夜に conf へ行を入れると当日分がその場で catch-up で走る。
- ★daily_jobs.sh の差し替えは `cp` で上書きしない（走行中の bash が壊れる）。隣に置いて `mv`。commit はパス指定。
- ★2026-12-18 ドーベルマン：`bin/autocommit_stale.py`（15分ごと）は60分以上たった未追跡ファイルを commit する。bin/ に作業ファイル（`.new` `.rej` `.orig`）を置き忘れると git に入り両機へ配られる。失敗で止めたら必ず消す。
- ★STOP 札と `.done` を外すときは「STOP を外す→.done を消す」の順（逆だと間のサイクルで .done が付き直り、その日は黙って動かない）。
