"""第11週（むくみ）の見出し画像 ec_*.png と図 fig_*.png を作る（w5 の部品を使う）
使い方: python3 assets/w11/make_images.py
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
 ('71', '71日目', '先に聞く', '両足か、片足か', '「むくみって、<br>水分のとりすぎですか？」', 294),
 ('72', '72日目', '戻りきらない', '健康な人も夕方にむくむ', '「水を控えてるのに、<br>夕方には靴がきつい」', 293),
 ('73', '73日目', '止めない', '座って動かないとむくむ', '「座ってるだけなのに、<br>なんでむくむんですか？」', 292),
 ('74', '74日目', '足のポンプ', 'ふくらはぎが血を押し上げる', '「ふくらはぎって、<br>第二の心臓なんですか？」', 291),
 ('75', '75日目', '重ねる', 'ソックスと足首の運動', '「着圧ソックスと運動、<br>どっちがいいですか？」', 290),
 ('76', '76日目', '1枚にする', '聞く・測る・動かす・重ねる', 'むくみのお客様が来たら。<br>受診のサインから着圧ソックスまで', 289),
 ('77', '77日目', '11週間目', '止まっている時間を、数える', 'ミサキの記録　11週間目<br>「止まっている時間を、数える」', 288),
 ('n1', '受診のサイン11', '片足か？', '急な片足の腫れは、その日のうちに', 'むくみは<br>「片足か、両足か」を最初に見る', None),
 ('n2', '測り方11', '8の字', '朝と夕方に足首を測る', 'むくみは「朝と夕方」に、<br>足首の8の字で測る', None),
 ('n3', '筋肉の図鑑', '足のポンプ', 'ふくらはぎのふくらみ', '腓腹筋（ひふくきん）', None),
 ('n4', '伝え方11', '言いかえる', '「水分を控えて」と言わない', 'むくみのお客様に、<br>つい言ってしまう4つの言葉', None),
 ('n5', '筋肉の図鑑', '座って動く', 'ふくらはぎの奥の筋肉', 'ヒラメ筋（ひらめきん）', None),
 ('n6', '一般の方向け11', '水を減らす？', '研究でわかっていること', '夕方の足のむくみ、<br>水を減らせばいいの？', None),
]

def flags():
    return cards([('片足だけ急に', '腫れ・痛み・赤み（その日のうちに）'), ('息苦しい', '横になると苦しい・息切れ'), ('引かない', '朝になっても引かない・広がる'), ('硬い', '押してもへこまない'), ('両足か', '夕方だけか、1日中か'), ('水を控えて', 'いないかも聞く')])

def filtration():
    return f'''<svg width="520" height="340" viewBox="0 0 520 340" font-family="Noto Sans CJK JP">
    <defs><marker id="a" markerWidth="10" markerHeight="10" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6" fill="{ORANGE}"/></marker>
    <marker id="b" markerWidth="10" markerHeight="10" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6" fill="{BLUE}"/></marker></defs>
    <rect x="30" y="40" width="460" height="60" rx="30" fill="{RED}" opacity="0.8"/>
    <text x="180" y="78" font-size="21" font-weight="700" fill="white">毛細血管</text>
    <rect x="30" y="250" width="460" height="44" rx="22" fill="{BLUE}" opacity="0.8"/>
    <text x="200" y="279" font-size="20" font-weight="700" fill="white">リンパ管</text>
    <path d="M120,105 L120,170" stroke="{ORANGE}" stroke-width="7" marker-end="url(#a)"/>
    <path d="M200,105 L200,170" stroke="{ORANGE}" stroke-width="7" marker-end="url(#a)"/>
    <path d="M280,105 L280,170" stroke="{ORANGE}" stroke-width="7" marker-end="url(#a)"/>
    <path d="M380,190 L380,240" stroke="{BLUE}" stroke-width="7" marker-end="url(#b)"/>
    <text x="70" y="208" font-size="20" font-weight="700" fill="{ORANGE}">しみ出す水（重力で増える）</text>
    <text x="330" y="180" font-size="19" font-weight="700" fill="{INK}">回収する</text>
    <text x="40" y="330" font-size="18" fill="{INK}">しみ出す ＞ 回収する　→　むくみ</text></svg>'''

def evening():
    return bars([('朝', 0.1, '#9aa1ae'), ('夕方（左）', 62.4, YEL), ('夕方（右）', 94.4, ORANGE)], 100, unit='mL').replace('>0.1mL<', '>基準<') + '<div class="small">12人・すねから下の体積が朝から7時間で増えた量</div>'

def sitting():
    return bars([('動かさない足', 5.7, '#9aa1ae'), ('自由に動かした足', 2.7, ORANGE)], 6, unit='%') + '<div class="small">6人・8時間座り続けたあとの足のふくらみ</div>'

def pump():
    return f'''<svg width="520" height="360" viewBox="0 0 520 360" font-family="Noto Sans CJK JP">
    <defs><marker id="a" markerWidth="10" markerHeight="10" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6" fill="{ORANGE}"/></marker></defs>
    <path d="M150,20 C120,120 110,180 140,300 L200,300 C230,200 220,110 210,20 Z" fill="#e9e1d0" stroke="{INK}" stroke-width="3"/>
    <ellipse cx="160" cy="150" rx="38" ry="80" fill="{RED}" opacity="0.7"/>
    <rect x="172" y="40" width="14" height="250" rx="7" fill="{BLUE}"/>
    <path d="M172,120 L179,132 L186,120 M172,190 L179,202 L186,190" stroke="white" stroke-width="3" fill="none"/>
    <path d="M230,260 L230,80" stroke="{ORANGE}" stroke-width="6" marker-end="url(#a)"/>
    <text x="250" y="90" font-size="20" font-weight="700" fill="{ORANGE}">血を心臓へ押し上げる</text>
    <text x="250" y="170" font-size="19" fill="{INK}">赤＝ふくらはぎの筋肉</text>
    <text x="250" y="200" font-size="19" fill="{INK}">青＝静脈（弁で逆流を防ぐ）</text>
    <text x="250" y="250" font-size="19" fill="{INK}">筋肉が縮むと静脈が押される</text></svg>
    <div class="small">横から見た模式図</div>'''

def stockings():
    rows = [('何も履かない', 62.4, '#9aa1ae'), ('軽いサポート', 40.3, YEL), ('圧クラスI', -39.6, ORANGE), ('圧クラスII', -59.1, ORANGE)]
    out = ''; y = 10; x0 = 300
    for n, v, c in rows:
        w = int(abs(v) * 1.7); x = x0 if v >= 0 else x0 - w
        tx = x0 + w + 8 if v >= 0 else x0 - w - 90
        out += f'<text x="0" y="{y+30}" font-size="20" font-weight="700" fill="{INK}">{n}</text><rect x="{x}" y="{y+6}" width="{w}" height="34" rx="4" fill="{c}"/><text x="{tx}" y="{y+32}" font-size="20" font-weight="900" fill="{INK}">{v:+.1f}</text>'
        y += 56
    out += f'<path d="M{x0},0 L{x0},{y}" stroke="{INK}" stroke-width="2"/>'
    return f'<svg width="520" height="{y+10}" viewBox="0 0 520 {y+10}" font-family="Noto Sans CJK JP">{out}</svg><div class="small">夕方のむくみ（mL）。マイナス＝朝より減った（12人）</div>'

def eight():
    return f'''<svg width="520" height="340" viewBox="0 0 520 340" font-family="Noto Sans CJK JP">
    <path d="M150,20 L150,200 C150,240 170,260 200,270 L420,280 C450,282 460,300 440,310 L180,310 C130,310 110,280 110,240 L110,20" fill="#e9e1d0" stroke="{INK}" stroke-width="3"/>
    <circle cx="160" cy="230" r="9" fill="{INK}"/>
    <path d="M165,232 C230,200 300,240 320,300 C300,320 220,320 180,300 C150,290 130,270 125,240 C120,220 140,215 165,232" fill="none" stroke="{ORANGE}" stroke-width="6" stroke-dasharray="12 6"/>
    <text x="250" y="150" font-size="20" font-weight="700" fill="{ORANGE}">くるぶし → 足の甲 →</text>
    <text x="250" y="178" font-size="20" font-weight="700" fill="{ORANGE}">土踏まず → アキレス腱</text>
    <text x="30" y="60" font-size="18" fill="{INK}">すね</text></svg>
    <div class="small">足首の8の字測定（模式図）。50人で一致度0.99</div>'''

def gastro():
    return f'''<svg width="520" height="360" viewBox="0 0 520 360" font-family="Noto Sans CJK JP">
    <path d="M180,10 L180,340 M340,10 L340,340" stroke="#d8d4ca" stroke-width="3"/>
    <path d="M205,30 C170,110 190,190 250,230 L270,230 C330,190 350,110 315,30 Z" fill="{RED}" opacity="0.85"/>
    <path d="M250,230 L250,330 L270,330 L270,230" fill="#e9e1d0" stroke="{INK}" stroke-width="2"/>
    <text x="360" y="60" font-size="19" fill="{INK}">ひざの裏の少し上</text>
    <text x="360" y="150" font-size="19" font-weight="700" fill="{INK}">腓腹筋（2つの頭）</text>
    <text x="350" y="300" font-size="19" fill="{INK}">アキレス腱へ</text></svg>
    <div class="small">後ろから見た模式図（ふくらはぎのふくらみ）</div>'''

def soleus():
    return f'''<svg width="520" height="360" viewBox="0 0 520 360" font-family="Noto Sans CJK JP">
    <path d="M180,10 L180,340 M340,10 L340,340" stroke="#d8d4ca" stroke-width="3"/>
    <path d="M205,30 C170,110 190,190 250,230 L270,230 C330,190 350,110 315,30 Z" fill="none" stroke="{GRAY}" stroke-width="2" stroke-dasharray="6 5"/>
    <path d="M215,90 C200,160 220,220 250,260 L270,260 C300,220 320,160 305,90 Z" fill="{RED}" opacity="0.85"/>
    <path d="M250,260 L250,330 L270,330 L270,260" fill="#e9e1d0" stroke="{INK}" stroke-width="2"/>
    <text x="360" y="60" font-size="19" fill="{GRAY}">点線＝腓腹筋</text>
    <text x="360" y="170" font-size="19" font-weight="700" fill="{INK}">ヒラメ筋（奥）</text>
    <text x="360" y="200" font-size="18" fill="{INK}">ひざをまたがない</text>
    <text x="350" y="300" font-size="19" fill="{INK}">アキレス腱へ</text></svg>
    <div class="small">後ろから見た模式図（腓腹筋の奥）</div>'''

def note_page():
    return f'''<div style="background:#fbf8f0;border:2px solid #e6dfcf;border-radius:14px;padding:24px 34px;background-image:repeating-linear-gradient(transparent,transparent 41px,#e6dfcf 42px)">
    <p style="font-size:18px;line-height:42px">1 腰痛 ／ 2 肩こり ／ 3 側弯 ／ 4 猫背 ／ 5 反り腰 ／ 6 巻き肩<br>7 冷え ／ 8 生理 ／ 9 眠り ／ 10 頭痛 ／ 11 むくみ</p>
    <p class="serif" style="font-size:28px;line-height:42px;font-weight:700">原因を1つに決めない。<br>止まっている時間を、数える</p></div>'''

def rephrase():
    rows = [('水分のとりすぎですね', '夕方のむくみは、足を動かさない時間が関係していることが多い'),
            ('水を控えましょう', '持病で指示があれば、それを優先してください'),
            ('塩分のせいですね', '両足ですか、片足ですか？　朝には引きますか？'),
            ('鍛えればむくみません', '鍛えることと、こまめに足首を動かすこと、両方')]
    return ''.join(f'<div style="display:flex;gap:16px;align-items:center;margin-bottom:14px"><div style="flex:1;background:#eceef2;border-radius:12px;padding:16px 20px;font-size:21px;color:#5b6170;text-decoration:line-through">{a}</div><div style="font-size:28px;color:{ORANGE};font-weight:900">→</div><div style="flex:1.4;background:{BEIGE};border-radius:12px;padding:16px 20px;font-size:21px;font-weight:700">{b}</div></div>' for a, b in rows)

FIG = {
 '71': ('71日目', 'むくみは、両足か片足かで考えることが変わる',
        flags(), None,
        'Trayes 2013（むくみの診断と対応のまとめ）'),
 '72': ('72日目', 'むくみは、水がたまるより、戻りきらない',
        filtration(), box('わかっていること', ['健康な人も夕方に足がむくむ', '12人で朝から夕方に62〜94mL増えた', '飲んだ水の量だけでは決まらない'], '持病で水の指示がある人はそれを優先'),
        'Partsch 2004／Trayes 2013'),
 '73': ('73日目', '座って止まっていると、足はむくむ',
        sitting(), box('現場では', ['座り仕事の人にも当てはまる', '足首の上下・かかと上げ', '足を組みっぱなしにしない'], '6人の小さな実験'),
        'Noddeland 1988（8時間座り続けた6人）'),
 '74': ('74日目', 'ふくらはぎは、静脈の血を押し上げるポンプ',
        pump(), box('わかっていること', ['重い静脈の病気の31人', '6か月の運動で筋ポンプの値が改善', '逆流・生活の質は変わらず'], '健康な人にそのままあてはめない'),
        'Padberg 2004'),
 '75': ('75日目', '着圧ソックスで、夕方のむくみは減った',
        stockings(), box('選び方', ['ソックスと運動を重ねる', '1時間に1回、足首10回・かかと上げ10回', '強めの圧は医師・薬剤師に相談', '朝と夕方を2週間記録'], '楽になったのは10mmHgを超える圧'),
        'Partsch 2004（12人）／Noddeland 1988'),
 '76': ('76日目', 'むくみのお客様が来たら。この順番で',
        cards([('受診のサイン', '片足だけ急に・息苦しい・引かない・硬い'), ('聞く', '両足か・朝に引くか・仕事の姿勢'), ('測る', '朝と夕方に足首の8の字'),
               ('動かす', '1時間に1回、足首とかかと上げ'), ('重ねる', '着圧ソックス＋ふくらはぎの運動'), ('記録', '足首の太さ・運動の日・2週間後に確認')]), None,
        '71〜75日目・夜の記事のまとめ'),
 '77': ('77日目', 'ミサキのノート　11週間目',
        note_page(), box('藤田さんの今', ['両足・夕方のむくみ', '水を我慢するのをやめた', '電話の合間に足首を動かす', '朝と夕方の足首を2週間記録'], '来週（第12週）は呼吸'),
        '残りは288日'),
 'n1': ('受診のサイン11', 'むくみは「片足か、両足か」を最初に見る',
        flags(), box('深部静脈血栓症', ['疑って受診した593人', '見つかったのは16.0％', '見立て：低3％・中17％・高75％'], '最後は検査で確かめる'),
        'Wells 1997／Trayes 2013'),
 'n2': ('測り方11', 'むくみは「朝と夕方」に、足首の8の字で測る',
        eight(), box('記録の決まり', ['朝と夕方の両方', '同じ時間・姿勢・人', '押して5秒、へこみが残るか', '2週間たまってから一緒に見る']),
        'Tatro-Adams 1995（50人）／Trayes 2013'),
 'n3': ('筋肉の図鑑21', '腓腹筋：ふくらはぎのふくらみをつくる、足のポンプ',
        gastro(), box('わかっていること', ['重い静脈の病気の31人', '6か月の運動で筋ポンプの値が改善']).replace('</div>', '<h3 style="margin-top:18px">練習</h3><ul><li>立ってかかと上げ×10回</li><li>ひざは伸ばしたまま</li></ul></div>', 1),
        'Padberg 2004'),
 'n4': ('伝え方11', '「水分を控えて」と言わない。こう言いかえる',
        rephrase(), None,
        'Trayes 2013／Partsch 2004（夕方のむくみは生理的な現象）'),
 'n5': ('筋肉の図鑑22', 'ヒラメ筋：座っていても動かせる、ふくらはぎの奥の筋肉',
        soleus(), box('わかっていること', ['8時間座った6人', '動かした足はふくらみが半分ほど']).replace('</div>', '<h3 style="margin-top:18px">練習</h3><ul><li>座ってかかと上げ×10回</li><li>電話の合間にも</li></ul></div>', 1),
        'Noddeland 1988'),
 'n6': ('一般の方向け11', '夕方の足のむくみ、水を減らせばいいの？',
        cards([('片足だけ急に？', '腫れ・痛み・赤み→その日のうちに病院'), ('止めない', '1時間に1回、足首とかかと上げ'), ('重ねる', '着圧ソックス。水は我慢しない')]), None,
        'Wells 1997／Partsch 2004／Trayes 2013／Noddeland 1988'),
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
