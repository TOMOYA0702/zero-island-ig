"""Instagram 問いかけ型（1枚目クイズ＋ミサキ／2枚目答え＋解剖図／3・4枚目は ig_make の形）。
使い方: python3 ig_quiz.py <出力先posts> [MM-DD ...]
画像: assets/ig/MMDD_m.png（ミサキ・白背景を抜いたもの）, MMDD_n.png（解剖図）
"""
import sys, re, html, base64, pathlib, importlib.util
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).parent; ROOT = HERE.parent.parent; IMG = ROOT / 'assets' / 'ig'
def mod(f):
    s = importlib.util.spec_from_file_location(f, str(HERE / (f + '.py'))); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
M = mod('ig_make'); Q = mod('q5_9').Q
GOLD, NAVY, CREAM = M.GOLD, M.NAVY, M.CREAM
COL = ['#E8735A', '#5DB7A0', '#6AA6D8']
CSS2 = f'''<style>
.kick{{font-size:44px;font-weight:900;color:{NAVY};letter-spacing:4px;margin-top:10px}}
.q{{line-height:1.25;font-weight:900;margin-top:26px;letter-spacing:2px}}
.q ruby rt{{font-size:28px;font-weight:700;letter-spacing:0}}
.op{{display:flex;align-items:center;gap:22px;background:#fff;border:5px solid {NAVY};border-radius:999px;padding:22px 28px;margin-bottom:26px;font-weight:900;box-shadow:8px 8px 0 {NAVY};white-space:nowrap}}
.op i{{font-style:normal;width:66px;height:66px;border-radius:50%;color:#fff;display:flex;align-items:center;justify-content:center;font-size:40px;flex:none}}
.ans{{font-size:56px;font-weight:900;margin-top:40px}}
.ans b{{display:inline-block;color:#fff;border-radius:18px;padding:6px 30px;margin-left:10px;font-size:76px}}
#a2 .st{{font-size:38px;line-height:1.7;padding:30px 0}}
#a2 .st b{{font-size:62px}}
.ansx{{font-weight:900;line-height:1.25;margin-top:30px;white-space:nowrap}}
</style>'''
def du(p): return 'data:image/png;base64,' + base64.b64encode(p.read_bytes()).decode()
def qhtml(t):
    return '<br>'.join(re.sub(r'\{(.+?)\|(.+?)\}', r'<ruby>\1<rt>\2</rt></ruby>', html.escape(x)) for x in t.split('/'))
def plain(t): return re.sub(r'\{(.+?)\|.+?\}', r'\1', t)
FT = '<div class="ft" style="background:inherit"><span>零島灯路｜ZERO ISLAND</span><span>@reijima_toji</span></div>'

def s1(k, g, q):
    lines = plain(q['q']).split('/')
    fs = min(92, int(540 / max(len(x) for x in lines[1:] or lines)), int(900 / len(lines[0])))
    ops = ''.join(f'<div class="op" style="font-size:{46 if len(o) <= 8 else int(400 / len(o))}px"><i style="background:{COL[i]}">{"ABC"[i]}</i>{html.escape(o)}</div>' for i, o in enumerate(q['o']))
    return f'''<div class="s" style="background:{CREAM}">
      <img src="{du(IMG / f'{k}_m.png')}" style="position:absolute;right:-40px;bottom:130px;height:900px;max-width:640px;object-fit:contain;object-position:right bottom">
      <div class="tag">{html.escape(g['tag'].split('｜')[0])}｜3秒クイズ</div><div class="pg">1/4</div>
      <div class="kick">＼ あなたはどれだと思う？ ／</div>
      <div class="q" style="font-size:{fs}px">{qhtml(q['q'])}</div>
      <div style="position:absolute;left:84px;top:700px;width:560px">{ops}</div>
      <div style="position:absolute;left:84px;top:1140px;font-size:34px;font-weight:700">答えは次のページへ →</div>{FT}</div>'''

def s2(k, g, q):
    hl = q['h'].split('/'); fs = min(76, int(500 / max(len(x) for x in hl)))
    sts = q.get('st') or g['stats']; src = q.get('src') or g['src']
    body = ''.join(f'<div class="st">{M.big(t)}</div>' for t in sts)
    return f'''<div class="s" id="a2" style="background:{NAVY};color:{CREAM}">
      <div class="tag" style="color:{GOLD}">{html.escape(g['tag'].split('｜')[0])}｜3秒クイズ</div><div class="pg">2/4</div>
      <div style="position:absolute;right:84px;top:150px;width:360px;height:470px;border-radius:24px;overflow:hidden;background:#F3EBDD"><img src="{du(IMG / f'{k}_n.png')}" style="width:100%;height:100%;object-fit:cover;object-position:50% 35%"></div>
      <div class="ans">答えは<b style="background:{COL[q['a']]}">{"ABC"[q['a']]}</b></div>
      <div class="ansx" style="font-size:{fs}px">{'<br>'.join(html.escape(x) for x in hl)}</div>
      <div style="position:absolute;left:84px;right:84px;top:630px">{body}</div>
      <div class="src">出典：{html.escape(src)}</div>{FT}</div>'''

def main():
    out = pathlib.Path(sys.argv[1]); only = set(sys.argv[2:])
    D = M.load('w5_6') + M.load('w7_9')
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350})
        for d in D:
            m, dd = d['d']; key = f'{m:02d}-{dd:02d}'
            if (m, dd) not in Q or (only and key not in only): continue
            k = f'{m:02d}{dd:02d}'
            if not (IMG / f'{k}_m.png').exists() or not (IMG / f'{k}_n.png').exists(): print('画像なし', key); continue
            g = d['ig']; q = Q[(m, dd)]
            base = M.slides(g)
            sl = [s1(k, g, q), s2(k, g, q), base[2].replace('3/4', '3/4'), base[3]]
            y = 2026 if m == 12 else 2027
            folder = out / f'{y}-{m:02d}-{dd:02d}'; folder.mkdir(parents=True, exist_ok=True)
            for i, h in enumerate(sl, 1):
                pg.set_content('<html><head><meta charset="utf-8">' + M.CSS + CSS2 + '</head><body>' + h + '</body></html>'); pg.wait_for_timeout(150)
                pg.screenshot(path=str(folder / f'{i}.jpg'), type='jpeg', quality=92)
            print('ok', key)
        b.close()

if __name__ == '__main__':
    main()
