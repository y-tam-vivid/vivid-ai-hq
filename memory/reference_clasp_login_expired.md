---
name: reference_clasp_login_expired
description: clasp の資格が invalid_rapt で切れる。12/16 に専用の鍵（3スコープ）へ替えた。GAS を clasp で触る前に確かめる。直し方と、無いときの逃げ道
metadata:
  type: reference
---

# clasp の資格（11/4 に切れ → 12/16 に専用の鍵へ）

- 症状：`clasp` が `invalid_rapt` で失敗する。MacBook・Mac mini の両方で確認（11/4）。12/16 も mini で同じ（前回 login 12/14 夜 → 12/16 朝に切れた）。
- ★GAS を clasp で作る・push する前に、まず `clasp` の実行結果で資格の生死を確かめる（推測で進めない）。
- 直す：有璽氏の手で `! clasp login`（対話が要る）。AI は代わりにログインできない。
- **★12/16 の恒久対策（有璽氏の手・mini）**：既定の clasp 鍵は Cloud 系スコープ（cloud-platform・service.management・logging.read）を含み、Workspace の Google Cloud 再認証に引っかかる（推定・公式の一覧なし）。自社 Cloud に**内部のデスクトップ OAuth クライアント**を作り、`~/.vivid-relay/secrets/clasp_client.json`（600）へ置いた。`clasp login --use-project-scopes` で **script.projects / script.deployments / userinfo.email の3つだけ**になる（有璽氏の login で3スコープのみ表示・12/16 17:14 の pull 一致を実測）。
- ✅12/17 08:45 に `clasp pull` が通った（12/16 17:14 の専用鍵の login から約15時間後・切れず）。ただし1回だけの確認（切れにくさの結論ではない）。経緯の正は [[project_giji_automation_gas]]。戻し：`~/.clasprc.json.bak_20261216`。
- 旧い版の戻し・CLAUDE.md の規範は触らない。Workspace 全体の設定は変えていない。
- 無いとき：ブラウザの GAS エディタで作る。開くときは `authuser=y_tam@…` を URL に付けて、個人アカウントを選ぶ。
- 初回の実行許可の前は、Web アプリの `/exec` が 403「アクセスが拒否されました」を返す（リール動画LPで実測・11/4）。許可の後に確かめる。

関連 → [[project_orangeworks_portfolio_site]]（リール動画LP・clasp で作った GAS） ／ [[reference_slack_tokens_and_socket_mode]]（同じ罠を別の面で踏んだ記録）
