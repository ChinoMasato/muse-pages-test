#!/usr/bin/env python3
src = open('/home/hatch/workspace/your_files/sotsugyo-20261124/index.html').read()
head = src.split('</style>')[0] + '</style>\n'
head = head.replace('<title>卒業制作｜2026.11.24｜ベータまで14日・GitHubを毎日動かす（4D）</title>',
                    '<title>ゲーム開発｜2026.12.04｜レジェンドの視点で直す（2D・3D）</title>')
# noindex メタはテンプレート側に既存（<meta name="robots" content="noindex, nofollow">）のため追加しない
tail = src[src.rfind('<script src="https://cdnjs.cloudflare.com/ajax/libs/reveal.js'):]

def S(id_, no, kick, title, lead, body, notes=""):
    n = f'\n<aside class="notes">{notes}</aside>' if notes else ''
    return f'''
<section id="{id_}">
<div class="kicker"><span class="no">{no}</span>{kick}</div>
<h2>{title}</h2>
<p class="lead">{lead}</p>
{body}{n}
</section>'''

slides = []

slides.append(f'''
<section id="title">
<p style="font-family:'DotGothic16',sans-serif;color:var(--main-color);font-size:.85em;letter-spacing:.12em;margin:0 0 .4em;width:100%;box-sizing:border-box;padding-right:min(38vw,17em);text-align:center">2026.12.04（金）1・2限　ゲーム開発（2D・3D）　担当：千野正登</p>
<div style="max-width:46em;width:100%">
<p style="color:#aab;margin:0 0 .2em">ゲーム開発（チーム制作）</p>
<h1 style="margin-bottom:.25em!important">レジェンドの視点で、直す。<br><span style="font-size:.62em;color:#fff;text-shadow:0 0 12px rgba(0,255,204,.5)">15人の物差しで見た指摘を、今日のうちに直して、動画で残す。</span></h1>
<div class="glass-card mint"><span class="t">今日の到達点</span><p>全26チームのゲームを、<b>レジェンドクリエイター15人の「考え方のクセ」を物差し</b>にしてチェックした資料がある。今日はそれを読み、<b>「まず直す1つ」から直して、報告して、最後に通し動画を提出する</b>ところまでを1周する。</p></div>
<div class="banner pink">直す対象は2系統：①資料の「まず直す1つ」　②ダメ出しループでまだ直っていない項目。</div>
</div>
<aside class="notes">今日の授業の全体像を最初に宣言する。資料は学生にとって初見なので、「あとで詳しく説明する」と予告してよい。ポイントは「読む→直す→報告→動画」までを今日1日で1周すること。</aside>
</section>''')

slides.append(S("flow","01","今日の流れ","1限は「決める」、2限は「直して残す」",
"2限の終わりには、全チームが通し動画を提出している状態にする。そこから逆算して動く。",
'''<div class="timeline-bar">
<div class="timeline-step"><div class="step-time">1限・前半</div><div class="step-name">資料の読み方<br>物差しを知る</div></div><div class="timeline-arrow">→</div>
<div class="timeline-step"><div class="step-time">1限・後半</div><div class="step-name">今日直すものを<br>確定する</div></div><div class="timeline-arrow">→</div>
<div class="timeline-step"><div class="step-time">2限・前半</div><div class="step-name">直す<br>相互試遊で確かめる</div></div><div class="timeline-arrow">→</div>
<div class="timeline-step"><div class="step-time">2限・後半</div><div class="step-name">報告する<br>通し動画を提出</div></div>
</div>
<div class="grid2">
<div class="glass-card mint"><span class="t">1限 ― 資料の読み方と、今日直すものの確定</span><p>この資料が何かを理解し、自チームのカードを読んで、今日直すものをチームで決める。ダメ出しの未修正も数える。</p></div>
<div class="glass-card pink"><span class="t">2限 ― 直す・試す・報告・動画提出</span><p>決めたものを直し、作っていない人に遊んでもらって確かめ、Slackに報告し、直した状態の通し動画を撮って提出する。</p></div>
</div>''',
"時間配分の目安。1限で「決める」が終わらないチームは2限の作業時間が削れるので、1限の終わりに確定を必ず確認する。"))

slides.append(S("about","02","この資料は何か","15人の物差しで、全26チームをチェックした結果",
"まず、この資料の正体をはっきりさせる。誰かの感想でも、先生の意見でもない。",
'''<div class="grid3">
<div class="glass-card mint"><span class="t">物差しは「考え方のクセ」</span><p>レジェンドクリエイター15人について、著作・講演・インタビューなどの<b>公開資料</b>から「何を大事にして、何を嫌うか」を読み取り、物差しにした。</p></div>
<div class="glass-card pink"><span class="t">本人の言葉ではない</span><p>本人がこの授業のために言ったことではない。「その人の考え方で見ると、ここが引っかかる」という<b>見方の再現</b>として読むこと。</p></div>
<div class="glass-card yel"><span class="t">資料ベースのチェック</span><p>判定の材料は、通し動画・GitHub・ダメ出し・Slack報告。<b>実際に遊んだ感触そのものは判定していない</b>。データ時点は 2026年12月3日 13:57。</p></div>
</div>
<div class="banner mint">資料はこちら（授業中ずっと開いておくこと）：<br><a href="https://chinomasato.github.io/muse-pages-test/game-dev-15perspectives-20261203/" target="_blank" rel="noopener" style="color:var(--main-color);text-decoration:underline;font-size:1.15em">chinomasato.github.io/muse-pages-test/game-dev-15perspectives-20261203/</a></div>''',
"URLを読み上げ、全員が開けたか確認する。本人の発言ではないこと、実プレイ判定ではないことは、誤解を防ぐために必ず口頭でも言う。"))

slides.append(S("rulers","03","物差しの例","「誰の目で見るか」で、見えるダメが変わる",
"15人全員を紹介はしない。今日よく出てくる4人だけ先に押さえる。残り11人も資料の中にいる。",
'''<div class="grid2">
<div class="glass-card mint"><span class="t">堀井雄二の物差し ― 導入で迷わせない</span><p>プレイヤーを迷子にせず、物語のレールに乗せて運べているか。チュートリアルと序盤の案内を厳しく見る。</p></div>
<div class="glass-card pink"><span class="t">宮本茂の物差し ― 説明なしで分かるか</span><p>初めて触る人の顔が見えているか。文字の説明を読まなくても、触って分かる作りになっているかを見る。</p></div>
<div class="glass-card yel"><span class="t">増田順一の物差し ― 音は標識</span><p>音は飾りではなく、「何が起きたか」を言葉なしで知らせる標識。無音や、音が役目を果たしていない場所を見る。</p></div>
<div class="glass-card"><span class="t" style="color:var(--yellow)">宮崎英高の物差し ― 罰は達成感から逆算</span><p>難しさや罰は、乗り越えた時の達成感から逆算して置くもの。理不尽な罰・重すぎるやり直しを見る。</p></div>
</div>
<p class="small">ほかに、桜井政博（核と駆け引き）・岩田聡（作る人を不安にさせない）・吉田直樹（立て直しの計画）・小島秀夫（テーマの一言）など、全部で15人の物差しがある。チームごとに、当たる物差しは違う。</p>''',
"4人の物差しは、5枚目の「全チーム共通の指摘」と対応していることを意識して話す。全員分を覚える必要はないと伝える。"))

slides.append(S("common","04","全体の傾向","全チームに共通して出た指摘",
"26チーム分のカードを通して読むと、同じ場所を指す指摘が何度も出てくる。今日の直しは、だいたいこの4つのどれか。",
'''<div class="grid2">
<div class="glass-card pink"><span class="t">① 導入・チュートリアルが足りない</span><p>資料のあるチームの<b>半数以上</b>で出た指摘。始まってすぐに何をすればいいか分からない、操作を覚える仕組みがない（堀井の物差し）。</p></div>
<div class="glass-card pink"><span class="t">② 説明が文章に頼りすぎ</span><p>文字だらけの説明・文字だけのチュートリアル・読めない小さな文字。「読ませる」のではなく「触って分かる」が足りない（宮本の物差し）。</p></div>
<div class="glass-card yel"><span class="t">③ 罰の設計が逆算できていない</span><p>失敗したら全部やり直し、最初の攻撃で即死、など。達成感から逆算されていない罰は、ただの意地悪になる（宮崎の物差し）。</p></div>
<div class="glass-card mint"><span class="t">④ 音が無い・音が標識になっていない</span><p>無音のチームが目立つ。取った・当たった・終わったが、音で分からない。手応えの提示不足とセットで出てくる（増田の物差し）。</p></div>
</div>
<div class="banner yel">裏を返すと、中身（仕組み・量）そのものが足りないチームは少数派。多くのチームは「中身はあるのに、初めての人が入れない・伝わらない」で止まっている。</div>''',
"「中身はあるのに伝わらない」が全体の結論。だから今日の直しは、大きな作り直しではなく入口まわりが中心になる、と伝えて学生の負担感を下げる。"))

slides.append(S("howto","05","カードの読み方","自チームのカードは、この順番で読む",
"カードは上から順に読むように作ってある。いきなり指摘の細部に入らないこと。",
'''<div class="glass-card mint"><ol class="steps">
<li><b>資料の状態</b> ― どの材料で判定したか。ここが「不足」のチームは、指摘以前に材料を出すことが課題</li>
<li><b>視点ごとの指摘</b> ― どの物差しで、どこが引っかかったか。根拠つきで書いてある</li>
<li><b>みんなが同じことを言っている点</b> ― 複数の物差しが同じ場所を指したら、それが最優先</li>
<li><b>意見が分かれた点</b> ― 物差しによって結論が違う場所。チームで議論して決める所</li>
<li><b>まず直す1つ</b> ― 今日、手を付けるのはここ。全部を一度に直そうとしない</li>
</ol></div>
<p class="small">資料ページでは、上部の絞り込み（全部／2D／3D／資料不足）とキーワード検索で、自分のチームのカードへすぐ行ける。</p>
<div class="banner mint">「まず直す1つ」は、指摘の中でいちばん効く1件という意味。ここが終わったら、次の指摘に進んでよい。</div>''',
"読み方を実演できるとよい（次の実例スライドで3D-08のカードの流れをなぞる）。資料の状態が「不足」のチームは、まず材料を出すことが先、と補足。"))

slides.append(S("good","06","良い実例","直して・報告すると、指摘が前に進む",
"昨日（12/3）の半日で、指摘→修正→報告の輪が実際に回った2チーム。何が起きたかを見る。",
'''<div class="grid2">
<div class="glass-card mint"><span class="t">3D-08『SHOGI BLINK』― 修正報告8件</span><p>前回の「まず直す1つ」だった「取った瞬間に得点が出る表示」は、Slackの報告とGitHubのPRの両方で対応が確認できた。他の7件も概ね対応済み。<b>指摘が消えたので、見る物差しが差し替わり</b>、次の「まず直す1つ」は「駒の見分け」に進んだ。</p></div>
<div class="glass-card mint"><span class="t">3D-06『GolfBlackhole』― 修正報告6件</span><p>壁越しスタックのバグ、引力とショットのボタン分離、バンカー減速の強化など6件が、報告とコードの一致で対応済み。残る課題は作品の中身ではなく、<b>「直した状態の通し動画を出す」</b>ことになった。</p></div>
</div>
<div class="banner pink">教訓：直しただけでは、チェックする側には伝わらない。「報告」と「コード」の両方がそろって、初めて「直った」と数えられる。</div>''',
"この2チームをほめる場面でもある。報告とコードの両方が必要、という基準を全チームに共有するのが主目的。「視点が差し替わる」＝進んだ証拠、と説明する。"))

slides.append(S("decide","07","今日直すものの決め方","直す対象は2系統、順番はこれ",
"今日直すものは、思いつきで決めない。下の順番で、上から順に手を付ける。",
'''<div class="grid2">
<div class="glass-card mint"><span class="t">① 資料の「まず直す1つ」</span><p>レジェンド視点の資料で、自チームのカードの最後に書いてある1件。複数の物差しが一致して選ばれた、今日いちばん効く直し。</p></div>
<div class="glass-card yel"><span class="t">② ダメ出しループの未修正</span><p>12/2のダメ出し（全276件）の中で、自チーム分でまだ直っていない項目。①が終わったら、こちらに進む。</p></div>
</div>
<div class="glass-card pink"><span class="t">②の中での優先順位</span><p>未修正の中では、<b>入口・分かりやすさに関わるもの</b>を先に（タイトル・遊び方の伝わり方・序盤で詰まる場所）。見た目や音の磨き込みは、その後。</p></div>''',
"順番を守ることが今日の規律。①を飛ばして好きな所から直し始めるチームが出たら声をかける。"))

slides.append(S("work1","08","1限の作業","1限の終わりまでに「今日直すもの」を確定する",
"作業は3つ。終わったチームから、2限を待たずに修正に入ってよい。",
'''<div class="glass-card mint"><ol class="steps">
<li><b>自チームのカードを読む</b> ― 読み方の順番どおりに。「まず直す1つ」を全員で確認する</li>
<li><b>ダメ出しの未修正を数える</b> ― #ゲーム開発 にある「ダメ出し修正タスク一覧（2D・3D）2026-12-03」で、自チーム分のダメ出しのうち、まだ直っていない項目が何件あるか数える</li>
<li><b>今日直すものを確定する</b> ― ①「まず直す1つ」＋②未修正から今日やる分を、チームで決めて書き出す</li>
</ol></div>
<div class="grid2">
<div class="glass-card pink"><span class="t">数える時の注意</span><p>「直したつもり」は未修正に数える。報告とコードの両方で確かめられるものだけが「直った」。</p></div>
<div class="glass-card yel"><span class="t">決められないチーム</span><p>意見が分かれた点で迷ったら、まず「まず直す1つ」だけは確定する。②の選定は2限の頭でよい。</p></div>
</div>
<div class="banner mint">ダメ出しが0件だった <b>2D-08・3D-01</b> は、数える項目がない。その分、自チームのカードの指摘と「まず直す1つ」に集中してよい。</div>''',
"巡回して「まず直す1つ言える？」と各チームに聞く。未修正の件数はチームごとに把握させる（後の報告で突き合わせる材料になる）。"))

slides.append(S("flow2","09","2限の流れ","直す → 試す → 報告 → 動画",
"2限は手を動かす時間。最後の動画提出までが今日の授業のうち。",
'''<div class="timeline-bar">
<div class="timeline-step"><div class="step-time">最初</div><div class="step-name">修正作業<br>決めた順番で直す</div></div><div class="timeline-arrow">→</div>
<div class="timeline-step"><div class="step-time">中盤</div><div class="step-name">相互試遊<br>初めての人に遊んでもらう</div></div><div class="timeline-arrow">→</div>
<div class="timeline-step"><div class="step-time">終盤</div><div class="step-name">Slackに報告<br>pushまで済ませる</div></div><div class="timeline-arrow">→</div>
<div class="timeline-step"><div class="step-time">最後</div><div class="step-name">通し動画を撮る<br>提出する</div></div>
</div>
<div class="banner mint">動画は「直した状態」で撮る。だから順番は、修正と報告が終わってから最後に撮るのが正解。</div>''',
"時間配分の目安を口頭で添える（例：修正に大半、試遊は短く、最後に報告と動画の時間を必ず残す）。動画を先に撮りたがるチームには、直した状態で撮る意味を説明する。"))

slides.append(S("playtest","10","相互試遊のやり方","作っていない人の「詰まり」が、いちばん正直な判定",
"直したら、隣のチームの人に遊んでもらう。作った側は、口を出さないのがルール。",
'''<div class="grid2">
<div class="glass-card mint"><span class="t">遊ぶ側のルール</span><ul>
<li>隣チームのゲームを、<b>説明を受けずに</b>遊ぶ</li>
<li>分からなくなった場所・辞めたくなった場所で、手を止める</li>
<li>詰まった場所だけをメモして、作った側に渡す</li></ul></div>
<div class="glass-card pink"><span class="t">作った側のルール</span><ul>
<li>操作方法を口で教えない。教えたくなったら、それが「伝わっていない証拠」</li>
<li>詰まった場所を言い訳しない。メモを受け取るだけ</li>
<li>もらったメモを、自チームのカードの指摘と照合する</li></ul></div>
</div>
<div class="banner yel">カードの指摘と、初見の人の詰まりが同じ場所だったら、その直しは正解に近い。違う場所で詰まったら、それが次の課題。</div>''',
"宮本の物差し（説明なしで分かるか）の実地版だと位置づける。時間が押したら、試遊は1チーム往復だけでも成立させる。"))

slides.append(S("report","11","報告の書き方","「タスク文コピー＋直しました」が形",
"報告先は、Slack <b>#ゲーム開発</b> チャンネルのスレッド「１２月３日　ゲーム開発　ダメ出し修正報告スレッド」。直したものはここに報告する。書き方の形は決まっている。",
'''<div class="grid2">
<div class="glass-card mint"><span class="t">形 ― この3点セット</span><ul>
<li>元のダメ出し（タスク）の文を、そのままコピーする</li>
<li>その後に「〜、直しました」と続ける</li>
<li>何をどう変えたかが分かるように、変更点も一言添える</li></ul></div>
<div class="glass-card pink"><span class="t">実例の型（3D-06・3D-08の報告から）</span><ul>
<li>「壁越しに吸い込まれてスタックする」→ 復帰処理を入れて直しました</li>
<li>「取った瞬間に得点が出ない」→ 得点ポップアップと持ち駒へ飛ぶ演出を入れて直しました</li>
<li>報告とGitHubのpushがそろって、初めて「直った」と数える</li></ul></div>
</div>
<div class="banner pink">現状、修正報告が回っているのは3チームだけ。今日は全チームが、最低1件はこの形で報告するところまで行く。</div>''',
"報告は自己申告で、コードが裏付けになる、という前スライドの基準とセットで話す。スレッドの場所を口頭で再確認する。"))

slides.append(S("video","12","最後に ― 通し動画の提出","全チーム必須。これが次のチェックの材料になる",
"今日の締めは動画。直した状態を、1本の通し動画にして提出する。",
'''<div class="grid3">
<div class="glass-card mint"><span class="t">撮り方</span><p><b>タイトル画面から、クリア（またはゲームオーバー）まで1周</b>を通して撮る。編集でごまかさない。詰まった所も含めて、そのまま。</p></div>
<div class="glass-card yel"><span class="t">提出先</span><p>ドライブの<b>「ゲーム開発 通し動画 2026-11-27」</b>フォルダの、自チームの場所へ入れる。</p></div>
<div class="glass-card pink"><span class="t">なぜ必須か</span><p>この動画が、<b>次のチェックの判定材料</b>になる。「直しました」の報告と動画がそろえば、次の資料では指摘が消えて、物差しが差し替わる。</p></div>
</div>
<div class="banner mint">現在の提出は 24／26チーム。今日の終わりには 26／26 にする。</div>''',
"データ時点（12/3 13:57）で24/26、未提出は2D-01と3D-11。撮り方の基準は前回と同じ（タイトルから1周、編集でごまかさない）。"))

slides.append(S("late","13","案内 ― 2D-01・3D-11へ","この2チームは、今日の最優先が違う",
"指摘を直す以前に、チェックする材料がない状態を今日で終わらせる。",
'''<div class="grid2">
<div class="glass-card pink"><span class="t">2D-01『ローグライターズ「形容の塔」』</span><p>通し動画が未提出で、リポジトリも 11/27 から止まっている。今日は<b>今の状態の通し動画を1本撮って提出する</b>ことが最優先。あわせて「どこまで出来ていて、何が残っているか」を数行で添えると、次の相談が一気に具体的になる。</p></div>
<div class="glass-card pink"><span class="t">3D-11『ELDEN MINI』</span><p>「動かせて敵と戦える」ところまでは来ているが、通し動画は未提出のまま。今日は<b>その動く状態を、タイトルから通して撮って提出する</b>ことが最優先。素材は多いのに勝敗のルールが見えない、という指摘に答えるのは、その動画から。</p></div>
</div>
<div class="banner yel">動画が出れば、次のチェックでは作品の中身の話ができる。出ない限り、指摘は「材料がない」のままになる。</div>''',
"この2チームには個別に声をかける前提で話す。責める調子ではなく、「動画1本で状況が変わる」ことを強調する。"))

slides.append(S("close","14","今日の提出チェック","終わりに、全チームで3点を確認する",
"今日の成果は、この3点がそろったかどうかで測る。",
'''<div class="glass-card mint"><ul class="checks">
<li>直した内容を GitHub に push した</li>
<li>修正報告スレッドに「タスク文コピー＋直しました」の形で報告した</li>
<li>直した状態の通し動画を、提出フォルダに入れた</li>
</ul></div>
<div class="grid2">
<div class="glass-card pink"><span class="t">1つでも欠けたら</span><p>「直した」ことにはならない。報告だけ・コードだけ・動画だけでは、次回のチェックで「直った」と数えられない。</p></div>
<div class="glass-card yel"><span class="t">次回は</span><p>今日の報告と動画をもとに、資料を更新して再チェックする。直った指摘は消え、新しい物差しで次の指摘が出る。</p></div>
</div>''',
"終了前に3点を声に出して確認させる。欠けたチームは、その場で何が残っているか言える状態にして終わる。"))

html = head + '\n</head>\n<body>\n<button id="backbtn" class="backbtn" type="button" hidden>◀ 戻る</button>\n<nav class="quicknav"><a href="#/flow">🕐 今日の流れ</a><a href="#/decide">🎯 直すものの決め方</a><a href="#/video">🎬 通し動画</a><a href="#/close">✅ 提出チェック</a></nav>\n<div class="reveal">\n<div class="slides">\n' + '\n'.join(slides) + '\n</div>\n</div>\n<script src="https://cdnjs.cloudflare.com/ajax/libs/reveal.js/4.5.0/reveal.min.js"></script>\n' + tail
open('/home/hatch/workspace/your_files/game-dev-20261204/index.html','w').write(html)
print("sections", html.count('<section'))
print("notes", html.count('<aside class="notes">'))
print("bytes", len(html.encode()))
