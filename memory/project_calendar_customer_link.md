---
name: project_calendar_customer_link
description: カレンダーの予定の時点で相手を社内顧客IDに紐付け、議事録が入った瞬間に結ぶ仕組み（12/9 有璽氏の提案）
metadata:
  type: project
---

2026-12-09 09:12 有璽氏の提案（原文要旨）：カレンダーに商談・面談を入れた時点で相手を拾い「この人はどの人ですか」と紐付けておけば、議事録とすぐ結べ、面談後の推測もでき、顧客との紐付けが事前に終わる。全部は無理でも、できる限り試して使っていきたい。

- 窓口の整理：読む先＝有璽氏のGoogleカレンダー（前日〜7日先・朝＋昼）。題名【商談】【面談】【打ち合わせ】＋社外参加者メール・説明欄。【保護者面談】【現場業務】【社内定例】【私用】【定例】・STAND UP/オレンジワークスの利用者関係は対象外（機微）。照合＝台帳00/02/03・メールドメイン・顧客DB。迷いは前日までに○×カード（候補3・新規・社内）。台帳に無い相手は受付へAI巡回で。議事録が入ったら日時の重なり＋題名で予定を引き、予定のIDを議事録へ（既存書き戻しと同じ2列・安全策）。
- ▶まず dry-run：過去30日の予定と議事録で「予定から相手が分かった件数／議事録と結べた件数／今は未紐付けで新たに結べる件数」→報告→検査役→本番。
- Slackカードの答えは回答ログ（[[project_slack_answer_log]]）経由で拾う。

関連 [[project_anken_kanri_sheet]] [[project_sales_minutes_integration]]
- ✅12/9 09:18 dry-run（読むだけ・calendar_customer_link.py／dryrun_20261209-0918.md・csv）：過去30日452予定→対象36（高13・迷う10・台帳に無い9・自社4）。議事録と結べた予定19。ID空の議事録31件のうち高で新たに結べる8件（うち6件は「機微の疑い」付き＝03の未決と同じ）。既存IDとの検算 一致4・不一致0。参加者メールはほぼ空＝根拠は題名。
- ★miniの鍵にカレンダー権限なし。本番はA：mini の claude -p からコネクタで読めるか実測／B：calendar.readonly を足して再同意（人の手1回）。▶Aを先に実測。
- 設計案：案件管理シートに「予定⇄顧客」タブ（予定IDキー）・launchd 7:30/12:30・高は自動確定・迷うはカード・台帳に無いは受付・議事録は日時±1日＋題名で引いて minutes_customer_id_link と同じ2列。検査役はまだ。
- ⛔12/9 案A不可（miniのclaude -pにコネクタが載らない）→ 本番は案B＝calendar.readonly を既存OAuthクライアントに足して再同意（有璽氏の手1回・トークン google_token_cal.json 想定）。▶有璽氏の可否待ち。
- ★12/9 09:40 有璽氏（判断カード「進める」）：mini の Google 許可に calendar.readonly（閲覧のみ・作成/変更/削除なし）を足す準備を進める。▶ピタゴラスが許可画面を用意→押す場所を有璽氏へ→読めるか確認→検査役→本番7:30/12:30。
- ✅12/9 09:5x 許可の受け口を用意（oauth_cal.py・calendar.readonly のみ・保存先 google_token_cal.json・受け口 mini localhost:8765 は約12:55で自動終了・URL控え oauth_cal_url.txt）。★デスクトップ型クライアント＝戻り先 localhost 固定でスマホからは押せない（端末コード方式は calendar 不可）。押せるのは mini の前か MacBook（ssh -L 8765:localhost:8765 mini）。★Calendar API がGCP 472246617753で有効か未確認（403なら Cloud Console で有効化＝有璽氏）。▶有璽氏がmini/MacBookの前に居る時刻待ち。
- ✅12/9 15:54 有璽氏がminiで許可を押した→ google_token_cal.json 保存（calendar.readonly のみ・refresh有）。★受け口は python3 -u で起動（-u無しだとnohupでURLがログに出ない）。⛔読み取りは403 accessNotConfigured＝GCP 472246617753 で Calendar API が無効。▶有璽氏が Cloud Console で「有効にする」を1回押す（miniのブラウザに開いた）→数分後に再実測。
- ✅12/9 15:58 有璽氏が Calendar API を有効化→ google_token_cal.json で primary の予定が読めることを実測（直近5件取得）。▶本番化：毎朝7:30・昼12:30／前日〜7日先／機微・社内は除外／迷うものは○×／台帳に無い相手は受付へ／機微の疑い6件は個人タスクの判断待ちで書かない。つる・ステラ・ドーベルマンを通してから載せる。
