"""第6週（巻き肩）の見出し画像 ec_*.png と図 fig_*.png を作る（w5 の部品を使う）
使い方: python3 assets/w6/make_images.py
"""
import pathlib, importlib.util
from playwright.sync_api import sync_playwright

OUT = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location('w5', OUT.parent / 'w5' / 'make_images.py')
w5 = importlib.util.module_from_spec(spec); spec.loader.exec_module(w5)
ec_html, fig_html, box, bars, cards = w5.ec_html, w5.fig_html, w5.box, w5.bars, w5.cards
INK, ORANGE, YEL, BEIGE, GRAY = w5.INK, w5.ORANGE, w5.YEL, w5.BEIGE, w5.GRAY

EC = [
 ('36', '36日目', '痛む場所から', '形より先に、痛みの出方を聞く', '「肩が前に出てるの、<br>胸が硬いからですか？」', 329),
 ('37', '37日目', '測れる、けど', '数字は、その人の変化を追うために', '「どれくらい前に出てるか、<br>測れるんですか？」', 328),
 ('38', '38日目', '試してみる', '筋肉の長さは、動き方を変えることがある', '「胸が硬いと、<br>腕の上げ方まで変わるんですか？」', 327),
 ('39', '39日目', '3人に2人', 'なりやすさは、運命ではない', '肩甲骨の動きが「おかしい」人。<br>3人に2人は、痛くならなかった', 326),
 ('40', '40日目', '合間の2つ', '運動は、続く場所に置く', '「仕事の合間にできるやつ、<br>ありますか？」', 325),
 ('41', '41日目', '1枚にする', '聞く・測る・分ける・選ぶ', '巻き肩のお客様が来たら。<br>受診のサインから運動まで', 324),
 ('42', '42日目', '6週間目', '痛む動きを探して、前と後で比べる', 'ミサキの記録　6週間目<br>「痛む動きを探す」', 323),
 ('n1', '受診のサイン6', '肩の痛み', '運動の前に、この4つを聞く', 'けが・夜の痛み・しびれ。<br>先に整形外科へつなぐサイン', None),
 ('n2', '測り方6', 'ベッドから肩', '測れても、判断には使わない', '巻き肩は<br>「ベッドから肩まで」で測る', None),
 ('n3', '筋肉の図鑑', '胸の奥のひも', '肩甲骨を前に引く', '小胸筋（しょうきょうきん）', None),
 ('n4', '伝え方6', '言いかえる', '「肩が内に入ってますね」と言わない', '巻き肩のお客様に、<br>つい言ってしまう4つの言葉', None),
 ('n5', '筋肉の図鑑', 'わきの下の歯', '肩甲骨を肋骨に沿わせる', '前鋸筋（ぜんきょきん）', None),
 ('n6', '一般の方向け6', '直すべき？', '巻き肩と肩の痛みの、本当の関係', '巻き肩って、<br>直さないといけないの？', None),
]

def shoulders():
    # 横から見た肩の位置（模式図）
    out = ''
    for i, (dx, n) in enumerate([(0, '後ろ寄り'), (18, 'ふつう'), (40, '前寄り')]):
        x = i * 170
        out += f'''<g transform="translate({x},0)">
        <circle cx="70" cy="50" r="30" fill="#e9e1d0" stroke="{INK}" stroke-width="3"/>
        <path d="M70,80 C60,150 62,230 72,320" stroke="{INK}" stroke-width="8" fill="none" stroke-linecap="round"/>
        <circle cx="{80+dx}" cy="115" r="22" fill="{YEL}" stroke="{INK}" stroke-width="3"/>
        <path d="M{80+dx},137 L{84+dx*1.2},250" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>
        <text x="75" y="360" font-size="24" font-weight="900" fill="{INK}" text-anchor="middle">{n}</text></g>'''
    return f'<svg width="520" height="380" viewBox="0 0 520 380" font-family="Noto Sans CJK JP">{out}</svg><div class="small">横から見た肩の位置（模式図）。人によって大きく違う</div>'

def supine():
    return f'''<svg width="520" height="250" viewBox="0 0 520 250" font-family="Noto Sans CJK JP">
    <rect x="20" y="180" width="480" height="22" rx="6" fill="#d8d4ca"/>
    <ellipse cx="90" cy="150" rx="46" ry="30" fill="#e9e1d0" stroke="{INK}" stroke-width="3"/>
    <path d="M136,150 C220,120 360,120 470,160" stroke="{INK}" stroke-width="30" fill="none" stroke-linecap="round" opacity="0.25"/>
    <circle cx="200" cy="120" r="16" fill="{ORANGE}"/>
    <line x1="200" y1="136" x2="200" y2="180" stroke="{ORANGE}" stroke-width="5"/>
    <line x1="188" y1="180" x2="212" y2="180" stroke="{ORANGE}" stroke-width="5"/>
    <text x="222" y="72" font-size="21" font-weight="700" fill="{INK}">肩の後ろの骨（肩峰）</text>
    <text x="222" y="165" font-size="24" font-weight="900" fill="{ORANGE}">ここの高さ</text>
    <text x="30" y="235" font-size="19" fill="{GRAY}">ベッド</text></svg>
    <div class="small">仰向けで、ベッドから肩の後ろまでを測る（模式図）</div>'''

def tilt():
    return bars([('長いグループ', 100, '#9aa1ae'), ('短いグループ', 62, YEL)], 100, unit='').replace('>100<', '><').replace('>62<', '><') + \
        '<div class="cap" style="font-weight:900;margin:6px 0 4px">腕を上げるときの、肩甲骨の「後ろに倒れる動き」</div><div class="small">肩に痛みのない50人（模式図。棒の長さは差の向きだけを表す）</div>'

def pie():
    import math
    def arc(p, col):
        a = 2 * math.pi * p
        x, y = 150 + 120 * math.sin(a), 150 - 120 * math.cos(a)
        return f'<path d="M150,150 L150,30 A120,120 0 {1 if p > 0.5 else 0} 1 {x:.1f},{y:.1f} Z" fill="{col}"/>'
    return f'''<svg width="520" height="320" viewBox="0 0 520 320" font-family="Noto Sans CJK JP">
    <circle cx="150" cy="150" r="120" fill="{BEIGE}" stroke="{INK}" stroke-width="3"/>{arc(0.35, YEL)}
    <text x="200" y="110" font-size="30" font-weight="900" fill="{INK}">35%</text>
    <text x="70" y="210" font-size="30" font-weight="900" fill="{INK}">65%</text>
    <rect x="300" y="90" width="26" height="26" fill="{YEL}"/><text x="336" y="112" font-size="20" font-weight="700" fill="{INK}">あとで痛みが出た</text>
    <rect x="300" y="140" width="26" height="26" fill="{BEIGE}" stroke="{INK}"/><text x="336" y="162" font-size="20" font-weight="700" fill="{INK}">出なかった</text>
    <text x="300" y="215" font-size="18" fill="{GRAY}">（乱れのない人では25%）</text></svg>
    <div class="small">肩甲骨の動きに乱れがあったスポーツ選手 160人のその後</div>'''

def note_page():
    return f'''<div style="background:#fbf8f0;border:2px solid #e6dfcf;border-radius:14px;padding:30px 36px;background-image:repeating-linear-gradient(transparent,transparent 47px,#e6dfcf 48px)">
    <p style="font-size:24px;line-height:48px">1週目　腰痛<br>2週目　肩こり<br>3週目　側弯<br>4週目　猫背<br>5週目　反り腰<br>6週目　巻き肩</p>
    <p class="serif" style="font-size:28px;line-height:48px;font-weight:700">形を見たら、痛む動きを探す。<br>見つかったら、その前と後で比べる</p></div>'''

def rephrase():
    rows = [('肩が内に入ってますね', '今の肩の高さを測って、4週間後に比べましょう'),
            ('肩甲骨の動きがおかしいです', '左右で少し動き方が違います'),
            ('巻き肩だから痛いんです', '腕を上げる途中の、どこで引っかかるかを見てみましょう'),
            ('胸を張って', '1時間に1回、ドアの枠で胸を伸ばしてみましょう')]
    return ''.join(f'<div style="display:flex;gap:16px;align-items:center;margin-bottom:14px"><div style="flex:1;background:#eceef2;border-radius:12px;padding:16px 20px;font-size:22px;color:#5b6170;text-decoration:line-through">{a}</div><div style="font-size:28px;color:{ORANGE};font-weight:900">→</div><div style="flex:1.4;background:{BEIGE};border-radius:12px;padding:16px 20px;font-size:22px;font-weight:700">{b}</div></div>' for a, b in rows)

def pecminor():
    return f'''<svg width="520" height="360" viewBox="0 0 520 360" font-family="Noto Sans CJK JP">
    {''.join(f'<path d="M80,{90+i*48} C200,{70+i*48} 320,{70+i*48} 440,{90+i*48}" stroke="#d8cfbd" stroke-width="16" fill="none" stroke-linecap="round"/>' for i in range(5))}
    <circle cx="360" cy="50" r="16" fill="#cfc6b3" stroke="{INK}" stroke-width="2"/>
    <path d="M348,60 L250,180 L290,200 L300,230 L372,62 Z" fill="#e07f72" opacity="0.9"/>
    <text x="150" y="40" font-size="20" font-weight="700" fill="{INK}">肩甲骨の前の出っぱり →</text>
    <text x="120" y="330" font-size="20" font-weight="700" fill="{INK}">3〜5番目あたりの肋骨</text></svg>
    <div class="small">小胸筋（模式図）。大胸筋のさらに奥にある</div>'''

def serratus():
    return f'''<svg width="520" height="360" viewBox="0 0 520 360" font-family="Noto Sans CJK JP">
    {''.join(f'<path d="M60,{40+i*36} C200,{20+i*36} 330,{30+i*36} 420,{60+i*36}" stroke="#d8cfbd" stroke-width="13" fill="none" stroke-linecap="round"/>' for i in range(8))}
    <path d="M440,40 L470,330 L430,330 L410,50 Z" fill="#cfc6b3" stroke="{INK}" stroke-width="2"/>
    {''.join(f'<path d="M{250-i*6},{44+i*36} L430,{70+i*30} L430,{88+i*30} L{240-i*6},{62+i*36} Z" fill="#e07f72" opacity="0.9"/>' for i in range(8))}
    <text x="330" y="355" font-size="20" font-weight="700" fill="{INK}">肩甲骨の内側の縁</text>
    <text x="20" y="25" font-size="20" font-weight="700" fill="{INK}">1〜8番目あたりの肋骨</text></svg>
    <div class="small">前鋸筋（模式図）。のこぎりの歯のように肋骨から始まる</div>'''

FIG = {
 '36': ('36日目', '背中の丸さと肩の痛みは、はっきり結びついていない',
        shoulders(), box('運動の前に聞く4つ', ['けがのあとから腕が上がらないか', '夜も痛むか。熱・体重の減少はないか', '首を動かすと腕まで痛む・しびれるか', '気になるのは見た目か、痛みか'], '当てはまれば、先に整形外科へ'),
        '10の研究で、痛みの有無で背中の丸みに差なし（Barrett 2016）／肩の痛みの主な4つの原因（Mitchell 2005）'),
 '37': ('37日目', '肩の高さは測れる。ただし、それだけで判断しない',
        supine(), box('測るときの決まり', ['左右とも、同じマット・同じ寝方で', '高い数字を「異常」と言わない', '腕を上げたときの引っかかりも記録', '比べるのは、その人の4週間後'], '同じ人が測り直すと、値はよくそろう'),
        'Lewis 2007（肩の症状がある45人とない45人）。症状のない人も高く出やすい'),
 '38': ('38日目', '小胸筋が短いと、腕を上げるときの肩甲骨の動きが変わる',
        tilt(), box('現場での使い方', ['胸を伸ばす前と後で、腕を上げてみる', '引っかかる角度が変われば続ける', '変わらなければ、別の理由を探す', '「胸が硬いから痛い」とは言わない'], '動きの違いが痛みにつながるかは、まだ不明'),
        'Borstad 2005（肩に痛みのない50人）'),
 '39': ('39日目', '肩甲骨の動きに乱れがあっても、3人に2人は痛くならなかった',
        pie(), box('伝え方', ['「おかしい」「異常」と言わない', '「左右で少し動きが違う」と事実だけ', '今ある痛みは、痛みとして別に見る', '動画で記録し、4週間後に同じ角度で'], 'なりやすさは約1.4倍。必ずなるわけではない'),
        'Hickey 2018（5つの研究・合わせて419人のスポーツ選手。9〜24か月の追跡）'),
 '40': ('40日目', '仕事の合間にできる2つ',
        cards([('胸を伸ばす', 'ドアの枠に前腕を当て、一歩前へ。30秒'), ('壁を押す', 'ひじを伸ばし、背中を少し丸めて遠くへ押す。10回'), ('前と後で比べる', '腕を上げたときの引っかかる角度')]), None,
        'Lynch 2010（大学の水泳選手28人・8週間の運動で、頭と肩が前に出る姿勢が小さくなった）'),
 '41': ('41日目', '巻き肩の人が来たら。この順番で',
        cards([('受診のサイン', 'けがのあと上がらない・夜の痛み・しびれ'), ('測る', '肩の高さ・引っかかる角度・肩甲骨の動画'), ('形と痛みを分ける', '背中の丸さより、痛む動きを見る'),
               ('運動を選ぶ', '目的を決めて、合間にできる2つ'), ('伝え方', '「巻き肩を直しましょう」と言わない'), ('記録', '肩の高さ・角度・痛む時間帯・次の測定日')]), None,
        '36〜40日目・夜の記事のまとめ'),
 '42': ('42日目', 'ミサキのノート　6週間目',
        note_page(), box('高橋さんの今', ['夕方に右の肩の前がじんわり痛む', '右の肩の高さ7.5cm・左6cm', 'シャンプー台の横で、胸伸ばしと壁押し', '1月の第2週に、もう一度測る'], '来週（第7週）は冷え'),
        '残りは323日'),
 'n1': ('受診のサイン6', '肩の痛み。運動の前に、この4つを聞く',
        cards([('けが', '転んだ・ぶつけたあとから腕が上がらない'), ('全身の症状', '熱・理由のない体重の減少・がんの治療歴'), ('首から', '首を動かすと腕まで痛む・しびれる'), ('どの方向も', '上げても下げても動かしにくい状態が続く')]), None,
        'Mitchell 2005（BMJ。肩の痛みの主な原因：腱板・肩関節・鎖骨の先の関節・首）'),
 'n2': ('測り方6', '巻き肩は「ベッドから肩まで」で測る',
        supine(), box('測り方', ['仰向けで、腕は体の横', '肩の後ろの骨（肩峰）を探す', 'ベッドからの距離を定規で読む', '左右とも記録する'], '判断ではなく、変化を追うために使う'),
        'Lewis 2007（同じ人の測り直しは値がよくそろう。症状のない人も高く出やすい）'),
 'n3': ('筋肉の図鑑11', '小胸筋：肩甲骨を前に引く、胸の奥のひも',
        pecminor(), box('仕事', ['肩甲骨を前と下に引く', '深く息を吸うとき肋骨を持ち上げる']).replace('</div>', '<h3 style="margin-top:18px">練習</h3><ul><li>ドアの枠にひじを当て、一歩前へ。30秒×左右2回</li><li>腕にしびれが出たら中止</li></ul></div>', 1),
        'Borstad 2005（短いグループは、腕を上げるときに肩甲骨が後ろに倒れる動きが小さかった）'),
 'n4': ('伝え方6', '「肩が内に入ってますね」と言わない。こう言いかえる',
        rephrase(), None,
        'Barrett 2016（10の研究のまとめ）／Hickey 2018（乱れがあっても65%は痛みが出なかった）'),
 'n5': ('筋肉の図鑑12', '前鋸筋：肩甲骨を肋骨に沿わせる、わきの下ののこぎり',
        serratus(), box('仕事', ['肩甲骨を前に送り、肋骨に沿わせる', '腕を上げるとき肩甲骨を上に回す']).replace('</div>', '<h3 style="margin-top:18px">練習</h3><ul><li>壁押し：ひじを伸ばして遠くへ押す。10回</li><li>肩をすくめない</li></ul></div>', 1),
        'Ludewig 2000（肩の痛みがあるグループで、前鋸筋の働きが小さかった）'),
 'n6': ('一般の方向け6', '巻き肩でも、肩が痛くならない人はたくさんいる',
        pie(), box('家でできること', ['1時間に1回、ドアの枠で胸を伸ばす（30秒）', '壁に両手をついて、遠くへ押す（10回）', '手のひらを外に向けて腕を回す（10回）'], 'けがのあと上がらない・夜の痛み・しびれは整形外科へ'),
        'Barrett 2016／Hickey 2018'),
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
