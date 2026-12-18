"""第10週（頭痛）の見出し画像 ec_*.png と図 fig_*.png を作る（w5 の部品を使う）
使い方: python3 assets/w10/make_images.py
"""
import pathlib, importlib.util
from playwright.sync_api import sync_playwright

OUT = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location('w5', OUT.parent / 'w5' / 'make_images.py')
w5 = importlib.util.module_from_spec(spec); spec.loader.exec_module(w5)
ec_html, fig_html, box, bars, cards = w5.ec_html, w5.fig_html, w5.box, w5.bars, w5.cards
INK, ORANGE, YEL, BEIGE, GRAY = w5.INK, w5.ORANGE, w5.YEL, w5.BEIGE, w5.GRAY
RED = '#e07f72'; BLUE = '#7fa7d9'

EC = [
 ('64', '64日目', '先に聞く', 'いつもと同じ頭痛か', '「頭痛のとき、<br>首をもんでいいですか？」', 301),
 ('65', '65日目', '材料を集める', 'タイプを決めるのは医師', '「私の頭痛って、<br>何タイプなんですか？」', 300),
 ('66', '66日目', '首と頭痛', 'どちらが先かは、まだわからない', '「首がこってるから、<br>頭が痛いんですか？」', 299),
 ('67', '67日目', '数える', '痛み止めを飲んだ日', '「痛み止め、今月何回飲んだかな」<br>頭痛薬の日数を数える', 298),
 ('68', '68日目', '週3回40分', '運動も、選択肢の1つ', '「頭痛持ちでも、<br>運動していいんですか？」', 297),
 ('69', '69日目', '1枚にする', '聞く・記録する・数える・選ぶ', '頭痛のお客様が来たら。<br>受診のサインから運動まで', 296),
 ('70', '70日目', '10週間目', 'さわる前に、聞く', 'ミサキの記録　10週間目<br>「さわる前に、聞く」', 295),
 ('n1', '受診のサイン10', 'いつもと同じ？', '危ない頭痛を先に確かめる', '頭痛は<br>「いつもと同じか」を最初に聞く', None),
 ('n2', '測り方10', 'カレンダー', '1か月の記録と6つの質問', '頭痛は「1か月のカレンダー」と<br>「6つの質問」で見る', None),
 ('n3', '筋肉の図鑑', '首のロープ', '首を斜めに走る', '胸鎖乳突筋（きょうさにゅうとつきん）', None),
 ('n4', '伝え方10', '言いかえる', '「首のこりが原因ですね」と言わない', '頭痛のお客様に、<br>つい言ってしまう4つの言葉', None),
 ('n5', '筋肉の図鑑', 'つなぎ目', '頭と首のあいだの小さな筋肉', '後頭下筋群（こうとうかきんぐん）', None),
 ('n6', '一般の方向け10', 'もんでいい？', '研究でわかっていること', '頭痛のとき、<br>首をもんでもいいの？', None),
]

def flags():
    return cards([('突然', '今までにない激しい頭痛'), ('神経の症状', 'しびれ・言葉が出にくい・意識がぼんやり'), ('熱', '熱など全身の症状'), ('頭を打った', 'そのあとから始まった'), ('変わった', '最近始まった・様子が変わった'), ('薬', '痛み止めの使いすぎ・新しい薬')])

def two_types():
    rows = [('続く時間', '4〜72時間', '30分〜7日'), ('場所', '片側が多い', '両側が多い'), ('痛み方', 'ずきずき', '締めつけ'), ('動くと', '悪化する', '悪化しない'), ('吐き気', 'あることが多い', 'ない')]
    head = f'<tr><th></th><th style="padding:10px;font-size:21px;background:{INK};color:white">片頭痛</th><th style="padding:10px;font-size:21px;background:{GRAY};color:white">緊張型頭痛</th></tr>'
    body = ''.join(f'<tr><td style="padding:10px 12px;font-size:20px;font-weight:700">{a}</td><td style="padding:10px;font-size:20px;text-align:center">{b}</td><td style="padding:10px;font-size:20px;text-align:center">{c}</td></tr>' for a, b, c in rows)
    return f'<table style="border-collapse:collapse;background:{BEIGE};width:100%">{head}{body}</table><div class="small" style="margin-top:10px">ICHD-3 の基準をもとに簡単にした表（診断は医師が行う）</div>'

def calendar():
    days = ''.join(f'<div style="width:52px;height:52px;border:1px solid #d8d4ca;border-radius:6px;font-size:14px;padding:3px;position:relative;background:white">{d}' + (f'<div style="position:absolute;left:14px;top:20px;width:22px;height:22px;border-radius:11px;background:{RED}"></div>' if d in (3,4,8,11,12,15,18,19,22,25,26) else '') + (f'<div style="position:absolute;right:3px;bottom:2px;font-size:13px;font-weight:900;color:{ORANGE}">薬</div>' if d in (4,11,12,18,19,25) else '') + '</div>' for d in range(1, 29))
    return f'<div style="display:flex;flex-wrap:wrap;gap:6px;width:400px">{days}</div><div class="small" style="margin-top:10px">赤丸＝頭痛があった日／薬＝痛み止めを飲んだ日（例）</div>'

def neck():
    return f'''<svg width="520" height="360" viewBox="0 0 520 360" font-family="Noto Sans CJK JP">
    <defs><marker id="a" markerWidth="10" markerHeight="10" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6" fill="{ORANGE}"/></marker></defs>
    <circle cx="230" cy="110" r="80" fill="#e9e1d0" stroke="{INK}" stroke-width="3"/>
    <path d="M250,190 C250,230 260,270 270,300 L330,300 C320,260 315,220 320,175" fill="#e9e1d0" stroke="{INK}" stroke-width="3"/>
    <ellipse cx="300" cy="182" rx="20" ry="12" fill="{RED}"/>
    <path d="M120,330 L420,330" stroke="{INK}" stroke-width="3"/>
    <path d="M60,60 L130,60" stroke="{ORANGE}" stroke-width="5" marker-end="url(#a)"/>
    <text x="30" y="40" font-size="19" font-weight="700" fill="{ORANGE}">頭が前に出る</text>
    <path d="M318,182 L380,150" stroke="{INK}" stroke-width="2"/>
    <text x="385" y="140" font-size="19" font-weight="700" fill="{INK}">首の付け根</text>
    <text x="385" y="164" font-size="19" font-weight="700" fill="{INK}">の奥の筋肉</text></svg>
    <div class="small">横から見た模式図（左が顔の側）</div>'''

def mt_bars():
    return bars([('ふつうの診療', 1, '#9aa1ae'), ('徒手療法', 2, ORANGE)], 2, unit='').replace('>1<', '>基準<').replace('>2<', '>平均6.4日多く減った<') + '<div class="small">慢性の緊張型頭痛82人・8週後の頭痛の日数の減り方（模式図）</div>'

def counts():
    rows = [('アセトアミノフェン', '月15日以上 × 3か月超'), ('いくつかの種類を合わせて', '合計で月10日以上 × 3か月超'), ('頭痛の日', '月15日以上')]
    return '<div style="font-size:22px">' + ''.join(f'<div style="display:flex;gap:12px;margin-bottom:12px"><div style="flex:1.1;background:{BEIGE};border-radius:10px;padding:14px 18px;font-weight:700">{a}</div><div style="flex:1;background:#fdecd9;border-radius:10px;padding:14px 18px;color:{ORANGE};font-weight:900">{b}</div></div>' for a, b in rows) + '</div><div class="small">ICHD-3 の「薬剤の使用過多による頭痛」の目安（判断は医師）</div>'

def three_groups():
    return bars([('運動（週3回40分）', 0.93, ORANGE), ('リラクセーション', 0.83, YEL), ('予防の薬', 0.97, '#9aa1ae')], 1.0, unit='回') + '<div class="small">片頭痛91人・3か月後の発作の減り方（1か月あたり）。3つに差はなかった</div>'

def note_page():
    return f'''<div style="background:#fbf8f0;border:2px solid #e6dfcf;border-radius:14px;padding:24px 34px;background-image:repeating-linear-gradient(transparent,transparent 41px,#e6dfcf 42px)">
    <p style="font-size:19px;line-height:42px">1 腰痛 ／ 2 肩こり ／ 3 側弯 ／ 4 猫背 ／ 5 反り腰<br>6 巻き肩 ／ 7 冷え ／ 8 生理 ／ 9 眠り ／ 10 頭痛</p>
    <p class="serif" style="font-size:28px;line-height:42px;font-weight:700">さわる前に、聞く。<br>聞いたら、記録して、数える</p></div>'''

def rephrase():
    rows = [('首のこりが原因ですね', '頭痛のタイプは、お医者さんに確かめてもらいましょう'),
            ('ストレスですね', '頭痛が出やすい日を、カレンダーで一緒に見てみませんか'),
            ('薬は飲まないほうがいい', '飲んだ日を書いて、お医者さんに見せてみてください'),
            ('首をほぐせば楽になります', '痛くない範囲で、首と肩甲骨を動かす練習から')]
    return ''.join(f'<div style="display:flex;gap:16px;align-items:center;margin-bottom:14px"><div style="flex:1;background:#eceef2;border-radius:12px;padding:16px 20px;font-size:22px;color:#5b6170;text-decoration:line-through">{a}</div><div style="font-size:28px;color:{ORANGE};font-weight:900">→</div><div style="flex:1.4;background:{BEIGE};border-radius:12px;padding:16px 20px;font-size:22px;font-weight:700">{b}</div></div>' for a, b in rows)

def scm():
    return f'''<svg width="520" height="360" viewBox="0 0 520 360" font-family="Noto Sans CJK JP">
    <circle cx="260" cy="100" r="78" fill="#e9e1d0" stroke="{INK}" stroke-width="3"/>
    <path d="M215,170 L215,280 M305,170 L305,280" stroke="{INK}" stroke-width="3"/>
    <path d="M120,290 L400,290" stroke="{INK}" stroke-width="5"/>
    <path d="M200,150 L250,288" stroke="{RED}" stroke-width="16" stroke-linecap="round"/>
    <path d="M320,150 L270,288" stroke="{RED}" stroke-width="16" stroke-linecap="round" opacity="0.6"/>
    <text x="40" y="150" font-size="19" fill="{INK}">耳の後ろの骨</text>
    <text x="330" y="320" font-size="19" fill="{INK}">鎖骨・胸の骨</text></svg>
    <div class="small">前から見た模式図（首の前を斜めに走る）</div>'''

def subocc():
    return f'''<svg width="520" height="360" viewBox="0 0 520 360" font-family="Noto Sans CJK JP">
    <path d="M110,40 C110,200 410,200 410,40" fill="#e9e1d0" stroke="{INK}" stroke-width="3"/>
    <rect x="235" y="200" width="50" height="34" rx="8" fill="#d8d4ca" stroke="{INK}"/>
    <rect x="235" y="244" width="50" height="40" rx="8" fill="#d8d4ca" stroke="{INK}"/>
    <path d="M252,205 L225,160 M268,205 L295,160 M248,248 L185,165 M272,248 L335,165" stroke="{RED}" stroke-width="10" stroke-linecap="round"/>
    <path d="M287,217 L360,217" stroke="{INK}" stroke-width="2"/><text x="365" y="223" font-size="18" fill="{INK}">首の1番目の骨</text>
    <path d="M287,264 L360,264" stroke="{INK}" stroke-width="2"/><text x="365" y="270" font-size="18" fill="{INK}">2番目の骨</text>
    <text x="195" y="90" font-size="20" font-weight="700" fill="{INK}">頭の骨（後ろ）</text></svg>
    <div class="small">後ろから見た模式図（左右4対の小さな筋肉）</div>'''

FIG = {
 '64': ('64日目', '首をさわる前に、危ない頭痛でないかを聞く',
        flags(), None,
        'Do 2019（SNNOOP10。二次性頭痛を見落とさないための一覧）'),
 '65': ('65日目', 'タイプを当てるより、材料をそろえる',
        two_types(), box('カレンダーに書くこと', ['頭痛の日・時間・場所', '痛み方と強さ', '吐き気・光や音', '動くと悪化するか', '痛み止めを飲んだか'], '受診のときに医師に見せる'),
        'ICHD-3 2018（国際頭痛学会の分類）'),
 '66': ('66日目', '首と頭痛はつながっている。どちらが先かは、まだわからない',
        neck(), box('わかっていること', ['頭痛のある人の65％に、首の奥の痛む点', '頭が前に出るほど頭痛の頻度が多い傾向', '徒手療法で頭痛の日数が減った研究も'], '首をさわる前に、受診のサインを確かめる'),
        'Fernández-de-las-Peñas 2006（20人と20人）／Castien 2011（82人）'),
 '67': ('67日目', '痛み止めは、数えると見えてくる',
        counts(), box('現場では', ['飲んだ日をカレンダーに書く', '月10日を超えるようなら医師に相談', '「減らしましょう」とは言わない']),
        'ICHD-3 2018（日数の目安は専門家の意見に基づく）'),
 '68': ('68日目', '運動でも、発作は薬と同じくらい減った',
        three_groups(), box('選び方', ['ずきずきする日は休む', '頭痛のない日に、息が少し弾む運動', '週3回ほど', '2〜3か月の単位で見る'], '有酸素運動のまとめでは月0.6日減'),
        'Varkey 2011（91人）／Lemmens 2019（6つの研究のまとめ）'),
 '69': ('69日目', '頭痛のお客様が来たら。この順番で',
        cards([('受診のサイン', '突然・神経の症状・頭を打った・様子が変わった'), ('記録する', '頭痛カレンダー1か月'), ('数える', '痛み止めを飲んだ日'),
               ('運動を選ぶ', '痛む日は休む。頭痛のない日に週3回'), ('伝え方', '「首のこりが原因ですね」と言わない'), ('記録', 'カレンダー・運動の日・4週間後に確認')]), None,
        '64〜68日目・夜の記事のまとめ'),
 '70': ('70日目', 'ミサキのノート　10週間目',
        note_page(), box('中村さんの今', ['夕方の締めつける頭痛', '月に1〜2回、片側のずきずき', '頭痛カレンダーを持って頭痛外来へ', '頭痛のない日に週3回歩く'], '来週（第11週）はむくみ'),
        '残りは295日'),
 'n1': ('受診のサイン10', '頭痛は「いつもと同じか」を最初に聞く',
        flags(), None,
        'Do 2019（SNNOOP10）。突然・神経の症状・頭を打ったあとは救急へ'),
 'n2': ('測り方10', '頭痛は「1か月のカレンダー」と「6つの質問」で見る',
        calendar(), box('HIT-6', ['頭痛が生活に与える影響を6問で測る', '1,103人の調査で作られた', '2週間あけた答えの一致 0.80'], '1か月たまってから一緒に見る'),
        'ICHD-3 2018／Kosinski 2003'),
 'n3': ('筋肉の図鑑19', '胸鎖乳突筋：首を斜めに走る、頭を支えるロープ',
        scm(), box('わかっていること', ['慢性の緊張型頭痛の人だけに', '押すと頭痛と同じ痛みが出る点', '僧帽筋・胸鎖乳突筋・側頭筋']).replace('</div>', '<h3 style="margin-top:18px">練習</h3><ul><li>あごを軽く引いて5秒</li><li>首の前は強くもまない</li></ul></div>', 1),
        'Fernández-de-las-Peñas 2006（25人と25人）'),
 'n4': ('伝え方10', '「首のこりが原因ですね」と言わない。こう言いかえる',
        rephrase(), None,
        'Fernández-de-las-Peñas 2006（関係はあるが、どちらが先かは不明）／ICHD-3 2018'),
 'n5': ('筋肉の図鑑20', '後頭下筋群：頭と首のつなぎ目の小さな筋肉たち',
        subocc(), box('わかっていること', ['頭痛のある人の65％に痛む点', '頭が前に出るほど頭痛が多い傾向', '20人ずつの小さな研究']).replace('</div>', '<h3 style="margin-top:18px">練習</h3><ul><li>仰向けで小さくうなずく×10回</li><li>痛みが強くなる日はやめる</li></ul></div>', 1),
        'Fernández-de-las-Peñas 2006'),
 'n6': ('一般の方向け10', '頭痛のとき、首をもんでもいいの？',
        cards([('いつもと違う？', '突然・しびれ・熱・頭を打った→すぐ病院'), ('数える', '頭痛の日と痛み止めの日をカレンダーに'), ('動く', '首は強くもまない。頭痛のない日に運動')]), None,
        'Do 2019／Fernández-de-las-Peñas 2006／Castien 2011／ICHD-3 2018／Varkey 2011'),
}

def main():
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1280, 'height': 700})
        for k, label, big, sub, title, remain in EC:
            pg.set_content(ec_html(label, big, sub, title, remain)); pg.wait_for_timeout(150)
            pg.locator('#c').screenshot(path=str(OUT / f'ec_{k}.png'))
        for k, (label, title, left, right, cite) in FIG.items():
            pg.set_content(fig_html(label, title, left, right, cite)); pg.wait_for_timeout(150)
            pg.locator('#c').screenshot(path=str(OUT / f'fig_{k}.png'))
        b.close()

if __name__ == '__main__':
    main()
