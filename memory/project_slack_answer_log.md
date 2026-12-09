---
name: project_slack_answer_log
description: Slackのカード・スレッドで有璽氏が答えた内容をNotion「🔔 Slack回答ログ（営業管理）」DBへ1件1行で残す（claude.ai側が二度聞きしないため）
metadata:
  type: project
---

2026-12-08 夜 有璽氏「このままだとSlackで答える意味がない」＝claude.ai側（司令塔）はSlackの答えを読めず、同じことを二度聞いていた。

- 置き場：Notion「🔔 Slack回答ログ（営業管理）」data source collection://4307b156-8b57-8148-8ec2-000ba9d00cb2（司令塔が作成）。列：件名/受付番号/回答日時/回答者/種類/回答/社内顧客ID/話題/公開範囲/Slackリンク/反映先/反映済み
- 作り：mini `~/.vivid-relay/slack_answer_log.py`（ピタゴラス）＝ask_hub台帳・巡回・meeting_sort・Bot DM(D0AT4NQ6X7D)のスレッド返信を後から拾って追記。★ask_hub.py/slack_socket.py は別担当の持ち物なので書き換えず、ボタンの答えはこのスクリプトがカードのスレッドへ「○○を選びました」と書き戻す
- 聞く前に `answered(ask_id)` / `--lookup` で答え済みか確かめる（二度聞き防止）
- **Why:** Slackで答えても他の面に届かなければ、答えた意味が無くなる
- **How to apply:** 有璽氏に新しく聞く前に、このDBで同じ受付番号・同じ件名を検索する

関連 [[project_ask_hub_push_decisions]] [[project_anken_kanri_sheet]]

## 現在地（12/8 22:3x）
- 福本さんの2件（#s58e160・#sab3281）の答え4行をDBへ記録・読み直し済み。s番号＝vivi_desk.py が Bot DM の ts を sha1 して振る受付番号（ask_hub台帳には無い）。
- 「公開」の選択・統合先ID列の承認は★どこにも無い（つるの問いで止まっている）。推測で埋めていない。
- ドーベルマン条件付き可（失敗が黙る・3日窓で古いカードのスレッド返信を取りこぼす・writebackの重複）→直し中。ステラ検査中。launchd 未load・全体apply未。
- ★地雷（12/8 実測）：Slack conversations.history の oldest に str(float) を渡すと小数7桁になることがあり、Slack は ok:true のまま0件を返す（約3割）。'%.6f' で渡す。14日分0件は異常として心拍を失敗に。
- ステラ・ドーベルマンの条件を反映済み（12/8 22:5x）。書き戻しは「スレッドごとにまとめ1行・答えごとに記録」。sab3281で2連続テスト＝再投稿なし。
- ★12/8 22:30 有璽氏：福本さんの件（#s58e160/#sab3281）の「公開」は入力ミスで意味は無い。探さない・回答ログの公開範囲は空のまま。つるの15:55の問い（統合先ID列）は別件で未回答のまま。
- ✅12/8 22:36 本番稼働：launchd com.vivid.slack-answer-log（10分毎）・レジスタ「Slack回答ログ」有効ON。DBは23行（12/1〜の19件＋福本さん4件）。止め方 touch ~/.vivid-relay/slack_answer_log/STOP＋レジスタ有効OFF。★「共有=する」を公開範囲「公開」に写していた9行（機微あり5）→✅空へ戻した（控え out/publicscope_before_20261208-223652.json）。公開範囲はカードの scope 選択があるときだけ入れる。

## 12/9 09:27 未回答カードをDBへ登録・Project側回答でSlackを閉じる（ピタゴラス・本番載せ替え済み）
- slack_answer_log.py（10分毎の既存launchd）に追加：open カードを問いごとに状態=未回答で1行登録→Slackで答えれば同じ行が回答済み／Project側で行が 回答済み・AIで決定・取り下げ になれば ask_hub.close_without_answer でカードを閉じる（全問そろうまで閉じない）。除外リスト slack_answer_log/project_answered.json。端末の承認は登録しない。★Project側回答は台帳・議事録へ自動反映しない（反映待ち＝DBの反映済み未チェック・反映は書き手）。戻し方 _backups/slack_answer_log.py.bak_20261209_0930＋未回答行を取り下げに。
