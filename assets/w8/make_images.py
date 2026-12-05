"""第8週（生理）の見出し画像 ec_*.png と図 fig_*.png を作る（w5 の部品を使う）
使い方: python3 assets/w8/make_images.py
"""
import pathlib, importlib.util
from playwright.sync_api import sync_playwright

OUT = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location('w5', OUT.parent / 'w5' / 'make_images.py')
w5 = importlib.util.module_from_spec(spec); spec.loader.exec_module(w5)
ec_html, fig_html, box, bars, cards = w5.ec_html, w5.fig_html, w5.box, w5.bars, w5.cards
INK, ORANGE, YEL, BEIGE, GRAY = w5.INK, w5.ORANGE, w5.YEL, w5.BEIGE, w5.GRAY
RED = '#e07f72'

EC = [
 ('50', '50日目', '行っていい', '生理痛で病院に行っていい', '「生理痛のとき、<br>運動はしないほうがいい？」', 315),
 ('51', '51日目', '3か月の記録', '点数は、本人と医師をつなぐ道具', '「毎月のことだから、<br>記録なんて」', 314),
 ('52', '52日目', '約25点', 'ひと月かけて効いてくる習慣', '「生理痛に、運動って効くんですか？」<br>12の研究のまとめ', 313),
 ('53', '53日目', 'ごくわずか', '周期の差は、その人の記録でわかる', '生理中は力が落ちる？<br>78の研究が出した、意外と小さい答え', 312),
 ('54', '54日目', '選べる道具', '温める・薬を使う・休む・ふだん動く', '「生理の日にできること、<br>ありますか？」', 311),
 ('55', '55日目', '1枚にする', '聞く・記録する・分ける・選ぶ', '生理痛のお客様が来たら。<br>受診のサインから運動まで', 310),
 ('56', '56日目', '8週間目', '我慢しなくていい、と最初に言う', 'ミサキの記録　8週間目<br>「我慢しなくていい」', 309),
 ('n1', '受診のサイン8', '婦人科へ', 'いつから・年々・生理以外も', '生理痛で<br>婦人科へつなぐ目安', None),
 ('n2', '測り方8', 'カレンダー', '痛み・薬・生活・体の軽さ', '生理痛は<br>「3か月のカレンダー」で見る', None),
 ('n3', '筋肉の図鑑', 'もう1つの筋肉', '毎月ぎゅっと縮む', '子宮の筋肉（子宮筋層）', None),
 ('n4', '伝え方8', '言いかえる', '「生理痛は我慢するもの」と言わない', '生理痛のお客様に、<br>つい言ってしまう4つの言葉', None),
 ('n5', '筋肉の図鑑', '底のハンモック', '骨盤の底で内臓を支える', '骨盤底筋（こつばんていきん）', None),
 ('n6', '一般の方向け8', '我慢しない', '生理痛にできることは、いくつもある', '生理痛、<br>我慢しなくていいの？', None),
]

def calendar():
    days = [('1日目', '8', '○', '×'), ('2日目', '5', '○', '△'), ('3日目', '3', '×', '○'), ('4日目', '1', '×', '○')]
    head = ''.join(f'<th style="padding:10px 14px;font-size:20px;background:{INK};color:white">{h}</th>' for h in ['', '痛み 0〜10', '痛み止め', 'いつもどおり'])
    rows = ''.join(f'<tr><td style="padding:10px 14px;font-size:20px;font-weight:700">{d}</td>' + ''.join(f'<td style="padding:10px 14px;font-size:22px;text-align:center">{v}</td>' for v in r) + '</tr>' for d, *r in days)
    return f'<table style="border-collapse:collapse;background:{BEIGE};border-radius:12px;overflow:hidden;width:100%"><tr>{head}</tr>{rows}</table><div class="small" style="margin-top:10px">記録の例（3か月分ためてから比べる）</div>'

def first_check():
    return cards([('いつから', '生理が始まったころから？大人になってから？'), ('年々', '強くなっていない？生理以外も痛まない？'), ('量・周期', '急に増えた・大きく乱れた・生理以外の出血')])

def pain_bar():
    return f'''<svg width="540" height="260" viewBox="0 0 540 260" font-family="Noto Sans CJK JP">
    <text x="0" y="40" font-size="21" font-weight="700" fill="{INK}">運動なし</text><rect x="150" y="16" width="350" height="36" rx="4" fill="#9aa1ae"/>
    <text x="0" y="110" font-size="21" font-weight="700" fill="{INK}">運動あり</text><rect x="150" y="86" width="262" height="36" rx="4" fill="{YEL}"/>
    <line x1="412" y1="76" x2="500" y2="76" stroke="{ORANGE}" stroke-width="4"/>
    <text x="300" y="165" font-size="26" font-weight="900" fill="{ORANGE}">約25mm減った</text>
    <text x="150" y="215" font-size="18" fill="{GRAY}">100mmの痛みのものさし（模式図）</text></svg>
    <div class="small">ヨガ・ストレッチ・エアロビクスなど。週3回以上、1回45〜60分が多い</div>'''

def phases():
    ph = [('生理〜卵胞期はじめ', 0.94), ('卵胞期おわり', 1), ('排卵', 1), ('黄体期', 1)]
    out = ''
    for i, (n, v) in enumerate(ph):
        y = 20 + i * 62
        out += f'<text x="0" y="{y+28}" font-size="20" font-weight="700" fill="{INK}">{n}</text><rect x="210" y="{y+6}" width="{int(280*v)}" height="34" rx="4" fill="{YEL if i else ORANGE}"/>'
    return f'<svg width="520" height="280" viewBox="0 0 520 280" font-family="Noto Sans CJK JP">{out}</svg><div class="small">周期ごとのパフォーマンス（模式図。差は「ごくわずか」）</div>'

def tools3():
    return cards([('温める', 'お腹に温かいものを当てる。研究は少ないが痛みが少なかった'), ('薬を使う', '痛み止めで楽になった人は45〜53%（偽の薬では18%）'), ('ふだん動く', '1か月を通して続ける運動で、痛みが減った')])

def uterus():
    return f'''<svg width="520" height="345" viewBox="0 0 520 345" font-family="Noto Sans CJK JP">
    <path d="M160,60 C160,20 360,20 360,60 C360,170 300,230 280,250 L240,250 C220,230 160,170 160,60 Z" fill="{RED}" opacity="0.85"/>
    <path d="M200,70 C200,45 320,45 320,70 C320,150 280,200 270,215 L250,215 C240,200 200,150 200,70 Z" fill="#f6d6cf"/>
    <rect x="245" y="250" width="30" height="60" rx="10" fill="{RED}" opacity="0.7"/>
    <path d="M160,60 C120,40 80,50 60,80" stroke="{RED}" stroke-width="10" fill="none"/>
    <path d="M360,60 C400,40 440,50 460,80" stroke="{RED}" stroke-width="10" fill="none"/>
    <text x="375" y="170" font-size="21" font-weight="900" fill="{INK}">壁＝筋肉</text>
    <text x="375" y="198" font-size="18" fill="{INK}">（平滑筋）</text>
    <text x="10" y="335" font-size="18" fill="{GRAY}">生理のとき、内膜を押し出すために縮む</text></svg>
    <div class="small">子宮を前から見た模式図</div>'''

def pelvic_floor():
    return f'''<svg width="520" height="320" viewBox="0 0 520 320" font-family="Noto Sans CJK JP">
    <path d="M60,60 C60,200 160,260 260,260 C360,260 460,200 460,60" stroke="#cfc6b3" stroke-width="22" fill="none" stroke-linecap="round"/>
    <path d="M110,190 C180,250 340,250 410,190" stroke="{RED}" stroke-width="22" fill="none" stroke-linecap="round"/>
    <circle cx="200" cy="160" r="30" fill="#a9c4e6"/><circle cx="260" cy="150" r="34" fill="#f2b8ab"/><circle cx="320" cy="160" r="28" fill="#d9c39a"/>
    <text x="175" y="110" font-size="18" fill="{INK}">膀胱</text><text x="240" y="100" font-size="18" fill="{INK}">子宮</text><text x="305" y="112" font-size="18" fill="{INK}">直腸</text>
    <text x="150" y="300" font-size="21" font-weight="900" fill="{INK}">骨盤底筋：下から支えるハンモック</text></svg>
    <div class="small">骨盤を前から見た模式図</div>'''

def note_page():
    return f'''<div style="background:#fbf8f0;border:2px solid #e6dfcf;border-radius:14px;padding:26px 36px;background-image:repeating-linear-gradient(transparent,transparent 43px,#e6dfcf 44px)">
    <p style="font-size:22px;line-height:44px">1週目　腰痛　／　2週目　肩こり<br>3週目　側弯　／　4週目　猫背<br>5週目　反り腰　／　6週目　巻き肩<br>7週目　冷え　／　8週目　生理</p>
    <p class="serif" style="font-size:28px;line-height:44px;font-weight:700">我慢しなくていい、と最初に言う。<br>選べる道具を並べて、記録で確かめる</p></div>'''

def rephrase():
    rows = [('生理中は運動を休みましょう', 'つらい日は休んで、動ける日は軽くやりましょう'),
            ('みんな我慢してるから', '生理痛で婦人科に行くのは、大げさではありません'),
            ('痛み止めは飲まないほうがいい', '薬のことは、薬剤師さんや医師に相談してみてください'),
            ('生理中は力が落ちるから', '今日の体の軽さを、0〜10で教えてください')]
    return ''.join(f'<div style="display:flex;gap:16px;align-items:center;margin-bottom:14px"><div style="flex:1;background:#eceef2;border-radius:12px;padding:16px 20px;font-size:22px;color:#5b6170;text-decoration:line-through">{a}</div><div style="font-size:28px;color:{ORANGE};font-weight:900">→</div><div style="flex:1.4;background:{BEIGE};border-radius:12px;padding:16px 20px;font-size:22px;font-weight:700">{b}</div></div>' for a, b in rows)

FIG = {
 '50': ('50日目', '生理痛で婦人科に行くのは、大げさではない',
        first_check(), None,
        'Iacovides 2015（原発性の生理痛は生理のある女性の45〜95%）／Armour 2019（原発性は生理が始まって数年以内に出ることが多い）'),
 '51': ('51日目', '生理痛は「3か月のカレンダー」で見る',
        calendar(), box('なぜ記録するか', ['生理は毎月少しずつ違う', '痛みは気分・眠り・生活にも影響する', '婦人科で話すときの材料になる'], '3か月たまるまで、良い悪いを決めない'),
        'Iacovides 2015（生理痛は生活の質や眠りにもすぐ影響する）'),
 '52': ('52日目', '運動を続けた人は、生理痛が大きく減っていた',
        pain_bar(), box('ただし', ['研究の質は低い〜とても低い', '痛み止めとの比較はまだ不明', '運動での困りごとの報告が少ない'], '「痛み止めをやめて運動を」とは言わない'),
        'Armour 2019（Cochrane。12の試験・854人）'),
 '53': ('53日目', '周期による力の差は、平均するとごくわずか',
        phases(), box('現場での使い方', ['「生理中は休みましょう」と一律に言わない', '体の軽さを0〜10で記録する', 'つらい日はばねを軽く・回数を減らす'], '一人ひとりの反応に合わせる'),
        'McNulty 2020（78の研究のまとめ）'),
 '54': ('54日目', '生理の日にできること。本人が選べるように並べる',
        tools3(), None,
        'Jo 2018（温熱療法・6つの試験）／Marjoribanks 2015（痛み止め・80の試験・5,820人）／Armour 2019'),
 '55': ('55日目', '生理痛の人が来たら。この順番で',
        cards([('受診のサイン', '大人になってから・年々強く・生理以外も痛む'), ('記録する', '痛み・薬・生活・体の軽さを3か月'), ('分ける', '生理の日にできること／ふだん続けること'),
               ('運動を選ぶ', '1か月を通して。生理の日は軽く'), ('伝え方', '「我慢するもの」と言わない'), ('記録', '3か月後にカレンダーを一緒に見る')]), None,
        '50〜54日目・夜の記事のまとめ'),
 '56': ('56日目', 'ミサキのノート　8週間目',
        note_page(), box('佐々木さんの今', ['中学生のころから同じ生理痛', '先月の1日目は8', '1月の生理のあと婦人科へ', '3か月後にカレンダーを一緒に見る'], '来週（第9週）は眠りと自律神経'),
        '残りは309日'),
 'n1': ('受診のサイン8', '生理痛で婦人科へつなぐ目安',
        first_check(), None,
        'Iacovides 2015／Armour 2019。当てはまらなくても、つらければ相談してよい'),
 'n2': ('測り方8', '生理痛は「3か月のカレンダー」で見る',
        calendar(), box('記録する4つ', ['痛み（0〜10）', '痛み止めを飲んだか', 'いつもどおりできたか', '体の軽さ（0〜10）']),
        'Iacovides 2015'),
 'n3': ('筋肉の図鑑15', '子宮の筋肉：毎月ぎゅっと縮む、体の中のもう1つの筋肉',
        uterus(), box('生理痛との関係', ['プロスタグランジンが子宮の筋肉を縮ませる', '強い生理痛の人ではこの物質が多い', '痛み止めは、この物質を作る働きを抑える']),
        'Marjoribanks 2015'),
 'n4': ('伝え方8', '「生理痛は我慢するもの」と言わない。こう言いかえる',
        rephrase(), None,
        'Iacovides 2015／Armour 2019／McNulty 2020'),
 'n5': ('筋肉の図鑑16', '骨盤底筋：骨盤の底で内臓を支える、見えないハンモック',
        pelvic_floor(), box('わかっていること', ['尿もれのある女性で練習をすると', '「治った」と答えた人：56%（しない人6%）', '31の試験・1,817人のまとめ']).replace('</div>', '<h3 style="margin-top:18px">練習</h3><ul><li>5秒締めて5秒ゆるめる×10回</li><li>お尻や太ももには力を入れない</li></ul></div>', 1),
        'Dumoulin 2018（Cochrane。腹圧性尿失禁）'),
 'n6': ('一般の方向け8', '生理痛にできることは、いくつもある',
        tools3(), None,
        'Marjoribanks 2015／Jo 2018／Armour 2019。大人になってから・年々強く・生理以外も痛むときは婦人科へ'),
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
