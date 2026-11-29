#!/usr/bin/env python3
"""おさんぽ日和 リニューアル案の生成スクリプト。
共通の値（メール・URL）はここだけで直す → python3 build.py
出力: site/（独自ドメイン案の4ページ）と artifact.html（確認用1ファイル・フォント切替つき）"""
from pathlib import Path
import re, base64

ROOT = Path(__file__).parent
OUT = ROOT / "site"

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

HEADER = """<header class="hd"><div class="wrap">
  <a class="logo" href="index.html"><img src="img/logo.jpg" alt="">おさんぽ日和</a>
  <nav class="nav" aria-label="メニュー">
    <a href="index.html#activities">活動</a>
    <a href="index.html#tabecaekko">アレルギーのレシピ</a>
    <a href="request.html">法人・園・学校の方へ</a>
    <a href="about.html">プロフィール</a>
    <a class="cta" href="index.html#apply">申し込む</a>
  </nav>
</div></header>
"""

FOOT = f"""<footer class="ft"><div class="wrap">
  <div class="cols">
    <div>
      <h4>おさんぽ日和（おさんぽびより）</h4>
      <p style="margin:0">すべての人に「食のたのしさ」を。<br>グルテンフリー・アレルギー対応の子どもお料理教室と、食育講座・レシピ開発。大阪府松原市。</p>
    </div>
    <div>
      <h4>活動</h4>
      <ul>
        <li><a href="index.html#apply">子どもお料理教室</a></li>
        <li><a href="request.html">講師依頼（法人・園・学校）</a></li>
        <li><a href="{TABECAEKKO}" {EXT}>たべかえっこ</a></li>
      </ul>
    </div>
    <div>
      <h4>おさんぽ日和について</h4>
      <ul>
        <li><a href="about.html">プロフィール</a></li>
        <li><a href="about.html#philosophy">経営理念</a></li>
        <li><a href="tokushoho.html">特定商取引法に基づく表記</a></li>
      </ul>
    </div>
  </div>
  <p class="copy">© おさんぽ日和</p>
</div></footer>
"""
END = "</body>\n</html>\n"

# ======================= ホーム =======================
INDEX = head("おさんぽ日和｜グルテンフリー・アレルギー対応の子どもお料理教室（大阪）",
             "すべての人に「食のたのしさ」を。大阪・平野のグルテンフリー・アレルギー対応の子どもお料理教室「おうちシェフ」、園・学校・法人向けの食育講座、給食の献立から代わりのレシピを探せる「たべかえっこ」。") + f"""<main>
<section class="hero" style="padding:0">
  <img src="img/hero.jpg" alt="親子で笑顔でおやつを囲む様子">
  <div class="hero-copy">
    <p class="kicker">グルテンフリー・アレルギー対応の子どもお料理教室</p>
    <h1>すべての人に「食のたのしさ」を。</h1>
    <p>アレルギーがあっても、同じテーブルで「おいしいね」と言える毎日を。<br>学校栄養士として働いてきた講師が、子どもと一緒に料理をつくります。</p>
    <div class="btns">
      <a class="btn btn-main" href="#apply">教室に申し込む</a>
      <a class="btn btn-line" href="#tabecaekko">アレルギーのレシピを探す</a>
    </div>
  </div>
</section>

<section class="tint"><div class="wrap worry">
  <img src="img/kids-hands.jpg" alt="子どもが料理の材料を手に取る様子">
  <div>
    <h2>こんなこと、ありませんか？</h2>
    <ul class="checks">
      <li>給食の献立表を見るたびに、「代わりに何をつくろう」と考えてしまう</li>
      <li>みんなと同じものを食べられない子どもに、どう声をかけたらいいかわからない</li>
      <li>料理教室に行かせたいけれど、アレルギーのことを相談できる場所がない</li>
    </ul>
    <p class="answer">おさんぽ日和は、娘のグルテン過敏症をきっかけに、パン教室をグルテンフリーのお料理教室に変えました。同じ悩みをもつご家庭の「食べられる」を、いっしょに増やしていきます。</p>
  </div>
</div></section>

<section><div class="wrap philo">
  <h2 class="h2">わたしたちの想い</h2>
  <p class="mission">「つくること」「たべること」を通して<br>自然と感謝し、笑顔あふれる社会に。</p>
  <ul>
    <li>「私でも食べられる」という可能性を届け、子どもたちの夢を広げます</li>
    <li>食を通して創造力と思いやりを育み、自分で考えて動ける場をつくります</li>
    <li>どんなときも「思いやりと美味しさ」を届けます</li>
  </ul>
  <a class="more" href="about.html#philosophy">経営理念を読む</a>
</div></section>

<section class="tint" id="activities"><div class="wrap">
  <h2 class="h2">おさんぽ日和の活動</h2>
  <p class="lead">子どもの「つくる」「たべる」を、教室・講座・レシピの3つから支えています。</p>
  <div class="row">
    <img src="img/class.jpg" alt="教室で講師と子どもが料理する様子">
    <div class="txt">
      <span class="who">4歳〜小学生のお子さまと保護者の方へ</span>
      <h3>子どもお料理教室「おうちシェフ」</h3>
      <p>レシピのないお料理教室です。グルテンフリーで、アレルギーに配慮したメニューを子ども自身がつくり、盛りつけと片付けまで行います。お料理の部とスイーツの部があります。</p>
      <a class="more" href="#apply">日程と料金を見る</a>
    </div>
  </div>
  <div class="row rev">
    <img src="img/seminar.jpg" alt="子どもたちの前で講座をする講師">
    <div class="txt">
      <span class="who">法人・幼稚園・保育園・学校の方へ</span>
      <h3>講師のご依頼</h3>
      <p>保護者向けの食育講座、親子教室、先生向けの講座、法人向けの健康管理セミナー、レシピ開発。目的に合わせて内容をご提案します。</p>
      <a class="more" href="request.html">講座の内容と流れ</a>
    </div>
  </div>
  <div class="row">
    <img src="img/sweets.jpg" alt="グルテンフリーのお菓子が並ぶ食卓">
    <div class="txt">
      <span class="who">アレルギーのあるお子さまのご家庭へ</span>
      <h3>アレルギー対応のレシピ</h3>
      <p>米粉を使ったレシピや、アレルギーに対応したレシピを開発しています。給食の献立名から代わりのレシピを探せる「たべかえっこ」もご案内しています。</p>
      <a class="more" href="#tabecaekko">たべかえっこについて</a>
    </div>
  </div>
</div></section>

<section id="tabecaekko"><div class="wrap app">
  <div>
    <span class="label">試作版を公開中</span>
    <h2>たべかえっこ</h2>
    <p class="sub">給食メニューのアレルギー代用レシピ。こんなサービスもあります。</p>
    <ol>
      <li>給食の献立表にある料理名を入れる（例：クリームシチュー、から揚げ、蒸しパン）</li>
      <li>避けたいものを選ぶ（小麦・卵・乳・大豆から複数選べます）</li>
      <li>使わずにつくれる「代わりレシピ」が、材料と作り方つきで出てきます</li>
    </ol>
    <a class="btn btn-main" href="{TABECAEKKO}" {EXT}>たべかえっこを使ってみる</a>
    <p class="caution">対応しているのは現在、小麦・卵・乳・大豆の4品目です。レシピの提供を目的としたサービスです。アレルギーの治療方針は医師にご相談のうえ、園・学校とご協議ください。</p>
  </div>
  <div class="phone"><img src="img/app.jpg" alt="たべかえっこで「クリームシチュー」を探した画面。豆乳とお米粉のやさしいシチューが出ている"></div>
</div></section>

<section class="tint"><div class="wrap">
  <h2 class="h2">実績・レシピ本</h2>
  <p class="lead">レシピコンテストでの受賞や、雑誌・新聞への掲載。レシピは本やKindle、noteでもお届けしています。</p>
  <div class="ach">
    <div>
      <h3>受賞・掲載</h3>
      <table class="years">
        <tr><th>2017</th><td>食物アレルギーレシピコンテスト 受賞</td></tr>
        <tr><th>2018</th><td>『栄養と料理』6月号 掲載</td></tr>
        <tr><th>2019</th><td>第二回ライスジュレレシピコンテスト 受賞</td></tr>
        <tr><th>2020</th><td>朝日新聞「なにわびと」掲載</td></tr>
        <tr><th>2021</th><td>「ひらのの巻」掲載／コープこうべステーション掲載</td></tr>
        <tr><th>2024</th><td>「ええやんRINRI」紹介</td></tr>
      </table>
    </div>
    <div>
      <h3>本・レシピ集</h3>
      <ul class="books">
        <li><a href="{KINDLE}" {EXT}><small>Kindle</small><b>おさんぽ日和 ３歳の娘と、パン教室の先生だった私のグルテンフリーライフ</b></a></li>
        <li><a href="{RECIPE_BOOK}" {EXT}><small>レシピ本（オンラインストア）</small><b><span class="todo">書名を確認中</span></b></a></li>
        <li><a href="{NOTE_MAGAZINE}" {EXT}><small>noteマガジン</small><b>学校給食に使えるレシピ集</b></a></li>
      </ul>
    </div>
  </div>
</div></section>

<section id="apply"><div class="wrap">
  <h2 class="h2">お申し込み・お問い合わせ</h2>
  <p class="lead">保護者の方と、法人・園・学校の方で窓口を分けています。</p>
  <div class="apply">
    <div class="box">
      <img src="img/kid-cook.jpg" alt="フライパンで料理する子ども">
      <h3>子どもお料理教室「おうちシェフ」</h3>
      <p class="who">保護者の方へ</p>
      <table class="info">
        <tr><th>対象</th><td>4歳〜小学生（中学生もご一緒にどうぞ）</td></tr>
        <tr><th>会場</th><td>平野校：クレオ大阪南（大阪市平野区）<br>地下鉄谷町線「喜連瓜破駅」から徒歩約2〜5分・駐車場なし</td></tr>
        <tr><th>日程</th><td>原則 第2土曜日<br>午前 10:00〜12:00／スイーツ専科 12:30〜14:00／午後 15:00〜17:00<br>会場の都合で第3土曜・日曜・祝日になることがあります</td></tr>
        <tr><th>料金</th><td>お料理 3,000円／スイーツ 3,500円<br>登録料 1,000円（次年度から500円）<br>体験レッスン 2,800円（登録料なし・ご紹介の方は2,300円）</td></tr>
        <tr><th>持ち物</th><td>タオル・エプロン・三角巾・水筒・お箸セット</td></tr>
        <tr><th>アレルギー</th><td>7大アレルゲンの除去が基本です（会場の設備上、微量の混入の可能性があります）。事前にご相談ください。</td></tr>
      </table>
      <div class="btns">
        <a class="btn btn-main" href="{FORM_CLASS}" {EXT}>フォームで申し込む</a>
        <a class="btn btn-green" href="{LINE_CLASS}" {EXT}>LINEで相談する</a>
      </div>
      <p class="small">24時間以内にお返事します。当日のお休みは朝9時までにご連絡ください（ご連絡のないキャンセルは1,500円をいただいています）。</p>
    </div>
    <div class="box">
      <img src="img/seminar.jpg" alt="園での食育講座の様子">
      <h3>講師のご依頼</h3>
      <p class="who">法人・幼稚園・保育園・学校の方へ</p>
      <p>保護者向けの食育講座、親子教室、先生向けの講座、法人向けの健康管理セミナー、レシピ開発などをお受けしています。「こんな講座をお願いしたい」というご相談もどうぞ。</p>
      <p>費用は講師料と往復交通費です（料理の場合は材料費が別にかかります）。</p>
      <div class="btns">
        <a class="btn btn-line" href="request.html">講座の内容と流れを見る</a>
        <a class="btn btn-main" href="{FORM_REQUEST}" {EXT}>依頼フォームへ</a>
      </div>
    </div>
  </div>
</div></section>

<section class="tint"><div class="wrap">
  <h2 class="h2">日々の発信</h2>
  <p class="lead">教室の様子やレシピを発信しています。</p>
  <div class="follow">
    <a href="{INSTAGRAM}" {EXT}><b>Instagram</b><small>教室の様子・季節のレシピ</small></a>
    <a href="{NOTE_MAGAZINE}" {EXT}><b>note</b><small>学校給食に使えるレシピ集</small></a>
  </div>
</div></section>
</main>
""" + FOOT + END

# ======================= 講師依頼 =======================
REQUEST = head("講師依頼（法人・幼稚園・保育園・学校の方へ）｜おさんぽ日和",
               "食育講座・親子料理教室・先生向け講座・法人向け健康管理セミナー・レシピ開発のご依頼。学校栄養士として働いてきた講師が、目的に合わせて内容をご提案します。") + f"""<main>
<div class="page-plain page-hero2"><div class="wrap ph2">
  <div class="t"><h1>法人・園・学校の方へ</h1><p>食育講座・親子教室・セミナー・レシピ開発のご依頼</p></div>
  <img src="img/seminar.jpg" alt="子どもたちの前で講座をする講師">
</div></div>
<div class="wrap crumb"><a href="index.html">ホーム</a> ／ 講師依頼</div>
<section style="padding-top:40px"><div class="wrap prose">
  <p>学校給食や高齢者施設の栄養士として働いてきた経験をもとに、目的に合わせた講座をご提案します。企画書をお送りしますので、目的に合うものをお選びください。「こんな講座をお願いしたい」というご相談もお受けします。</p>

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
      <p>学校給食や高齢者施設の栄養士を経て、2016年に独立。娘のグルテン過敏症をきっかけに、グルテンフリーのお料理教室をはじめる。レシピコンテストでの受賞、雑誌・新聞への掲載多数。</p>
      <a class="more" href="about.html">プロフィールを読む</a>
    </div>
  </div>

  <div class="cta-band">
    <h3>講師のご依頼・ご相談</h3>
    <p style="margin:0">メールでも受け付けています：<span class="mail">{EMAIL}</span></p>
    <div class="btns"><a class="btn btn-main" href="{FORM_REQUEST}" {EXT}>依頼フォームへ</a></div>
  </div>
</div></section>
</main>
""" + FOOT + END

# ======================= プロフィール・経営理念 =======================
ABOUT = head("プロフィール・経営理念｜おさんぽ日和",
             "おさんぽ日和 代表・冨井聖子のプロフィールと経営理念。栄養士・調理師・製菓衛生士。グルテンフリー・アレルギー対応の子どもお料理教室を大阪で開いています。") + f"""<main>
<div class="page-plain"><div class="wrap">
  <h1>おさんぽ日和について</h1>
</div></div>
<div class="wrap crumb"><a href="index.html">ホーム</a> ／ プロフィール・経営理念</div>
<section style="padding-top:40px"><div class="wrap prose">
  <div class="profile">
    <img src="img/teacher.jpg" alt="講師 冨井聖子">
    <div>
      <p class="name">冨井 聖子</p>
      <p class="role">おさんぽ日和 代表</p>
      <p><b>資格</b>　栄養士、調理師、製菓衛生士、フードスペシャリスト、幼児食アドバイザー、健康運動実践指導士 など</p>
      <p>調理の道を志して大学を離れ、短期大学の食物栄養学科で栄養士に。夜間の調理師学校と製菓衛生師の課程にも通う。学校給食や高齢者施設の栄養士として働いたのち、2016年に開業。</p>
      <p>育休中にママ友向けのレッスンを始め、パン教室を開く。娘が3歳の誕生日を過ぎたころにグルテン過敏症がわかり、パン教室をグルテンフリーのお料理教室に変えた。</p>
    </div>
  </div>

  <h2>いまの活動</h2>
  <ul>
    <li>子どもお料理教室「おうちシェフ」（完全グルテンフリー・アレルギー対応）</li>
    <li>幼稚園・保育園での食育セミナー／法人向け健康管理セミナー</li>
    <li>レシピ開発</li>
    <li>グルテンフリーのお料理・スイーツのインストラクター育成</li>
    <li>アレルギーで悩む保護者の方の相談会</li>
    <li>自分をもっと好きになる講座</li>
  </ul>

  <h2>受賞・掲載</h2>
  <table class="years">
    <tr><th>2017</th><td>食物アレルギーレシピコンテスト 受賞</td></tr>
    <tr><th>2018</th><td>『栄養と料理』6月号 掲載</td></tr>
    <tr><th>2019</th><td>第二回ライスジュレレシピコンテスト 受賞</td></tr>
    <tr><th>2020</th><td>朝日新聞「なにわびと」掲載（9月）</td></tr>
    <tr><th>2021</th><td>「ひらのの巻」掲載（1月）／コープこうべステーション掲載（6・7月）</td></tr>
    <tr><th>2024</th><td>「ええやんRINRI」紹介（3月）</td></tr>
  </table>

  <h2 id="philosophy">経営理念</h2>
  <p><b>vision</b><br><span class="hand" style="font-size:21px">すべての人に「食のたのしさ」を。</span></p>
  <p><b>mission</b><br>「つくること」「たべること」を通して、自然と感謝し、笑顔あふれる社会に貢献します。</p>
  <p><b>value</b></p>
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

# ======================= 特商法 =======================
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

pages = {"index.html": INDEX, "request.html": REQUEST, "about.html": ABOUT, "tokushoho.html": TOKUSHO}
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
css += """
body{background:var(--bg)}.view{display:none}.view.on{display:block}
.fontbar{position:fixed;left:50%;transform:translateX(-50%);bottom:calc(14px + env(safe-area-inset-bottom,0px));z-index:50;background:#2f2a2c;color:#fff;border-radius:999px;padding:6px;display:flex;gap:4px;align-items:center;box-shadow:0 8px 24px rgba(0,0,0,.25);font-family:"Noto Sans JP",sans-serif;letter-spacing:0;max-width:calc(100% - 24px)}
.fontbar span{font-size:12px;padding:0 8px 0 12px;opacity:.8;white-space:nowrap}
.fontbar button{border:0;background:transparent;color:#fff;font:inherit;font-size:12.5px;padding:8px 12px;border-radius:999px;cursor:pointer;white-space:nowrap}
.fontbar button[aria-pressed="true"]{background:var(--pink);font-weight:700}
@media (max-width:560px){.fontbar span{display:none}.fontbar button{padding:8px 9px;font-size:12px}}
.ft{padding-bottom:96px}
"""
views = {"home": _main(INDEX), "request": _main(REQUEST), "about": _main(ABOUT), "tokushoho": _main(TOKUSHO)}
body = HEADER + "".join(f'<main class="view" id="v-{k}">{v}</main>' for k, v in views.items()) + FOOT
body = (body.replace('href="index.html#', 'href="#').replace('href="index.html"', 'href="#home"')
            .replace('href="request.html"', 'href="#request"').replace('href="about.html#', 'href="#')
            .replace('href="about.html"', 'href="#about"').replace('href="tokushoho.html"', 'href="#tokushoho"'))
body = re.sub(r'src="(img/[^"]+)"', _img, body)
bar = """<div class="fontbar" role="group" aria-label="フォントの比較">
  <span>フォント比較</span>
  <button type="button" id="fA" data-f="A">A LIFE STAND UP寄り</button>
  <button type="button" id="fB" data-f="B">B こどもS寄り</button>
  <button type="button" id="fC" data-f="C">C 今のサイト寄り</button>
</div>"""
js = """<script>
(function(){var R=document.documentElement;R.lang='ja';
function setF(f){R.setAttribute('data-font',f);document.querySelectorAll('.fontbar button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.f===f)});try{localStorage.setItem('osanpo-font',f)}catch(e){}}
var saved='A';try{saved=localStorage.getItem('osanpo-font')||'A'}catch(e){}
setF(saved);document.querySelectorAll('.fontbar button').forEach(function(b){b.addEventListener('click',function(){setF(b.dataset.f)})});
function route(){var h=(location.hash||'#home').slice(1)||'home';
 var t=document.getElementById('v-'+h)||document.getElementById(h);
 var v=t?(t.classList.contains('view')?t:t.closest('.view')):null;
 if(!v){v=document.getElementById('v-home');t=null}
 document.querySelectorAll('.view').forEach(function(e){e.classList.toggle('on',e===v)});
 requestAnimationFrame(function(){if(t&&!t.classList.contains('view')){t.scrollIntoView()}else{window.scrollTo(0,0)}})}
addEventListener('hashchange',route);route();})();
</script>"""
art = f"""<title>おさんぽ日和 リニューアル案</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS}" rel="stylesheet">
<style>{css}</style>
{body}
{bar}
{js}
"""
(ROOT / "artifact.html").write_text(art, encoding="utf-8")
print("wrote artifact.html", len(art.encode()) // 1024, "KB")
