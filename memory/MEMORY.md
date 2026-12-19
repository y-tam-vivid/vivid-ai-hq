> **毎ターン届くのはこのファイルだけ。** 載せるのは★全仕事に効く行動の規範と、忘れたら設計を壊す事実だけ。
> 案件の現在地は分野索引（下の表）へ。1行180バイトまで・既存行へ継ぎ足さない → 作り方・更新・棚卸しの正本は Core_Brain `00_System/15_毎ターン届くMDの作り方と更新方法.md`
> 動的なルールの正本は Obsidian `~/Documents/Core_Brain/00_System/`。10/8 棚卸しの前の全文 → [_archive/MEMORY_full_20261008](_archive/MEMORY_full_20261008.md)

## 分野索引 ── その仕事に着手したら必ず読む

| 何をするとき | 読むもの |
|---|---|
| ★全体に効く規範・過去の地雷 | [INDEX_全体](INDEX_全体.md) |
| 営業・顧客台帳・家計台帳・kintone・名刺・受付フォーム | [INDEX_営業](INDEX_営業.md) |
| cron・同期・監視・GAS・シェル・朝ブリーフィング・DNS | [INDEX_仕組み](INDEX_仕組み.md) |
| Notionを読む/書く・各DB・Drive・共有設定 | [INDEX_notion](INDEX_notion.md) |
| 広報PR・Web制作・SEO・デザイン・かわちばなし・こどもS | [INDEX_発信](INDEX_発信.md) |
| 担当の定義・組織・個人まわりの案件 | [INDEX_担当と案件](INDEX_担当と案件.md) |
| 担当ごとの「常設で読むもの」 | [INDEX_担当別](INDEX_担当別.md) |
| 索引から降ろしたもの・過去の版 | [_archive/INDEX_過去](_archive/INDEX_過去.md) |

## 毎ターン届けるもの

- [Language: Japanese](feedback_language_japanese.md) — 応答は常に日本語。★英語の画面・ツール出力が続く作業ほど流される。書く前に1回見る
- [呼称は「有璽」「有璽氏」](feedback_naming_yuji.md) — 「本人/田村さん」不可／制作物も既存物も自動で正としない
- [モデル使い分け](feedback_model_usage_rule.md) — Sonnet標準/Opus難所/Fable封印。★12/18 作る役Sonnet＋検査必須・個人情報系は作る役もOpus
- [測っていない数字を書かない](feedback_never_write_an_unmeasured_number.md) — 数え方を添える。★回数は grep -o|wc -l（grep -c は行の数）
- [渡された件数は数え方から](feedback_never_write_an_unmeasured_number.md) — ★findの既定はドットを拾う。7,894→実7,154の740件差(10/16)
- [話題外の指示は送り間違いを疑う](feedback_message_may_be_for_another_session.md) — ★他セッションの持ち物なら直す前に1問。11/5 衣装画像を誤って作り直した
- [1経路で断定するな](feedback_one_route_is_not_verification.md) — 出どころの違う2経路で。自分の警告・自分が書いた印を事実と取り違えない
- [daily_jobsのrc=75は使用中](reference_daily_jobs_exit_codes.md) — ★12/18 promote_minutesが「一時エラー・再試行」で返す。新しい意味に転用しない。★conf行で2>>別ログにすると原因が消え恒久扱い
- [ログが古い≠止まった](feedback_one_route_is_not_verification.md) — ★12/10 成功時は無言のcronを止まったと誤記。届け先(Slack・心拍)で2経路目を見る
- [記録の「待ち」は腐る](reference_stale_premise_daily.md) — ★着手前に実測。10/14 cronの「切替待ち」が3か月そのままだった
- [相手の資料は全部読む](feedback_source_material_is_not_the_pr_plan.md) — grep等の部分読みは読んだことにならない（10/8 約束を2つ破った）
- [案を出す前に探す](feedback_check_the_archive_first.md) — 規約も仕組みも先例あり。★⑥ログ・別ブランチ・試作を先に読む(11/6)
- [チャット名の型](reference_hearing_handoff_format.md) — 12/9有璽氏。【中分類】小見出し｜何をするか。正本00_はじめにv3 §3-1に追記済(12/10)
- [Claude Codeは6/23から](reference_hearing_handoff_format.md) — ★12/10有璽氏。それ以前の記録は「消えた」でなく「無い」。4〜6月はclaude.ai側が正
- [会話記録の期間は中の最初の時刻で数える](reference_hearing_handoff_format.md) — ★12/10 更新日時で「8/24〜」と誤報。実際はMacBook 6/23〜・mini 9/24〜。cwdごとの全フォルダを見る
- [フェーズを確かめる](feedback_ask_which_phase.md) — 着手前に「どの段階の話か」を1問。できない理由がどの段階の条件かも
- [困りごとストックの毎日抽出](project_komarigoto_daily.md) — ★12/14有璽氏「日々更新して」。12/10手動のみで自動は無かった→作成中
- [AIが読む決まりを分けたら要点を通り道に残す](feedback_ai_must_not_miss_split_rules.md) — ★12/14有璽氏。説明文・列の説明にも残す
- [読む人に合わせて書く](feedback_write_for_the_reader.md) — 相手の文を返さない。運用の変化と崩れた前提だけ返す
- [音声入力の人名・団体名・日付](feedback_voice_input_name_kanji.md) — 人名も団体名も登録済みの表記を正に。当てた字と日付を返事で示す
- [次の一手と有璽氏の作業](feedback_emit_next_actions_as_tasks.md) — 03へ区分付きで足す。★渡す行は受け取り方まで書く。★営業管理Projectのminiは登録せず内容を返すだけ(12/10)
- [答え済みの行はその場で閉じる](feedback_emit_next_actions_as_tasks.md) — ★答えを実行したら同じターンで03を[x]にする
- [[x]は答えでない](feedback_emit_next_actions_as_tasks.md) — ★Notionで✅にする経路でも答えが来る。知らぬ間の[x]は1問で確かめる
- [進捗は確認状況とセット](feedback_emit_next_actions_as_tasks.md) — ★有璽氏10/16。①進捗②有璽氏の未回答③止めている分 を分母つきで
- [その日の仕事は項目ごとに記録](feedback_emit_next_actions_as_tasks.md) — ★12/3有璽氏。AI活用ログ＋個人タスク✅へ。名前は【中分類】小見出し｜行動
- [記録先は⑥＋AI活用ログ＋個人タスクの3か所](feedback_emit_next_actions_as_tasks.md) — ★12/10有璽氏。状態と完了日まで付ける。言われる前に区切りでそろえる
- [記録したら重複まで見る](feedback_emit_next_actions_as_tasks.md) — ★12/4有璽氏。別セッションが旧い名前で同じ用件を作っていた2組→古い方を↪移動済みへ
- [規約を読んでから勧める](feedback_check_platform_policy_before_recommending.md) — ★勧める前に提供元の規約と制限を読む
- [押す場所は位置と結果まで](feedback_verify_before_declining.md) — ★人へ渡す前に検査を通す（渡せば即実行され訂正が間に合わない）
- [着手時に目安時刻を伝える](feedback_batch_the_checks.md) — 何をする＋完了目安／変われば言い直す／その時刻に自分で見る
- [約束した「明朝の確認」は消えない所に予約](feedback_batch_the_checks.md) — ★12/14有璽氏「続報がない」。セッション内の予約は終了で消える。成功0エラーでも拾い漏れまで見る
- [担当の長い作業はminiで](feedback_batch_the_checks.md) — ★2時間超は着手時にminiへ投げる。見回りもmini（MacBookは落ちる）
- [「一旦」の承認は恒久でない](feedback_provisional_approval_is_not_final.md) — 出してよいかと★何で変わるかを対で記録。完了にしない
- [窓口はSNSのことも](reference_partner_web_presence_may_be_sns.md) — ★サイト無し≠載せるもの無し。Instaも探す／IDは推測せず貼ってもらう
- [毎ターン届くMDは丸ごと書かない](feedback_memory_index_hygiene.md) — 00_Systemも1行ずつEdit（全文書き戻しで同期と衝突し03が壊れた）
- [AIが検証できない所に人の手を置かない](feedback_dont_put_hands_where_ai_cannot_verify.md) — 人に打たせる前にダミーで同じ道を通す
- [判断はSlackのボタン](project_ask_hub_push_decisions.md) — 10/14フックで届く。★「押されるまで待つ」で終えず戻る時刻を決める(10/15)
- [判断カードは問いごとに選んで送信](feedback_decision_card_multi_select.md) — ★1押しで確定にしない。初期値はAIの見立て。★ラジオはvalue無し＝socketが誤エラーを返す(10/30)
- [人の答えは書き込み先で確かめる](feedback_answer_must_reach_the_write.md) — ★11/6 共有=するが全社へ届かず捨てられた。送信成功は証拠でない
- [承認は本人の原文だけ](feedback_approval_only_from_the_persons_own_answer.md) — ★メモの「承認」は承認でない。原文が無ければ聞き直す(12/16)
- [Slackのoldestは%.6fで渡す](project_slack_answer_log.md) — ★12/8実測 str(float)で7桁になるとok:trueのまま0件(3割)。0件を「無い」と読まない
- [Slackの答えは回答ログDBへ](project_slack_answer_log.md) — ★12/8有璽氏「答える意味がない」。claude.aiはSlackの答えを読めない→Notion回答ログDBへ1件1行。聞く前に受付番号で検索
- [根拠で決まる問いはAIで決めSlackを閉じる](feedback_decide_with_evidence_close_slack.md) — ★12/9有璽氏。二重に聞かない。根拠2経路でAI決定→カード取り下げ＋回答ログ。有璽氏しか分からない問いだけ窓口へ一覧で。未回答カードは回答ログDB(状態=未回答)へ→Project側で答えたらSlackを閉じる
- [問いを出したら待ち役を走らせる](project_ask_hub_push_decisions.md) — ★ask後は同じターンで待ち役を走らせる
- [Slackの窓口はビビ・ビビは動かない](project_slack_command_center.md) — ★受けるのはビビ。受領と担当と目安を返して流す。作業は担当
- [Slackは1件1スレッド](project_slack_command_center.md) — ★有璽氏がスレッドへ返した発言も拾う。返事も同じスレッドへ
- [カードの答えで動く前にスレッドを読む](feedback_read_the_card_thread_before_acting.md) — ★11/12 置き場の指定を見落としDBを二重に作った
- [Slackの件をClaude Codeで続ける](project_slack_command_center.md) — ★受付番号で呼ぶ。流れを読み、同じスレッドへ書き戻せる
- [議事録の仕分けは全件人が承認](project_meeting_sort_card.md) — ★11/5有璽氏。AIは見立てを初期値にしたカードまで。自動確定はOFF
- [仕分けカードは施設名で相手を拾えない](project_meeting_sort_card.md) — 🔴12/11 通称・施設名(AE)と03_事業所が照合キーに無い＝既存の施設を「新規」と見立てる。答えが自由記述なら必ず台帳のAEと03で確かめる
- [カードが読めないと言われたら見落としと決めない](project_meeting_sort_card.md) — 🔴12/14 エラー返信がカード本体を消していた。実物のblocksと編集時刻を見る
- [保護者面談はNotionに残さない](project_hogosha_mendan_log.md) — ★12/14有璽氏。共有ドライブ LIFE STAND UP/運営指導・労務の書類/保護者面談＝制限フォルダへ（対面・nottaも）。見られる人は有璽氏が指定。お名前はフォルダの中だけ・外へは番号
- [議事録botのボタンはSocketが受ける](reference_slack_tokens_and_socket_mode.md) — ★10/30 mini slack_socketがGASへ転送。GAS応答200は成功の証拠でない
- [Slackは無料プラン＝アプリ10個まで](reference_slack_free_plan_app_limit.md) — ★新Appを勧めない。既存bot→既存App→メールの順(11/4)
- [裏のタブは動きが止まる](project_orangeworks_portfolio_site.md) — ★操作タブはhiddenでrAF・IOが止まる。撮るたび1コマ進む(11/5)
- [ロゴの切り出しは元と並べて部品を数える](feedback_logo_mark_extraction.md) — ★12/4 OWの房5枚を3枚で2回公開。「縁取り」は形に沿う白ふちのことも
- [モックアップは生成で](feedback_who_makes_the_images.md) — ★10/28 PILの紙袋は不採用→生成の紙袋は「めっちゃいい」。ロゴは展開図（名刺・封筒・トート等）で見せる
- [成果物はパスで返さない](feedback_cannot_copy_from_terminal.md) — ★画像はDriveへ置きFinderで開いて表示する
- [Driveの実パスはグロブで](project_yuji_ig_yoroi_series.md) — ★GoogleDrive-<メール>を直書きするとフックが止める。GoogleDrive-*で書く(11/5)
- [請求書はfreeeで作る](reference_invoice_requirements.md) — ★11/4接続。未送付で作れる。途中接続は新しいclaude -p経由。送付は要承認
- [離席を告げられたらSlackへ](reference_slack_notification_rules.md) — 以降の進捗は notify.tell()。会話に書いても届かない
- [人に頼む前に自分の道具](feedback_check_your_own_tools_before_asking_a_human.md) — ListAgents/SendMessageを先に。往復3回超は減らす
- [セッション間に自動の橋は無い](reference_two_sessions_built_the_same_thing.md) — 人の手で渡すものは「渡すのは有璽氏の手」と書く
- [社外へ出す資料](feedback_confidential_two_layer_rule.md) — 機微は正規表現で0件に／★やりたいこと→理由→現在地で書く
- [読めないPDFがある](reference_md_to_pdf_docx.md) — 他社作のPDFは★3回で止め、画像か元ファイルをもらう
- [商談スカウターと台帳](project_sales_minutes_integration.md) — 🔴顧客DBの関連議事録は全社DB向き＝顧客から辿れるのは1/507(12/7)
- [Geminiメモの取り込み](reference_gemini_notes_not_ingested.md) — ✅12/14 23:08 新着優先＋過去分3件/時を本番で開始（過去分の残り49件・6/14〜）。段階2（それ以前）は人が決める
- [社内の面談は機微なら登録前に毎回聞く](reference_gemini_notes_not_ingested.md) — ★12/15有璽氏。社内会議のGeminiメモも取り込む(12/8の対象外を変更)
- [予定の時点で顧客に結ぶ](project_calendar_customer_link.md) — ✅12/9 16:2x本番(launchd com.vivid.calendar-link 7:30/12:30・つる/ステラ/ドーベルマン条件付き可)。初回 高2・台帳に無い3・カード0。止めるは calendar_link/STOP
- [予定の相手確認は週2回にまとめる](project_calendar_customer_link.md) — ★12/9有璽氏。週1で翌週分＋前日夕に翌日分。一括OK＋迷う/無い/同じ相手かだけ個別。毎日は出さない
- [商談の予定は詳細欄の「児童」等で外さない](project_calendar_customer_link.md) — ★12/12有璽氏。題名が商談・提案・打ち合わせ＋会社名か施設名のとき。【】無しの商談・他社からの招待も見極める(✅15:28本番・招待は必ず聞く)。保護者・利用者個人は従来どおり外す。✅12/12 13:06 詳細欄の照合を本番へ（ネット検索は段2で後日）
- [個人を外す語は許可リストで緩める](project_calendar_customer_link.md) — 🔴12/12 推定で緩めると山田君・山田母が通った(33件中17件)。緩めたら名字＋君/母/父/体験の反例を流す
- [顧客DB「次の一手」の決め方](project_sales_minutes_integration.md) — ★12/19本番済(次の一手46社・顧客×商材491社・毎朝8:40/8:50)。完了報告12/23。仕入先・toC除外。180日超は書かない／人が消した社は再記入しない
- [欲しい紹介の素材は議事録側](project_sales_minutes_integration.md) — ★ニーズ・紹介依頼312件(32%)。顧客DBのマッチング希望は3件
- [引き継ぎ書はzipの中のことも](reference_handoff_inside_claude_design_zip.md) — ★findもmdfindもzip内を見ない。日本語名はdittoで展開
- [名字だけの相手は重複を疑う](feedback_surname_only_duplicates.md) — ★12/8有璽氏。新番号の前に同じ名字の既存と担当・流入・メモで照合→候補は○×／記入者にフルネームを求める。議事録で既存と分かれば寄せてよい
- [ダコくんCSVの置き場](reference_daco_kun_csv_folder.md) — ★12/10有璽氏。共有ドライブ 02_だこ君CSV(1-G_Y3rK…)・日付の子フォルダ。ローカルに出ない＝API で読む。同意前はシートに書かない。★営業以外は all_staff に保存。業務メモを読むのはスタッフOK済み(12/10有璽氏)・実働は評価に使わない
- [会社名は法人名だけ](feedback_company_name_legal_only.md) — ★12/10有璽氏。サービス名・屋号は「通称・施設名」列へ。括弧書きしない。見え方の工夫は提案中
- [顧客か見込み客かは取引の有無](project_anken_kanri_sheet.md) — ★12/10有璽氏。案件受注・請求・契約が有れば顧客、無ければ見込み客。台帳とNotion種別を同じ値に。迷う分だけ○×
- [Notion登録は止めない](project_anken_kanri_sheet.md) — ★12/10有璽氏。登録が止まる＝仕組みが止まる。似た名前でも作って同期メモに要確認→月曜一覧。台帳の全IDがNotionにあるか0件まで突合
- [freee照合で台帳に入れない4社](project_anken_kanri_sheet.md) — ★12/10有璽氏。タチバナ・Desia(社内 高橋さん)＝自社関連／ReSow・HALE＝対象外。照合のたびに出さない
- [BとCの分け方](reference_b_or_c_customer_id.md) — ★12/7有璽氏。Bは事業の相手(個人事業・所属不明の個人も)／Cは個人向けサービスの客だけ。法人格で決めない
- [使っているサービスの会社も取引先として台帳に](project_calendar_customer_link.md) — ★12/10有璽氏。仕入先・利用サービスは外さず「取引先（仕入）」。提携に近い。銀行・役所・私用は対象外のまま
- [事業所のサブ番号を振る](project_customer_id_subnumbers.md) — ★12/7有璽氏。施設単位の付き合いのときだけB-####-NN。テレアポは資料送付で発行＋先方担当者を入れて追客。置き場03_事業所。施設名は00のAEに必ず残す
- [案件管理シート](project_anken_kanri_sheet.md) — ★12/7作成。案件・対応記録・ニーズ候補(潜在＝案件に載せない)・商材・顧客×商材(黄潜在/青提案/緑案件化)＋00_記入例。F3/G3はARRAYFORMULA
- [営業は今まで通りの所へ入れる](project_anken_kanri_sheet.md) — ★12/7有璽氏。テレアポ表等へ入力→AIが巡回して案件管理シートへ反映。入力ルールの統合は後。書く場所を増やすと止まる(08は9月で停止)
- [巡回カードは作業をそのまま言う・短く](project_anken_kanri_sheet.md) — ★12/8有璽氏「対応記録を足す」では分からない→「○日の議事録『題』を○○の商談記録に紐付けてよいか」＋題・要約・リンク。1問2〜3行。★確認担当が増えても分かる言い方が基準(有璽氏OK)
- [「補足をください」は問いにして選択肢を付ける](project_anken_kanri_sheet.md) — ★12/9有璽氏「回答に困る」。不足名でなく「誰の記録か」＋候補ID/新規/社内/分からない。社内・解決済みの行は聞かない
- [○×カードに補足を書ける](project_anken_kanri_sheet.md) — ★12/7有璽氏。違う時はSlackで正しい情報・URL等を書ける→受付「更新提案」へ1行→反映。巡回のカードに必ず付ける
- [Slackに貼るだけで営業記録へ](project_anken_kanri_sheet.md) — ★12/7有璽氏の合意。🔴12/19実測で専用の入口は未実装（巡回はカードのスレッド返信だけ読む）。代わり＝ビビDM(slack_inbox 5分毎)・議事録の仕分けカード
- [ゲームオーナー顧客は2か月ごとの定期確認](project_anken_kanri_sheet.md) — ★12/9有璽氏。止めて埋もれさせない。2〜3か月に1回 進捗確認の連絡か顔合わせ→次を判断して回す。基本2か月(設定で3か月)・希望者は個別対応
- [統合・重複の印は「統合先の社内顧客ID」列](project_anken_kanri_sheet.md) — ★12/9有璽氏。00/01/02/08/40の同名列に統合先IDを入れる＝集計・検査・照合はこの列だけを見る。備考の文言で判定しない。「履歴（」行は除外しない
- [受付の「○ 同じ人」は台帳に行を足す](project_anken_kanri_sheet.md) — 🔴12/9 同じ商談の重複行を寄せたら40・08にB-0515が3行ずつ。重複の受付行は「○同じ人」にせず保留＋メモで止める
- [テレアポの「担当者」列は先方](project_anken_kanri_sheet.md) — ★12/7有璽氏。対応案件の担当者=相手側(野谷様等)。社内担当に使わない。見本の仮の値は全部注記
- [法人番号の全件データは最新を拾う](reference_corp_number_bulk_download.md) — ★12/7 固定名で受付登録が落ちた。corp_lookup は 00_zenkoku_all_*.csv の最新を読む
- [処理区分71は閉鎖ではない](reference_corp_number_bulk_download.md) — ★12/12 71=合併で残った側。閉鎖判定は閉鎖日か21だけ（71で閉鎖にすると稼働中の番号を捨てる）
- [Notionのrelationは25件で切れる](reference_notion_relation_dual_landmine.md) — ★12/8 has_moreを見ずに読んで足してPATCHすると既存が黙って消える。超えたら書かずに保留
- [他言語文字の混入](reference_unicode_escape_kanji_swap.md) — カタカナ語の1字目が化ける。台帳へ書く直前に非ASCIIを数える
- [鍵の扱い](reference_plaintext_credentials_handling.md) — 人が入れる／AIは読めない。★Drive直下のclient_secretは有璽氏判断で現状維持(10/14)
- [器のコピーはフォームも増やす](reference_sheet_backup_breeds_form_copies.md) — ★フォーム付きの器は複製しない。退避はsnapshot()
- [Downloadsは片付け箱だけ自動](project_downloads_archive_system.md) — ★10/28 デスクトップの片付け箱の中だけ毎朝移す。直下は触らない
- [移動表の承認は見せた版まで](reference_drive_placement_rules.md) — ★12/17 12-200完了・番号は重複させない。部門議事録フォルダはGASの保存先＝移す時は設定シートのIDも直す
- [15-300は移動表v0.2で承認待ち](reference_drive_placement_rules.md) — ★12/19 猫の手v1.1：00=受付・01=運営指導の書類・02〜は整理側。実行は有璽氏承認＋猫の手の確認3点の後。HUG改名はスクリプト2本も
- [ドライブを改名する前にスクリプトをgrep](reference_drive_placement_rules.md) — ★12/17 第一階層の番号づけでHUGの2本が旧名を引いていた→直済。第二階層は要検討で未着手
- [部門の議事録フォルダはマイドライブのまま](reference_drive_placement_rules.md) — ★12/18有璽氏。全社ルールの例外（個人と社内が混在）。GASの保存先＝設定シートで実測済み
- [ドライブの置き場](reference_drive_placement_rules.md) — ★2段。一旦マイドライブの部門軸→共有と決めたものだけ共有ドライブ
- [補助金はどの部門か](reference_drive_placement_rules.md) — ★中身を直す人で4区分。迷ったら顧客が申請者の側
- [名前と日付の付け方](reference_drive_placement_rules.md) — ★日付は実際の作成日（整理日でない）／★中身を見てから名前を付ける(10/14)
- [議事録は移しても元にショートカット](reference_drive_placement_rules.md) — ★12/9有璽氏。AIが議事録として拾えるよう元の議事録フォルダにDriveショートカットを残す。作るのはDrive API（コネクタ不可）
- [共有ドライブへフォルダはmvで移せない](reference_drive_placement_rules.md) — ★12/8 Drive for desktopはmv成功後に元へ戻す(UNIMPLEMENTED)。ファイルは可＝同名フォルダを作り1件ずつ移す。★Drive APIでも同じく不可(12/9 403)。.gdocはfind -type fに出ない
- [制度資料はFUKU-CHIの98_参考資料/制度資料/<制度名>](reference_drive_placement_rules.md) — ★12/15有璽氏。就労B型を移済。同じ共有ドライブ内ならフォルダごとmvで通る(実測)
- [自己分析の診断は_機微に時系列で足す](reference_self_analysis_diagnosis_archive.md) — ★12/9有璽氏。脳傾向性診断は定期受診→新しい結果・派生は上書きせず日付付きで同フォルダへ。掛け合わせて分析
- [経営企画室は中身で分ける・個人は2つに分ける](reference_drive_placement_rules.md) — ★12/12有璽氏。自分だけ＝マイドライブ00_個人が正本＋会社側はショートカット（題名は可・中身は不可）
- [空フォルダは1つの箱へまとめる](reference_drive_placement_rules.md) — ★12/12有璽氏。AIは消さない。中身0件を確かめて箱へ→有璽氏が箱ごと削除
- [ドライブ格納ルールは全AI共通](reference_drive_placement_rules.md) — ★12/15有璽氏。正本はNotion全社ルール。miniは~/.claude/CLAUDE.mdに節を追加済・MacBookは未
- [7月の命名規約・組織マスターは正解でない](feedback_july_naming_rules_not_authoritative.md) — ★12/15有璽氏。名前は毎回検証・部門コードは目安で最新化が要る
- [2つの版の正は日付と中身で](reference_drive_placement_rules.md) — ★「共有で作業中」は新しさの根拠でない。更新日時で比べる
- [機微の線は不利益の有無](feedback_confidential_two_layer_rule.md) — ★個人情報かでなく、外へ出て誰が困るかで決める
- [検知≠隔離](feedback_confidential_two_layer_rule.md) — ★機微は置き場を実物で数える。10/15 理由文に出すだけで3件素通りしていた
- [★外出先ではminiに届かない](project_macmini_remote_workhorse.md) — 10/10 .localもIPも同じLAN内だけ。まず自分の網を見る
- [crontabが書けない時はlaunchdとdaily_jobs](reference_cron_write_blocked_in_session.md) — ★12/8 営業巡回は launchd com.vivid.anken-patrol(10分)・書き戻し/週次は daily_jobs。止めるのは書けると確かめてから
- [Mac mini作業機](project_macmini_remote_workhorse.md) — ssh mini＝Tailscale経由(10/11〜外でも届く)。家LAN用は mini-lan
- [Obsidian⇄Notionが止まったらminiを疑う](project_macmini_remote_workhorse.md) — ★同期はminiで動く。再起動後のロックで全部止まる
- [稼働盤は一旦停止中](project_ops_dashboard.md) — ★10/27有璽氏。mini cronの該当行を停止中。再開は外すだけ・戻さない
- [miniの実行環境](reference_mac_mini_execution_env.md) — ★claude -pは対話用フックを子に引き継ぐ＝判定が黙って死ぬ。10/15 両機で隔離済み
- [外を読むclaude -pは--safe-mode](reference_mac_mini_execution_env.md) — ★12/12実測 claude -p は社内の記憶を丸ごと読む。外のページを読ませるときは --safe-mode
- [時刻はゼロ埋め](reference_hand_built_timestamp_zero_pad.md) — 4:28:50 を fromisoformat は読めない。10/20 読む側を直した・書き手は未特定
- [シェルは全角の直前で落ちる](reference_shell_fullwidth_paren_breaks_var.md) — 変数は${VAR}。★埋め込みPythonは取り出してpy_compile
- [Obsidian Core_Brainが動的正本](project_obsidian_core_brain.md) — 00_Systemを毎ターン@import／10_Skills_RepositoryはSync対象外
- [ツールの使い分け](project_tool_roles_and_adoption.md) — Obsidian=机・Notion=本棚。★有璽氏が普段見るのはObsidian（10/8）
- [Current_Focus⇄Notion同期](project_notion_focus_sync.md) — ★12/15有璽氏 タスクはNotionが正・Obsidianは写し(9/25の分担を置換)。★12/15 人の一時停止のまま(12/1〜)・案1/2未実装。再開すると取り込み503件で03が560行に。12/9の承認は顧客DB同期の話で別物。★取り込みA案(12/15)・有璽氏の入口はNotion(Claude経由)。🔴12/3に名前の型で作り直し→02/03の180行が古いページを指す。✅12/15 179行書換・[x]62行を閉じた。03は期日ありを全部(ア)。▶03選別シートの答え待ち→ピタゴラスへ直し依頼
- [[x]が消えない＝目印の重複](project_notion_focus_sync.md) — ★同期が同名の新行へ既存の目印を付けていた。10/27修正・両行凍結
- [仮称を識別子に入れない](reference_provisional_name_isolate_identifiers.md) — 識別子は役割で付ける。置換は数えてから
- [CanvaコネクタはTeamsで繋がっている](reference_canva_connector_team_plan.md) — ✅12/10 有璽氏が繋ぎ直し済み（ブランドキット1件見える）。0件に戻ったら Canvaでチームを切替→claude.aiで繋ぎ直す。★投稿画像はブランドのデザインシステムで（ふくち。DS／119番CI・VI・正はDrive）＋写真に近い画像を敷く（OW HPのブログのアイキャッチが見本）
- [インスタのハイライトカバー](reference_instagram_highlight_cover.md) — ★縁の丸を画像の幅いっぱいに。縁は消さない
- [インスタは毎回確認](feedback_ask_instagram_each_time.md) — 法人問わずレポートごとに「作るか／投稿までか」を聞く
- [HUGの本日の様子](reference_hug_record_output.md) — ★受け取り→専用スクリプト。正本は00_System/19
- [Workspaceのagentic](reference_workspace_agentic_oauth.md) — 11/11期限の通知は影響なし。既存クライアントに印を付けない(10/13決定)
- [Vercelの向け先はverifyで取る](reference_vivid_dns_sakura.md) — ★npx vercel domains verify の records が正。config APIは入る前だと汎用値しか出ない(11/17)
- [さくらはログインで鯖が替わる](feedback_sakura_cp_switches_server.md) — 書く前に初期ドメインで確認（10/13 団体側へ誤追加）
- [芽育ラボの応募](project_orangeworks_portfolio_site.md) — ★11/25 承認60件が未送信(送りが人の一言待ち)。有璽氏:数を増やす・全自動可
- [こどもSの顔隠しはにこにこスタンプ](project_minamikawachi_kodomo_station_site.md) — ★12/1有璽氏 ぼかし廃止→face_stamps.py smile・手で読んだ顔枠×0.83（restamp_all.py）
- [こどもSの期限切れ告知は【受付終了】へ](project_minamikawachi_kodomo_station_site.md) — ★12/1有璽氏 消さず終了のお知らせに書き換え・New外す（v67）
- [こどもSの本番フォルダと反映](project_minamikawachi_kodomo_station_site.md) — ★12/17 本番=demo-v68(手差替・build再実行で消える)/?tは410
- [HPの予約公開はfromで](project_minamikawachi_kodomo_station_site.md) — ★こどもS 記事に公開時刻fromを持たせ時刻前は非表示（miniのVercel鍵切れ12/1）。番号news-Nは外部リンク済みなら動かさない
- [こどもSのプレスリリースは一覧に集約](project_minamikawachi_kodomo_station_site.md) — ★12/1 Artifact KffnPZXu＝PR TIMES全件を配信日順・下書き内包。新しい下書きはここへ足す
- [ふくち。ニュースは見た目まで見せてから](reference_group_blogs_and_cms.md) — ★12/3有璽氏。日付は出来事に合わせ有璽氏が決める。画像の中の日付も直す
- [ニュースは簡素にしない](reference_group_blogs_and_cms.md) — ★12/3有璽氏。報告は当日の写真・告知はPR素材・サイト公開は複数ページの画面を本文に
- [サムネイルと本文1枚目を同じ画像にしない](reference_group_blogs_and_cms.md) — ★12/3有璽氏。記事は中央800px(760は狭い)
- [ふくち。記事の紺は濃いめ](reference_group_blogs_and_cms.md) — ★12/3有璽氏。#0F2940 より濃くしたい。#0B2035・太さ700で公開済み
- [ふくち。ヘッダーの改修](reference_group_blogs_and_cms.md) — ✅12/3公開・有璽氏OK。見出しの印も12/3公開済み・反応しない所は保留(催促しない)／年末年始は✅12/4公開済み。1240px以下は三本線・GROUP表記は全幅で残す
- [OW本体WPは横2560超で画像がつぶれる](project_orangeworks_portfolio_site.md) — ★長辺2560以下で上げ、公開後に縦横比を実測(12/3)
- [週の枠の％は自動処理から読める](project_ai_usage_tracking.md) — 週70%で大量処理停止。★12/18 2時まで一時85%（自動で戻る）
- [重い制作は消費の目安を先に](feedback_heavy_work_eats_usage_limit.md) — ★12/11有璽氏 金額でなく週の枠の％・モデル使い分け前提で出す。12/14 Robloxは1か所＋動画1本だけ再開→終わったら止めて消費を見る
- [停止線はその時の残りで動く](feedback_heavy_work_eats_usage_limit.md) — ★12/17有璽氏 Robloxは今回90%まで可（恒久でない）
- [改善点はログに残して次へ](feedback_keep_improvement_backlog.md) — ★12/17有璽氏 作った物ごとに記録・余力で直す。南禅寺は直し1回で次へ
- [Robloxの作成物は番号フォルダへ](project_roblox_artifact_storage.md) — ★12/17有璽氏 恒久。画像・動画・MDを京都NN/共通NNに格納。旧動画は移動済み・全社統一は全体司令塔へ依頼中(12/17)
- [LITALICO出力の仕分け(MIKKE)](reference_litalico_export_sorting.md) — ★12/18 追加書類118件の移動表は承認待ち。別紙7件は配置済み重複。Macは pypdf で読む
- [LITALICO出力の仕分け：有璽氏回答反映](reference_litalico_export_sorting.md) — ★12/18 運営指導で猫の手からサッと出す前提。個人情報の一覧9件は猫の手で持つか未決＝保留
- [ファイル管理の方針を早く決め切る](reference_litalico_export_sorting.md) — ★12/18 有璽氏：既存の型＋年度で並べ猫の手にも取り込む。多機能型・協力施設増を見据える。正本へは司令塔が書く
- [Roblox京都は60/70/80/90の段階式](feedback_roblox_staged_quality.md) — ★12/19有璽氏承認。全場所70→80→新名所を70→余力で90。％＝全項目合格の最高段階(正本2章)
