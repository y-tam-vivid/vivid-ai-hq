---
name: reference_corp_number_bulk_download
description: 国税庁の法人番号は全件データのダウンロードにアプリケーションIDが要らない。API申請を待つ設計にすると1か月止まる
metadata:
  type: reference
---

**法人番号の取得経路は2つある。片方は申請が要らない。**

```
経路A  Web-API          1社ずつ即時に引ける
                        ★アプリケーションIDの発行に 2週間〜1か月かかる
                        申込 https://www.invoice-kohyo.nta.go.jp/web-api/index.html#cmsprereg
                        入力は 氏名／メールアドレス のみ（3分）

経路B  全件ダウンロード  ★申請が要らない。今日から使える
                        https://www.houjin-bangou.nta.go.jp/download/
                        前月末時点の全件（CSV／XML）＋日別の差分
                        全国分・都道府県別のどちらでも落とせる
```

**2026-08-20 実測** ── 経路Bのダウンロードページはログイン無しで200を返し、
フォームのCSRFトークンも取れた。アプリケーションIDの入力欄は無い。
選択肢（`selDlFileNo`）はJSで動的に入るため、HTMLの静的解析だけでは出てこない。

## 自動化するときの形（2026-08-20 実測。まだ実装していない）

```
更新の頻度   毎月末に作り直され、翌日0時までに公開される（月末が休日なら直前の平日）
             ★いまローカルにある 2026-07-31 版が最新。次は8月末
落とし方     GET  /download/zenken/  でページを取る
               ├ CSRFトークン  name="…CNSFWTokenProcessor.request.token"
               └ doDownload(NNNNN) の NNNNN ＝ ファイル番号
             POST 同URL に event=download / selDlFileNo=NNNNN / トークン
★ファイル番号は毎月変わる（2026-07版は全国CSV-Unicodeが 27660）。
  固定値で書くと翌月から静かに別のファイルを落とす。★毎回ページから取り直すこと
見出しのid   csv-sjis / csv-unicode / xml-sjis / xml-unicode（各見出しの直後が全国分）
```

**⚙️自動処理レジスタに行が無い。** 古くなっても🔴が立たない状態のまま。
月次で落とし直す処理を作るなら、**同じ作業でレジスタの行を作るところまでが1作業**。

**⛔2026-08-27 解決済み。** ドーベルマンが `~/.vivid-relay/corp_number_monthly_update.py` を
新設し `daily_jobs.conf` 09:35 へ登録・レジスタにも行を作った。上の2行は当時の状態。

## 🔴 落としても、読む側が古い版を見続ける（2026-09-06 実測）

**更新は動いていた。使われていなかった。**

```
実測   ~/data/houjin_bangou/  に 00_zenkoku_all_20260731.csv と 00_zenkoku_all_20260831.csv
                              （8月末版は 9/1 09:45 に自動取得済み）
       corp_number_fill.py を走らせると  走査 5,816,535行 → ★07-31版を読んでいる
       独立に書いた照合器で 08-31版を読むと  5,827,771行（★11,236行多い）
真因   corp_lookup.py:30    ZENKEN = '…/00_zenkoku_all_20260731.csv'   ★ファイル名を固定で持つ
       corp_number_fill.py:41 も同じ定数を別に持つ                      ★同じ値が2箇所
```

- **★「更新されている」と「使われている」は別。**取得を自動化しても、読む側が固定名なら
  永久に初回の版を見る。**心拍は緑のまま**（取得は成功しているため）。
- **★直し方はディレクトリの中で最も新しい `00_zenkoku_all_*.csv` を選ぶ形にする**（2026-09-06 時点で未実施）。
  ★同じ値を2ファイルに持っているので、片方だけ直すと食い違う → [[reference_stale_copy_of_kintone_columns]]
- **★版が違えば結果も違いうる。**照合の件数を報告するときは**どの版で数えたかを必ず書く**
  → [[feedback_never_write_an_unmeasured_number]]
- ★`ledger_report.py` の文言「全件データの月次更新はまだ自動化していない」も
  **8/27 に自動化済みで古い**（毎朝の出力に載り続けている）→ [[reference_stale_premise_daily]]

## なぜこれが要るか

「法人番号の自動取得」を経路Aだけで設計していたため、**アプリケーションIDの申請が
有璽氏の操作待ちとなり、⑤のステップが止まっていた。** 申請は1か月かかるので、
待つ設計にした時点で1か月の停止が確定していた。

**片方の経路しか見ずに「人の操作待ち」と判定していた。**
→ [[feedback_one_route_is_not_verification]] と同じ形。

## 使い分け

| | どちらを使うか |
|---|---|
| 台帳の既存行を埋める（一括） | **経路B**。月1回まとめて落として突合すれば足りる |
| 受付フォームから入った瞬間に埋める | 経路A。即時性が要る |

## ★注意

- 利用規約に**取得元の明示義務**がある。ただし**社外へ公開する画面を作る場合のみ**。
  台帳の中で使う分には関係ない
- 突合して1社に絞れたときだけ確定してよい。
  → [[reference_recover_exponential_corp_number]]（計算で復元してはいけない）
- 法人番号が違えば別法人。統合してはいけない
  → [[project_sales_workbook_read_first]]

## ★2026-12-07 読み先の固定名で登録が落ちた
- `~/.vivid-relay/corp_lookup.py` の ZENKEN が `00_zenkoku_all_20260731.csv` 固定だった。月次の差し替えで本体が消え（.asc だけ残る）、`intake_register.py --run` が FileNotFoundError で落ちた（新規Bがある日は毎朝落ちる型）
- `00_zenkoku_all_*.csv` の最新を拾う形に直した（控え corp_lookup.py.bak_20261207）。★器の行追加だけは落ちる前に済むので、落ちた後は空行が増えているだけ
