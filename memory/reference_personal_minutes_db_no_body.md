---
name: reference_personal_minutes_db_no_body
description: 個人議事録DBの行には本文が無く列の要約だけ。中身を読む作業は「元ファイルリンク」の文書から読む
metadata:
  type: reference
---

**個人議事録DB（Notion）の各行には本文が入っていない。** 列に160〜380字の要約だけがある。

- 実測（2026-12-15 0時台・抜き取り30件）：本文は全件0字。要約から困りごとを抽出するとほぼ0件になった。
- 元の文書は「元ファイルリンク」（Drive）にある。商談・面談・定例・社内の878件すべてにリンクがある。
- 読む作業（抽出・突合・検索）は、要約ではなく元ファイルを開く。要約しか読まずに「無い」と結論しない（[[feedback_one_route_is_not_verification]]）。

**Why:** 要約だけで抽出すると、件数0を「該当なし」と誤読する。0件の結果をそのまま報告すると、仕組みが動いていないと誤判断する。
**How to apply:** 個人議事録DBを読むときは、行の本文の有無を先に数える。本文0字なら元ファイルリンクを辿る。関連 [[project_komarigoto_daily]] [[project_giji_automation_gas]]
