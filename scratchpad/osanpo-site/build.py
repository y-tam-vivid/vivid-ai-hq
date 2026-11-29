#!/usr/bin/env python3
"""おさんぽ日和 新サイト（独自ドメイン案）の生成スクリプト。
共通の値（メール・URL）はここだけで直す → python3 build.py で site/ を書き直す。"""
from pathlib import Path

OUT = Path(__file__).parent / "site"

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

def insta_link(cls=""):
    if INSTAGRAM:
        return f'<a href="{INSTAGRAM}" target="_blank" rel="noopener" {cls}>'
    return f'<a href="#" aria-disabled="true" {cls}>'

def head(title, desc, path):
    return f"""<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:locale" content="ja_JP">
<meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700&family=Zen+Maru+Gothic:wght@500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="hd"><div class="wrap">
  <a class="logo" href="index.html"><img src="img/logo.jpg" alt=""><span><small>こども料理教室・アレルギー対応レシピ</small>おさんぽ日和</span></a>
  <nav class="nav">
    <a href="index.html#pillars">活動</a>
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
      <p style="margin:0 0 8px">すべての人に「食のたのしさ」を。<br>グルテンフリー・アレルギー対応の子どもお料理教室と、食育講座・レシピ開発。</p>
      <p style="margin:0">大阪府松原市</p>
    </div>
    <div>
      <h4>活動</h4>
      <ul>
        <li><a href="index.html#apply">子どもお料理教室</a></li>
        <li><a href="request.html">講師依頼（法人・園・学校）</a></li>
        <li><a href="{TABECAEKKO}" target="_blank" rel="noopener">たべかえっこ（アレルギー代用レシピ）</a></li>
      </ul>
    </div>
    <div>
      <h4>おさんぽ日和について</h4>
      <ul>
        <li><a href="about.html">プロフィール</a></li>
        <li><a href="about.html#philosophy">経営理念</a></li>
        <li><a href="tokushoho.html">特定商取引法に基づく表記</a></li>
        <li><a href="mailto:{EMAIL}">メールでのお問い合わせ</a></li>
      </ul>
    </div>
  </div>
  <p class="copy">© おさんぽ日和</p>
</div></footer>
</body>
</html>
"""

# ======================= ホーム =======================
INDEX = head("おさんぽ日和｜グルテンフリー・アレルギー対応の子どもお料理教室（大阪）",
             "すべての人に「食のたのしさ」を。大阪・平野のグルテンフリー・アレルギー対応の子どもお料理教室「おうちシェフ」、園・学校・法人向けの食育講座、給食の献立から代わりのレシピを探せる「たべかえっこ」。", "index.html") + f"""
<main>
<!-- 1. ファーストビュー -->
<section class="hero">
  <img class="hero-photo" src="img/hero.jpg" alt="親子で笑顔でおやつを囲む様子">
  <div class="hero-copy">
    <span class="tag">グルテンフリー・アレルギー対応の子どもお料理教室</span>
    <h1>すべての人に<em>「食のたのしさ」</em>を。</h1>
    <p class="lead">アレルギーがあっても、同じテーブルで「おいしいね」と言える毎日を。<br>学校栄養士の経験をもつ講師が、子どもと一緒に料理をつくります。</p>
    <div class="btns">
      <a class="btn btn-main" href="#apply">教室に申し込む</a>
      <a class="btn btn-sub" href="#tabecaekko">アレルギーのレシピを探す</a>
    </div>
  </div>
</section>

<!-- 2. 共感 -->
<section class="alt"><div class="wrap">
  <p class="sec-en">FOR PARENTS</p>
  <h2 class="sec-title">こんなこと、ありませんか？</h2>
  <p class="sec-lead">アレルギーのある子のごはんづくりは、毎日のことだからこそ悩みがつきません。</p>
  <div class="voices">
    <div class="voice"><p>給食の献立表を見るたびに、<br>「代わりに何をつくろう」と考えてしまう。</p></div>
    <div class="voice"><p>みんなと同じものを食べられない子どもに、<br>どう声をかけたらいいかわからない。</p></div>
    <div class="voice"><p>料理教室に行かせたいけれど、<br>アレルギーのことを相談できる場所がない。</p></div>
  </div>
  <p class="answer maru">おさんぽ日和は、娘のグルテン過敏症をきっかけに<br>グルテンフリーのお料理教室をはじめました。<br>同じ悩みをもつご家庭の「食べられる」を、いっしょに増やしていきます。</p>
</div></section>

<!-- 3. 理念 -->
<section><div class="wrap">
  <div class="philo">
    <p class="sec-en">PHILOSOPHY</p>
    <h2 class="sec-title">わたしたちの想い</h2>
    <p class="big maru">「つくること」「たべること」を通して<br>自然と感謝し、笑顔あふれる社会に。</p>
    <ul class="values">
      <li><b>01</b>「私でも食べられる」という可能性を届け、子どもたちの夢を広げます</li>
      <li><b>02</b>食を通して創造力と思いやりを育み、自ら考え行動できる場をつくります</li>
      <li><b>03</b>どんなときも「思いやりと美味しさ」を届けます</li>
    </ul>
    <p style="margin-top:20px"><a href="about.html#philosophy">経営理念をすべて読む →</a></p>
  </div>
</div></section>

<!-- 4. 3本柱 -->
<section class="sage" id="pillars"><div class="wrap">
  <p class="sec-en">WHAT WE DO</p>
  <h2 class="sec-title">おさんぽ日和の3つの活動</h2>
  <p class="sec-lead">子どもの「つくる」「たべる」を、教室・講座・レシピの3つの方向から支えています。</p>
  <div class="pillars">
    <article class="pillar">
      <div class="ph">写真：おうちシェフのレッスン</div>
      <div class="body">
        <span class="num">01</span>
        <h3>子どもお料理教室</h3>
        <p class="for">4歳〜小学生のお子さまと保護者の方へ</p>
        <p>レシピのないお料理教室「おうちシェフ」。グルテンフリーで、アレルギーに配慮したメニューを子ども自身がつくり、盛りつけ・片付けまで行います。</p>
        <a class="btn btn-main" href="#apply">日程・料金を見る</a>
      </div>
    </article>
    <article class="pillar">
      <div class="ph">写真：園・学校での食育講座</div>
      <div class="body">
        <span class="num">02</span>
        <h3>講師依頼</h3>
        <p class="for">法人・幼稚園・保育園・学校の方へ</p>
        <p>保護者向けの食育講座、親子教室、先生向けの講座、法人向けの健康管理セミナーなど。目的に合わせて内容をご提案します。</p>
        <a class="btn btn-sub" href="request.html">講師依頼について</a>
      </div>
    </article>
    <article class="pillar">
      <div class="ph">画面：たべかえっこ</div>
      <div class="body">
        <span class="num">03</span>
        <h3>アレルギー対応レシピ</h3>
        <p class="for">給食の献立で悩む保護者の方へ</p>
        <p>給食の献立名を入れるだけで、小麦・卵・乳・大豆を使わない「代わりレシピ」が見つかる「たべかえっこ」をご案内しています。</p>
        <a class="btn btn-sub" href="#tabecaekko">たべかえっことは</a>
      </div>
    </article>
  </div>
</div></section>

<!-- 5. たべかえっこ -->
<section id="tabecaekko"><div class="wrap">
  <p class="sec-en">TRY IT</p>
  <h2 class="sec-title">献立名を入れるだけ。代わりのレシピが見つかる</h2>
  <p class="sec-lead">こんなサービスもあります。給食と同じメニューを、おうちでも安心して。</p>
  <div class="app">
    <div>
      <span class="badge">試作版を公開中</span>
      <h3 class="maru">たべかえっこ</h3>
      <p style="margin:0;color:var(--sub)">給食メニューのアレルギー代用レシピ</p>
      <ol class="steps">
        <li>給食の献立表にある料理名を入れる<br><small style="color:var(--sub)">例：クリームシチュー、から揚げ、蒸しパン</small></li>
        <li>避けたいものを選ぶ（小麦・卵・乳・大豆から複数選べます）</li>
        <li>使わずにつくれる「代わりレシピ」が表示されます</li>
      </ol>
      <a class="btn btn-main" href="{TABECAEKKO}" target="_blank" rel="noopener">たべかえっこを使ってみる</a>
    </div>
    <div class="demo" aria-hidden="true">
      <div class="field">クリームシチュー</div>
      <div class="chips"><span class="chip on">小麦</span><span class="chip">卵</span><span class="chip on">乳</span><span class="chip">大豆</span></div>
      <div class="result"><b>代わりレシピ</b><br>米粉と豆乳でつくる、とろとろシチュー …</div>
      <p class="note">※画面はイメージです。対応しているのは現在、小麦・卵・乳・大豆の4品目です。レシピは調理の参考としてお使いください。アレルギーの治療方針は医師にご相談のうえ、園・学校とご協議ください。</p>
    </div>
  </div>
</div></section>

<!-- 6. 実績・本 -->
<section class="alt"><div class="wrap">
  <p class="sec-en">ACHIEVEMENTS</p>
  <h2 class="sec-title">実績・レシピ本</h2>
  <p class="sec-lead">レシピコンテストの受賞や、雑誌・新聞への掲載。レシピは本やKindleでもお届けしています。</p>
  <div class="ach">
    <ul class="timeline">
      <li><b>2017</b>食物アレルギーレシピコンテスト 受賞</li>
      <li><b>2018</b>『栄養と料理』（6月号）掲載</li>
      <li><b>2019</b>第二回ライスジュレレシピコンテスト 受賞</li>
      <li><b>2020</b>朝日新聞「なにわびと」掲載</li>
      <li><b>2021</b>「ひらのの巻」掲載／コープこうべステーション掲載</li>
      <li><b>2024</b>「ええやんRINRI」紹介</li>
    </ul>
    <div class="books">
      <a class="book" href="{KINDLE}" target="_blank" rel="noopener">
        <span class="cover">Kindle</span>
        <span><small>Kindle（電子書籍）</small><b>おさんぽ日和 ３歳の娘と、パン教室の先生だった私のグルテンフリーライフ</b><small>Amazonで見る →</small></span>
      </a>
      <a class="book" href="{RECIPE_BOOK}" target="_blank" rel="noopener">
        <span class="cover g">レシピ本</span>
        <span><small>レシピ本</small><b><span class="todo">書名を確認中</span></b><small>オンラインストアで見る →</small></span>
      </a>
      <a class="book" href="{NOTE_MAGAZINE}" target="_blank" rel="noopener">
        <span class="cover n">note</span>
        <span><small>noteマガジン</small><b>学校給食に使えるレシピ集</b><small>noteで読む →</small></span>
      </a>
    </div>
  </div>
</div></section>

<!-- 7. 申込・問い合わせ -->
<section id="apply"><div class="wrap">
  <p class="sec-en">CONTACT</p>
  <h2 class="sec-title">お申し込み・お問い合わせ</h2>
  <p class="sec-lead">保護者の方と、法人・園・学校の方で窓口を分けています。</p>
  <div class="apply">
    <div class="card parent">
      <h3>子どもお料理教室「おうちシェフ」</h3>
      <p class="for">保護者の方へ</p>
      <table class="info">
        <tr><th>対象</th><td>4歳〜小学生（中学生も一緒に参加できます）</td></tr>
        <tr><th>会場</th><td>平野校：クレオ大阪南（大阪市平野区）<br><small>地下鉄谷町線「喜連瓜破駅」から徒歩約2〜5分・駐車場なし</small></td></tr>
        <tr><th>日程</th><td>原則 第2土曜日<br>午前 10:00〜12:00／スイーツ専科 12:30〜14:00／午後 15:00〜17:00<br><small>会場の都合で第3土曜・日曜・祝日になることがあります</small></td></tr>
        <tr><th>料金</th><td>お料理 3,000円／スイーツ 3,500円<br>登録料 1,000円（次年度から500円）<br>体験レッスン 2,800円（登録料なし・ご紹介の方は2,300円）</td></tr>
        <tr><th>持ち物</th><td>タオル・エプロン・三角巾・水筒・お箸セット</td></tr>
        <tr><th>アレルギー</th><td>7大アレルゲンの除去が基本です（会場の設備上、微量の混入の可能性があります）。事前にご相談ください。</td></tr>
      </table>
      <div class="btns">
        <a class="btn btn-main" href="{FORM_CLASS}" target="_blank" rel="noopener">フォームで申し込む</a>
        <a class="btn btn-sage" href="{LINE_CLASS}" target="_blank" rel="noopener">LINEで相談する</a>
      </div>
      <p class="note">24時間以内にお返事します。当日のお休みは朝9時までにご連絡ください（ご連絡なしのキャンセルは1,500円をいただいています）。</p>
    </div>
    <div class="card corp">
      <h3>講師のご依頼</h3>
      <p class="for">法人・幼稚園・保育園・学校の方へ</p>
      <p>保護者向けの食育講座、親子教室、先生向けの講座、法人向けの健康管理セミナー、レシピ開発などをお受けしています。</p>
      <ul style="padding-left:1.2em;margin:0 0 18px">
        <li>目的に合わせた講座内容のご提案</li>
        <li>「こんな講座をお願いしたい」というご相談も可能</li>
        <li>費用は講師料＋往復交通費（料理の場合は材料費が別途）</li>
      </ul>
      <div class="btns">
        <a class="btn btn-sub" href="request.html">講座の内容と流れを見る</a>
        <a class="btn btn-sage" href="{FORM_REQUEST}" target="_blank" rel="noopener">依頼フォームへ</a>
      </div>
    </div>
  </div>
</div></section>

<!-- 8. 発信 -->
<section class="alt"><div class="wrap">
  <p class="sec-en">FOLLOW</p>
  <h2 class="sec-title">日々の発信</h2>
  <p class="sec-lead">教室の様子やレシピを発信しています。</p>
  <div class="media">
    {insta_link()}<span class="k">INSTAGRAM</span><b>教室の様子・季節のレシピ</b><small>{"Instagramを見る →" if INSTAGRAM else "準備中"}</small></a>
    <a href="{NOTE_MAGAZINE}" target="_blank" rel="noopener"><span class="k">NOTE MAGAZINE</span><b>学校給食に使えるレシピ集</b><small>noteで読む →</small></a>
  </div>
</div></section>
</main>
""" + FOOT

# ======================= 講師依頼 =======================
REQUEST = head("講師依頼（法人・幼稚園・保育園・学校の方へ）｜おさんぽ日和",
               "食育講座・親子料理教室・先生向け講座・法人向け健康管理セミナー・レシピ開発のご依頼。学校栄養士の経験をもつ講師が、目的に合わせて内容をご提案します。", "request.html") + f"""
<main>
<div class="page-hero"><div class="wrap">
  <p class="crumb"><a href="index.html">ホーム</a> ／ 講師依頼</p>
  <h1>法人・園・学校の方へ</h1>
  <p>食育講座・親子教室・セミナー・レシピ開発のご依頼をお受けしています。学校給食や高齢者施設の栄養士として働いてきた経験をもとに、目的に合わせた内容をご提案します。</p>
</div></div>
<section><div class="wrap prose">
  <h2>お受けしている内容</h2>
  <div class="grid2">
    <div class="item"><b>保護者向けの食育講座</b>子どもの体調を整える食事、好き嫌いとの付き合い方など</div>
    <div class="item"><b>親子料理教室</b>園や学校の行事として、親子でつくる料理・おやつのレッスン</div>
    <div class="item"><b>先生向けの講座</b>食育の考え方を、現場で使える形でお伝えします</div>
    <div class="item"><b>行事・イベント</b>味噌づくりの監修、卒業イベントのレッスンなど</div>
    <div class="item"><b>懇談会のプチ講座</b>保護者懇談会のなかで15分ほどの食育のお話</div>
    <div class="item"><b>法人向け</b>健康管理セミナー、グルテンフリー・アレルギー対応のレシピ開発</div>
  </div>
  <p>企画書をお送りしますので、目的に合うものをお選びください。「こんな講座をお願いしたい」というご相談もお受けします。</p>

  <h2>これまでの講座の例</h2>
  <ul>
    <li>免疫力をつけよう 〜風邪に負けない身体をつくる〜</li>
    <li>やってみよう時短テク 〜コンロ1個、レンジなしでも20分で晩ごはん〜</li>
    <li>夏休みは、親子でお料理をしよう 〜子どもたちの生きる力を育てるために〜</li>
    <li>好き嫌い、あってもいいの？ダメなの？</li>
    <li>いただきます、してますか？</li>
    <li>親子でつくろう！カラフル白玉</li>
  </ul>

  <h2>費用</h2>
  <p>講師料＋往復交通費です。料理教室の場合は、別途材料費をいただきます。内容・人数・時間をうかがってお見積りします。</p>

  <h2>ご依頼の流れ</h2>
  <ol class="flow">
    <li>フォームからご相談（日時・人数・ご希望の内容）</li>
    <li>費用・日時・講座の内容をすり合わせ</li>
    <li>内容の決定・ご契約</li>
    <li>配布物の作成（印刷・配布・回収はご依頼先でお願いしています）</li>
    <li>講座の開催・感想の共有</li>
  </ol>

  <h2>講師</h2>
  <div class="profile">
    <div class="ph round">写真：講師</div>
    <div>
      <p style="margin-top:0"><b class="maru" style="font-size:20px">冨井 聖子</b>（おさんぽ日和 代表）</p>
      <p>栄養士・調理師・製菓衛生士・フードスペシャリスト・幼児食アドバイザーなど、食と運動に関する資格をもつ。学校給食や高齢者施設の栄養士を経て、2016年に独立。娘のグルテン過敏症をきっかけに、グルテンフリーのお料理教室をはじめる。</p>
      <p><a href="about.html">プロフィールをくわしく見る →</a></p>
    </div>
  </div>

  <div class="card corp" style="margin-top:48px;text-align:center">
    <h3>講師のご依頼・ご相談</h3>
    <p class="for">法人・幼稚園・保育園・学校の方へ</p>
    <div class="btns" style="justify-content:center">
      <a class="btn btn-main" href="{FORM_REQUEST}" target="_blank" rel="noopener">依頼フォームへ</a>
      <a class="btn btn-sub" href="mailto:{EMAIL}">メールで問い合わせる</a>
    </div>
  </div>
</div></section>
</main>
""" + FOOT

# ======================= プロフィール・経営理念 =======================
ABOUT = head("プロフィール・経営理念｜おさんぽ日和",
             "おさんぽ日和 代表・冨井聖子のプロフィールと経営理念。栄養士・調理師・製菓衛生士。グルテンフリー・アレルギー対応の子どもお料理教室を大阪で開いています。", "about.html") + f"""
<main>
<div class="page-hero"><div class="wrap">
  <p class="crumb"><a href="index.html">ホーム</a> ／ プロフィール・経営理念</p>
  <h1>おさんぽ日和について</h1>
  <p>すべての人に「食のたのしさ」を。食をコーディネートしています。</p>
</div></div>
<section><div class="wrap prose">
  <h2>プロフィール</h2>
  <div class="profile">
    <div class="ph round">写真：講師</div>
    <div>
      <p style="margin-top:0"><b class="maru" style="font-size:20px">冨井 聖子</b>（おさんぽ日和 代表）</p>
      <p><b>資格</b>　栄養士、調理師、製菓衛生士、フードスペシャリスト、幼児食アドバイザー、健康運動実践指導士 など</p>
      <p>大学の農学部から調理の道を志して進路を変え、短期大学の食物栄養学科で栄養士に。夜間の調理師学校と製菓衛生師の課程にも通う。学校給食や高齢者施設の栄養士として働いたのち、2016年に開業。</p>
      <p>育休中にママ友向けのレッスンを始め、パン教室を開く。娘が3歳の誕生日を過ぎたころにグルテン過敏症がわかり、パン教室をグルテンフリーのお料理教室に生まれ変わらせた。</p>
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
  <ul class="timeline">
    <li><b>2017</b>食物アレルギーレシピコンテスト 受賞</li>
    <li><b>2018</b>『栄養と料理』（6月号）掲載</li>
    <li><b>2019</b>第二回ライスジュレレシピコンテスト 受賞</li>
    <li><b>2020</b>朝日新聞「なにわびと」掲載（9月）</li>
    <li><b>2021</b>「ひらのの巻」掲載（1月）／コープこうべステーション掲載（6・7月）</li>
    <li><b>2024</b>「ええやんRINRI」紹介（3月）</li>
  </ul>

  <h2 id="philosophy">経営理念</h2>
  <p><b>vision</b><br><span class="maru" style="font-size:20px">すべての人に「食のたのしさ」を。</span></p>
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
""" + FOOT

# ======================= 特商法 =======================
TOKUSHO = head("特定商取引法に基づく表記｜おさんぽ日和",
               "おさんぽ日和の特定商取引法に基づく表記。", "tokushoho.html") + f"""
<main>
<div class="page-hero"><div class="wrap">
  <p class="crumb"><a href="index.html">ホーム</a> ／ 特定商取引法に基づく表記</p>
  <h1>特定商取引法に基づく表記</h1>
</div></div>
<section><div class="wrap prose">
  <table class="legal">
    <tr><th>販売事業者名</th><td>おさんぽ日和（おさんぽびより）</td></tr>
    <tr><th>代表者</th><td>冨井 聖子</td></tr>
    <tr><th>所在地</th><td>〒580-0001 大阪府松原市若林<br><small>番地以降は、下記メールアドレスへご請求いただければ遅滞なく開示します。</small></td></tr>
    <tr><th>電話番号</th><td>080-1298-1670（受付：月〜金 10:00〜16:00）</td></tr>
    <tr><th>メールアドレス</th><td><a href="mailto:{EMAIL}">{EMAIL}</a></td></tr>
    <tr><th>販売価格</th><td>各講座・商品のお申し込み画面に表示（消費税は外税）</td></tr>
    <tr><th>お支払い方法</th><td>クレジットカード、銀行振込、決済代行会社の定める方法</td></tr>
    <tr><th>引渡し時期</th><td>決済完了後24時間以内にメールでご案内します</td></tr>
    <tr><th>返品・キャンセル</th><td>対面・リアルタイムのレッスン：お申し込みから1週間以内にご連絡ください。開催14日前からは各講座に記載のキャンセル料がかかります。<br>動画レッスン：商品の性質上、不良品を除き返品はお受けできません。</td></tr>
    <tr><th>主催者都合の中止</th><td>振替日程、または動画での振替にてご対応します。</td></tr>
  </table>
</div></section>
</main>
""" + FOOT

pages = {"index.html": INDEX, "request.html": REQUEST, "about.html": ABOUT, "tokushoho.html": TOKUSHO}
OUT.mkdir(exist_ok=True)
for name, html in pages.items():
    (OUT / name).write_text(html, encoding="utf-8")
print("wrote", ", ".join(pages))

# ======================= 確認用：1ファイル版（Artifact） =======================
import re, base64
def _main(html):
    return re.search(r"<main>(.*)</main>", html, re.S).group(1)
def _b64(p, mime):
    return f"data:{mime};base64," + base64.b64encode(Path(p).read_bytes()).decode()
css = (OUT / "style.css").read_text(encoding="utf-8")
css = css.replace("position:sticky;top:0;", "position:sticky;top:env(safe-area-inset-top,0px);")
css += "\nbody{background:var(--bg)}.view{display:none}.view.on{display:block}\n"
views = {"home": _main(INDEX), "request": _main(REQUEST), "about": _main(ABOUT), "tokushoho": _main(TOKUSHO)}
hdr = re.search(r"(<header.*?</header>)", INDEX, re.S).group(1)
ftr = re.search(r"(<footer.*?</footer>)", INDEX, re.S).group(1)
body = hdr + "".join(f'<main class="view" id="v-{k}" data-view="{k}">{v}</main>' for k, v in views.items()) + ftr
body = (body.replace('href="index.html#', 'href="#').replace('href="index.html"', 'href="#home"')
            .replace('href="request.html"', 'href="#request"').replace('href="about.html#', 'href="#')
            .replace('href="about.html"', 'href="#about"').replace('href="tokushoho.html"', 'href="#tokushoho"'))
body = body.replace('src="img/hero.jpg"', f'src="{_b64("/tmp/claude-0/hero_s.jpg","image/jpeg")}"')
body = body.replace('src="img/logo.jpg"', f'src="{_b64(OUT/"img/logo.jpg","image/jpeg")}"')
js = """<script>
function route(){var h=(location.hash||'#home').slice(1)||'home';
 var t=document.getElementById('v-'+h)||document.getElementById(h);
 var v=t?(t.classList.contains('view')?t:t.closest('.view')):document.getElementById('v-home');
 if(!v){v=document.getElementById('v-home');t=null}
 document.querySelectorAll('.view').forEach(function(e){e.classList.toggle('on',e===v)});
 if(t&&!t.classList.contains('view')){t.scrollIntoView()}else{window.scrollTo(0,0)}}
document.documentElement.lang='ja';addEventListener('hashchange',route);route();
</script>"""
art = f"""<title>おさんぽ日和 リニューアル案</title>
<meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700&family=Zen+Maru+Gothic:wght@500;700&display=swap" rel="stylesheet">
<style>{css}</style>
<div lang="ja">{body}</div>
{js}
"""
(Path(__file__).parent / "artifact.html").write_text(art, encoding="utf-8")
print("wrote artifact.html", len(art.encode()) // 1024, "KB")
