"""第9週（眠りと自律神経）の見出し画像 ec_*.png と図 fig_*.png を作る（w5 の部品を使う）
使い方: python3 assets/w9/make_images.py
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
 ('57', '57日目', '分けて聞く', '寝つき・目覚め・昼間の眠気', '「寝つけないのは、<br>自律神経が乱れてるから？」', 308),
 ('58', '58日目', '睡眠日誌', '眠りは、長さよりパターンで見る', '「何時間寝ればいいんですか？」<br>睡眠日誌をつける', 307),
 ('59', '59日目', 'ゆらぐ心臓', '健康な心臓は、メトロノームではない', '「自律神経って、<br>測れるんですか？」', 306),
 ('60', '60日目', '布団の外へ', 'スマホはゼロにしなくていい', '寝る前のスマホで、眠りはどう変わる？<br>紙の本と比べた研究', 305),
 ('61', '61日目', '66の研究', '運動は、眠りを支える土台', '「眠るために、<br>運動したほうがいいですか？」', 304),
 ('62', '62日目', '1枚にする', '聞く・記録する・分ける・選ぶ', '眠れないお客様が来たら。<br>受診のサインから運動まで', 303),
 ('63', '63日目', '9週間目', '大きな言葉を、小さく分ける', 'ミサキの記録　9週間目<br>「大きな言葉を、小さく分ける」', 302),
 ('n1', '受診のサイン9', 'いびき', '昼間の眠気も一緒に聞く', '眠れない人に聞く<br>「いびき」と「昼間の眠気」', None),
 ('n2', '測り方9', '1週間の日誌', '6つの欄で、眠りのパターンを見る', '眠りは<br>「1週間の睡眠日誌」で見る', None),
 ('n3', '筋肉の図鑑', '呼吸のドーム', '呼吸のリズムを作る', '横隔膜（おうかくまく）', None),
 ('n4', '伝え方9', '言いかえる', '「自律神経が乱れてますね」と言わない', '眠れないお客様に、<br>つい言ってしまう4つの言葉', None),
 ('n5', '筋肉の図鑑', 'あごの力持ち', '寝ているあいだも食いしばる', '咬筋（こうきん）', None),
 ('n6', '一般の方向け9', '眠れない夜', '研究でわかっている、できること', '眠れない夜に、<br>できること', None),
]

def three_kinds():
    return cards([('寝つき', '布団に入ってから眠るまでが長い'), ('夜中の目覚め', '何度も目が覚める・早く目が覚める'), ('昼間の眠気', '会議中や運転中に強く眠い')])

def stop4():
    return cards([('いびき', '話し声より大きい・ドア越しに聞こえる'), ('昼間の疲れ', '疲れ・だるさ・眠気をよく感じる'), ('止まる息', '寝ているとき息が止まると言われた'), ('血圧', '高血圧がある・治療を受けている')])

def diary():
    cols = ['布団に入った', '眠った', '夜中に起きた', '起きた', '目覚め', '寝る前1時間']
    vals = [('月', '23:30', '0:00', '3回', '6:30', '4', 'スマホ'), ('火', '23:00', '23:40', '2回', '6:30', '5', 'スマホ'), ('水', '23:15', '23:30', '1回', '6:30', '6', '入浴')]
    head = '<th></th>' + ''.join(f'<th style="padding:8px 8px;font-size:17px;background:{INK};color:white">{c}</th>' for c in cols)
    rows = ''.join('<tr>' + ''.join(f'<td style="padding:8px 8px;font-size:19px;text-align:center">{v}</td>' for v in r) + '</tr>' for r in vals)
    return f'<table style="border-collapse:collapse;background:{BEIGE};width:100%"><tr>{head}</tr>{rows}</table><div class="small" style="margin-top:10px">睡眠日誌の例（1週間ためてから一緒に見る）</div>'

def hrv():
    import math
    beats = [60, 158, 262, 355, 462, 552, 660]
    lines = ''.join(f'<line x1="{x}" y1="60" x2="{x}" y2="150" stroke="{RED}" stroke-width="5"/>' for x in beats)
    gaps = ''.join(f'<text x="{(beats[i]+beats[i+1])/2}" y="190" text-anchor="middle" font-size="18" fill="{INK}">{(beats[i+1]-beats[i])/100:.2f}秒</text>' for i in range(len(beats)-1))
    return f'''<svg width="540" height="240" viewBox="0 0 700 240" font-family="Noto Sans CJK JP">
    <line x1="20" y1="150" x2="690" y2="150" stroke="#d8d4ca" stroke-width="3"/>{lines}{gaps}
    <text x="20" y="40" font-size="22" font-weight="900" fill="{INK}">心拍の間隔は、1拍ごとに少しずつゆらぐ</text></svg>
    <div class="small">心拍変動（HRV）の模式図</div>'''

def phone_vs_book():
    rows = [('寝つくまでの時間', '長くなった'), ('夜の眠気', '弱まった'), ('メラトニン', '減った'), ('体内時計', '後ろにずれた'), ('次の朝の目覚め', '悪くなった')]
    return '<div style="font-size:21px">' + ''.join(f'<div style="display:flex;gap:12px;margin-bottom:10px"><div style="flex:1;background:{BEIGE};border-radius:10px;padding:10px 16px;font-weight:700">{a}</div><div style="flex:1;background:#fdecd9;border-radius:10px;padding:10px 16px;color:{ORANGE};font-weight:900">{b}</div></div>' for a, b in rows) + '</div><div class="small">光る画面の電子書籍で読んだ日（紙の本の日と比べて）</div>'

def sleep_effects():
    return bars([('眠っている時間', 1, '#9aa1ae'), ('眠りの効率', 1, '#9aa1ae'), ('寝つくまでの時間', 1.5, YEL), ('眠りの質', 2, ORANGE)], 2, unit='').replace('>1<', '>少し<').replace('>1.5<', '>少し〜中<').replace('>2<', '>中くらい<') + '<div class="small">運動を続けた人での変化の大きさ（模式図）</div>'

def note_page():
    return f'''<div style="background:#fbf8f0;border:2px solid #e6dfcf;border-radius:14px;padding:24px 34px;background-image:repeating-linear-gradient(transparent,transparent 41px,#e6dfcf 42px)">
    <p style="font-size:20px;line-height:42px">1週目 腰痛 ／ 2週目 肩こり ／ 3週目 側弯<br>4週目 猫背 ／ 5週目 反り腰 ／ 6週目 巻き肩<br>7週目 冷え ／ 8週目 生理 ／ 9週目 眠り</p>
    <p class="serif" style="font-size:28px;line-height:42px;font-weight:700">大きな言葉を、小さく分ける。<br>分けたら、1つずつ確かめる</p></div>'''

def rephrase():
    rows = [('自律神経が乱れてますね', '寝つき、夜中の目覚め、昼間の眠気、どれがいちばん困っていますか'),
            ('8時間は寝ないと', 'まず1週間、睡眠日誌をつけてみましょう'),
            ('スマホはやめましょう', '布団に入ったら見ない、から始めてみませんか'),
            ('運動すれば眠れます', '運動は、眠りを少しずつ支える土台になります')]
    return ''.join(f'<div style="display:flex;gap:16px;align-items:center;margin-bottom:14px"><div style="flex:1;background:#eceef2;border-radius:12px;padding:16px 20px;font-size:22px;color:#5b6170;text-decoration:line-through">{a}</div><div style="font-size:28px;color:{ORANGE};font-weight:900">→</div><div style="flex:1.4;background:{BEIGE};border-radius:12px;padding:16px 20px;font-size:22px;font-weight:700">{b}</div></div>' for a, b in rows)

def diaphragm():
    return f'''<svg width="520" height="380" viewBox="0 0 520 380" font-family="Noto Sans CJK JP">
    <path d="M80,60 C120,20 400,20 440,60 L440,300 L80,300 Z" fill="none" stroke="#cfc6b3" stroke-width="12"/>
    <path d="M90,230 C150,110 370,110 430,230" stroke="{RED}" stroke-width="18" fill="none" stroke-linecap="round"/>
    <path d="M90,250 C150,175 370,175 430,250" stroke="{RED}" stroke-width="6" fill="none" stroke-dasharray="10 8" opacity="0.7"/>
    <text x="200" y="100" font-size="20" font-weight="700" fill="{INK}">胸（肺）</text>
    <text x="235" y="285" font-size="20" font-weight="700" fill="{INK}">お腹</text>
    <text x="80" y="335" font-size="19" fill="{INK}">太線：ゆるむ＝上がって息が出る</text>
    <text x="80" y="365" font-size="19" fill="{ORANGE}">点線：縮む＝下がって吸う</text></svg>
    <div class="small">横隔膜を前から見た模式図</div>'''

def masseter():
    return f'''<svg width="520" height="330" viewBox="0 0 520 330" font-family="Noto Sans CJK JP">
    <path d="M150,40 C80,60 70,200 140,280 C200,320 330,320 380,280 C440,220 430,80 360,40 Z" fill="#e9e1d0" stroke="{INK}" stroke-width="3"/>
    <path d="M330,120 L380,130 L395,250 L345,265 Z" fill="{RED}" opacity="0.9"/>
    <circle cx="400" cy="110" r="10" fill="{INK}"/>
    <text x="410" y="95" font-size="18" fill="{INK}">耳</text>
    <text x="250" y="305" font-size="20" font-weight="900" fill="{INK}">咬筋：ほおの横〜あごの角</text></svg>
    <div class="small">顔を横から見た模式図</div>'''

FIG = {
 '57': ('57日目', '「自律神経の乱れ」で止めず、3つに分けて聞く',
        three_kinds(), None,
        'Chung 2008（睡眠時無呼吸の4つの質問。2,467人）／Qaseem 2016（不眠症の最初の治療は認知行動療法）'),
 '58': ('58日目', '眠りは、時間の長さよりパターンで見る',
        diary(), box('目安', ['健康な大人：1日7〜9時間', '65歳以上：7〜8時間', '時間より、困りごとのパターンを見る'], '1週間ためてから、本人と一緒に見る'),
        'Hirshkowitz 2015（米国立睡眠財団・専門家18人）'),
 '59': ('59日目', '健康な心臓は、メトロノームではない',
        hrv(), box('現場での使い方', ['1つの数字で「乱れ」を決めない', '毎朝起きてすぐ・同じ姿勢・同じ機器', '人と比べず、本人の変化を見る', '数字が気になって眠れないなら見ない']),
        'Shaffer 2017（心拍変動のレビュー。測る時間・年齢・性別で基準値が変わる）'),
 '60': ('60日目', '寝る前の光る画面で、眠りが後ろにずれた',
        phone_vs_book(), box('小さな一歩', ['布団に入ったら見ない', '寝室の外で充電する', '画面を暗くする'], '1週間試して、日誌で変化を見る'),
        'Chang 2015（PNAS。光る電子書籍と紙の本の比較）'),
 '61': ('61日目', '運動を続けると、眠りの質が中くらい良くなった',
        sleep_effects(), box('ほかにわかっていること', ['寝つきの早い人は、手足から熱を逃がしていた', '効き方は運動の種類・時間帯・続け方で変わる'], '昼休みに外を15分歩く'),
        'Kredlow 2015（66の研究のまとめ）／Kräuchi 1999（Nature）'),
 '62': ('62日目', '眠れない人が来たら。この順番で',
        cards([('受診のサイン', 'いびき・昼間の眠気・気分の落ち込み・長く続く不眠'), ('記録する', '睡眠日誌1週間'), ('分ける', '寝つき・夜中の目覚め・昼間の眠気'),
               ('運動を選ぶ', '昼間に外を歩く。寝る前はゆっくり呼吸'), ('伝え方', '「自律神経が乱れてますね」と言わない'), ('記録', '日誌・運動の時間帯・2週間後に確認')]), None,
        '57〜61日目・夜の記事のまとめ'),
 '63': ('63日目', 'ミサキのノート　9週間目',
        note_page(), box('石井さんの今', ['夜中に2〜3回目が覚める', 'いびきと昼間の眠気→睡眠の病院へ', '睡眠日誌を2週間', '昼休みに15分歩く'], '来週（第10週）は頭痛'),
        '残りは302日'),
 'n1': ('受診のサイン9', '眠れない人に聞く4つの質問',
        stop4(), None,
        'Chung 2008（STOP質問票。「はい」が多いほど睡眠時無呼吸の可能性が高い）'),
 'n2': ('測り方9', '眠りは「1週間の睡眠日誌」で見る',
        diary(), box('記録するときの決まり', ['時計を何度も見ない。だいたいでよい', '1週間たまってから一緒に見る', '運動した日と時刻も書く']),
        'Hirshkowitz 2015（健康な大人は1日7〜9時間）'),
 'n3': ('筋肉の図鑑17', '横隔膜：呼吸のリズムを作る、胸とお腹のあいだのドーム',
        diaphragm(), box('わかっていること', ['ゆっくり呼吸（1分に10回未満）で', '心拍変動が大きくなった', '落ち着き・リラックスが増えた']).replace('</div>', '<h3 style="margin-top:18px">練習</h3><ul><li>4秒吸って6秒吐く×5分</li><li>息苦しくなったら、ふだんの呼吸に</li></ul></div>', 1),
        'Zaccaro 2018（15の研究のレビュー）'),
 'n4': ('伝え方9', '「自律神経が乱れてますね」と言わない。こう言いかえる',
        rephrase(), None,
        'Shaffer 2017（心拍変動は条件で値が変わり、1つの数字で「乱れ」は決められない）'),
 'n5': ('筋肉の図鑑18', '咬筋：寝ているあいだも食いしばる、あごの力持ち',
        masseter(), box('ブラキシズム', ['歯の食いしばり・歯ぎしり', '寝ているあいだ：睡眠時', '起きているあいだ：覚醒時']).replace('</div>', '<h3 style="margin-top:18px">気づく練習</h3><ul><li>上と下の歯は少し離す</li><li>1時間に1回、歯がくっついていないか確かめる</li></ul></div>', 1),
        'Lobbezoo 2013（国際的な専門家の合意）'),
 'n6': ('一般の方向け9', '眠れない夜に、できること',
        cards([('スマホ', '寝室の外で充電。布団に入ったら見ない'), ('昼に歩く', '外を15分。運動は眠りの質を支える'), ('ゆっくり呼吸', '4秒吸って6秒吐く×5分')]), None,
        'Chang 2015／Kredlow 2015／Hirshkowitz 2015。いびきと昼間の眠気・長く続く不眠は病院へ'),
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
