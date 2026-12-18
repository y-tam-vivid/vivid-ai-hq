# 仕組み ── 分野索引

**cron・同期・監視・GAS・シェル・議事録の自動処理**

- [一部サイトだけ開かない＝IPv4だけ迷子](reference_office_network_ipv4_down.md) — 10/1解決。真因は有線がNTT直結なのに古いDHCP住所のまま→DHCPリース更新で復旧。★回線・ONUは無実。TP-LinkはAPモード化済み(網1つ・192.168.1.x)

> この分野の作業に着手したら読む。正本は各ファイルの本文。ここは索引。
> **上限は無い。** 毎ターン届く `MEMORY.md` と違い、必要なときだけ読まれる。
> 呼び出しの対応は [[INDEX_担当別]] にある。

- [SIGTERMでは後始末が走らない](project_lifestandup_website_wordpress.md) — ★try/finally・atexitはSIGTERMで飛ぶ。signal.signalで捕まえる／Chromeの--dump-domは返らないことがある。--screenshotへ寄せる
- [Downloads→Drive本棚](project_downloads_archive_system.md) — 受け皿17分類。sort_downloads.pyが週次(要フルディスクアクセス)
- [カレンダー テンプレ挿入](project_calendar_template_autofill.md) — GASで自動挿入。タイトル【種別】で振り分け＝命名ルールが前提
- [git add -A は飲み込む](reference_git_add_all_swallows_others.md) — 他体の書きかけが混入。触ったファイルを名指し・件数を数える／**★9/24 resetで外しても★別系統からpushされ同期を1日止めた。衝突は待つ前に★中身をハッシュ突合する／★synced/毎朝変化＝検問が毎日拾う(10/4も未対処・10/3はスキル本文まで無審査で自動確定)→9/30差し戻し12/12件がsynced／★10/2 自動確定は新規フォルダ(??dir/)を黙って飛ばす＝manifestだけ入り本体が届かない**
- [同期は作業中だけ黙って止まる](reference_silent_sync_failure.md) — cronから`git pull --ff-only`を直呼びしない／★枝分かれはff-onlyでは永久に解けない（自動merge＋衝突ならabort）／**🔴9/5 2回目＝機械は設計どおり止まったが誰も解かなかった。真因は🔴の説明文が「未コミット」決め打ちで、未コミット0だと打つ手が無いように読めること。🔴を見たらまず`git status --porcelain|wc -l`と rev-list を叩き、0件なら自分で`git merge origin/main`**
- [対話か claude -p かの見分け方](reference_detect_noninteractive_session.md) — ★`CLAUDE_CODE_ENTRYPOINT` の1本だけ（cli=対話／sdk-cli=非対話）。agent_id・isatty・CHILD_SESSIONは全部使えないと実測。transcriptにも同じ欄があり誤検知率を事前に測れる／**★9/7 対話セッションでもAskUserQuestionがツール一覧に無い構成がある。拒否より手前でToolSearchが0件**
- [直した所は配られるか](reference_fix_where_git_reaches.md) — ★自動配布にした結果、逆に`~/.vivid-relay/`を直すと15分後に黙って巻き戻る。触る前に`bin/hooks/`に同名が無いか見る
- [corrections.logは86%が非有璽氏だった](reference_corrections_log_polluted_by_non_utterances.md) — ✅9/21 偽物は止まった(探針は別ファイルへ逃げ・起動プロンプトは3条件ANDで除外)。★受け入れ基準は「消える」でなく★「新しく生まれない」／**🔴穴は別に2つ＝①PATTERNSが「〜してください」型を1つも拾わない(実測・命令形が網に無い) ②corrections.logは機械ローカルで有璽氏はMacBookで話す＝miniの棚卸しに本物は構造的に来ない。両方★ピタゴラス案件・未着手。★網は件数でなく「本来入る実物」を当てて評価する**／**🔴9/24 穴3＝材料の「ログの失敗」欄は全*.logをtail -40するだけで日付を見ない(9/24は7本中6本が6〜17日前)。ピタゴラス案件・未着手**／**🔴9/25 穴4＝Desktopの`<system-reminder>`(フォルダ未選択/移動時)が有璽氏の発言として4ラベル全部で届く(9/24に2件)。除外は task-notification のみ。ピタゴラス案件・未着手**
- [非対話ではPermissionRequestが鳴らない](reference_permission_request_hook_headless.md) — ★2026-09-06 実測10ケース＋実体の文字列。`claude -p`では承認フックが一度も発火せず、dontAskの自動拒否をallowで上書きもできない＝「Slackのボタンで端末の承認を代行」は非対話については成立しない。PreToolUseは非対話でも発火する（allow/deny/ask/deferを返せる）
- [検問は1か所に置いて分岐から呼ぶ](reference_permission_request_hook_headless.md) — ★9/6 `mcp__`だけ早期returnで長さ判定を素通りし、外部へ書くMCPが中身0行＋許可ボタンで出ていた。分岐ごとに書くと後から増えた分岐だけ検問の外に出る
- [取り込めない日はorigin/mainを直接読む](reference_silent_sync_failure.md) — ★9/7 miniはbehind34＋書きかけ5本でmergeできず。`git show origin/main:<path>`と`git grep origin/main`で重複を回避。**手元に無い＝未記録の証拠にならない**／**🔴9/16 毎朝の棚卸しの材料（memory_sweep.py:54）が★HEADしか見ず、前日68件中20件しか渡していなかった＝★向こうは既にmemory19本を書いていた。棚卸しの一手目は`git fetch -q`＋`git log ... HEAD origin/main`**
- [汚れ1件の中身を見る](reference_silent_sync_failure.md) — **✅9/14 構造を直した＝DIRTY_TRACKED新設（判定は`--untracked-files=no`・人へ見せるDIRTYは従来どおり）。隔離環境で再現し「直す前=試さない／直した後=ff-only成功・未追跡は無事」を実測。★9/12に同じ真因（未追跡の生成物1件でゲートが1回もmergeを試さない）を特定しながら★手順（人が見たらmerge）だけ書いて構造を直さず、2日間 毎日ほぼ24時間 受信が止まり続けた＝記録は再発を止めない**
- [巡回はSYNC_STATUSの色も数える](reference_silent_sync_failure.md) — **🔴9/11 13分おきの巡回を10回まわし、走行中0件だけ見て🔴(未取込12件)を素通り。★走行中0件＝異常なしではない。★クリーンなのに取り込めない＝汚れでなく枝分かれ(ahead10/behind12)＝mergeが要る**
- [🔴には2種類ある](reference_silent_sync_failure.md) — **★9/11「未取込N件」＝自分でmergeして解く／「リモートに繋がっていない」＝通信断で打つ手なし。★後者は`git ls-remote origin HEAD`が返れば一過性。**🔴10/5 返らず既定経路も無し＝10/1から4日継続・ahead7未送信**
- [色より先にmtimeを見る](reference_silent_sync_failure.md) — **🔴9/11 一過性と判定したが★SYNC_STATUSが67分止まっていた(cron 4回未発火)。真因はMacBookのスリープ(pmset実測16:09-16:36)。★30分以上古い🔴は状態でなく機械停止の証拠。手当ては`bash bin/vivid-sync.sh`1手**
- [🔴は書かれた時刻の判定](reference_silent_sync_failure.md) — ★9/13 5型目。色を見たら自分でfetchし直す。3経路が同SHAなら未取込0
- [mtimeが新しくても中身は古い](reference_silent_sync_failure.md) — **🔴9/12 ★バックグラウンドへ投げたsyncが3時間19分ハングし、★11:30の判定で14:45の🟢を上書きした。★mtimeは6分前＝30分ルールをすり抜ける。★中身の「◯◯時点」も読む／★巡回のsyncは前面で走らせる**
- [crontabへの書き込み](reference_cron_write_blocked_in_session.md) — ⛔**9/7に直っていた／🔴9/8つるのセッションでは書けない（2経路ともoperation not permitted・被害0）＝機械でなくセッションの属性。触る前に1行試す**。★日次ジョブの正本はbin/daily_jobs.confのまま。crontab直接は10分おき等それに乗らないものだけ・移したら元を消す
- [launchdでファイル権限が消える](reference_launchd_loses_file_access.md) — TCCは起動元で判定。移す前にlaunchd経由でdry-runを1回
- [ブラウザ衛生の週次チェック](project_browser_hygiene_check.md) — 拡張は型で見る。毎週月曜09:30(MacBook)。慢性的な黄色を出さない
- [止めてあるものを混ぜない](reference_monitor_must_exclude_parked.md) — 警告≠異常。止めてある/保留/★直った は除く／**★検査役2体が違う数字を出したら分類の基準が違う。真因はレジスタの「有効」フラグが実態と合っていないこと(2026-08-23)**／**★心拍の宛先は行名の文字列一致。相乗り・beat無しで、動いているのに永久に🟡になる(8/27に2件)**／**★8/28 heartbeat_names_check の5件中4件が誤検知だった（PROC_NAME固定・行末コメント・自前beatラッパ）。修正済。同じ穴を4回踏んでいる＝次は正規表現を足さずastか自己申告へ**／**★「有効」フラグのズレは2回目。今回は常駐(Slack Socket Mode)で、人が手で起動した後もレジスタが2日間 有効=False＝永久に🔴が立たない状態だった。起動と登録は1セット**／**★9/1 毎朝の材料「ログの失敗N件」の中身を初実測＝10件中6件がSlackの正常なdisconnect。「異常でない」と別memoryで判定済みなのに self_audit.py がそれを読まないため12日間鳴り続けている。件数は tail -25 の窓で動くので増減も指標にならない。直すのはピタゴラス**／**★9/5 指摘(findings)側にも「保留」を持てるようにした。clear(直った)とpark(人がいまは対応しないと決めただけ)を分離＝park は台帳から消さず・連続日数も伸ばさず・毎朝の画面に⏸で理由/決めた人/戻し方まで出す。戻すのは `findings_tracker.py --unpark "<key>"` の1手。営業台帳の3件を実際に保留にした（findings_escalate の対象0件＝明朝のSlack督促は出ない）**
- [ブロックの見出しから行の属性を借りない](reference_monitor_must_exclude_parked.md) — 🔴9/6 self_auditの「7日以上放置」10件が★全部偽陽性。日付をブロック先頭から取り、取り消し線・✅の決着印を読んでいない。**未修正・担当ピタゴラス**
- [判断待ちは配布を止めない](reference_pending_decision_does_not_pause_the_pipeline.md) — ★9/1 intake_notifyが「人の目視を挟むか判断待ち」の最中にSlackへ本番投稿5件。文書の保留を機械は読まない／★レジスタの有効=Falseは実行を止めない(監視の対象外にするだけ)。止めるならdaily_jobs.confの行を止める
- [無言の失敗](reference_silent_failure_kills_adoption.md) — 失敗時こそ返す＋逃げ道。★押下は受け側にログ無し(launchd未load)＝届いたか不明
- [「動いた」と「成功した」は別](reference_ran_is_not_succeeded.md) — 常駐は一定間隔で心拍／心拍はmain()の外で包む。末尾は例外が素通り
- [記録は出口を数える](reference_log_needs_an_exit.md) — 器を作ったら出口を書き出す／★入口を直す依頼が来たら先にその列の出口を数える。受付シート「連絡が取れる手段」は台帳へ移送されない孤立列だった(2026-08-24)／**★手順書に「まだ無い機能」を書いた。決着済みの設計を在るものとして扱った。人が読む文書の前に動線を1回自分で通す(2026-08-24)**
- [稼働ダッシュボード](project_ops_dashboard.md) — ★9/9 合言葉[SENSITIVE]誤診2回目。UTF-8修正済／合言葉200は目視でしか検証不可
- [心拍の「残N本」は数え直す](reference_heartbeat_proves_life_not_results.md) — **★9/18実測 裸のsys.exit型は残10本でなく★残9本（intake_matchも直っていた）。★9/18に直した office_answer_apply は★別の型（落ちていないのにreturnで心拍を打たない）＝同じ数字に足さない。★MEMORY.md:77 の『残10本』は古い。他セッションが編集中のため当方は触っていない**
- [自動処理レジスタ(心拍)](project_automation_register.md) — ★有効=Falseは故障でなく設計。備考を全文読む前に--beatを足すな(9/6)／心拍名は1文字違うと黙って失敗／★心拍を打たないスクリプトは登録漏れ検知の対象外(9/7・agent_watchdog.py未申告本番稼働の実例)／**★9/18「1回見てからTrueへ」は解除されない＝5日間⚪のまま2件(会議室のボタン/作り物検問)。いつ・誰が・何を見たらONかを3つ書く。有効ONと同時に期待間隔も入れる**／**★9/18 403を「まだ1件も無い」と読むと止まっているのに🟢（office_answer_apply.py:74・実物を特定）。404と403を同じ箱に入れない**／**★9/18 🔴が立つには有効=True★かつ既知(対応保留)=False の2つが要る。有効だけ直して「戻した」と書いた＝1経路。更新APIの成功でなく取り直して変えた列以外も読む**／**★9/21 週次検査の「ズレ3件」は3件とも性質が違い1件は偽物＝「台帳に無い」でなく★実体セルが空（突合キーが実体列にしか無い）。①はファイル名・参考は日本語の処理名で出るので同一物と気づけない。行を新設すると二重になる／同ログに実行日時が1文字も無く慢性か新規か測れない**
- [議事録→顧客relation付与](project_meeting_customer_relation_linker.md) — mini cron 07:35で稼働。自社5社は除外。残115件は多くが顧客でない
- [フォルダ分類は誤答を強制する](reference_folder_classification_forces_wrong_answers.md) — 1つしか選べない置き場に判断を置かない。3割超の偏りは既定値と疑う
- [入力と出力先を先に見る](reference_ai_output_blamed_before_inputs.md) — ★フォールバックは工程ごとに散る(議事録で7個)。1本直しても潰れない
- [印を消すだけでは戻らない](reference_processed_flag_is_not_enough.md) — 元データが取得元にあるかを見る／隔離配下は対象外にする
- [却下は永続的な取りこぼし](reference_silent_rejection_backlog.md) — 却下=処理済み扱いで二度と拾われない。連続0件の日で探す
- [議事録の仕分けカード③](project_meeting_sort_card.md) — ★10/30〜mini cron 15分毎。リンカーは仕分け空/受付待ちの行だけ。共有は顧客が付いてから
- [議事録自動整理GAS](project_giji_automation_gas.md) — ★10/30 承認カード廃止・改名移動は自動。溜まり134/135件移動済。相手確認カードは名鑑側へ。★12/8 21:55 Geminiメモ取込を入れて反映(停止中)。承認管理ブックにシートを足さない(getActiveSheet)
- [clasp資格は切れる→12/16 専用の鍵へ](reference_clasp_login_expired.md) — ★12/16 専用OAuth＋--use-project-scopes（3スコープ）。12/17 08:45 pull 通過（login から約15h・1回のみ）。GAS前に確かめる
- [議事録の社員展開](project_minutes_employee_rollout.md) — パイロット5名で入口を開いた。全社への自動昇格は意図的に未実装
- [議事録の隔離運用](project_minutes_quarantine.md) — 空・機微・重複はDrive`_要確認`へ移す。移動のみ・削除は有璽氏
- [議事録の整理ルール](project_giji_organizing_rules.md) — 区分は台帳が持つ／表記は台帳と同じ／指標は社外会議の紐付率
- [Apps ScriptのAPI突合](reference_apps_script_api_verification.md) — node --checkは存在しないメソッドを見逃す。所属クラスの突合が必須
- [検査が偽陰性を出す](reference_reference_audit_false_negative.md) — 定数経由の参照を落とし13本を1本と誤判定／**★「0件」は「見た範囲に異常が無い」。自動処理の突合はcron/daily_jobsしか見ずlaunchd・手動実行を落とし、翌日2件出た(2026-08-24)。実行の経路は4つ**
- [見つけた≠失敗した](reference_finding_is_not_failing.md) — ★memory_audit.pyがズレ検出でrc=1→daily_jobs.shが恒久エラー誤判定・5枠即諦め＋誤通知(8/25)。8/26に常時0へ修正済。所見は心拍で伝える
- [同名定義は後勝ち](reference_apps_script_name_collision.md) — 新版を貼っても旧版が動き混在する。`関数名.toString()`で実体を読む
- [Drive上の.gsは開けない](reference_drive_gs_file_not_previewable.md) — octet-stream固定。Googleドキュメントとして作り直す
- [本数で切ると希少な版が消える](reference_retention_by_count_deletes_the_wrong_ones.md) — 残す単位は日ごと最新1本
- [リレーは積み上がる](reference_relay_piles_up_and_blames_the_user.md) — 周期より長い処理はロック必須。「読んだ」の確定は実行の前
- [bash3.2は全角直後で落ちる](reference_bash32_multibyte_unbound_var.md) — `${var}`で必ず区切る。新規シェルスクリプトは毎回grepで検査
- [コマンド置換内のexitは効かない](reference_bash_subshell_exit_pitfall.md) — `OUT="$(func)"`内のexitはサブシェルだけ終わりrc=0で完走する。詰まり対策は戻り値+グローバル変数で。★隔離テストはPATH優先順位に注意(/usr/local/binが$HOME/.npm-global/binより先)
- [デフォルト引数は隔離を破る](reference_default_arg_leaks_test_isolation.md) — import時に固定。★隔離は本物の置き場の前後不変で確認
- [Slack通知の作法](reference_slack_notification_rules.md) — 宛先/手段/条件/書式を1枚に集約(9/3新設・従来3箇所に散在)。**★経路は2つ＝報告tell()／判断ask()。ask()は1回1件・tell()は「返信不要」を自動付与**／DM`D0AT4NQ6X7D`固定・チャンネル禁止／**★9/4 ask()はask_hub委譲＝ボタンで出る（記述式は廃止）**／検査は`VIVID_NOTIFY_OFF=1`必須。**関数のモックで代用しない＝委譲で出口が2つになり9/4に本番へ2回飛んだ**(過去にも8件誤送信)／有璽氏はコピー不可なのでlink=で渡す／**🔴金額はSlackに書かずNotionリンクへ＝当方の導出で承認未取得。確認はビビが実施・結果待ち**／**🔴9/5実測 ssh越しに`VIVID_NOTIFY_OFF=1`は渡らない(手元exportは無効=ミュートしたつもりで本物のDMへ飛ぶ)。sshに渡すコマンド文字列の中に書く**／**🔴9/9 tell()/ask()に「確認用の空撃ち」は無い。戻り値を見たくて2回目を呼ぶとそれも本番投稿になる＝実際に2通届いた。確認はSlack APIで実物を読む。重複はchat.deleteで消せる**
- [Slackから指示→ビビが回す](project_slack_command_center.md) — ★10/14 有璽氏の理想。slack_inbox(5分毎)が既に在る＝新しく作らない。10/5〜10/14 claude認証切れで止まっていた→claude_cron.shで復旧
- [Slackから動かす経路](reference_slack_tokens_and_socket_mode.md) — ★8/25からSocket Mode常駐(launchd)。人の承認3件が台帳へ通った／**形式外value(UUID)は9日目・累計31回(8/25=1 8/26=13 8/27=3 8/28=7 8/29=0 8/30=0 8/31=1 9/1=6)。押した人にエラーが返り続けている＝別アプリのボタン。★0が2日続いたのは直ったからでなく誰も押さなかっただけ。★8/29に書いた「次に読んだ人がapi_app_idをログへ出す」は grep実測0件＝入っていない。担当を名指しした＝ピタゴラス／検査ステラ**／貼った鍵のlog平文は未revoke／**★scopeは「足してSave」では効かない。再インストールまでが1セット。実測は auth.test の x-oauth-scopes ヘッダ(本文には出ない)**
- [判断はSlackのボタンで返す](project_ask_hub_push_decisions.md) — ★2026-09-03 稼働・実地2件通過。`ask_hub.ask()`で有璽氏のDMへボタン投稿→slack_socket.pyのinteractiveで受ける／「その他」はSlackのモーダル（新スコープ・購読不要）／**★発行は必ずminiから＝台帳`ask_hub_queue.json`が受信側にしか無い。MacBookから投げると「受付番号が見つかりません」になる**／**★notify.pyのslack_pending.jsonとは別物。こちらは誰も止めない**／宛先は`ROUTES`1か所・営業以外はDM・チャンネル分割は基準未決で保留／cron未登録・ステラ検査未了
- [バックオフのリセットが早すぎる](reference_retry_backoff_resets_too_early.md) — ★9/2 Socket Modeが19秒で9回再接続(8回 too_many_websockets)。原因はSlackでなくこちら＝1秒で張り直すので古いソケットが生きたまま数えられる。`backoff=1`が「ソケットが開いた時点」でリセットされ指数バックオフが一度も効かない。**見るのは切断の件数でなく「秒数が増えているか」。同じ数字が3つ並べば黒**。★9/2 08:43 修正済(hello受信時にリセットへ移動・ステラ検査済)。**★9/3 07:50 自然発生で検証完了＝1→2→…→300と正しく伸びた。だが断絶は9秒→23分41秒へ悪化し24分間ボタンが死んだ（心拍は緑のまま）。「速すぎる再接続が原因」の仮説は支持されず。上限300秒は復旧の遅さの下限でもある。残＝上限見直し/jitter/連続失敗の警報の3点、まだ誰にも投げていない**
- [md→Word変換](reference_md_to_docx.md) — bin/md2docx.py。★pandoc/LibreOfficeは無い。python-docxを両機へ導入済／変換後は読み返して数える
- [銀行明細CSVの形3種](reference_bank_csv_formats.md) — 楽天個人4列/りそな21列(★日付2種混在)/楽天法人=全銀協20列。裏取りはトレーラー件数／平成は自動判別できない
- [日本語ファイル名はNFD](reference_japanese_filename_normalization.md) — macOSのファイル名はNFD。NFC文字列でgrep/in判定すると静かに0件になる。★担当の申告と検算が食い違ったら、まず検算側を疑う（両機のフォント在庫も実測記載）
- [fresh eyes 2パス方式](reference_fresh_eyes_two_pass.md) — 検問インフラ限定。★8/29初実演＝A疑義10件→Bで消えたのは2件(実測で消した)・Bで新規1件。Aが0件でもBを省かない／依頼文で型を指定しないと使われない
- [申告が無くても差分は読める](reference_read_the_change_from_the_revision.md) — 旧版はrevisionsのexportLinksで.xlsx化（get_mediaは404）／★保険であって申告を省く根拠でない=最後に必ず報告を書く
- [文字混入は「これから出る字」しか止まらない](reference_unicode_escape_kanji_swap.md) — ★9/9 ⚙️レジスタ備考に簡体字「晓」（晒の誤り）が在庫として残っていた。Stopフック検査4はtranscriptだけを見る＝導入(9/5)以前にNotion/シートへ書かれた混入は素通り。DBを丸ごと引いて数え直すしかない
- [固定値は時間で静かに腐る](reference_constants_that_rot.md) — ★エラーも警告も出ず心拍も緑のまま通る。実測2件＝①9/12 かわちばなし「今月」が`getMonth()===8`で9月固定（10月に既定の一覧が空になる）②9/6 corp_lookup.py:30 が国税庁データを07-31版で固定（更新は動いているのに読む側が古い・同じ値が2箇所・**未修正**）。★「いま」を含む語は時計から導く／ファイルは最新を選ぶ。★見つかるのは実物を描いたときだけで、コードを眺めても出ない
- [日次ジョブは定刻に動かない](project_automation_register.md) — ★9/12実測 07:50→08:00 / 08:15→08:30 / 09:35→09:45＝15分巡回で拾うので10〜15分遅れる。レジスタの「予定」は「この時刻以降、最初の巡回で動く」と書き、期待間隔にこの15分を織り込む（定刻基準だと🟡が毎日立つ）。crontab直書きのものはこの遅れが無い。★ただし再起動で抜けた分は取り戻さない（9/28 07時台5本が0回）
- [成果物は受け取り手の要件で検査する](feedback_deliverable_must_satisfy_receiver_not_just_self_check.md) — ★9/9 テーマzipが「theme/lifestandup/style.css」の2階層で本番WPに弾かれた。自分側の数え上げ(ファイル本数)は全部合格していた＝受信側(WordPress)の構造要件が検査に無かった
- [出力は残らないと存在しない](reference_output_captured_but_unrecorded.md) — ★9/13 editor_apply.pyはprintが正しいのにcrontabが`>/dev/null`で捨てログ0。git管理下を書いてもcommitせず他機へ届かず。修正=出力先を.logへ／適用ごとにgit commit(0件時は空コミット禁止)
- [共有の置き場へ書くと相手を巻き込む](reference_shared_write_races.md) — ★9/13同型3件: Blob上書き消失/git addが書きかけごと載る/再コピー
- [検証用WPは共用資源](reference_shared_wp_test_env_collision.md) — ★9/14再発。deploy.py等も同型危険。計測中は他セッションの使用有無を先に確認
- [再起動後のPIDロック誤認](reference_pid_lock_reused_after_reboot.md) — ★9/28 slack_socketがPID再利用で黙って停止。ロックはPIDの生死でなくコマンド名まで見る（恒久対策は未実施）。★同じ朝 crontab直書き5本も抜けた→自動処理レジスタ
- [Vercelコネクタの再接続](reference_vercel_connector_reauth.md) — 10/8 再接続の途中で2FA勧誘画面が出る＝エラーではない。設定推奨（本番ドメインを持つ）。切れていてもCLIで作業は続く
- [daco-kunのVercel→GitHub Actions移行](reference_vercel_github_actions_secrets.md) — 10/8 ★フォークは有璽氏の個人アカウント＝Secrets登録とVercelのDisconnectは有璽氏の手でしかできない。3つの名前は推測（指示文が正）


## MEMORY.md から移した現在地（2026-10-08 棚卸し）

- [朝ブリーフィング](project_secretary_agent.md) — ✅10/8 復元後の自動更新を確認＝解決。SUCCEEDEDは書き込み先が生きている証拠でない
- [お名前のDNSは一段ある](reference_vivid_dns_sakura.md) — NSを01-04.dnsv.jpへ変えて初めて効く。権威を先に見る／**★10/8 Vercelの向け先は案件ごとに違う（過去の cname.vercel-dns.com. を流用して訂正された）。渡す前にその案件のVercel Domainsの値を見る**
- [効果記録は判定に任せると漏れる](reference_effect_log_is_not_optional.md) — 台帳もプルダウンも「仕組み」＝記録の対象
- [Supabaseの認証URL](reference_supabase_auth_urls.md) — ★再設定メールは Site URL/Redirect URLs へ飛ぶ。独自ドメインを繋いだ日に同じ日に直す／TOTPは環境ごとに別登録
- [PHP 脆弱性への版上げ（2026-10）](project_php_upgrade_202610.md) — 対象＝さくら vivid（4サイト）＋エックスサーバー（LSU）。★10/28 両サーバーとも 8.3.36（修正版）で稼働を実測＝作業不要
- [行政ニュースの自動配信（構想）](project_gov_news_feed.md) — 11/12発案・厚労省RSS/jGrants/パブコメ★🏛️行政ニュース集約DB→Slack分野ごと1投稿。11/12 mini cron 9:05 稼働・レジスタ有効。NPO助成は別軸。★12/10有璽氏 公開レベルは外部公開可（発信に使ってよい・既存87行も更新済み）
- [web計測の検問ログの「止めた selfcheck_fixture」は毎朝の生死点検](reference_web_gate_selfcheck_fixture.md) — ★止まるのが正常。件数に数えない・fixtureに触らない（12/3 前日実績で拾った）
