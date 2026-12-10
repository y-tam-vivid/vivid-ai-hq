---
name: feedback_company_name_legal_only
description: 台帳00の会社名は法人名だけ。サービス名・屋号・施設名は「通称・施設名」列へ。括弧書きで足さない（12/10 有璽氏）
metadata:
  type: feedback
---
会社名（00_企業マスタ「会社名」）は法人名だけを入れる。サービス名・屋号・施設名は同じ行の「通称・施設名」列（AE）に入れる。「法人名（サービス名）」の括弧書きはしない。

**Why:** 12/10 9:00 有璽氏「括弧書きは不要。インカムライフはサービス名。そういうパターンは結構ある」。一方で「法人名だけだと何のことか分からなくなるので、台帳側で分かりやすくなったらいい」。

**How to apply:** 例 B-0515＝会社名「ディーシーエム合同会社」・通称「インカムライフ」。見え方の工夫（Notion顧客DBに通称プロパティ＋同期、台帳で会社名の隣に通称が見える形）は提案段階＝実装前に有璽氏へ。既存列の名前・値は変えない。Notion顧客DBには通称のプロパティが無い（12/10確認）、notion_customer_upsert.py も通称を送っていない。関連 [[project_anken_kanri_sheet]]

**12/10 ピタゴラス設計案（読むだけ・未実装）**：推奨＝Notion顧客DBに rich_text「通称」を足し upsert に台帳AE→通称を1本（C・props_for・RESTORE_PROPS の3か所、Nameは法人名のまま）＋台帳00の末尾AGに表示用数式「表示名」=会社名（通称）。次点＝台帳は別タブQUERY。Nameを「通称｜法人名」にする案は by_name照合・NAME_CHANGE_GUARD・idfillの名前照合を壊すので不採用。実測：通称入り21行／会社名に括弧・「／」混在10行（直すかは有璽氏）。Notion API検索はタイトルのみ＝通称はDB内フィルタで引く。▶有璽氏の判断待ち
- 12/10 09:03 問1（Notion通称欄＋台帳AG表示名）はProject側で可→ピタゴラスが手直し版作成中（本番・スキーマ・台帳は未変更）。▶ステラ→入れ替え→通称で検索できるか1件で確認。問2（括弧書き8社の書き換え）は有璽氏カード待ち＝触らない
- 12/10 ピタゴラス wip完了：upsert_wip（C・props_for・RESTORE_PROPS＋db_has_prop安全弁）dry-run 更新0/新規2(B-0499,B-0515)/書込0。AGはARRAYFORMULA推奨（G列の行式は512行中491＝既に抜け）。列位置依存で壊れる0本（GAS engagementImportRun3 は未読）。運用ルールに機械列一覧なし＝追記不要。▶ステラ検査中
- 12/10 ステラ（通称）条件つき：①Notion「通称」欄を足したあとdry-run再取得（更新約21・上書き0）②GAS engagementImportRun3 の行追加方式を実物確認するまでAGを足さない（appendRow+ARRAYFORMULAだと末尾に飛ぶ恐れ）③手順書に並べ替えはA〜AFだけ・判定表は「本機0本・GAS未確認」に。Notion通称は台帳のミラー＝手で直さない周知。▶②③ピタゴラス、①は欄追加の承認待ち
- 12/10 GASは読めず（clasp invalid_rapt＝人のclasp login要・付属スクリプトIDも不明）。→GASに依存しない行ごとの式（案A）＋日次で空のAGだけ補う掃き、に切り替える方針（ARRAYFORMULAは""を返す行もgetLastRowに数えられappendRowが最下行へ飛ぶ恐れ）。手順書・判定表は直し済み。▶Notion通称欄の追加は有璽氏に確認中
