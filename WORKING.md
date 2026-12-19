# いま手をつけているもの

> **このファイルは毎ターン自動で読まれる**（`CLAUDE.md` が `@WORKING.md` で取り込む）。
> 目的は1つだけ ── **二重に手をつけるのを、着手する前に止めること。**
>
> 決定は ③決定・論点ログ、経緯は ⑥ディスカッションログ、忘れたら困る事実は
> `memory/MEMORY.md` の1行。**ここには「いま進行中のもの」しか置かない。**
> 終わったら消す。ここに履歴を溜めない（溜めた瞬間に読まれなくなる）。
> **上限の目安 15KB。** 書き方・棚卸しの手順の正本は Core_Brain `00_System/15_毎ターン届くMDの作り方と更新方法.md`

---

## 降ろした分はどこにあるか

```
2026-10-13  19,697B → ✅の経緯を全部 _archive/WORKING_完了ログ_20261013.md
            （有璽氏「隅の方に移して・アクティブの方に」＝★残すのは進行中と待ちと禁止だけ）
それ以前    _archive/WORKING_完了ログ_{20261011,20261008,20261003,20260825}.md
            （10/8 は 35,951B からのスリム化。これも有璽氏の許可で降ろした）
```

**ここには進行中・判断待ち・相手待ち・🔴・「同じ対象に手をつけないでください」だけを置く。**
巡回は毎日09:20（ドーベルマン）。

## 使い方（3行）

```
着手する前に   自分のセッションのブロックに1行足す（対象と、書くのか読むのかを書く）
終わったら     その行を消す（経緯は ⑥ログ か _archive へ。ここに✅を積まない）
読むのは       毎ターン自動。読み忘れは起きない
```

**他のセッションのブロックを書き換えない。** 自分のブロックだけを足し引きする。
同じ対象が既に載っていたら、着手せずに先に相談する。

---

## 🔴 全セッション・全担当への周知（2026-09-04 有璽氏の指示・★2回目）

**「特に私の判断が要るものに関しては選択できるものにして。」**

```
★判断が要るもの  ask_hub.ask() でボタンを付ける。★Mac mini から発行する（台帳がminiにしかない）
★報告            notify.tell()。冒頭に「返信は要りません」。★判断語を1つも入れない
★禁止            notify.ask()（記述式）を新しく呼ばない／tell()に「どちらにしますか」を混ぜない
★送る前に        notify.py に ask_hub があるか実物を見る
```

**★「ターミナルに書いた」は送ったことにならない。** 判断を求めたら、その場で ask_hub へ出す。
→ `memory/project_ask_hub_push_decisions.md`

---

## Mac mini セッション

### 【リリス / mini 2026-10-06】かわちばなし：kb_live.sh の未反映3件 ── ★有璽氏のデプロイ判断待ち（ステラの検査は別途）
- 実装済み・★本番未反映：①イベント静的ページ（印「イベント静的ページ」）②合言葉を外す前の片付け（印「片付け」）③Clarity ytbpus9k6u（印「Clarity」）
- 結果 `~/.vivid-relay/kawachi_{eventpages,cleanup,clarity}_result.md`／控え `_backups/kb_live.sh.bak_20261006_*`
- **★同じ対象に手をつけないでください**: `~/.vivid-relay/kb_live.sh`

### 【ピタゴラス / mini 2026-10-06】かわちばなし：掲載中イベントの週次見張り `kb_watch.py` ── ★cron前（レジスタ行の相談→ドーベルマン点検 待ち）
- 読むだけ。結果 `~/.vivid-relay/kawachi_guard_result.md`
- **★同じ対象に手をつけないでください**: `~/.vivid-relay/kb_watch.py`

### 【ビビ / mini 2026-12-08】営業の巡回（テレアポ表・受付・議事録→案件管理シートの候補→Slackで○×）
- 新規 `~/.vivid-relay/anken_patrol.py`（ピタゴラス）。書く：案件管理シート 1SYlhctF…（案件・対応記録・ニーズ候補）、受付「更新提案」への追記。読むだけ：テレアポ表・議事録DB。★ask_hub.py・slack_socket.py・meeting_sort.py・intake_*.py は import のみで書き換えない
- **★同じ対象に手をつけないでください**: `~/.vivid-relay/{anken_patrol.py,anken_patrol/}`・案件管理シート

### 【ビビ / mini 2026-12-08 夜】営業巡回の自動化・議事録⇄社内顧客ID ── ✅載せ替え済み／▶明朝の初回を見る・Geminiメモ取込は改修中（clasp再認証済み）
- ✅12/9 08:31 初回確認・レジスタ有効ON済み。▶巡回は未回答カード#3bb504待ち
- **★同じ対象に手をつけないでください**: `~/.vivid-relay/{minutes_customer_id_link.py,minutes_customer_id_link/,sales_weekly_gaps.py,anken_patrol/tick.sh}`・launchd com.vivid.anken-patrol
- ▶12/8 21:0x Geminiメモ取込（議事録GAS改修・ピタゴラス）着手。控え `~/.vivid-relay/_backups/gas_giji_20261208_2044/`・作業 `~/.vivid-relay/gas_giji_work_20261208/`。12/8 21:55 GEMINI_ENABLED=false で本番反映済み。▶#49d8a4 の答え→3件試運転。照合強化 `minutes_customer_match_v2.py`（dry-run）も作業中
  **★同じ対象に手をつけないでください**: GAS「議事録自動整理スクリプト」の checkNewFiles／processFile
  ▶12/15 0時 この GAS の push は本セッション（営業管理 mini）に一本化。順番＝①題付け＋②（1回でまとめて反映）＝これから先の社内会議のGeminiメモを登録・カード（有璽氏 12/14 23:58 承認・nottaと同じ会議は1件に）→③保護者面談の自動保存。本番＝160ca8b94e44
  ▶12/11 10:xx ピタゴラス追記（有璽氏12/11 9:37・9:39の方針）：作業フォルダの コード.js を「新着は毎時の定例を先に・過去分は別枠で3件ずつ（段階1=6/14〜／段階2=それ以前はプロパティで人が切替）・過去分だけ止めるスイッチ GEMINI_BACKFILL_ENABLED・進み具合シート gemini_進み具合」へ改修中。push前・ステラ検査待ち／clasp 再認証待ち。控え `_backups/gas_giji_20261211_since0614/`・差分 DIFF_backfill_design.diff・ステラ条件付き合格→v2で直し済み（DIFF_backfill_design_v2.diff・反映手順書_backfill.md は作業フォルダ）
  ✅12/14 23:08 上の版を本番へ（clasp login 済み・過去分ON・残り49件・3件/時）。▶00:07の回を確認→過去分が終わったらつるの確認
- ▶12/8 22:0x Gemini試運転（3件/回）本番中・meeting_sort.py に過去分除外1行（控え _backups/meeting_sort.py.bak_20261208_gemini）。Slack回答ログ `slack_answer_log.py`（検査中・launchd未load）
  **★同じ対象に手をつけないでください**: `~/.vivid-relay/{slack_answer_log.py,slack_answer_log/,minutes_customer_match_v2.py,minutes_customer_match_v2/}`


### 【ピタゴラス / mini 2026-12-09】架電件数の3者突き合わせ `sales_call_triangulate.py`（新規・読むだけ・cron/launchd無し）
- 読む：SUBLINE置き場CSV・テレアポ表・KPIシート02。★書かない（シート/Notion/Slack）。出力は `~/.vivid-relay/sales_kpi/` のCSVのみ
- ✅12/9 ステラ合格・ライブ1回確認（15日抽出）。▶センゴク最終OK＋定例で本人説明が済むまで週次自動にしない。送り先は有璽氏DMのみ
- **★同じ対象に手をつけないでください**: `~/.vivid-relay/sales_call_triangulate.py`

### 【ピタゴラス / mini 2026-12-09】発番後の社内顧客IDを既存Notionページの空欄へ書く `notion_idfill_from_intake.py`（新規・有効OFFで配置→明朝の実行を見てON）
- 書く：顧客DBの「社内顧客ID」空欄のみ（控え→--undo）。読む：受付シート・台帳。★notion_customer_upsert.py は触らない
- **★同じ対象に手をつけないでください**: `~/.vivid-relay/{notion_idfill_from_intake.py,notion_idfill_from_intake/}`・daily_jobs.conf の当該1行

### 【ピタゴラス / mini 2026-12-09】仕分けカードに「既存の方（候補から選ぶ）」── ✅12/9 16:01 本番へ置換済み（ステラ条件付き合格→直し済）。▶次に新しい議事録のカードが出た回で e 選択肢を実物確認
- ▶12/11 07:30以降 パワー・カーゴ（受付96）の発番とNotion 3a07b156…へのID入りを実物で確認
- 戻し方：`cp -p ~/.vivid-relay/_backups/meeting_sort.py.bak_20261209 ~/.vivid-relay/meeting_sort.py`
- **★同じ対象に手をつけないでください**: `~/.vivid-relay/meeting_sort/new_20261209/`

### 【ピタゴラス / mini 2026-12-09】予定⇄顧客 本番 `calendar_link.py` ── ✅launchd 7:30/12:30 稼働・12/9 16:3x 題頭一致＋名字だけは候補にしない＋エオン行(B-0517)先書き。▶12/10 7:30 の初回を実物で見る（戻し `cp -p ~/.vivid-relay/calendar_link/calendar_link.py.bak_20261209_keys ~/.vivid-relay/calendar_link.py`）
- **★同じ対象に手をつけないでください**: `~/.vivid-relay/{calendar_link.py,calendar_link/}`・launchd com.vivid.calendar-link・案件管理シート「予定⇄顧客」タブ
- ✅12/10 12:30回 確認済み（受付1・タブ1・NG0）・13:28 loop_rowsガードを本番へ（戻し `cp -p ~/.vivid-relay/calendar_link/calendar_link.py.bak_20261210_pre_loopguard ~/.vivid-relay/calendar_link.py`）
- ★運用：`calendar_link_v2.py` は本番の写し（backfill が import）。本番を直すときは必ず両方
- ▶12/15朝：①8:00の後 B-0533 のNotionページを確かめて議事録7件を結ぶ（ジンベエ）②7:40〜12:20に予定の直し `stage_20261214_fix/prod_build/` を本番へ→12:30の回を見る ③議事録GASの題付け（写し `gas_giji_work_20261214_title/`）はステラ検査後に本番
- ✅12/15 05:55 議事録GASの統合版を本番へ（013ce8ce3574・12/15 0時以降の社内会議から登録）。▶6:07の回と最初の社内会議を実物で確認。戻すときは先にGASで holdToProcessedBeforeRollback を実行→ `gas_giji_release_20261215_internal_rollback/` を push
- ▶12/14 23:3x 仕分けカードの直し（自社の人の名で候補を探さない・「台帳に未登録・過去に○件」）を写し `meeting_sort/stage_20261214_known/` で作成中（有璽氏承認済み・本番 meeting_sort.py はステラ検査後に置換）
- ▶12/14 23:3x ピタゴラス：議事録カードの相手探しの直し（自社の人を鍵から外す／台帳未登録の相手の過去件数／元の予定の題・メール）。写し `~/.vivid-relay/meeting_sort/stage_20261214_known/` だけ・本番 meeting_sort.py は触らない（置換はステラ検査後）
- ✅12/15 07:43 読み落とし4点の直しを本番へ（5b0d637f51e3／25ab717c95d6）。▶12:30の回を見る。戻し＝`_backups/calendar_link_20261215_stage13/`
- ✅12/12 15:28 段1.2を本番へ（【】無しの商談・他社からの招待。calendar_link.py＝v2 046a15384852／party_resolver.py 15a1b2c53cdd）。段1へ戻す控え＝`_backups/calendar_link_20261212_stage12/` の3本。★既知の残りは `calendar_link/stage_20261212_desc/prod_build/反映手順書.md`。backfill は使う前に二重除去を通す直しが要る
- ✅12/12 13:06 段1を本番へ（詳細欄・場所から相手を拾う＋国税庁の手元データ・ネット検索なし。`party_resolver.py` 新設・tick.sh も）。✅12/13・12/14 の4回成功を確認／▶段2＝ネット検索／▶定型行「■相手/会社」の確認。説明欄だけ止める＝`calendar_link/STOP_DESC`。戻し＝`_backups/calendar_link_20261212_stage1/` の calendar_link.py・calendar_link_v2.py・tick.sh を戻す。★`calendar_link/wip_cardview.py` は古い版が土台＝本番へそのまま上書きしない

### 【ピタゴラス / mini 2026-12-09 18:00】ダコくんCSV取り込み口 `daco_kun_{fetch,ingest}.py`（読むだけ・cron/launchd無し）── ✅12/10 置き場=共有ドライブ02_だこ君CSV・取得口ステラ合格で本番置換。▶日次は同意がそろってから
- 書く：`~/.vivid-relay/daco_kun/` 配下のみ。★本番シート・Slack・Notion へ書かない。--apply は config.consent=true の人だけ（今は全員 false）。配布版2ファイルは作っていない（構成案のみ・有璽氏の確認後）
- **★同じ対象に手をつけないでください**: `~/.vivid-relay/{daco_kun_ingest.py,daco_kun/}`

### 【ピタゴラス / mini 2026-12-11】営業の自動処理3点 ── ✅ステラ再検査合格・結び直し9件済・通称B-0515済→残り19社展開中（B-0500/B-0509は人の確認待ち）。▶12/12 07:22 card_log 初回を実物確認（控え `_backups/*.bak_20261211_fix4b`）
- ②受付発番後の議事録の結び直し `minutes_intake_relink_wip.py`／③顧客ページ本文の「通称：」行 `notion_alias_line_wip.py`／④受付カードの文面ログ＋--sample明示化 `intake_notify_v2.py`
- **★同じ対象に手をつけないでください**: `~/.vivid-relay/{minutes_intake_relink_wip.py,notion_alias_line.py,notion_alias_line_wip.py,intake_notify_v2.py,intake_match/card_log/}`
- ✅12/11 09:4x 通称行を本番化（`notion_alias_line.py`・daily_jobs.conf 08:10・レジスタ有効ON・初回 limit1 成功）。▶12/12 08:10 の初回自動実行を実物で見る（書く0件・心拍成功のはず）。戻し：conf の行頭に # ／`notion_alias_line.py --undo`／conf控え `_backups/daily_jobs.conf.bak_20261211_alias`

### 【ビビ→ピタゴラス / mini 2026-12-15】困りごとストックの毎日の抽出 `komarigoto_daily` ── ✅launchd 毎朝8:20／▶初回の確認・過去分の試し
- 読む：個人議事録DB・テレアポ対応案件・受付メモ列・社内会議の議事録。書く：困りごとストックの新しい行と「同種の件数・最後に拾った日」だけ。書き込み口は保護者面談側の `komarigoto/komarigoto_write.py` を共用（こちらは書き換えない）
- **★同じ対象に手をつけないでください**: `~/.vivid-relay/{komarigoto_daily.py,komarigoto_daily/}`

### 【ビビ→ピタゴラス / mini 2026-12-15】使用率で大量処理を止める共通部品 `usage_guard.py` ── ✅12/15 検査合格・import可
- **★同じ対象に手をつけないでください**: `~/.vivid-relay/{usage_guard.py,usage_guard/}`（使う側は import だけ）

### 【ビビ / mini 2026-12-15】Obsidian⇄Notion同期の再開（Notion優先へ作り替え）── ✅179行書き換え・[x]62行を閉じた・03はア（期日ありを全部）／▶03選別シートの答え待ち→ピタゴラスへ直し依頼
- launchd com.vivid.notion-focus-sync は止めたまま（12/1〜）。控え `_backups/focus/*_20261215-174730_before_rename179.md`
- **★同じ対象に手をつけないでください**: `~/.vivid-relay/{notion_focus_sync.py,notion_focus_sync_state.json}`・launchd com.vivid.notion-focus-sync・02/03の目印

### 【ビビ→ピタゴラス / mini 2026-12-18】顧客DB「次の一手」4列＋毎朝写す・顧客×商材を広げる・月曜一覧の完了印（有璽氏12/18カード承認・期限12/25）
- 書く：顧客DBの新4列のみ（既存列・値は触らない）／案件管理シート「顧客×商材」の行追加／daily_jobs の「動かない日」扱い。作業 `~/.vivid-relay/next_action/`
- **★同じ対象に手をつけないでください**: `~/.vivid-relay/{next_action.py,next_action/}`・`bin/daily_jobs.sh`（今回の直し）・案件管理シート「顧客×商材」タブ

## MacBook セッション

### 【ビビ / MacBook 2026-10-02〜】家計台帳 ⇄ 営業台帳の連携 ── ▶相手待ち2件・★有璽氏の判断待ち1件
- ▶相手待ち：★本番の窓口と鍵（できたら設計担当から連絡）／★商標の確認（済むまでメール送信者名・件名・規約は変えない）
- ★有璽氏の判断待ち：`#5dedca` Se20の持分の割合（家計台帳へ送る金額に直結）
- ▶本番が来たら：有璽氏の手で `crm_key_set.sh both prod` を1回 → こちらが環境引数を足して送る
- ★設計担当（claude.ai）へ回すタスクは、行の名前に「（家計台帳 設計担当へ）」を付ける＝★有璽氏が持っていく
- ★実装担当セッションとは直接やり取りする（資料・状態はこちらから送る／★判断は必ず有璽氏へ戻す）
- 経緯 `memory/project_kakei_daicho.md`
- **★同じ対象に手をつけないでください**: 営業ワークブックの `02_個人マスタ`（総合ステータス列・検討時期列V）／
  `90_選択肢マスタ` の末尾2列／`~/.vivid-relay/{crm_dev.env,crm_key_check.sh,kakei_payload_20261007.*}`／
  `memory/{project_kakei_daicho,project_toc_customer_ledger,reference_dropdowns_prevent_value_sprawl}.md`

### 進行中（MacBookセッション記入）
- **【ビビ / MacBook 2026-11-12】行政ニュースの自動配信（試作）** ── #d320a4：社内・Slack・府市ページ込み。✅11/12 見本v2をDMへ（60件→9件）。#8f077f＝まとめ1通は不採用・DBに集約→出し分け。✅#6ab3bb→分野ごと配信に作り替え。★集約先は有璽氏指定（#s5dd414）の🏛️行政ニュース集約DB（フランキー作成）に一本化・こちらで作った📰行政ニュースDBは⛔廃止。✅11/12 16:2x mini cron 9:05 登録・レジスタ有効（検査2者 条件付き可）。✅11/13 09:05 cron初回を実物で確認。NPO助成の別軸は11/24 有璽氏判断で保留（今の配信のまま継続）。書く：mini `~/.vivid-relay/{gov_news.py,gov_news/}`・集約DBの行。経緯 `memory/project_gov_news_feed.md`
  **★同じ対象に手をつけないでください**: mini `~/.vivid-relay/{gov_news.py,gov_news/}`
- **【ビビ / MacBook 2026-10-30】議事録GAS：承認カードをやめて改名・移動を自動に** ── ✅GAS 変更（ステラ条件付き合格→直し済み）・✅溜まった PENDING 135件中134件を移動（1件はゴミ箱）。▶次に議事録が入った回で自動移動を実物で確かめる。③相手確認カードは名鑑の設計担当へ（引き継ぎ書 `scratchpad/handoff/2026-10-30_議事録GASの変更と名鑑側で引き取ること.md`・渡すのは有璽氏の手）
  **★同じ対象に手をつけないでください**: GAS「議事録自動整理スクリプト」の processFile／moveAndRename_／backlog*
- **【ビビ→ピタゴラス(mini) / 2026-10-30 11:09〜】議事録の仕分けカード③ 段階1** ── 設計は名鑑の設計担当（`scratchpad/handoff/2026-10-30_仕分けカード③の設計.md`・クラウドのブランチ）。✅10/30 11:57 mini cron に載せた（--live 15分毎・--digest 17:05。ステラ条件付き合格→直し済み・ドーベルマン条件付き可）。▶初回の見張り：17:06 の夕方の一覧／新しい議事録が入った最初の回。経緯 `memory/project_meeting_sort_card.md`
  **★同じ対象に手をつけないでください**: mini `~/.vivid-relay/{meeting_sort.py,meeting_sort/}`
  （12/11 mini 追記：12/11 有璽氏承認（カード18:38）で mini が meeting_sort.py の相手探しに施設名（00 通称・施設名／03_事業所）を追加。控え _backups/meeting_sort.py.bak_20261211_facility・お礼文の部分は触らない）
  ✅10/30 カードを「問いごとに選ぶ→送信」へ（ask_hub questions・slack_socket askhubq_）。✅11/5 21:56 社内の自動確定をOFF＝全件カードで有璽氏が承認（有璽氏）。▶#78d80b（GASの改名移動・古い議事録のリンカーも承認にするか）の答え待ち。✅11/6 23:00 問いをプルダウンに。✅#a5915e 反映（社内＋機微なし＋共有=する→全社へ共有）
- **【ビビ / MacBook 2026-10-28】オレンジワークス クリエイター名義の別ポートフォリオ（参考 studio-myy.com）** ── ✅10/29 https://orange-works.co/portfolio/ に静的ページで公開（`/home/vivid/www/orangeworks/portfolio/`・ssh ow-sakura）。★WPのファイル・設定・DB・.htaccess は触らない。✅10/30 計測タグ入り（発火確認済み）。▶有璽氏がブラウザで見た目を確認中。⛔11/2 見積もりシミュレーション v2 は見づらく v1 に戻した（非公開 https://claude.ai/artifact/4R8GkvJ3C6wuEv9ffkLr3x）。✅11/3 見積もりページ /portfolio/estimate/ 公開（リンク無し・本番確認済み）。✅11/3 作品集に料金の目安（対応範囲を2列）を本番反映・8サイズで収まりを確認。★本番へは有璽氏のOK後
- **【ビビ / MacBook 2026-11-07】芽育ラボ クラウドソーシングの案件探し `meiku_jobs.py`（mini）** ── #776989 有璽氏：全自動・送るのは本人確認（週明け・登記簿/印鑑証明）のあと・1日5件。✅段階1（候補探し＋下書き＋Slack一覧・★送信なし）＝11/7 14:45 mini cron 毎朝08:10 に登録（ドーベルマン・ステラ・センゴク条件付き可・レジスタ行あり・本番どおりの実行で心拍成功）。▶11/8 08:10 の初回を実物で確認。▶段階2＝#79632e 人の確認つき。11/10 ランサーズ本人確認済み→✅初回1件送信（#1c0a49）・✅パッケージ6本公開（#250a2b）。✅11/10 毎朝カード化（各サイト2件・cards.json）。✅11/10 応募8件（LN3・CW5）。上限 各サイト5件/日（#78dd9d）・LNはAIが最後まで／CWは最後だけ有璽氏（#d60bce）。▶11/11 08:10 から毎朝カード（送る手順は project memory）。▶コンペ（#132085・センゴク条件付き可）の拾い出しは未着手。⛔11/25 承認済みカード60件が未送信と判明（送りが人の一言待ち）→LNはログイン制限中でカード停止（LN_OFF）・CWはログイン切れ＝★有璽氏のログイン待ち。▶ログイン後に送信再開＋送りを人の一言なしで回す形へ。12/3 作品集・/works/ に119番・医療連携LP・AIゲーム（動画を独立）を追加済み
  **★同じ対象に手をつけないでください**: mini `~/.vivid-relay/{meiku_jobs.py,meiku_jobs/}`
- **【ビビ / MacBook 2026-11-04】芽育ラボ リール動画LP `/reel/`（A/B・相談フォーム→GAS→シート＋Slack）** ── 書く：さくら `~/www/orangeworks/reel/`（新規）・新しいスプレッドシートとGAS。✅11/4 文言4点OK（#0e8521）・通知はまずメール(y_tam)→後でminiの既存botがSlackへ（#091732）。✅11/5 07:26 本番公開・本番確認済み（GAS版3）。✅11/5 Slack転送 mini `reel_lp_to_slack.py` を手で1回動かしDMに届いた。✅11/5 13:13 動き入りv2を本番反映・本番確認済み。✅16:33 ヘッダーがFV上端を隠す件と下フォームの横はみ出しを直して反映。▶cron に載せるか有璽氏の判断→ドーベルマン点検→レジスタ。★WPと .htaccess は触らない・OK前は上げない
  **★同じ対象に手をつけないでください**: さくら `orangeworks/reel/`
- **【ビビ / MacBook 2026-10-24】こどもS 助成金本選考プレゼンの写真選定・取り込み** ── 読む：Drive `04_NPO法人南河内こどもステーション/00_素材写真`（★読み取りのみ）。✅写真23枚・レポート・沿革の文面を Drive `04_…/10_助成金本選考プレゼン_写真と沿革/` へ。▶有璽氏が資料本体（.dc.html）を同じフォルダへ入れたら差し込む（03に行あり）
- **【ビビ / MacBook 2026-10-19】こどもの脳と関わりプログラム（長田瑞恵先生の講座＋CRAFT由来＋脳科学・まず児童）** ── 設計・導入計画v0.2・台本#3 まで済み。▶**有璽氏待ち**：先生への連絡（有璽氏が自分で）と導入計画§6の4点（03に行あり・@10/31）。★先生への文面は作らない・催促しない。経緯 `memory/project_family_growth_brain_content.md`
  **★同じ対象に手をつけないでください**: Drive `10-100_経営戦略/familyBrainコンテンツ開発/` の設計書群
- **【ビビ / MacBook 2026-10-23】社畜メガネ→ポイ活案件ページ→資産形成の導線** ── 非公開の下書き v0.3（Artifact）。▶公式LINEのリンク先と運営者情報が決まったら埋める。★公開しない。経緯 `memory/project_shachiku_poikatsu_funnel.md`
- **【バックオフィス担当 / MacBook 2026-10-17】Slack の窓口をビビに（ボタンもDMもビビが受け、スレッドに受領・誰が・目安。ビビは動かない）** ✅作った・ボタンは試験済み。▶DM の端から端の試験だけ残り
  **★同じ対象に手をつけないでください**: mini `~/.vivid-relay/{vivi_desk,ask_hub,slack_inbox}.py`
  （10/30 ビビ追記：ask_hub.py・slack_socket.py に「問いごとに選ぶ→送信」の差分を入れる。この担当の了承済み・後方互換・控え `_backups/*.bak_20261030-*`）
  （12/11 mini 追記：有璽氏承認でお礼文の作り直し分岐を slack_inbox.py に12/11 追加済み・ステラ再検査合格・写し _backups/slack_inbox.py.bak_20261211_thanks／戻し cp -p で写しを slack_inbox.py へ）
- **【バックオフィス担当 / MacBook 2026-10-16】行政届出を共有ドライブへ（年度→届出の時系列）** ✅R3〜R8 の72フォルダ・1,552件コピー済み＋10月のオレンジワークス申請を R8年度へ移動し、新しい手元の版を表にした（#b36181・#47be69）。▶年度外（研修関係・処遇改善加算・支援金など・送迎用バス・単独ファイル）と施設ごとの運営指導の綴りは未着手
  **★同じ対象に手をつけないでください**: 上の共有ドライブのフォルダ／台帳 1GsUpoBg…
- **【ビビ / MacBook 2026-10-14〜】マイドライブの片付け（Downloads書類アーカイブ → 00_部門軸アーカイブ）** ──
  ✅**書類の移動は17カテゴリすべて完了**。規則は「★名前に出たときだけ隔離」（commit `5ed38c8`）。
  機微の線は「★外へ出て誰が不利益を受けるか」＝個人情報の有無ではない → `memory/feedback_confidential_two_layer_rule.md`
  ✅**10/16 の有璽氏の判定で3つ片づいた**：①境界6件（①②⑤は `_機微` から出す・③④は機微のまま）
  ②`⛔空_移送済み_` の殻を**43個すべて削除**（16＋27・ゴミ箱へ＝30日戻せる。裏取り＝殻を消した隣に同名の本体が全部残っている）
  ③素材から「素材でないもの」13件を抜いた（`_個人(本人限定)`10／14-200_経理部_機微2／14-300_法務部_機微1）
  ▶**★有璽氏の答え待ち2件（03に行あり・どちらも止めている）**：
  ①`就労支援写真素材` の★2022年3〜7月の写真39件がどの事業所か（★中身はアパレルのリユースと商品撮影。
    同梱の「オレンジワークス_体験会告知」は2024年2月で、ドライブ内のオレンジワークス資料の最古は2023-09-05＝1年以上ずれる）
  ②外部の講座・書籍解説8件に `_学びの素材` を作ってよいか（「無ければ推奨で進めます」の型）
  ▶**明日やる**：素材の「記録」28件（相手と日付が在る音声・動画 → 相手の部門へ。★1件ずつ相手を見る）
  ▶残り `_要判断` **直下119件・実体1,147ファイル**（うちフォルダ44個・上位6個で948件＝80%）
  ★`find -type f` と `os.walk` は★ショートカットの分だけずれる（4件。本体は共有ドライブに在る＝仕分け対象外）
  ★戻し方：`python3 bin/drive_undo.py --find <名前の一部>` → `--undo <同じ>`（旧名→新名→先が全件ログに在る）
  ★`~/Documents/_ドライブ格納済み_元フォルダ_20261016/` に旧いきいき12GBが残っている（消すかは有璽氏の判断）
  **★同じ対象に手をつけないでください**: `bin/drive_sort.py`／`bin/drive_undo.py`／
  マイドライブ `Downloads書類アーカイブ`・`00_部門軸アーカイブ`（★共有ドライブへ移す段2は自動化しない）
- **【ビビ / MacBook 2026-10-12〜】JFBI 調査研究サイト ── 協力団体4件が本番稼働。残っているのは待ちだけ**
  ▶**相手待ち2件（10/13 有璽氏が先方へ依頼を送付済み・★こちらから催促しない）**：
  ①★リライフの写真（○が付いたものを 3:2 の枠へ収めて載せる）
  ②プラスワンのロゴ横組み ── **✅10/16 受領して差し替え済み（本番反映・実測で不合格0）**
  ✅**10/16 詳細ページに公式サイトのURL**（有璽氏の指示）＝団体名のすぐ下に統一。本番反映・実測不合格0。
  ✅a’s は★Instagram @okazaki_as（サイトが無い団体＝窓口はSNS。2経路で本人確認して掲載・本番反映）
  → `memory/reference_partner_web_presence_may_be_sns.md`
  ▶**条件付きの承認＝完了にしない2件**：①こどもSの紹介文と肩書き行（★団体の確認結果が来たら見直す）
  ②こちらで起こしたこどもSのロゴ（★団体から正式なロゴが出たら差し替える）→ `memory/feedback_provisional_approval_is_not_final.md`
  **★こどもSの写真7枚はこどもの顔が写る**（団体の公式サイトで公開中のもの）。JFBI は別サイト・別目的＝外す判断が出たら写真の節ごと落とせる形にしてある。
  ★このサイトはふくち。グループが制作した（`~/kodomo-photo-work/`・別セッション）。**★「作った側だから自由に使える」ではない**。
  経緯と実測値 `memory/project_jfbi_research_site.md`
  **★同じ対象に手をつけないでください**: `~/jfbi-research-site/{index.html,script.js,style.css,header.js,partners/,assets/,_source/}`
- **【ビビ / MacBook 2026-10-10〜】医療連携システムの自社開発（運営者版）** ── 設計完了・実装 段階1（背骨）まで済み。
  ▶10/14 朝の現在地：設計書20 v1.2・画面30/モック31 v0.6。実装は 0013（受付・同意）までコミット済み（`f6c95b9`・本物274通過）。0012 は検査2周を経た。**0014c までコミット済み（`3c9927c`・本物407通過）。0014da までコミット済み（`ca35f70`・本物455通過・ステラ87で2周を通過）。0015 前半もコミット済み（`623569f`・本物473通過）。0015a もコミット済み（`84830d6`・本物474通過・ステラ91で2周を通過）。0015b（後半）もコミット済み（`9ddcc0f`・本物486通過）。0015c までコミット済み（`4fe1f2c`・本物499通過・ステラ95で0015系は検査を通過）。画面30・モック31＝v0.7（Artifact Version 4・08:50）。モック v0.8 公開済み（Version 5）。モック v0.9 公開済み（Version 6・12:50）。モック v0.10 公開済み（Version 7・16:15）。モック v0.11 公開済み（Version 8・19:10）。▶有璽氏の確認待ち（対象外として覚えたコードの結び直し・予定表の実際の列）→ 検査役 → 0016（実データ前の R4・R6・R7・R11、同じ訪問の二重）**。E・F（同じ訪問の二重）ほかは 0015 の前。PostgreSQL は MacBook のみ（★同じ領域を2担当で同時に使わない・本物と簡易版を同時に流さない）。控え用の専用資格は作らない・画面に計測を入れない（有璽氏 10/13）。
  ★止めたまま：配分・精算の計算／事業者間の金額の項目／斡旋の管理／外向け画面／実データ（弁護士の確認は実データの前・前倒ししない＝有璽氏 10/13）。
  ★主治医の要件：国の通知は原則主治医・例外は主治医と情報共有できる場合のみ。大阪の扱いは不明＝所在地の市への照会を有璽氏が判断中。
  ★有璽氏の判断待ち：月の表の形／市への照会／現行のIDとパスワードの変更／安全の設定の上限値。
  ★現行 cross-care.net への追加調査は凍結。★`scratchpad/_restricted_iryo/` は設計/実装担当に渡さない・実データを入れない。
  経緯 `memory/project_iryo_renkei_system.md`
  **★同じ対象に手をつけないでください**: `scratchpad/iryo-renkei/`・`scratchpad/_restricted_iryo/`・`~/iryo-renkei-app`
- **【ビビ / MacBook 2026-10-05〜】かわちばなし** ── 本番 `kawachibanashi.osaka.jp` 公開中（イベント29件・19版まで反映済み）。
  ★本番へ出す道は mini の `kb_live.sh` ただ1本（MacBook に鍵が無い・Vercel 経路は画像が運べない）。
  **10/13 有璽氏の判断4件が出た**（03の4行は閉じた）：①終わった催しは一覧から外して現地レポートへ繋ぐ
  ②記事を増やす改修は依頼する ③毎週ある催し（火曜の食堂など）は今は載せない ④幅の崩れは点検する
  ①は実装・本番反映済み（一覧29件／落とした1件＝kb-0053。★詳細 event-kb-0053.html は残して記事へ繋いだ）。
  ✅**19版を本番へ反映済み（10/13 19:32）**＝24番（記事を `kawachi-reports.js` の1か所へ）と25番（小さい画面の横あふれ3か所）の両方。
  Drive `02_デザインの版/地域イベントポータルサイト設計 19`（135件）。★トップも19版で配れた（18版は picks で止まり17版のままだった）。
  ✅幅は再測定済み＝**25番の3か所はすべて0件・新しい崩れ0件**（イベント詳細は26ページ→0ページ）。
  ▶残り1か所＝トップ最終行「© かわちばなし編集部」が固定バーに隠れる（★19版で出たのではなく前からの状態・裏取り済み）。
    → 指示文**26番**を書いた。渡すのは有璽氏の手（03の「## いつでも」に行あり）。渡って直ったら同じ掃きで測り直す。
  ▶有璽氏の手の作業：器の下書き47件に「確認した／公開する」を付ける（03の「## いつでも」に行あり）
  ▶待ち：人形劇（kb-0057）の参加費（決まったら連絡＋★チラシ制作の依頼が来る見込み）／写真URLが空のイベントが多い
  ★記事の2本目からは `kawachi-reports.js` に1本書く＋写真を uploads へ（kb_live.sh は触らない）。
  ★残る手作業は `_SEO_PAGES["report"]` の題と説明だけ（いまは1本目の題が固定で出る）。経緯 `memory/project_kawachibanashi_portal.md`
  **★同じ対象に手をつけないでください**: `~/.vivid-relay/kb_collect.py`／シート `1mRp6Cx…` の「イベント」タブと kb-0051/0053〜0058 ／
  `bin/web_tracking/sites.json` のかわちばなしの行／`kb_live.sh`／`~/kb_build`／`~/kb_live`
- **【ビビ / 2026-10-09〜】定期タスクの自動起票** ── 本番稼働（mini cron 毎朝7:05・レジスタ「定期タスクの自動起票」）。▶初回の実物確認が残り（見方は `memory/project_personal_task_system.md` の末尾）。**★同じ対象に手をつけないでください**: mini `~/.vivid-relay/recurring_tasks.py`／Notion「🔁 定期タスク台帳」
- **【ビビ / MacBook 2026-10-08〜】119番 医療連携LP（児童/就労×A/B/C）の実装とSBフォーム営業の準備** ── 書く：公開用LPフォルダ・SBの文面下書き（保存は要承認）。読む：SBの設定・送信履歴。**★同じ対象に手をつけないでください**: 医療連携LPの公開用フォルダ／SB template（医療連携）
- **【ビビ / 2026-10-08〜】全公開サイトへSBタグ＋クリックログ** ── **▶残はビビッド1サイトだけ＝WPのログインURL待ち**。経緯と部品の在処は `scratchpad/handoff/2026-10-08_SBタグとクリックログ_3サイト.md`。**★同じ対象に手をつけないでください**: `~/.vivid-relay/sbtag/`
- **【ビビ / 2026-10-08〜】日々のメモの振り分け** ── ▶有璽氏のデイリーノートが数日分たまったら dry-run で当たり具合を見る（mini `memo_sort.py`・cron未登録）。**★同じ対象に手をつけないでください**: mini `~/.vivid-relay/memo_sort.py`
- **【ビビ+チョッパー / 2026-10-06】Web制作の出戻り対策** ──
  **★有璽氏の判断待ち4件**：本番の入口／既定の方式（resize or reload）／8750固定を外すか／重なり16〜18件/ページを目視で精査するか
  **★同じ対象に手をつけないでください**: mini `~/lifestandup-wp/{sweep_widths_fast.py,sweep_widths.py,tools/lsu_env.py}`／ポート8750
- **【リリス / 2026-10-05〜】公開中サイトへ Clarity＋SEO標準装備** ──
  ★残：ビビッド（www.vivid-global.com）のみ保留＝WPログインURL不明／SKILL.md 追記は承認待ち／10/12 週次初回／11/1 月次初回→旧クラウド月次 trig_01Y9 停止
  **★同じ対象に手をつけないでください**: 設置4サイトの head／GTM-PQX3L4TQ／`bin/web_tracking/{clarity_daily,weekly_seo_report,monthly_seo_report,ai_analysis}.py`／mini crontab の SEO 3行
- **【ビビ / MacBook 2026-10-13】こどもSの記事を WordPress から出す形（団体が使うのは後）** ── ✅記事の型 v1・✅WordPress https://cms.ko-station.org/kodomo-cms/（ふくち。側さくら vivid・無料SSL・noindex）。▶次：サイトの お知らせ・活動レポート を WordPress から読む形。★さくらは会員IDログインで鯖が替わる＝書く前に初期ドメイン確認。経緯 `memory/project_kodomo_article_cms.md`
- **【ビビ（サイト担当）/ 2026-10-03〜】こどもステーション団体サイト** ── ▶10/13 インスタ連載「れんげ通信」第1弾2本を Drive に納品・団体の確認待ち（道具 `~/kodomo-photo-work/renge_tsushin.py`）。本番 v51 稼働・Ad Grants 承認済み。
  📮**かわちばなし担当へ（10/9 有璽氏「新しいイベントはかわちばなしにも共有して掲載を進めて」）**：こどもステーションの主催イベント5件＋出店3件を Drive `06_かわちばなし_…/引き継ぎ_こどもステーションのイベントを掲載_20261009.md` に置いた。★器「イベント」タブはかわちばなし側の持ち物なので、こちらは書いていない。掲載はかわちばなし担当が進めてください
  ▶Ad Grants のキャンペーン作成は★Googleの本人確認で停止中＝**再開 10/14**（罠は `memory/reference_google_ads_campaign_wizard.md`）
  ★`~/kodomo-photo-work/build_site.py` を2セッションで触る。公開は★必ず最新の番号から（いま v55・10/13 ボランティア応募ボタン）。直しの正本は `oct3_fixes.py` ほか `*_fixes.py`
  **★同じ対象に手をつけないでください**: さくらの DNS（ko-station.org）／Vercel のドメイン設定／`~/kodomo-photo-work/{oct3_fixes,apply_oct3}.py`

## クラウドセッション（claude.ai/code）

- **【クラウド / 2026-11-20】119番サイト 119.fuku-chi.com（検索公開・/iryo・クリック名・解決パートナー準備中）** ── ✅本番 dpl_4jq2R7KT…（commit 1607532・main にも反映）。★本番 fukushi119-web は `scratchpad/f119-site/` を gitSource で出す（作業ブランチ claude/trusting-planck-573l32＝main と同じ）。✅旧医療LP iryo.vivid-global.com→/iryo 308（戻すときは dpl_7XwAUr3W… を本番へ）。▶残：①旧119番LP（さくら）の301＝手順書 `scratchpad/handoff/2026-11-20_旧119番LPを新サイトへ301.md`（mini）②Clarity の API 鍵 z46d8rwt4j を mini の clarity_tokens.json へ（有璽氏）③GTM-PQX3L4TQ に cta_click→GA4 のタグが無い（dataLayer と Clarity には届く・GA4 には届かない＝全サイト共通・リリスの持ち物）
  **★同じ対象に手をつけないでください**: Vercel fukushi119-web・fukushi119-iryo-lp の本番／`scratchpad/f119-site/build.py`
- **【クラウド / 2026-12-19】tane.サイトと tane.LAB（AIゲーム開発体験）サイトの試作** ── 非公開の試作のみ（公開・DNSは有璽氏の承認後）。作業 `scratchpad/tane-sites/`
  **★同じ対象に手をつけないでください**: `scratchpad/tane-sites/`

## Claude Desktop セッション

> 3つ目の面。SalesBreaker 関連のやり取りはここで行われている（2026-08-13 有璽氏）。
> こちらからは書かない。

### 進行中（Desktop セッション記入）


## 触ってはいけないもの（両セッション共通）

```
営業案件管理ワークブックの変更   ★誰の手が動くかで分かれる（2026-08-13 有璽氏）
  有璽氏が自分で触る             バックアップ不要
  AIが自律で書く                 ①バックアップ → ②diff → ③承認 → ④実行
                                99_バックアップ へ _バックアップ_YYYYMMDD-HHMM で1作業1本
  定期バックアップ               weekly_backup.gs が日曜19:54で稼働中。
                                8世代で頭打ち・あふれは _旧世代 へ移動（削除しない）
                                ★新しい仕組みを作らないこと
  buildWorkbook()               実行禁止のまま（sh.clear() で始まる）
  applySchemaV3()               実行禁止のまま（流入経路が旧10値に巻き戻る）

旧値ベタ書きのGAS               update_channel_master / merge_channel_detail は
                                選択肢マスタを巻き戻す力がある。上2本と同じ扱い
                                → memory/reference_hardcoded_option_lists.md

~/.claude/{agents,skills,        symlink。直接編集しない。編集先は ~/vivid-ai-hq/
  output-styles} と memory       例外は ~/.claude/CLAUDE.md（機械ローカルの実ファイル）
正本（kintone・マスタ）の行削除  当方では行わない。スクリプトを渡して人が実行
```

**呼称** ── 有璽氏を指すときは「有璽」「有璽氏」。**「本人」「田村さん」は使わない**
→ `memory/feedback_naming_yuji.md`

---

## 衝突したときの決め方

```
同じ対象が両方のブロックに載った
  └→ 先に載っていた方が続ける。後から来た方は降りる

このファイル自体が git で衝突した
  └→ 両方のブロックを残してマージする。相手の行を消さない

このファイルと memory / ③決定ログ が食い違った
  └→ ③決定ログが正。このファイルは進行中の状態しか持たない
```

---

*最終更新: 2026-10-13 / MacBook ビビ（✅の経緯を _archive/WORKING_完了ログ_20261013.md へ降ろした・有璽氏の許可「隅の方に移して・アクティブの方に」）*
