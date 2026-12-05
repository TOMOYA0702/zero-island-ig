"""第7週（冷え）の見出し画像 ec_*.png と図 fig_*.png を作る（w5 の部品を使う）
使い方: python3 assets/w7/make_images.py
"""
import pathlib, importlib.util
from playwright.sync_api import sync_playwright

OUT = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location('w5', OUT.parent / 'w5' / 'make_images.py')
w5 = importlib.util.module_from_spec(spec); spec.loader.exec_module(w5)
ec_html, fig_html, box, bars, cards = w5.ec_html, w5.fig_html, w5.box, w5.bars, w5.cards
INK, ORANGE, YEL, BEIGE, GRAY = w5.INK, w5.ORANGE, w5.YEL, w5.BEIGE, w5.GRAY
BLUE = '#7fa7d9'; RED = '#e07f72'

EC = [
 ('43', '43日目', '指の色', '冷え性は、いろいろ入る大きな箱', '「手足が冷たいのは、<br>血のめぐりが悪いから？」', 322),
 ('44', '44日目', '温度と点数', '感じている冷たさも、記録になる', '「冷えって、<br>測れるんですか？」', 321),
 ('45', '45日目', '真ん中を守る', '手足の冷たさは、体の仕組みでもある', '「寒いと手が冷たくなるのは、<br>体が守ってるから？」', 320),
 ('46', '46日目', '第2の心臓', '座っているあいだ、ポンプは休む', '座りっぱなしの足が冷える理由。<br>ふくらはぎは「第2の心臓」？', 319),
 ('47', '47日目', '2週間歩く', '温度より先に、感じ方が変わった', '「冷え性に、<br>運動って効くんですか？」', 318),
 ('48', '48日目', '1枚にする', '聞く・測る・分ける・選ぶ', '冷えのお客様が来たら。<br>受診のサインから運動まで', 317),
 ('49', '49日目', '7週間目', '目に見えないものは、点数にする', 'ミサキの記録　7週間目<br>「感じ方も、記録になる」', 316),
 ('n1', '受診のサイン7', '白くなる指', 'レイノー現象は、一度病院で', '指が白くなる冷えは、<br>一度病院で確かめる', None),
 ('n2', '測り方7', '2つで測る', '温度と、0〜10の点数', '冷えは<br>「温度」と「点数」の2つで測る', None),
 ('n3', '筋肉の図鑑', '表の力こぶ', '歩くたびに血を押し上げる', '腓腹筋（ひふくきん）', None),
 ('n4', '伝え方7', '言いかえる', '「冷え性は体質だから」と言わない', '冷えのお客様に、<br>つい言ってしまう4つの言葉', None),
 ('n5', '筋肉の図鑑', '奥の平たい筋', '座っていても立っていても働く', 'ヒラメ筋（ひらめきん）', None),
 ('n6', '一般の方向け7', '病気なの？', '冷えの仕組みと、歩くことの効果', '冷え性って、<br>病気なの？', None),
]

def fingers():
    cols = [('white', '白', '縮む'), ('#a38cc4', '紫', '血が足りない'), (RED, '赤', '戻る')]
    out = ''
    for i, (c, n, s) in enumerate(cols):
        x = 30 + i * 165
        out += f'''<rect x="{x+35}" y="40" width="60" height="190" rx="30" fill="{c}" stroke="{INK}" stroke-width="3"/>
        <text x="{x+65}" y="275" text-anchor="middle" font-size="28" font-weight="900" fill="{INK}">{n}</text>
        <text x="{x+65}" y="310" text-anchor="middle" font-size="19" fill="{INK}">{s}</text>'''
        if i < 2: out += f'<text x="{x+135}" y="145" font-size="34" font-weight="900" fill="{ORANGE}">→</text>'
    return f'<svg width="520" height="340" viewBox="0 0 520 340" font-family="Noto Sans CJK JP">{out}</svg><div class="small">レイノー現象の指の色の変化（模式図）</div>'

def two_measures(temp_lab='指先 26.5℃ / 足の甲 24.0℃', score='手 6 / 足 8'):
    return f'''<div style="display:flex;gap:18px">
    <div class="card" style="flex:1"><h4>温度</h4><p style="font-size:30px;font-weight:900;color:{BLUE}">℃</p><p>{temp_lab}</p></div>
    <div class="card" style="flex:1"><h4>冷たさの点数</h4><p style="font-size:30px;font-weight:900;color:{ORANGE}">0〜10</p><p>{score}</p></div></div>
    <div class="small" style="margin-top:10px">2つは、必ずしも一緒には動かない</div>'''

def body_core():
    return f'''<svg width="520" height="360" viewBox="0 0 520 360" font-family="Noto Sans CJK JP">
    <circle cx="260" cy="50" r="34" fill="{RED}" opacity="0.85"/>
    <rect x="215" y="90" width="90" height="140" rx="30" fill="{RED}" opacity="0.85"/>
    <path d="M215,110 L150,220" stroke="{BLUE}" stroke-width="26" stroke-linecap="round"/>
    <path d="M305,110 L370,220" stroke="{BLUE}" stroke-width="26" stroke-linecap="round"/>
    <path d="M235,230 L215,340" stroke="{BLUE}" stroke-width="28" stroke-linecap="round"/>
    <path d="M285,230 L305,340" stroke="{BLUE}" stroke-width="28" stroke-linecap="round"/>
    <text x="330" y="160" font-size="21" font-weight="900" fill="{INK}" text-anchor="start" dx="60">胴体：守る</text>
    <text x="20" y="260" font-size="21" font-weight="900" fill="{INK}">手足：血管を細く</text>
    <text x="20" y="288" font-size="18" fill="{INK}">（熱を逃がさない）</text></svg>
    <div class="small">寒いとき、体は真ん中の熱を守る（模式図）</div>'''

def calf_pump():
    return f'''<svg width="520" height="360" viewBox="0 0 520 360" font-family="Noto Sans CJK JP">
    <path d="M200,20 C150,100 150,200 190,300 L250,300 C270,200 280,100 250,20 Z" fill="{RED}" opacity="0.85"/>
    <path d="M225,330 L225,40" stroke="{BLUE}" stroke-width="14" stroke-linecap="round"/>
    <path d="M205,80 L225,40 L245,80" stroke="{BLUE}" stroke-width="10" fill="none" stroke-linecap="round"/>
    <text x="300" y="70" font-size="22" font-weight="900" fill="{INK}">心臓のほうへ</text>
    <text x="300" y="180" font-size="21" font-weight="700" fill="{INK}">筋肉が縮むたびに</text>
    <text x="300" y="208" font-size="21" font-weight="700" fill="{INK}">静脈を押して血を上へ</text>
    <text x="300" y="300" font-size="18" fill="{GRAY}">座っているあいだは休む</text></svg>
    <div class="small">ふくらはぎのポンプ（模式図）</div>'''

def steps_bar():
    return bars([('ふだん', 3000, '#9aa1ae'), ('＋2,000歩', 5000, YEL), ('研究（＋5,000歩）', 8000, YEL)], 8000, unit='歩').replace('>3000歩<', '>3,000歩<').replace('>5000歩<', '>5,000歩<').replace('>8000歩<', '>8,000歩<') + \
        '<div class="small">森さんの1日の歩数の目安。まずは2,000歩足すところから</div>'

def note_page():
    return f'''<div style="background:#fbf8f0;border:2px solid #e6dfcf;border-radius:14px;padding:26px 36px;background-image:repeating-linear-gradient(transparent,transparent 43px,#e6dfcf 44px)">
    <p style="font-size:22px;line-height:44px">1週目　腰痛　／　2週目　肩こり<br>3週目　側弯　／　4週目　猫背<br>5週目　反り腰　／　6週目　巻き肩<br>7週目　冷え</p>
    <p class="serif" style="font-size:28px;line-height:44px;font-weight:700">目に見えないものは、点数にする。<br>本人の感じ方も、記録になる</p></div>'''

def rephrase():
    rows = [('冷え性は体質だから仕方ない', '体が熱を守る仕組みが、強めに働いているのかもしれません'),
            ('血のめぐりが悪いですね', '手足の温度と冷たさの点数を、今日から記録しましょう'),
            ('ふくらはぎを動かせば温まります', 'ふくらはぎは、足の血を戻す手伝いをしています'),
            ('もっと運動しないと', '今の歩数に、まず2,000歩足してみましょう')]
    return ''.join(f'<div style="display:flex;gap:16px;align-items:center;margin-bottom:14px"><div style="flex:1;background:#eceef2;border-radius:12px;padding:16px 20px;font-size:22px;color:#5b6170;text-decoration:line-through">{a}</div><div style="font-size:28px;color:{ORANGE};font-weight:900">→</div><div style="flex:1.4;background:{BEIGE};border-radius:12px;padding:16px 20px;font-size:22px;font-weight:700">{b}</div></div>' for a, b in rows)

def calf_muscle(deep=False):
    outer = f'<path d="M190,30 C130,110 140,220 200,280 L240,280 C300,220 310,110 250,30 Z" fill="{RED}" opacity="{0.35 if deep else 0.9}"/>'
    inner = f'<path d="M180,120 C160,180 175,250 205,300 L235,300 C265,250 280,180 260,120 Z" fill="#c9635a" opacity="{0.95 if deep else 0.35}"/>'
    lab = 'ヒラメ筋（奥・平たい）' if deep else '腓腹筋（表・2つの頭）'
    return f'''<svg width="520" height="360" viewBox="0 0 520 360" font-family="Noto Sans CJK JP">
    {outer}{inner}<rect x="205" y="290" width="30" height="50" rx="8" fill="#e9e1d0" stroke="{INK}" stroke-width="2"/>
    <text x="300" y="120" font-size="22" font-weight="900" fill="{INK}">{lab}</text>
    <text x="300" y="320" font-size="19" fill="{INK}">アキレス腱 → かかと</text></svg>
    <div class="small">ふくらはぎを後ろから見た模式図</div>'''

FIG = {
 '43': ('43日目', '指の色が変わる冷えは、一度病院で確かめる',
        fingers(), box('運動の前に聞く4つ', ['寒いと指が白・紫に変わるか', '指先に治りにくい傷はないか', '関節の痛み・だるさ・息切れ・むくみ', '困っているのは冷たさか、眠れないことか'], '当てはまれば、まず内科や皮膚科へ'),
        'Garner 2015（33の研究・3万3千人あまり。一次性レイノー現象は一般の人の約4.85%）'),
 '44': ('44日目', '冷えは「温度」と「感じ方」の2つで見る',
        two_measures(), box('測るときの決まり', ['5分座ってから測る', '同じ部屋・同じ時間帯', '手と足を別々に点数で聞く', '2週間後・4週間後に比べる'], '冷えを感じる人は、温度と感じ方の両方が違った'),
        'Nagashima 2002（冷えを感じる女性6人と感じない女性6人の比較）'),
 '45': ('45日目', '寒いとき、体はまず真ん中を守る',
        body_core(), box('伝え方', ['「血のめぐりが悪い」と決めつけない', '胴体が冷えていないかも聞く', '温める工夫と、熱を作る工夫を分ける'], '反応の強さは、体格・性別・体力で変わる'),
        'Castellani 2016（寒さへの体の反応のレビュー）'),
 '46': ('46日目', 'ふくらはぎは、脚の血を心臓へ戻すポンプ',
        calf_pump(), box('現場での使い方', ['1時間に1回、かかとの上げ下げ10回', '夕方のむくみも一緒に聞く', '「温まる」ではなく「血を戻す手伝い」'], '動かして足が温まるかは、まだわかっていない'),
        'Uhl 2015（200人分・400本の脚の静脈の解剖）'),
 '47': ('47日目', '2週間歩いたら、冷たさの感じ方と眠りが変わった',
        steps_bar(), box('研究でわかったこと', ['指先・足先の冷たさが減った', '全身と足の温かさ・心地よさが上がった', '眠りの質が良くなった', '足の皮膚の温度は変わらなかった'], '各グループ8人の小さな研究'),
        'Yamazaki 2023（冷えに悩む20〜21歳の女性16人。週4日以上、ふだんより1日5,000歩以上）'),
 '48': ('48日目', '冷えの人が来たら。この順番で',
        cards([('受診のサイン', '指が白・紫になる・治りにくい傷・ほかの体の変化'), ('測る', '指先と足の甲の温度・冷たさの点数・歩数'), ('仕組みを説明', '手足の冷たさは、真ん中を守る仕組みでもある'),
               ('運動を選ぶ', '歩く量を少しずつ。座りっぱなしはかかと上げ'), ('伝え方', '「体質だから仕方ない」と言わない'), ('記録', '温度・点数・歩数・眠り・次の測定日')]), None,
        '43〜47日目・夜の記事のまとめ'),
 '49': ('49日目', 'ミサキのノート　7週間目',
        note_page(), box('森さんの今', ['寒いと指が白→赤に変わる。病院で相談予定', '指先26.5℃・足の甲24.0℃', '冷たさの点数 手6・足8', 'お昼休みに10分歩く'], '来週（第8週）は生理'),
        '残りは316日'),
 'n1': ('受診のサイン7', '指が白くなる冷えは、一度病院で確かめる',
        fingers(), box('まず内科や皮膚科へ', ['寒いと指が白や紫に変わる', '指先に治りにくい傷・硬い皮膚', '関節の痛み・だるさ・息切れ・むくみ', '片側だけ急に冷たく痛くなった'], '運動は並行して続けてよい'),
        'Garner 2015（一次性レイノー現象：女性・家族歴・喫煙・片頭痛と関係）'),
 'n2': ('測り方7', '冷えは「温度」と「点数」の2つで測る',
        two_measures('右手中指の先・右足の甲', '手と足を別々に 0〜10'), box('測るときの決まり', ['着いて5分座ってから', '人と比べない', '温度が変わらなくても点数の変化を大事に'], '歩く運動で、感じ方は変わったが温度は変わらなかった'),
        'Nagashima 2002／Yamazaki 2023'),
 'n3': ('筋肉の図鑑13', '腓腹筋：歩くたびに血を押し上げる、ふくらはぎの表の力こぶ',
        calf_muscle(False), box('仕事', ['つま先立ちになる（足首を伸ばす）', 'ひざを曲げる手伝い']).replace('</div>', '<h3 style="margin-top:18px">練習</h3><ul><li>かかとの上げ下げ。2秒で上げ、2秒で下ろす×10回</li><li>座りっぱなしの日は1時間に1回</li></ul></div>', 1),
        'Uhl 2015（ふくらはぎの静脈は、脚の静脈ポンプの中でいちばん強い）'),
 'n4': ('伝え方7', '「冷え性は体質だから」と言わない。こう言いかえる',
        rephrase(), None,
        'Castellani 2016（反応の強さは体格・性別・体力で変わる）／Yamazaki 2023'),
 'n5': ('筋肉の図鑑14', 'ヒラメ筋：座っていても立っていても働く、ふくらはぎの奥の平たい筋肉',
        calf_muscle(True), box('仕事', ['足首を伸ばす', '立っているとき体が前に倒れないよう支える']).replace('</div>', '<h3 style="margin-top:18px">練習</h3><ul><li>座ってかかと上げ。つま先は床のまま×20回</li><li>デスクワークの合間に</li></ul></div>', 1),
        'Uhl 2015（ヒラメ筋の静脈も、ふくらはぎのポンプの部品として調べられている）'),
 'n6': ('一般の方向け7', '冷え性は、体が熱を守る仕組みと、感じ方の違い',
        body_core(), box('家でできること', ['お昼休みなどに10分歩く', '1時間に1回かかとの上げ下げ（10回）', '首・手首・足首を覆うものを1枚足す'], '指が白・紫に変わるときは病院へ'),
        'Castellani 2016／Nagashima 2002／Yamazaki 2023'),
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
