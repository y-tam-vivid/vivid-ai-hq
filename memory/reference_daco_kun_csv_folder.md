---
name: reference_daco_kun_csv_folder
description: ダコくんCSVの置き場（12/10〜 共有ドライブ 01_人事フォルダ/02_だこ君CSV）と取り込みの読み方
metadata:
  type: reference
---

- ★12/10 有璽氏：ダコくんCSVの置き場は共有ドライブ「01_人事フォルダ/02_だこ君CSV」folderId `1-G_Y3rKpFUXSRTCl_WxufFA1lpkqNYfp`。しばらくここを読みに行く。場所が変わったら有璽氏から連絡がある。旧マイドライブ「ダコくんCSV」(17qiKBHc…)は使わない。
- 中身は日付の子フォルダ（例 `1209/daco-kun-sessions-2026-12.csv`）。★mini の Drive for desktop の「共有ドライブ」一覧に出ない＝ローカルのパスでは読めない。Drive API で子フォルダまでたどる。
- 読み方：`~/.vivid-relay/daco_kun_fetch.py`（読むだけ・12/10作成・ステラ検査待ち）が `daco_kun/drive_inbox/` へ写す → `daco_kun_ingest.py`（config.inbox_glob＝drive_inbox）。控え config.json.bak_20261210_shared_folder。
- アクセスは高橋・鈴木・有璽氏・人事総務の4者だけ（松本・土田さんは見えない）。
- 12/10 試運転（書き込みなし）：CSV1本・31行・14列・右端「業務メモ」列あり（v2.20.0反映）。対象者の週集計2行が出た。同意前なので KPI シートへは書かない。★個人の数字は Project への報告に書かない。
- 関連 [[project_anken_kanri_sheet]]
- 12/10 ステラ検査 条件付き合格（手動1回はOK）。日次前の必須：削除追随(退避)・例外/終了コード/心拍/ページング/アトミック・パス無害化と権限。drive_inbox は 700/600 に直した。▶ピタゴラスが直す→再検査。▶有璽氏に確認：日付フォルダのCSVは月の累積か差分か（累積なら最新フォルダだけ読む）
- ★12/10 決定（Project側が根拠で決定・私も手順書76行で確認）：日付フォルダのCSVは月の累積。ファイル名の年月ごとに最新の日付フォルダの1本だけ読む（月またぎの週は2本）。古い同じ年月は読まない
- 12/10 ピタゴラス直し版 ~/.vivid-relay/daco_kun_fetch_wip.py（削除追随・終了コード0/1/3・心拍 daco_kun/fetch_heartbeat.json・latest_only既定true・権限600/700）。単体19件通過・本物1回OK。本番未置換。▶ステラ再検査→置換（控え _backups/daco_kun_fetch.py.bak_20261210）。ingest案は scratchpad/ingest_proposed.py
- 12/10 ステラ再検査 条件付き合格：置換前に①取得前の失敗も心拍へ ②MMDDの年補いを最寄り年に（ピタゴラス直し中）。ingest案は採用可。cron前に決めること：_removed/ の保持期限（個人勤怠CSVが毎日たまる）・cronはingestと時刻をずらす
- ✅12/10 13:58 本番置換（fetch＋ingest案。控え _backups/daco_kun_{fetch,ingest}.py.bak_20261210）。試験24件PASS・実行 exit0・1件・600・前と同一・心拍ok・ingest dry-run 書き込み0。▶自動化前：_removed 保持期限を有璽氏に・レジスタ行・ドーベルマン・時刻はingestとずらす
- 12/10 _removed の保持は仮に90日（config removed_retention_days。削除処理はまだ無い）。正式は同意文面の保存期間と同じ問い＝有璽氏の個人タスクで回答待ち・別に聞かない。日次は同意がそろうまで始めない
- 12/10 有璽氏依頼で中身を確認：14列が手順書4-1と完全一致・業務メモ列あり（全体22/31行に記入）・12/1〜12/9・状態は全行「未締め」。松本・土田分は合わせて3行・業務メモ入り0行＝週のメモまとめは今は空。営業PJの指定(config.sales_pj)が空＝全PJ要確認。▶有璽氏にどのPJが営業か1問
- ★12/10 Project側の決定：営業の行は「部門＝営業部門」で見分ける（PJコードでは判定しない＝sales_pjの要確認は解消）。CSVには全スタッフの行と業務メモが入る＝同意の範囲外。取り込み時に営業部門以外の行は捨て、miniに保存しない（元CSVの写しも営業部門の行だけ）。名前で拾う対象に松本さんも残す（12月分の行は無い）。▶ピタゴラス実装→ステラ
