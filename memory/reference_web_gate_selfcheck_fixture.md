---
name: reference_web_gate_selfcheck_fixture
description: web_tracking_gate.log の「止めた selfcheck_fixture ✗1/1枚」は毎朝の生死点検。止まるのが正常で、異常の件数に数えない
metadata:
  type: reference
---

`bin/web_tracking/selfcheck_fixture/index.html` は計測タグを入れていない1枚のページ。
本文に「毎朝の生死点検用。計測タグが無いので検問が止めるのが正常」と書いてある。

`~/.vivid-relay/web_tracking_gate.log` には、2026-09-30 以降ほぼ毎朝 08:20 と 08:40 に
「止めた …/selfcheck_fixture ✗1/1枚 未検査0枚」が出る（同ファイルで 123 行・grep -c の実測）。
12-02 の前日実績でも「ログに出た失敗」の先頭に拾われた。

**Why:** 検問が生きているかを毎朝、わざと止まるページで確かめている。ログだけ読むと、
毎日失敗しているように見える。「止めた」の件数を異常の数として数えると、実際の止まりが埋もれる。

**How to apply:**
- 「止めた」を数えるときは `selfcheck_fixture` の行を除いて数える。
- この fixture に計測タグを入れる・消す・通す設定にすると、検問の生死点検そのものが効かなくなる。触らない。
- 同じ日に `selfcheck_fixture` 以外の「止めた」が出たら、それは実際の止まり。ここを基準に見る。

関連：[[reference_verify_outcome_not_mechanism]]（検問の結果で生きているかを見る）・
[[feedback_seo_standard_kit]]（計測の検問の仕組み）
