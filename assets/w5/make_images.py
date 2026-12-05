"""第5週（反り腰）の見出し画像 ec_*.png と図 fig_*.png を作る（HTML → Playwright）
使い方: python3 assets/w5/make_images.py
"""
import pathlib, html
from playwright.sync_api import sync_playwright

OUT = pathlib.Path(__file__).parent
NAVY = '#1c2a49'; ORANGE = '#e87c28'; YEL = '#f2c14e'; BEIGE = '#f3f0e8'; INK = '#1c2a49'; GRAY = '#8f949f'

BASE_CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:'Noto Sans CJK JP',sans-serif;color:{INK}}}
.serif{{font-family:'Noto Serif CJK JP',serif}}
"""

# ---------- 見出し画像 ----------
EC = [
 # key, label, big, sub, title, remain
 ('29', '29日目', '形より先に', '痛みの出方を、先に聞く', '「お腹が出て見えるのは、<br>腰が反ってるから？」', 336),
 ('30', '30日目', 'その人の基準', '骨盤の角度は、骨の形でも変わる', '「私、骨盤が前に<br>倒れてるんですよね？」', 335),
 ('31', '31日目', '腹筋と反り', '測ってみると、結びつかなかった', '「腹筋が弱いから、<br>反り腰なんですか？」', 334),
 ('32', '32日目', '形より動き', '違ったのは、動ける幅', '反り腰の人と腰痛の人。<br>違ったのは「形」ではなく「動き」', 333),
 ('33', '33日目', '続く運動', '種類より、続けやすさ', '「お腹を凹ませたい」に、<br>どの運動を選ぶか', 332),
 ('34', '34日目', '1枚にする', '聞く・測る・分ける・選ぶ', '反り腰のお客様が来たら。<br>受診のサインから運動まで', 331),
 ('35', '35日目', '5週間目', '形を見たら、次に動きを見る', 'ミサキの記録　5週間目<br>「形より、動き」', 330),
 ('n1', '受診のサイン5', '反ると痛い', '10代と中高年で、確かめることが違う', '「反ると痛い」は、<br>年齢で意味が変わる', None),
 ('n2', '測り方5', '骨盤の角度', '人と比べず、その人の変化を見る', '骨盤の傾きは、骨の形でも変わる。<br>測るときの注意', None),
 ('n3', '筋肉の図鑑', '奥のひも', '背骨と脚をつなぐ', '腸腰筋（ちょうようきん）', None),
 ('n4', '伝え方5', '言いかえる', '「反り腰を直しましょう」と言わない', '反り腰のお客様に、<br>つい言ってしまう4つの言葉', None),
 ('n5', '筋肉の図鑑', 'お腹の前の帯', '産後に「すき間」ができる', '腹直筋（ふくちょくきん）', None),
 ('n6', '一般の方向け5', '悪いこと？', '反り腰と腰痛の、本当の関係', '反り腰って、<br>悪いことなの？', None),
]

def ec_html(label, big, sub, title, remain):
    ring = ''
    if remain is not None:
        frac = (365 - remain) / 365
        import math
        r = 132; c = 2 * math.pi * r
        ring = f"""<svg width="300" height="300" style="position:absolute;left:880px;top:40px" viewBox="0 0 300 300">
        <circle cx="150" cy="150" r="{r}" fill="#16223d" stroke="#2f3b57" stroke-width="10"/>
        <circle cx="150" cy="150" r="{r}" fill="none" stroke="{ORANGE}" stroke-width="10" stroke-dasharray="{c*frac:.1f} {c:.1f}" transform="rotate(-90 150 150)"/>
        <text x="150" y="92" text-anchor="middle" font-size="28" font-weight="700" fill="white" font-family="Noto Sans CJK JP">残り</text>
        <text x="150" y="182" text-anchor="middle" font-size="96" font-weight="900" fill="white" font-family="Noto Sans CJK JP">{remain}</text>
        <text x="150" y="226" text-anchor="middle" font-size="28" font-weight="700" fill="white" font-family="Noto Sans CJK JP">日</text></svg>"""
    return f"""<html lang="ja"><head><style>{BASE_CSS}
    #c{{width:1280px;height:670px;background:{NAVY};position:relative;overflow:hidden}}
    .bar{{position:absolute;left:0;top:0;width:14px;height:670px;background:{ORANGE}}}
    .lab{{position:absolute;left:70px;top:56px;font-size:28px;font-weight:700;color:white}}
    .lab b{{color:{ORANGE};margin-right:18px}}
    .big{{position:absolute;left:66px;top:118px;font-size:118px;font-weight:900;color:{YEL};line-height:1.15;white-space:nowrap}}
    .ul{{position:absolute;left:70px;top:270px;width:140px;height:6px;background:{ORANGE}}}
    .sub{{position:absolute;left:70px;top:296px;font-size:28px;font-weight:700;color:white}}
    .tt{{position:absolute;left:70px;top:378px;font-size:46px;font-weight:600;color:white;line-height:1.45}}
    .by{{position:absolute;left:70px;top:604px;font-size:22px;color:#c9cdd6}}
    </style></head><body><div id="c"><div class="bar"></div>
    <div class="lab"><b>ZERO ISLAND</b>{label}</div>
    <div class="big serif">{big}</div><div class="ul"></div>
    <div class="sub">{sub}</div>
    <div class="tt serif">{title}</div>
    <div class="by">零島灯路｜理学療法士</div>{ring}</div></body></html>"""

# ---------- 図 ----------
def box(title, items, note=''):
    lis = ''.join(f'<li>{i}</li>' for i in items)
    n = f'<div class="note">{note}</div>' if note else ''
    return f'<div class="box"><h3>{title}</h3><ul>{lis}</ul>{n}</div>'

def fig_html(label, title, left, right, cite):
    return f"""<html lang="ja"><head><style>{BASE_CSS}
    #c{{width:1280px;background:white;padding:44px 60px 34px;}}
    .lab{{font-size:20px;font-weight:700;color:{ORANGE};margin-bottom:6px}}
    h2{{font-size:38px;font-weight:900;line-height:1.35;margin-bottom:28px}}
    .row{{display:flex;gap:40px;align-items:stretch}}
    .left{{flex:1.05;display:flex;flex-direction:column;justify-content:center}}
    .right{{flex:1}}
    .box{{background:{BEIGE};border-radius:14px;padding:26px 30px;height:100%}}
    .box h3{{font-size:26px;font-weight:900;margin-bottom:12px}}
    .box ul{{list-style:none}}
    .box li{{font-size:22px;line-height:1.55;padding-left:22px;position:relative;margin-bottom:6px}}
    .box li:before{{content:'';position:absolute;left:2px;top:14px;width:9px;height:9px;border-radius:50%;background:{INK}}}
    .note{{font-size:20px;font-weight:700;margin-top:14px}}
    .cite{{font-size:16px;color:{GRAY};margin-top:24px}}
    .cap{{font-size:20px;color:{INK}}}
    .small{{font-size:17px;color:{GRAY}}}
    .grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}}
    .card{{background:{BEIGE};border-radius:14px;padding:20px 22px;min-height:170px}}
    .num{{display:inline-block;width:32px;height:32px;border-radius:50%;background:{INK};color:white;font-weight:900;text-align:center;line-height:32px;font-size:18px;margin-bottom:10px}}
    .card h4{{font-size:25px;font-weight:900;margin-bottom:8px}}
    .card p{{font-size:20px;line-height:1.5}}
    </style></head><body><div id="c">
    <div class="lab">{label}</div><h2>{title}</h2>
    {('<div class="row"><div class="left">'+left+'</div><div class="right">'+right+'</div></div>') if right is not None else left}
    <div class="cite">{cite}</div></div></body></html>"""

def spines():
    # 腰の反りが浅い・ふつう・深い（模式図）
    def path(d):
        return f'M60,20 C{60-d*0.2},80 {60+d*0.3},130 60,170 C{60-d},215 {60-d},265 60,300'
    out = ''
    for i, (d, n, s) in enumerate([(10, '浅い', ''), (35, 'ふつう', ''), (70, '深い', '')]):
        out += f'<g transform="translate({i*170},0)"><circle cx="60" cy="10" r="0" /><path d="{path(d)}" stroke="{INK}" stroke-width="9" fill="none" stroke-linecap="round"/><ellipse cx="{60-d*0.5}" cy="305" rx="46" ry="22" fill="#d9cdb8"/><text x="45" y="360" font-size="24" font-weight="900" fill="{INK}" text-anchor="middle">{n}</text></g>'
    return f'<svg width="520" height="380" viewBox="0 0 520 380" font-family="Noto Sans CJK JP">{out}</svg><div class="small">腰のカーブ（模式図）。深さは人によって大きく違う</div>'

def bars(rows, maxv, unit='%', w=520):
    out = ''
    y = 10
    for name, v, col in rows:
        bw = int(210 * v / maxv)
        out += f'<text x="0" y="{y+30}" font-size="21" font-weight="700" fill="{INK}">{name}</text><rect x="200" y="{y+6}" width="{bw}" height="36" rx="4" fill="{col}"/><text x="{210+bw}" y="{y+33}" font-size="22" font-weight="900" fill="{INK}">{v}{unit}</text>'
        y += 58
    return f'<svg width="{w}" height="{y+10}" viewBox="0 0 {w} {y+10}" font-family="Noto Sans CJK JP">{out}</svg>'

def range_bar():
    # 0〜23°、平均13°
    x0, x1 = 30, 490
    sx = lambda v: x0 + (x1 - x0) * v / 25
    return f'''<svg width="520" height="195" viewBox="0 0 520 195" font-family="Noto Sans CJK JP">
    <line x1="{x0}" y1="110" x2="{x1}" y2="110" stroke="#d8d4ca" stroke-width="4"/>
    <rect x="{sx(0)}" y="92" width="{sx(23)-sx(0)}" height="36" rx="18" fill="{YEL}" opacity="0.85"/>
    <line x1="{sx(13)}" y1="72" x2="{sx(13)}" y2="148" stroke="{INK}" stroke-width="5"/>
    <text x="{sx(13)}" y="58" text-anchor="middle" font-size="22" font-weight="900" fill="{INK}">平均 13°</text>
    <text x="{sx(0)}" y="178" text-anchor="middle" font-size="22" font-weight="700" fill="{INK}">0°</text>
    <text x="{sx(23)}" y="178" text-anchor="middle" font-size="22" font-weight="700" fill="{INK}">23°</text>
    </svg><div class="small">30個の骨盤を、同じ基準の位置にそろえて測った角度の散らばり</div>'''

def triangle():
    pts = [(260, 50, '腹筋の力'), (90, 270, '骨盤の傾き'), (430, 270, '腰の反り')]
    out = ''
    for i in range(3):
        a, b = pts[i], pts[(i+1) % 3]
        out += f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{GRAY}" stroke-width="4" stroke-dasharray="10 10"/>'
        mx, my = (a[0]+b[0])/2, (a[1]+b[1])/2
        out += f'<circle cx="{mx}" cy="{my}" r="18" fill="white" stroke="{ORANGE}" stroke-width="4"/><text x="{mx}" y="{my+8}" text-anchor="middle" font-size="22" font-weight="900" fill="{ORANGE}">×</text>'
    for x, y, t in pts:
        out += f'<circle cx="{x}" cy="{y}" r="62" fill="{BEIGE}" stroke="{INK}" stroke-width="3"/><text x="{x}" y="{y+8}" text-anchor="middle" font-size="22" font-weight="900" fill="{INK}">{t}</text>'
    return f'<svg width="520" height="350" viewBox="0 0 520 350" font-family="Noto Sans CJK JP">{out}</svg><div class="small">健康な31人で測った3つ。意味のある関係は見られなかった</div>'

def shape_vs_move():
    def pair(y, label, a, b, note):
        return f'''<text x="0" y="{y}" font-size="23" font-weight="900" fill="{INK}">{label}</text>
        <text x="0" y="{y+42}" font-size="19" fill="{INK}">腰痛なし</text><rect x="100" y="{y+20}" width="{a}" height="30" rx="4" fill="#9aa1ae"/>
        <text x="0" y="{y+84}" font-size="19" fill="{INK}">腰痛あり</text><rect x="100" y="{y+62}" width="{b}" height="30" rx="4" fill="{YEL}"/>
        <text x="{110+max(a,b)}" y="{y+68}" font-size="21" font-weight="900" fill="{ORANGE}">{note}</text>'''
    return f'''<svg width="540" height="300" viewBox="0 0 540 300" font-family="Noto Sans CJK JP">
    {pair(30, '立ったときの腰の反り', 300, 300, '差なし')}
    {pair(170, '腰を動かせる幅・速さ', 300, 210, '小さい')}</svg>
    <div class="small">43の研究のまとめ（模式図。棒の長さは差の向きだけを表す）</div>'''

def pelvis():
    return f'''<svg width="520" height="260" viewBox="0 0 520 260" font-family="Noto Sans CJK JP">
    <path d="M110,90 C150,40 360,30 420,80 C450,110 440,190 380,220 C320,250 200,250 150,210 C100,170 80,120 110,90 Z" fill="#e9e1d0" stroke="{INK}" stroke-width="3"/>
    <circle cx="410" cy="150" r="11" fill="{ORANGE}"/><text x="400" y="185" font-size="20" font-weight="700" fill="{INK}" text-anchor="end">前の出っぱり</text>
    <circle cx="130" cy="110" r="11" fill="{ORANGE}"/><text x="30" y="80" font-size="20" font-weight="700" fill="{INK}">後ろの出っぱり</text>
    <line x1="130" y1="110" x2="410" y2="150" stroke="{INK}" stroke-width="4"/>
    <line x1="130" y1="110" x2="440" y2="110" stroke="{GRAY}" stroke-width="3" stroke-dasharray="8 8"/>
    <path d="M330,110 A200,200 0 0 1 328,139" stroke="{ORANGE}" stroke-width="4" fill="none"/>
    <text x="345" y="133" font-size="22" font-weight="900" fill="{ORANGE}">角度</text>
    </svg><div class="small">骨盤を横から見た模式図。2つの出っぱりを結んだ線の傾きを読む</div>'''

def psoas():
    return f'''<svg width="520" height="380" viewBox="0 0 520 380" font-family="Noto Sans CJK JP">
    <rect x="235" y="10" width="50" height="190" rx="10" fill="#cfc6b3"/>
    <g fill="#e9e1d0">{''.join(f'<rect x="232" y="{14+i*38}" width="56" height="30" rx="6"/>' for i in range(5))}</g>
    <path d="M200,230 C170,190 180,140 230,40 L250,40 C230,140 230,200 260,240 Z" fill="#e07f72"/>
    <path d="M120,200 C130,240 190,260 250,280 L262,262 C200,240 160,220 150,190 Z" fill="#e8a397"/>
    <path d="M250,250 C270,290 280,320 300,350" stroke="#e07f72" stroke-width="22" fill="none" stroke-linecap="round"/>
    <rect x="290" y="300" width="40" height="80" rx="12" fill="#cfc6b3" transform="rotate(-15 310 340)"/>
    <text x="300" y="70" font-size="20" font-weight="700" fill="{INK}">腰の背骨</text>
    <text x="40" y="180" font-size="20" font-weight="700" fill="{INK}">骨盤の内側</text>
    <text x="345" y="350" font-size="20" font-weight="700" fill="{INK}">太ももの骨</text></svg>
    <div class="small">大腰筋と腸骨筋が合流して、太ももの骨へ（模式図）</div>'''

def recti():
    return f'''<svg width="520" height="380" viewBox="0 0 520 380" font-family="Noto Sans CJK JP">
    <rect x="130" y="20" width="110" height="320" rx="30" fill="#e07f72"/>
    <rect x="280" y="20" width="110" height="320" rx="30" fill="#e07f72"/>
    {''.join(f'<line x1="135" y1="{y}" x2="235" y2="{y}" stroke="white" stroke-width="4"/><line x1="285" y1="{y}" x2="385" y2="{y}" stroke="white" stroke-width="4"/>' for y in (100,170,240))}
    <line x1="260" y1="20" x2="260" y2="340" stroke="#d8d4ca" stroke-width="6"/>
    <circle cx="260" cy="205" r="9" fill="{INK}"/>
    <line x1="240" y1="200" x2="280" y2="200" stroke="{ORANGE}" stroke-width="4"/>
    <text x="400" y="200" font-size="20" font-weight="900" fill="{ORANGE}">すき間</text>
    <text x="400" y="228" font-size="18" fill="{INK}">指2本以上で</text><text x="400" y="252" font-size="18" fill="{INK}">「離開」</text>
    <text x="50" y="370" font-size="18" fill="{GRAY}">左右の腹直筋と、真ん中の白線（模式図）</text></svg>'''

def note_page():
    return f'''<div style="background:#fbf8f0;border:2px solid #e6dfcf;border-radius:14px;padding:30px 36px;background-image:repeating-linear-gradient(transparent,transparent 47px,#e6dfcf 48px)">
    <p style="font-size:24px;line-height:48px">1週目　腰痛<br>2週目　肩こり<br>3週目　側弯<br>4週目　猫背<br>5週目　反り腰</p>
    <p class="serif" style="font-size:30px;line-height:48px;font-weight:700;margin-top:0">形を見たら、次に動きを見る。<br>動きを見たら、続けられるかを聞く</p></div>'''

def cards(items):
    return '<div class="grid">' + ''.join(f'<div class="card"><span class="num">{i+1}</span><h4>{h}</h4><p>{p}</p></div>' for i, (h, p) in enumerate(items)) + '</div>'

def rephrase():
    rows = [('反り腰を直しましょう', '今の角度を測って、4週間後に比べましょう'),
            ('腹筋が弱いから反るんです', 'お腹の力がつくと、立ち仕事で疲れにくくなります'),
            ('反り腰だから腰が痛いんです', '同じ姿勢が長いと、どんな腰でも重くなります'),
            ('骨盤を立てて', '30分に1回、腰を左右にゆらしてみましょう')]
    out = ''.join(f'<div style="display:flex;gap:16px;align-items:center;margin-bottom:14px"><div style="flex:1;background:#eceef2;border-radius:12px;padding:16px 20px;font-size:22px;color:#5b6170;text-decoration:line-through">{a}</div><div style="font-size:28px;color:{ORANGE};font-weight:900">→</div><div style="flex:1.4;background:{BEIGE};border-radius:12px;padding:16px 20px;font-size:22px;font-weight:700">{b}</div></div>' for a, b in rows)
    return out

FIG = {
 '29': ('29日目', '反りの深さと腰痛は、はっきり結びついていない',
        spines(), box('運動の前に聞く4つ', ['痛みはいつ出るか。夜も痛むか', '脚のしびれ・歩くと脚がつらいか', '反らすと鋭く痛むか（10代のスポーツ）', '気になるのは見た目か、つらさか'], '当てはまれば、先に整形外科へ'),
        '54の研究で、背骨のカーブと痛みに関係は見られず（Christensen 2008）／女性は反りが大きい傾向（Laird 2014）'),
 '30': ('30日目', '同じ姿勢でも、骨盤の角度は骨の形で変わる',
        range_bar(), box('測るときの決まり', ['人と比べて「倒れすぎ」と言わない', '同じ人・同じ靴・同じ時間帯', '左右差だけで「ゆがみ」と言わない', 'つらい動作も一緒に記録する'], '比べるのは、その人の4週間前'),
        'Preece 2008（骨盤30個）／Herrington 2011（健康な120人で、測り直しても値がそろった）'),
 '31': ('31日目', '腹筋の力と腰の反りは、測ると結びつかなかった',
        triangle(), box('伝え方', ['「腹筋が弱いから反る」と言わない', '腹筋の目的を言いかえる（疲れにくくする）', '反りを見たいなら、前後で同じ方法で測る', '本人が始めた運動は止めずに活かす'], '8週間の腹筋の練習でも、反りは変わらなかった'),
        'Walker 1987（20〜33歳の31人）／Levine 1997（8週間の腹筋の練習）'),
 '32': ('32日目', '腰痛の有無で、反りは同じ。違ったのは動く幅と速さ',
        shape_vs_move(), box('現場で見ること', ['前屈・反らす・横に倒す・ひねるの幅', '「反らすと怖い」などの言葉', '立ち仕事の合間に動かす回数'], '形を正すより、合間に動かす'),
        'Laird 2014（43の研究のまとめ）。動きが小さいのが先か、痛みが先かはわかっていない'),
 '33': ('33日目', '産後の腹直筋離開は、時間とともに減っていく',
        bars([('妊娠21週', 33.1, '#9aa1ae'), ('産後6週', 60.0, YEL), ('産後6か月', 45.4, YEL), ('産後12か月', 32.6, YEL)], 60)
        + '<div class="small">初めて出産した女性300人。指2本以上の広がりがある人の割合</div>',
        box('運動の選び方', ['産後の人は、腹筋の左右の幅を確かめる', '種類より、本人が続けられるもの', '目的を分けて書く（見た目／腰の重さ）', '4週間後に同じ方法で測る'], '運動で痛みは100点中 約15点下がった'),
        'Sperstad 2016（12か月時点で、離開の有無で腰や骨盤の痛みに差なし）／Hayden 2021（249の試験）'),
 '34': ('34日目', '反り腰の人が来たら。この順番で',
        cards([('受診のサイン', '10代で反ると痛い・歩くと脚がつらい・しびれ'), ('測る', '骨盤の角度・前屈の距離・反らした感じ'), ('形と痛みを分ける', '反りの深さより、動ける幅を見る'),
               ('運動を選ぶ', '種類より続けやすさ。産後は腹筋の幅も'), ('伝え方', '「反り腰を直しましょう」と言わない'), ('記録', '角度・前屈・つらい時間帯・次の測定日')]), None,
        '29〜33日目・夜の記事のまとめ'),
 '35': ('35日目', 'ミサキのノート　5週間目',
        note_page(), box('山本さんの今', ['夕方の腰の重さは「ずしっと」', '前屈は床まで10cm', 'レジの裏で、かかとの上げ下げと腰ゆらし30秒', '1月の第1週に、もう一度測る'], '来週（第6週）は巻き肩'),
        '残りは330日'),
 'n1': ('受診のサイン5', '「反ると痛い」は、年齢で確かめることが違う',
        '<div class="cap" style="font-weight:900;margin-bottom:8px">10代・20代のスポーツ選手：腰椎分離症</div>'
        + bars([('一般の人', 5.9, '#9aa1ae'), ('ラグビー・柔道', 20, YEL), ('プロ野球・サッカー', 30, YEL)], 30)
        + '<div class="small">数字は分離症が見られた割合（ラグビー・柔道、プロは「約」）</div>',
        box('中高年：脊柱管狭窄症のサイン', ['歩くと脚やお尻がつらくなる', '座る・前かがみで楽になる', '腰を30秒反らすと太ももが痛む', '脚のしびれ・力が入りにくい'], '当てはまれば、運動の前に整形外科へ'),
        'Sakai 2009（日本の一般の人2,000人のCT）／Sakai 2010／Genevay 2010'),
 'n2': ('測り方5', '骨盤の傾きは、2つの出っぱりを結んだ線で読む',
        pelvis(), box('測るときの決まり', ['裸足で、いつもどおりに立つ', '左右とも測って平均を記録', '人と比べない（骨の形で0〜23°散らばる）', '同じ人が、4週間後に同じ方法で'], '同じ人の変化を追う道具として使う'),
        'Herrington 2011（健康な120人）／Preece 2008（骨盤30個）'),
 'n3': ('筋肉の図鑑9', '腸腰筋：背骨と脚をつなぐ奥のひも',
        psoas(), box('仕事', ['脚を前に持ち上げる（股関節を曲げる）', '歩く・階段を上る・立ち上がる']) .replace('</div>', '<h3 style="margin-top:18px">練習</h3><ul><li>片ひざ立ちで、脚の付け根の前を伸ばす。30秒×左右2回</li><li>腰を反らして伸ばさない</li></ul></div>', 1),
        '「硬いと反り腰になる」という説明に、はっきりした結論はまだない'),
 'n4': ('伝え方5', '「反り腰を直しましょう」と言わない。こう言いかえる',
        rephrase(), None,
        'Christensen 2008（54の研究）／Laird 2014（43の研究のまとめ）'),
 'n5': ('筋肉の図鑑10', '腹直筋：産後に「すき間」ができる、お腹の前の帯',
        recti(), box('確かめ方', ['仰向けでひざを立て、頭を少し上げる', 'おへその上・おへそ・下で幅を測る', '指2本以上・押すと痛む・真ん中がふくらむ'], '気になるときは、産後ケアの専門家へ'),
        'Sperstad 2016（初めて出産した女性300人。産後6週で60.0%）'),
 'n6': ('一般の方向け5', '反り腰でも、腰痛のない人はたくさんいる',
        shape_vs_move(), box('家でできること', ['30分に1回、腰を左右にゆらす（10秒）', 'かかとの上げ下げ10回', '両手を腰に当てて、小さく前後に動かす'], '反らすと痛む・脚がつらい・しびれは整形外科へ'),
        'Laird 2014／Christensen 2008'),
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
