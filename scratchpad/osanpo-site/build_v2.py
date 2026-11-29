#!/usr/bin/env python3
"""おさんぽ日和 リニューアル案【第2版】の生成スクリプト（11/29 先方情報：育児の悩みが入口・価値観の提唱・ホーム6ブロック・教室申込を強調）。
第1版は build.py（site/・artifact.html）にそのまま残す。
共通の値（メール・URL）はここだけで直す → python3 build.py
出力: site/（独自ドメイン案の4ページ）と artifact.html（確認用1ファイル・フォント切替つき）"""
from pathlib import Path
import re, base64

ROOT = Path(__file__).parent
OUT = ROOT / "site_v2"

# ---- 先方確認で変わる値（ここだけ直す） ----
EMAIL = "pan.kyositu.w@gmail.com"   # ★仮：bellcom0401@gmail.com と統一先を先方が選ぶ
INSTAGRAM = "https://www.instagram.com/seikotom0ii/"  # 現サイトのSNS欄のリンクから取得
TABECAEKKO = "https://osuzudayon.github.io/tabecaekko/"
FORM_CLASS = "https://ws.formzu.net/fgen/S50406412/"
LINE_CLASS = "https://line.me/R/ti/p/%40wog2810z"
FORM_REQUEST = "https://forms.gle/8hdya3G4idcYeo59A"
NOTE_MAGAZINE = "https://note.com/osanpo_biyori/m/m945a00d95881"
KINDLE = "https://www.amazon.co.jp/dp/B073YRRV45"
RECIPE_BOOK = "https://osanpobiyori.stores.jp/items/5e8d37d6e20b0470ec87504d"
FONTS = ("https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;700"
         "&family=Kosugi+Maru&family=Yusei+Magic&family=Zen+Kaku+Gothic+New:wght@400;700&family=Zen+Maru+Gothic:wght@500;700&display=swap")

EXT = 'target="_blank" rel="noopener"'

def head(title, desc):
    return f"""<!doctype html>
<html lang="ja" data-font="A">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:locale" content="ja_JP">
<meta property="og:image" content="img/hero.jpg">
<meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS}" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head>
<body>
""" + HEADER

ICON_IG = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="17.3" cy="6.7" r="1.2" fill="currentColor"/></svg>'
ICON_NOTE = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="M5 20V6.5C5 5.1 6.1 4 7.5 4H15c2.2 0 4 1.8 4 4v12h-3.2V8.6c0-.9-.7-1.5-1.5-1.5H8.2V20z" fill="currentColor"/></svg>'

HEADER = f"""<header class="hd"><div class="wrap">
  <a class="logo" href="index.html"><img src="img/logo.jpg" alt="">おさんぽ日和</a>
  <nav class="nav" aria-label="メニュー">
    <a href="index.html#activities">活動</a>
    <a href="request.html">法人・園・学校の方へ</a>
    <a href="about.html">おさんぽ日和について</a>
    <a class="ico" href="{INSTAGRAM}" {EXT} aria-label="Instagram">{ICON_IG}</a>
    <a class="ico" href="{NOTE_MAGAZINE}" {EXT} aria-label="note 学校給食に使えるレシピ集">{ICON_NOTE}</a>
    <a class="cta" href="index.html#apply">申し込む</a>
  </nav>
</div></header>
"""

FOOT = f"""<footer class="ft"><div class="wrap">
  <div class="cols">
    <div>
      <h4>おさんぽ日和（おさんぽびより）</h4>
      <p style="margin:0">食べるって、こんなに素晴らしい。<br>子どもが主役の、レシピのないお料理教室。大阪府松原市。</p>
      <p class="sns"><a href="{INSTAGRAM}" {EXT} aria-label="Instagram">{ICON_IG}</a><a href="{NOTE_MAGAZINE}" {EXT} aria-label="note">{ICON_NOTE}</a></p>
    </div>
    <div>
      <h4>活動</h4>
      <ul>
        <li><a href="index.html#apply">子どもお料理教室</a></li>
        <li><a href="{TABECAEKKO}" {EXT}>たべかえっこ</a></li>
        <li><a href="request.html">法人・園・学校の方へ</a></li>
      </ul>
    </div>
    <div>
      <h4>おさんぽ日和について</h4>
      <ul>
        <li><a href="about.html">代表プロフィール</a></li>
        <li><a href="about.html#philosophy">経営理念</a></li>
        <li><a href="works.html">実績・メディア掲載</a></li>
        <li><a href="tokushoho.html">特定商取引法に基づく表記</a></li>
      </ul>
    </div>
  </div>
  <p class="copy">© おさんぽ日和</p>
</div></footer>
"""
END = '<a class="sp-cta" href="index.html#apply">教室に申し込む</a>\n</body>\n</html>\n'

V2_CSS = """
/* ===== 第2版で足したもの ===== */
.nav a.ico{display:inline-flex;align-items:center;justify-content:center;min-width:44px;min-height:44px;padding:8px}
@media (max-width:760px){.nav a.ico{display:inline-flex}}
.ft .sns{display:flex;gap:0;margin:10px 0 0}.ft .sns a{display:inline-flex;align-items:center;height:44px;padding:0 12px}.ft .sns a:first-child{padding-left:0}
.voice-note .todo{font-size:12.5px}
.page-hero img{object-position:center 22%}
.req-aside{display:none}
@media (min-width:1024px){
 .req-layout{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:56px;max-width:var(--max)}
 .req-layout .prose{max-width:none}
 .req-aside{display:block;position:sticky;top:96px;align-self:start;border:1.5px solid var(--pink);border-radius:10px;padding:24px;background:#fff}
 .ra-title{font-family:var(--f-head);font-weight:var(--head-w);font-size:19px;margin:0 0 12px}
 .req-aside dl{margin:0 0 18px;font-size:13.5px}
 .req-aside dt{color:var(--pink-d);font-weight:700;margin-top:10px}
 .req-aside dd{margin:2px 0 0}
 .req-aside .btn{width:100%}
 .ra-mail{font-size:12.5px;color:var(--sub);margin:12px 0 0;overflow-wrap:anywhere}
}
.hero-copy h1{font-size:clamp(28px,5.4vw,46px);word-break:keep-all;overflow-wrap:anywhere}
.story{max-width:720px;margin:0 auto;text-align:center}
.story .scene{color:var(--sub);margin:0 0 8px}
.story .big{font-family:var(--f-hand);font-size:clamp(24px,4vw,34px);margin:0 0 26px;line-height:1.6}
.story .mid{margin:0 0 26px}
.story .promise{display:inline-block;border-top:1.5px solid var(--pink);border-bottom:1.5px solid var(--pink);padding:14px 22px;font-family:var(--f-head);font-weight:var(--head-w);font-size:clamp(18px,2.8vw,22px);margin:0 0 6px}
.story .note{font-size:12.5px;color:var(--sub);margin:0 0 22px}
.voices{max-width:820px;margin:0 auto;display:grid;grid-template-columns:repeat(3,1fr);gap:0}
.voices p{margin:0;padding:8px 24px;text-align:center;font-family:var(--f-hand);font-size:clamp(17px,2.4vw,20px);line-height:1.7;border-left:1px solid var(--pink-line)}
.voices p:first-child{border-left:0}
@media (max-width:760px){.voices{grid-template-columns:1fr}.voices p{border-left:0;border-top:1px solid var(--pink-line);padding:18px 8px}.voices p:first-child{border-top:0}}
.voice-note{text-align:center;font-size:12.5px;color:var(--sub);margin:26px 0 0}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}
.card{display:flex;flex-direction:column;background:#fff;border-radius:8px;overflow:hidden;text-decoration:none;color:var(--ink);border:1px solid var(--line);transition:border-color .15s}
.card:hover{border-color:var(--pink)}
.card img{width:100%;aspect-ratio:3/2;object-fit:cover}
.card .in{padding:20px 22px 24px;display:flex;flex-direction:column;flex:1}
.card .who{color:var(--pink-d);font-size:12.5px;margin:0 0 4px}
.card h3{font-size:20px;margin:0 0 8px}
.card p{margin:0 0 16px;font-size:14.5px}
.card .go{margin-top:auto;font-weight:700;color:var(--pink-d);font-size:14px}
.card .go::after{content:" →"}
.card-tabe{background:#FAF6EC;border-color:#D9CBA3}.card-tabe:hover{border-color:#3E5C4A}
.card-tabe h3{font-family:"Zen Maru Gothic",var(--f-head);font-weight:700;color:#3E5C4A}
.card-tabe .who,.card-tabe .go{color:#3E5C4A}
.card .app-shot{background:#F3E3B8;display:flex;justify-content:center;align-items:flex-end;aspect-ratio:3/2;overflow:hidden}
.card .app-shot img{width:58%;aspect-ratio:auto;object-fit:cover;object-position:top;height:92%;border-radius:12px 12px 0 0;border:6px solid #2f2a2c;border-bottom:0}
@media (max-width:860px){.cards{grid-template-columns:1fr}}
.host{display:grid;grid-template-columns:120px 1fr;gap:24px;align-items:center;max-width:820px;margin:44px auto 0;padding:24px;border-top:1px solid var(--line)}
.host img{width:120px;height:120px;border-radius:50%;object-fit:cover;object-position:center 20%}
.host p{margin:0 0 6px}
.host .award{font-size:13.5px;color:var(--sub);margin-top:10px}
@media (max-width:600px){.host{grid-template-columns:1fr;text-align:center}.host img{margin:0 auto}}
.btn-big{min-height:58px;font-size:16.5px;padding:12px 34px;box-shadow:0 6px 16px rgba(224,99,130,.28)}
.trial{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:20px;background:#fff;border:2px solid var(--pink);border-radius:10px;padding:26px 30px;max-width:900px;margin:44px auto 0}
.trial .t1{font-family:var(--f-head);font-weight:var(--head-w);font-size:clamp(20px,3vw,24px);margin:0;color:var(--pink-d)}
.trial .t2{margin:2px 0 0;color:var(--sub);font-size:14px}
.apply2{display:grid;gap:20px;max-width:900px;margin:0 auto}
.box-main{border:2px solid var(--pink);box-shadow:0 10px 30px rgba(224,99,130,.12);position:relative;padding-top:40px}
.box-main .flag{position:absolute;top:-14px;left:28px;background:var(--pink);color:#fff;font-size:13px;font-weight:700;padding:3px 16px;border-radius:999px}
.box-main h3{font-size:24px}
.box-corp{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:16px;padding:22px 28px}
.box-corp h3{font-size:18px}.box-corp .who{margin:0 0 4px}
.sp-cta{display:none}
@media (max-width:760px){.sp-cta{display:flex;position:fixed;left:12px;right:12px;bottom:calc(12px + env(safe-area-inset-bottom,0px));z-index:40;min-height:54px;align-items:center;justify-content:center;background:var(--pink);color:#fff;font-weight:700;text-decoration:none;border-radius:999px;box-shadow:0 8px 20px rgba(0,0,0,.2)}.ft{padding-bottom:96px}.trial{padding:22px}}
"""

# ======================= ホーム（6ブロック） =======================
INDEX = head("おさんぽ日和｜子どもが主役の、レシピのないお料理教室（大阪）",
             "食べるって、こんなに素晴らしい。大阪・平野の子どもお料理教室「おうちシェフ」。グルテンフリー・アレルギー対応。給食の献立から代わりのレシピを探せる「たべかえっこ」、園・学校・法人向けの食育講座も。") + f"""<main>
<section class="hero" style="padding:0">
  <img src="img/hero.jpg" alt="親子で笑顔でおやつを囲む様子">
  <div class="hero-copy">
    <h1>食べるって、<wbr>こんなに素晴らしい。</h1>
    <p>子どもが主役の、レシピのないお料理教室。<br>親子でいっしょに「つくる」「たべる」をたのしむ場所です。</p>
    <div class="btns">
      <a class="btn btn-main" href="#apply">教室に申し込む</a>
      <a class="btn btn-line" href="{TABECAEKKO}" {EXT}>アレルギーのレシピを探す</a>
    </div>
  </div>
</section>

<section class="tint"><div class="wrap worry">
  <img src="img/kids-hands.jpg" alt="子どもが料理の材料を手に取る様子">
  <div>
    <h2>毎日のごはん、こんなふうに感じていませんか？</h2>
    <ul class="checks">
      <li>食べてくれない、好き嫌いが多い。ごはんの時間がつい戦いになってしまう</li>
      <li>子どもと一緒に料理をしてみたいけれど、散らかるし、教え方もわからない</li>
      <li>アレルギーがあって、みんなと同じものを食べさせてあげられない</li>
    </ul>
    <p class="answer">どれも、ひとりで抱えなくて大丈夫です。おさんぽ日和では、料理を「親子で一緒に楽しむための道具」として使います。</p>
  </div>
</div></section>

<section><div class="wrap story">
  <h2 class="h2">わたしたちの想い</h2>
  <p class="scene">みんなで一緒に、同じものを食べられた。その瞬間の子どもの顔が、すべての始まりでした。</p>
  <p class="big">食べるって、こんなに素晴らしい。</p>
  <p class="mid">料理は、そのための道具です。教えたいのは料理の手順ではなく、親子で一緒に楽しむこと。<br>だから、レシピのない教室で、主役は子どもです。</p>
  <p class="promise">食べたいものは、諦めなくていい。</p>
  <p class="note">おさんぽ日和を始めたころから、大切にしている言葉です。</p>
  <a class="more" href="about.html#philosophy">経営理念を読む</a>
</div></section>

<section class="tint"><div class="wrap">
  <h2 class="h2">保護者の方の声</h2>
  <p class="lead">こんな声をいただいています。</p>
  <div class="voices">
    <p>「ここだけは通えた」</p>
    <p>「本気で子どもを主役にしてくれる」</p>
    <p>「ここだとみんなで一緒に食べられる」</p>
  </div>
  <p class="voice-note"><span class="todo">掲載のご了承を確認中</span></p>
  <div class="trial">
    <div>
      <p class="t1">まずは体験レッスンから</p>
      <p class="t2">2,800円（登録料なし）・4歳〜小学生・平野校（クレオ大阪南）</p>
    </div>
    <div class="btns">
      <a class="btn btn-main btn-big" href="{FORM_CLASS}" {EXT}>体験レッスンに申し込む</a>
      <a class="btn btn-green" href="{LINE_CLASS}" {EXT}>LINEで相談する</a>
    </div>
  </div>
</div></section>

<section id="activities"><div class="wrap">
  <h2 class="h2">おさんぽ日和の活動</h2>
  <p class="lead">教室・レシピ・講座の3つで、子どもの「つくる」「たべる」を支えています。</p>
  <div class="cards">
    <a class="card" href="#apply">
      <img src="img/class.jpg" alt="教室で講師と子どもが料理する様子">
      <div class="in">
        <p class="who">4歳〜小学生のお子さまと保護者の方へ</p>
        <h3>子どもお料理教室</h3>
        <p>レシピのないお料理教室「おうちシェフ」。グルテンフリーで、アレルギーに配慮したメニューを子ども自身がつくります。</p>
        <span class="go">日程と料金を見る</span>
      </div>
    </a>
    <a class="card card-tabe" href="{TABECAEKKO}" {EXT}>
      <div class="app-shot"><img src="img/app.jpg" alt="たべかえっこの画面"></div>
      <div class="in">
        <p class="who">給食の献立で悩む保護者の方へ</p>
        <h3>たべかえっこ</h3>
        <p>給食の献立名を入れて、避けたいもの（小麦・卵・乳・大豆）を選ぶと、使わずにつくれる「代わりレシピ」が見つかります。試作版を公開中です。</p>
        <span class="go">たべかえっこを使ってみる</span>
      </div>
    </a>
    <a class="card" href="request.html">
      <img src="img/seminar.jpg" alt="子どもたちの前で講座をする講師">
      <div class="in">
        <p class="who">法人・幼稚園・保育園・学校の方へ</p>
        <h3>講師のご依頼</h3>
        <p>保護者向けの食育講座、親子教室、先生向けの講座、法人向けの健康管理セミナー、レシピ開発をお受けしています。</p>
        <span class="go">講座の内容と流れ</span>
      </div>
    </a>
  </div>
</div></section>

<section class="tint" id="apply"><div class="wrap">
  <h2 class="h2">お申し込み・お問い合わせ</h2>
  <p class="lead">保護者の方と、法人・園・学校の方で窓口を分けています。</p>
  <div class="apply2">
    <div class="box box-main">
      <span class="flag">保護者の方はこちら</span>
      <h3>子どもお料理教室「おうちシェフ」</h3>
      <p class="who">保護者の方へ</p>
      <table class="info">
        <tr><th>対象</th><td>4歳〜小学生（中学生もご一緒にどうぞ）</td></tr>
        <tr><th>会場</th><td>平野校：クレオ大阪南（大阪市平野区）<br>地下鉄谷町線「喜連瓜破駅」から徒歩約2〜5分・駐車場なし</td></tr>
        <tr><th>日程</th><td>原則 第2土曜日<br>午前 10:00〜12:00／スイーツ専科 12:30〜14:00／午後 15:00〜17:00</td></tr>
        <tr><th>料金</th><td>お料理 3,000円／スイーツ 3,500円<br>登録料 1,000円（次年度から500円）<br>体験レッスン 2,800円（登録料なし）</td></tr>
        <tr><th>アレルギー</th><td>7大アレルゲンの除去が基本です。事前にご相談ください。</td></tr>
      </table>
      <div class="btns">
        <a class="btn btn-main btn-big" href="{FORM_CLASS}" {EXT}>教室に申し込む（フォーム）</a>
        <a class="btn btn-green" href="{LINE_CLASS}" {EXT}>LINEで相談する</a>
      </div>
      <p class="small">24時間以内にお返事します。はじめての方は体験レッスン（2,800円・登録料なし）からどうぞ。</p>
    </div>
    <div class="box box-corp">
      <div>
        <h3>講師のご依頼</h3>
        <p class="who">法人・幼稚園・保育園・学校の方へ</p>
        <p style="margin:0">食育講座・親子教室・セミナー・レシピ開発。費用は講師料と往復交通費です。</p>
      </div>
      <div class="btns">
        <a class="btn btn-line" href="request.html">講座の内容と流れを見る</a>
      </div>
    </div>
  </div>
  <div class="host">
    <img src="img/teacher.jpg" alt="代表 冨井聖子">
    <div>
      <p><b>冨井 聖子</b>（おさんぽ日和 代表／栄養士・調理師・製菓衛生士）</p>
      <p>学校給食の栄養士を経て独立。娘のグルテン過敏症をきっかけに、グルテンフリーのお料理教室を始めました。</p>
      <a class="more" href="about.html">くわしく</a>
      <p class="award">食物アレルギーレシピコンテスト受賞、朝日新聞「なにわびと」掲載ほか　<a href="works.html">実績・メディア掲載</a></p>
    </div>
  </div>
</div></section>
</main>
""" + FOOT + END

# ======================= 講師依頼（第1版と同じ中身） =======================
REQUEST = head("講師依頼（法人・幼稚園・保育園・学校の方へ）｜おさんぽ日和",
               "食育講座・親子料理教室・先生向け講座・法人向け健康管理セミナー・レシピ開発のご依頼。学校栄養士として働いてきた講師が、目的に合わせて内容をご提案します。") + f"""<main>
<div class="page-plain page-hero2"><div class="wrap ph2">
  <div class="t"><h1>法人・園・学校の方へ</h1><p>食育講座・親子教室・セミナー・レシピ開発のご依頼</p></div>
  <img src="img/seminar.jpg" alt="子どもたちの前で講座をする講師">
</div></div>
<div class="wrap crumb"><a href="index.html">ホーム</a> ／ 講師依頼</div>
<section style="padding-top:40px"><div class="wrap req-layout"><div class="prose">
  <p>料理は、子どもが「食べるって素晴らしい」と感じるための道具です。学校給食や高齢者施設の栄養士として働いてきた経験をもとに、目的に合わせた講座をご提案します。企画書をお送りしますので、目的に合うものをお選びください。「こんな講座をお願いしたい」というご相談もお受けします。</p>
  <h2>お受けしている内容</h2>
  <div class="menu">
    <div><b>保護者向けの食育講座</b>子どもの体調を整える食事、好き嫌いとの付き合い方など</div>
    <div><b>親子料理教室</b>園や学校の行事として、親子でつくる料理・おやつのレッスン</div>
    <div><b>先生向けの講座</b>食育の考え方を、現場で使える形でお伝えします</div>
    <div><b>行事・イベント</b>味噌づくりの監修、卒業イベントのレッスンなど</div>
    <div><b>懇談会のプチ講座</b>保護者懇談会のなかで15分ほどの食育のお話</div>
    <div><b>法人向け</b>健康管理セミナー、グルテンフリー・アレルギー対応のレシピ開発</div>
  </div>
  <h2>これまでの講座</h2>
  <ul>
    <li>免疫力をつけよう 〜風邪に負けない身体をつくる〜</li>
    <li>やってみよう時短テク 〜コンロ1個、レンジなしでも20分で晩ごはん〜</li>
    <li>夏休みは、親子でお料理をしよう 〜子どもたちの生きる力を育てるために〜</li>
    <li>好き嫌い、あってもいいの？ダメなの？</li>
    <li>いただきます、してますか？</li>
    <li>親子でつくろう！カラフル白玉</li>
  </ul>
  <h2>費用</h2>
  <p>講師料と往復交通費です。料理教室の場合は、別に材料費をいただきます。内容・人数・時間をうかがってお見積りします。</p>
  <h2>ご依頼の流れ</h2>
  <ol class="steps">
    <li>フォームからご相談（日時・人数・ご希望の内容）</li>
    <li>費用・日時・講座の内容のすり合わせ</li>
    <li>内容の決定・ご契約</li>
    <li>配布物の作成（印刷・配布・回収はご依頼先でお願いしています）</li>
    <li>講座の開催・感想の共有</li>
  </ol>
  <h2>講師</h2>
  <div class="profile">
    <img src="img/teacher.jpg" alt="講師 冨井聖子">
    <div>
      <p class="name">冨井 聖子</p>
      <p class="role">おさんぽ日和 代表／栄養士・調理師・製菓衛生士</p>
      <p>学校給食や高齢者施設の栄養士を経て、2016年に独立。娘のグルテン過敏症をきっかけに、グルテンフリーのお料理教室をはじめる。</p>
      <a class="more" href="works.html">実績・メディア掲載</a>
    </div>
  </div>
  <div class="cta-band">
    <h3>講師のご依頼・ご相談</h3>
    <p style="margin:0">メールでも受け付けています：<span class="mail">{EMAIL}</span></p>
    <div class="btns"><a class="btn btn-main" href="{FORM_REQUEST}" {EXT}>依頼フォームへ</a></div>
  </div>
</div>
<aside class="req-aside" aria-label="ご依頼・ご相談">
  <p class="ra-title">ご依頼・ご相談</p>
  <dl>
    <dt>対象</dt><dd>法人・幼稚園・保育園・学校</dd>
    <dt>内容</dt><dd>食育講座・親子教室・先生向け講座・セミナー・レシピ開発</dd>
    <dt>費用</dt><dd>講師料＋往復交通費（料理は材料費が別）</dd>
  </dl>
  <a class="btn btn-main" href="{FORM_REQUEST}" {EXT}>依頼フォームへ</a>
  <p class="ra-mail">メール：<span class="mail">{EMAIL}</span></p>
</aside>
</div></section>
</main>
""" + FOOT + END

# ======================= おさんぽ日和について（プロフィール・理念） =======================
ABOUT = head("代表プロフィール・経営理念｜おさんぽ日和",
             "おさんぽ日和 代表・冨井聖子のプロフィールと経営理念。食べるって、こんなに素晴らしい。") + f"""<main>
<div class="page-plain"><div class="wrap"><h1>おさんぽ日和について</h1></div></div>
<div class="wrap crumb"><a href="index.html">ホーム</a> ／ おさんぽ日和について</div>
<section style="padding-top:40px"><div class="wrap prose">
  <h2>代表プロフィール</h2>
  <div class="profile">
    <img src="img/teacher.jpg" alt="代表 冨井聖子">
    <div>
      <p class="name">冨井 聖子</p>
      <p class="role">おさんぽ日和 代表</p>
      <p><b>資格</b>　栄養士、調理師、製菓衛生士、フードスペシャリスト、幼児食アドバイザー、健康運動実践指導士 など</p>
      <p>調理の道を志して大学を離れ、短期大学の食物栄養学科で栄養士に。夜間の調理師学校と製菓衛生師の課程にも通う。学校給食や高齢者施設の栄養士として働いたのち、2016年に開業。</p>
      <p>育休中にママ友向けのレッスンを始め、パン教室を開く。娘が3歳の誕生日を過ぎたころにグルテン過敏症がわかり、パン教室をグルテンフリーのお料理教室に変えた。</p>
      <a class="more" href="works.html">実績・メディア掲載</a>
    </div>
  </div>

  <h2 id="philosophy">経営理念</h2>
  <p>みんなで一緒に、同じものを食べられた。その瞬間がおさんぽ日和の原点です。</p>
  <p class="hand" style="font-size:22px;margin:18px 0">食べるって、こんなに素晴らしい。</p>
  <p>料理はそのための道具です。教えたいのは料理の手順ではなく、親子で一緒に楽しむこと。だから、レシピのない教室で、主役は子どもです。そして、始めたころから変わらない約束があります。</p>
  <p style="font-weight:700;font-size:18px">食べたいものは、諦めなくていい。</p>
  <h3 style="font-size:17px;margin-top:36px">大切にしていること</h3>
  <ol>
    <li>「私でも食べられる」という可能性を提供し、子どもたちの夢を広げます</li>
    <li>食を通して創造力と思いやりを育み、自ら考え行動できる教育の場とします</li>
    <li>現状に満足せず、チャレンジし続けます</li>
    <li>どんなときも「思いやりと美味しさ」を提供します</li>
    <li>家庭の中で食を預かる人が、自己実現でき安心してチャレンジできる環境を提供します</li>
  </ol>
</div></section>
</main>
""" + FOOT + END

# ======================= 実績・メディア掲載（新設） =======================
WORKS = head("実績・メディア掲載｜おさんぽ日和",
             "おさんぽ日和のレシピコンテスト受賞、雑誌・新聞への掲載、本とレシピ集。") + f"""<main>
<div class="page-plain"><div class="wrap"><h1>実績・メディア掲載</h1></div></div>
<div class="wrap crumb"><a href="index.html">ホーム</a> ／ 実績・メディア掲載</div>
<section style="padding-top:40px"><div class="wrap prose">
  <h2>受賞・掲載</h2>
  <table class="years">
    <tr><th>2017</th><td>食物アレルギーレシピコンテスト 受賞</td></tr>
    <tr><th>2018</th><td>『栄養と料理』6月号 掲載</td></tr>
    <tr><th>2019</th><td>第二回ライスジュレレシピコンテスト 受賞</td></tr>
    <tr><th>2020</th><td>朝日新聞「なにわびと」掲載（9月）</td></tr>
    <tr><th>2021</th><td>「ひらのの巻」掲載（1月）／コープこうべステーション掲載（6・7月）</td></tr>
    <tr><th>2024</th><td>「ええやんRINRI」紹介（3月）</td></tr>
  </table>
  <h2>本・レシピ集</h2>
  <ul class="books">
    <li><a href="{KINDLE}" {EXT}><small>Kindle</small><b>おさんぽ日和 ３歳の娘と、パン教室の先生だった私のグルテンフリーライフ</b></a></li>
    <li><a href="{RECIPE_BOOK}" {EXT}><small>レシピ本（オンラインストア）</small><b><span class="todo">書名を確認中</span></b></a></li>
    <li><a href="{NOTE_MAGAZINE}" {EXT}><small>noteマガジン</small><b>学校給食に使えるレシピ集</b></a></li>
  </ul>
  <p style="margin-top:28px"><span class="todo">アメブロの人気記事（サイリウムの記事）は、note へ移したあとここからリンクします</span></p>
</div></section>
</main>
""" + FOOT + END

# ======================= 特商法（第1版と同じ） =======================
TOKUSHO = head("特定商取引法に基づく表記｜おさんぽ日和", "おさんぽ日和の特定商取引法に基づく表記。") + f"""<main>
<div class="page-plain"><div class="wrap"><h1>特定商取引法に基づく表記</h1></div></div>
<div class="wrap crumb"><a href="index.html">ホーム</a> ／ 特定商取引法に基づく表記</div>
<section style="padding-top:40px"><div class="wrap prose">
  <table class="legal">
    <tr><th>販売事業者名</th><td>おさんぽ日和（おさんぽびより）</td></tr>
    <tr><th>代表者</th><td>冨井 聖子</td></tr>
    <tr><th>所在地</th><td>〒580-0001 大阪府松原市若林<br>番地以降は、下記メールアドレスへご請求いただければ遅滞なく開示します。</td></tr>
    <tr><th>電話番号</th><td>080-1298-1670（受付：月〜金 10:00〜16:00）</td></tr>
    <tr><th>メールアドレス</th><td><span class="mail">{EMAIL}</span></td></tr>
    <tr><th>販売価格</th><td>各講座・商品のお申し込み画面に表示（消費税は外税）</td></tr>
    <tr><th>お支払い方法</th><td>クレジットカード、銀行振込、決済代行会社の定める方法</td></tr>
    <tr><th>引渡し時期</th><td>決済完了後24時間以内にメールでご案内します</td></tr>
    <tr><th>返品・キャンセル</th><td>対面・リアルタイムのレッスン：お申し込みから1週間以内にご連絡ください。開催14日前からは各講座に記載のキャンセル料がかかります。<br>動画レッスン：商品の性質上、不良品を除き返品はお受けできません。</td></tr>
    <tr><th>主催者都合の中止</th><td>振替日程、または動画での振替にてご対応します。</td></tr>
  </table>
</div></section>
</main>
""" + FOOT + END

pages = {"index.html": INDEX, "request.html": REQUEST, "about.html": ABOUT, "works.html": WORKS, "tokushoho.html": TOKUSHO}
import shutil
OUT.mkdir(exist_ok=True)
shutil.copytree(ROOT/"site"/"img", OUT/"img", dirs_exist_ok=True)
(OUT/"style.css").write_text((ROOT/"site"/"style.css").read_text(encoding="utf-8")+V2_CSS, encoding="utf-8")
OUT.mkdir(exist_ok=True)
for name, html in pages.items():
    (OUT / name).write_text(html, encoding="utf-8")
print("wrote", ", ".join(pages))

# ======================= 確認用：1ファイル版（Artifact） =======================
def _main(html):
    return re.search(r"<main>(.*)</main>", html, re.S).group(1)

def _img(m):
    p = OUT / m.group(1)
    return 'src="data:image/jpeg;base64,' + base64.b64encode(p.read_bytes()).decode() + '"'

css = (OUT / "style.css").read_text(encoding="utf-8")
css += "@media (max-width:760px){.sp-cta{bottom:calc(70px + env(safe-area-inset-bottom,0px))}.ft{padding-bottom:150px}}"
css += """
body{background:var(--bg)}.view{display:none}.view.on{display:block}
.fontbar{position:fixed;left:50%;transform:translateX(-50%);bottom:calc(14px + env(safe-area-inset-bottom,0px));z-index:50;background:#2f2a2c;color:#fff;border-radius:999px;padding:6px;display:flex;gap:4px;align-items:center;box-shadow:0 8px 24px rgba(0,0,0,.25);font-family:"Noto Sans JP",sans-serif;letter-spacing:0;max-width:calc(100% - 24px)}
.fontbar span{font-size:12px;padding:0 8px 0 12px;opacity:.8;white-space:nowrap}
.fontbar button{border:0;background:transparent;color:#fff;font:inherit;font-size:12.5px;padding:8px 12px;border-radius:999px;cursor:pointer;white-space:nowrap}
.fontbar button[aria-pressed="true"]{background:var(--pink);font-weight:700}
@media (max-width:560px){.fontbar span{display:none}.fontbar button{padding:8px 9px;font-size:12px}}
.ft{padding-bottom:96px}
"""
views = {"home": _main(INDEX), "request": _main(REQUEST), "about": _main(ABOUT), "works": _main(WORKS), "tokushoho": _main(TOKUSHO)}
body = HEADER + "".join(f'<main class="view" id="v-{k}">{v}</main>' for k, v in views.items()) + FOOT + '<a class="sp-cta" href="#apply">教室に申し込む</a>'
body = (body.replace('href="index.html#', 'href="#').replace('href="index.html"', 'href="#home"')
            .replace('href="request.html"', 'href="#request"').replace('href="about.html#', 'href="#')
            .replace('href="about.html"', 'href="#about"').replace('href="tokushoho.html"', 'href="#tokushoho"').replace('href="works.html"', 'href="#works"'))
body = re.sub(r'src="(img/[^"]+)"', _img, body)
bar = """<div class="fontbar" role="group" aria-label="フォントの比較">
  <span>フォント比較</span>
  <button type="button" id="fA" data-f="A">A LIFE STAND UP寄り</button>
  <button type="button" id="fB" data-f="B">B こどもS寄り</button>
  <button type="button" id="fC" data-f="C">C 今のサイト寄り</button>
</div>"""
js = """<script>
(function(){var R=document.documentElement;R.lang='ja';
function setF(f){R.setAttribute('data-font',f);document.querySelectorAll('.fontbar button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.f===f)});try{localStorage.setItem('osanpo-font2',f)}catch(e){}}
var saved='A';try{saved=localStorage.getItem('osanpo-font2')||'A'}catch(e){}
setF(saved);document.querySelectorAll('.fontbar button').forEach(function(b){b.addEventListener('click',function(){setF(b.dataset.f)})});
function route(){var h=(location.hash||'#home').slice(1)||'home';
 var t=document.getElementById('v-'+h)||document.getElementById(h);
 var v=t?(t.classList.contains('view')?t:t.closest('.view')):null;
 if(!v){v=document.getElementById('v-home');t=null}
 document.querySelectorAll('.view').forEach(function(e){e.classList.toggle('on',e===v)});
 requestAnimationFrame(function(){if(t&&!t.classList.contains('view')){t.scrollIntoView()}else{window.scrollTo(0,0)}})}
addEventListener('hashchange',route);route();})();
</script>"""
art = f"""<title>おさんぽ日和 リニューアル案 第2版</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS}" rel="stylesheet">
<style>{css}</style>
{body}
{bar}
{js}
"""
(ROOT / "artifact_v2.html").write_text(art, encoding="utf-8")
print("wrote artifact_v2.html", len(art.encode()) // 1024, "KB")
