---
name: reference_gemini_notes_not_ingested
description: 8月以降のGoogle MeetのGeminiメモは「Google Meet」フォルダ（予定ごとの子フォルダ）へ入り、議事録GASのソース（Meet Recordings）に入らない＝取りこぼし
metadata:
  type: reference
---

2026-12-08 mini で実測（Drive を読んだだけ・設定は未変更）。

- 議事録GASのソースは設定シート「議事録整理_設定管理」(1alPu_…)の「ソースフォルダ」タブ。Meet Recordings(1JPFZnDa…) に最後に入ったのは 2026-08-07。
- それ以降の有璽氏のGeminiメモはマイドライブ「Google Meet」フォルダ 1Ipaqbzq9A1OnAp5fveMzCb6gLSTcmPnL の子フォルダ（予定ごと）に入る。
- 8/8〜12/8 の Gemini メモ 264件（y_tam 160／a_suzuki 47／a_matsumoto 40／s_takahashi 16）。y_tam 分はGASの改名の跡なし。2経路目：議事録DBに 11/29諸橋・12/1MIKKE・12/2川畑・松本さんの商談が無い。
- 社員分は本人のDrive（こちらから親フォルダが見えない）＝受付_各人フォルダへ寄せる運用が要る。
- ★紐付け率はこの取りこぼし分だけ高く見える（分母に入っていない）。
- 寄せ方（案A:Google Meetフォルダを子まで見る／B:社員は受付フォルダへ／C:社内定例の扱い）は有璽氏の判断待ち。

関連 [[project_giji_automation_gas]] [[project_sales_minutes_integration]]

## 12/8 20:40 追記（有璽氏の問いへの実測）
- 他の人が主催した会議のGeminiメモは、招待された人へ自動で共有される。★有璽氏が招待された会議なら、松本・鈴木・高橋さんの分も有璽氏のアカウントから読める（Drive検索で264件全部が出た・松本1件の本文を実際に取得）。
- 社外の商談に絞ると（名前に社内/定例/STAND UP/全体/進捗/秘書を含むものを除く）：有璽氏57／松本34／鈴木8／高橋0。
- ★フォルダの共有を3人に頼む必要は無い。GASは「有璽氏から見えるGeminiメモ」を検索して拾えばよい。見えないのは有璽氏を招待していない商談だけ（件数は不明）。
- 有璽氏の決定（12/8 カード）：本人の分を索引だけで取り込み・以後自動・社内定例は対象外。他の人の分の扱いは上の結果を返した後の判断。
