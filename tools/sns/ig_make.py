"""Instagram カルーセル（4枚・1080×1350）を作る。12/2 の Gamma 版の配色（金・紺・クリーム）に合わせる。
使い方: python3 ig_make.py <出力先posts> [日付 MM-DD ...]
"""
import sys, re, html, pathlib, importlib.util
from playwright.sync_api import sync_playwright

GOLD, NAVY, CREAM, INK = '#C9A961', '#1B2340', '#F4EDE0', '#1B2340'
ACC = '#FFF6E3'

def load(f):
    s = importlib.util.spec_from_file_location(f, str(pathlib.Path(__file__).parent / (f + '.py')))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m.D

# ---------- 線画アイコン（紺の線） ----------
S = f'fill="none" stroke="{NAVY}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"'
def vert(cx, cy, w=60, h=26, a=0):
    return f'<g transform="rotate({a} {cx} {cy})"><rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="9" {S}/><path d="M{cx+w/2} {cy} l26 -6" {S}/></g>'
ICON = {
 'spine': lambda: ''.join(vert(200 + 26*__import__('math').sin(i/2.2), 40 + i*34, a=8*__import__('math').cos(i/2.2)) for i in range(10)) + f'<path d="M150 380 q50 30 100 0" {S}/>',
 'pelvis': lambda: f'<path d="M80 120 q120 -90 240 0 q-10 90 -60 130 q-60 30 -120 0 q-50 -40 -60 -130z" {S}/><circle cx="200" cy="230" r="34" {S}/><path d="M120 330 l30 -60 M280 330 l-30 -60" {S}/><path d="M60 90 l280 0" stroke="{ACC}" stroke-width="5" stroke-dasharray="14 10"/>',
 'abs': lambda: f'<path d="M110 40 q90 -30 180 0 l0 300 q-90 40 -180 0z" {S}/><path d="M200 40 l0 320" {S}/>' + ''.join(f'<path d="M115 {110+i*70} q42 12 85 0 q43 12 85 0" {S}/>' for i in range(3)),
 'move': lambda: f'<circle cx="200" cy="60" r="30" {S}/><path d="M200 92 q-10 100 0 170 M200 150 l-70 50 M200 150 l70 -40 M200 262 l-50 110 M200 262 l60 100" {S}/><path d="M90 120 a140 140 0 0 1 220 0" stroke="{ACC}" stroke-width="6" fill="none" stroke-dasharray="4 14" stroke-linecap="round"/>',
 'walk': lambda: f'<circle cx="215" cy="55" r="30" {S}/><path d="M210 88 l-15 130 M205 130 l-60 60 M205 130 l55 45 M195 218 l-55 130 M195 218 l70 60 l-10 70" {S}/><path d="M60 380 l300 0" {S}/>',
 'shoulder': lambda: f'<circle cx="190" cy="85" r="48" {S}/><path d="M175 133 l-5 40 q-60 20 -70 90 l-10 130 M195 133 l10 35 q70 10 90 60 l-5 150" {S}/><circle cx="268" cy="215" r="26" fill="{ACC}" stroke="{NAVY}" stroke-width="6"/><path d="M300 215 l60 0 m-18 -16 l18 16 l-18 16" stroke="{NAVY}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
 'ruler': lambda: f'<rect x="60" y="300" width="290" height="36" rx="8" {S}/><circle cx="110" cy="250" r="40" {S}/><path d="M150 260 q80 -40 190 10" {S}/><path d="M200 220 l0 80" stroke="{ACC}" stroke-width="7" stroke-linecap="round"/><path d="M185 220 l30 0 M185 300 l30 0" stroke="{ACC}" stroke-width="7" stroke-linecap="round"/>' + ''.join(f'<path d="M{80+i*30} 300 l0 14" {S}/>' for i in range(9)),
 'scapula': lambda: f'<path d="M110 70 l180 -10 q-20 150 -100 270 q-70 -110 -80 -260z" {S}/><path d="M120 110 l160 -20" {S}/><path d="M300 80 q40 120 10 230" stroke="{ACC}" stroke-width="6" fill="none" stroke-dasharray="6 14" stroke-linecap="round"/>',
 'wall': lambda: f'<path d="M330 30 l0 360" {S}/><circle cx="130" cy="90" r="32" {S}/><path d="M135 122 l20 130 l-30 120 M155 252 l40 120 M145 160 l180 -10 M145 190 l180 10" {S}/>',
 'hand': lambda: f'<path d="M140 380 l0 -150 q0 -20 20 -20 l0 -120 q0 -24 24 -24 q24 0 24 24 l0 100 l0 -130 q0 -24 24 -24 q24 0 24 24 l0 130 l0 -100 q0 -24 24 -24 q24 0 24 24 l0 210 q0 60 -60 110" {S}/><path d="M184 60 l0 50" stroke="{ACC}" stroke-width="22" stroke-linecap="round"/>',
 'thermo': lambda: f'<path d="M170 60 q0 -30 30 -30 q30 0 30 30 l0 200 a55 55 0 1 1 -60 0z" {S}/><circle cx="200" cy="300" r="30" fill="{ACC}"/><path d="M200 300 l0 -170" stroke="{ACC}" stroke-width="16" stroke-linecap="round"/>' + ''.join(f'<path d="M240 {90+i*36} l24 0" {S}/>' for i in range(5)),
 'body': lambda: f'<circle cx="200" cy="55" r="34" {S}/><rect x="155" y="100" width="90" height="140" rx="30" fill="{ACC}" stroke="{NAVY}" stroke-width="7"/><path d="M155 120 l-60 120 M245 120 l60 120 M175 240 l-15 140 M225 240 l15 140" {S}/>',
 'calf': lambda: f'<path d="M170 30 q-70 120 -20 260 l10 90 l40 0 l0 -90 q50 -140 0 -260" {S}/><path d="M190 360 l0 -300" stroke="{ACC}" stroke-width="10" stroke-linecap="round"/><path d="M170 100 l20 -40 l20 40" stroke="{ACC}" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
 'flower': lambda: ''.join(f'<ellipse cx="200" cy="130" rx="38" ry="74" transform="rotate({a} 200 200)" {S}/>' for a in range(0, 360, 60)) + f'<circle cx="200" cy="200" r="30" fill="{ACC}" stroke="{NAVY}" stroke-width="7"/>',
 'calendar': lambda: f'<rect x="60" y="70" width="280" height="270" rx="20" {S}/><path d="M60 130 l280 0 M130 40 l0 60 M270 40 l0 60" {S}/>' + ''.join(f'<circle cx="{110+(i%4)*60}" cy="{180+(i//4)*60}" r="12" fill="{GOLD if i in (1,2,3) else NAVY}"/>' for i in range(12)),
 'moon': lambda: f'<path d="M250 60 a150 150 0 1 0 90 230 a120 120 0 1 1 -90 -230z" {S}/><circle cx="110" cy="80" r="6" fill="{ACC}"/><circle cx="330" cy="120" r="8" fill="{ACC}"/><circle cx="80" cy="200" r="5" fill="{ACC}"/>',
 'heart': lambda: f'<path d="M200 330 q-150 -100 -150 -190 q0 -60 70 -70 q60 0 80 60 q20 -60 80 -60 q70 10 70 70 q0 90 -150 190z" {S}/><path d="M40 210 l90 0 l25 -50 l35 100 l30 -70 l20 20 l120 0" stroke="{ACC}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
 'phone': lambda: f'<rect x="120" y="40" width="160" height="300" rx="26" {S}/><path d="M180 70 l40 0" {S}/><path d="M60 380 l280 0" {S}/><path d="M320 120 a60 60 0 1 0 0 0" /><path d="M300 90 q-30 20 0 50" stroke="{ACC}" stroke-width="6" fill="none"/>',
}

CSS = f'''<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;font-family:"Noto Sans CJK JP";color:{INK}}}
.s{{width:1080px;height:1350px;position:relative;padding:80px 84px}}
.tag{{font-size:30px;font-weight:700;letter-spacing:2px}}
.pg{{position:absolute;right:84px;top:84px;font-size:26px;font-weight:700;opacity:.7}}
.ft{{position:absolute;left:84px;right:84px;bottom:62px;display:flex;justify-content:space-between;font-size:26px;font-weight:700;opacity:.75;border-top:2px solid currentColor;padding-top:22px}}
h1{{font-size:96px;line-height:1.22;font-weight:900;margin-top:60px;letter-spacing:2px}}
h2{{font-size:66px;line-height:1.28;font-weight:900}}
.sub{{font-size:38px;font-weight:500;margin-top:34px;line-height:1.5}}
.bar{{width:110px;height:10px;background:{NAVY};margin-top:40px}}
.icon{{position:absolute;right:60px;bottom:140px;width:520px;height:520px}}
.st{{font-size:42px;line-height:1.75;padding:46px 0;border-bottom:2px solid rgba(201,169,97,.45)}}
.st b{{color:{GOLD};font-size:74px;font-weight:900;margin:0 4px;line-height:1.1;white-space:nowrap}}
.src{{position:absolute;left:84px;bottom:150px;font-size:26px;font-style:italic;opacity:.8}}
.ck{{font-size:48px;line-height:1.5;padding:42px 0 42px 78px;border-bottom:2px solid rgba(201,169,97,.8);position:relative;font-weight:500}}
.ck:before{{content:"✓";position:absolute;left:4px;top:38px;color:{GOLD};font-weight:900;font-size:52px}}
.mid{{position:absolute;left:84px;right:84px;top:150px;bottom:150px;display:flex;flex-direction:column;justify-content:center}}
.td{{display:flex;gap:28px;font-size:50px;line-height:1.45;padding:40px 0;border-bottom:2px solid rgba(27,35,64,.35);font-weight:700}}
.td i{{font-style:normal;width:64px;height:64px;border-radius:50%;background:{NAVY};color:{GOLD};font-size:36px;display:flex;align-items:center;justify-content:center;flex:none;margin-top:2px}}
.close{{margin-top:56px;background:{NAVY};color:{CREAM};border-radius:22px;padding:40px 44px;font-size:46px;line-height:1.45;font-weight:900}}
.save{{margin-top:34px;font-size:32px;font-weight:700}}
</style>'''

def esc(t): return html.escape(t).replace('\n', '<br>')
def big(t): return re.sub(r'\[(.+?)\]', r'<b>\1</b>', esc(t))

def slides(g):
    tag = esc(g['tag'])
    ft = '<div class="ft"><span>零島灯路｜ZERO ISLAND</span><span>@reijima_toji</span></div>'
    s1 = f'''<div class="s" style="background:{GOLD}"><div class="tag">{tag}</div><div class="pg">1/4</div>
      <h1>{esc(g['title'])}</h1><div class="bar"></div><div class="sub">{esc(g['sub'])}</div>
      <svg class="icon" viewBox="0 0 400 400">{ICON[g['icon']]()}</svg>{ft}</div>'''
    sts = ''.join(f'<div class="st">{big(t)}</div>' for t in g['stats'])
    s2 = f'''<div class="s" style="background:{NAVY};color:{CREAM}"><div class="tag" style="color:{GOLD}">{tag}</div><div class="pg">2/4</div>
      <div class="mid" style="bottom:200px"><h2 style="color:{CREAM}">研究で<br>わかっていること</h2><div style="margin-top:20px">{sts}</div></div>
      <div class="src">出典：{esc(g['src'])}</div>{ft}</div>'''
    h, items = g['checks']
    cks = ''.join(f'<div class="ck">{esc(t)}</div>' for t in items)
    s3 = f'''<div class="s" style="background:{CREAM}"><div class="tag">{tag}</div><div class="pg">3/4</div>
      <div class="mid"><h2>{esc(h)}</h2><div style="margin-top:40px">{cks}</div></div>{ft}</div>'''
    tds = ''.join(f'<div class="td"><i>{i+1}</i><span>{esc(t)}</span></div>' for i, t in enumerate(g['todo']))
    s4 = f'''<div class="s" style="background:{GOLD}"><div class="tag">{tag}</div><div class="pg">4/4</div>
      <div class="mid"><h2>今日から<br>できること</h2><div style="margin-top:30px">{tds}</div>
      <div class="close">{esc(g['close'])}</div><div class="save">保存して、あとで見返してください</div></div>{ft}</div>'''
    return [s1, s2, s3, s4]

def main():
    out = pathlib.Path(sys.argv[1]); only = set(sys.argv[2:])
    D = load('w4_1205') + load('w5_6') + load('w7_9')
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350})
        for d in D:
            m, dd = d['d']; key = f'{m:02d}-{dd:02d}'
            if only and key not in only: continue
            y = 2026 if m == 12 else 2027
            folder = out / f'{y}-{m:02d}-{dd:02d}'; folder.mkdir(parents=True, exist_ok=True)
            for i, sl in enumerate(slides(d['ig']), 1):
                pg.set_content('<html><head><meta charset="utf-8">' + CSS + '</head><body>' + sl + '</body></html>')
                pg.wait_for_timeout(120)
                pg.screenshot(path=str(folder / f'{i}.jpg'), type='jpeg', quality=92, clip={'x': 0, 'y': 0, 'width': 1080, 'height': 1350})
            (folder / 'caption.txt').write_text(d['ig']['cap'] + '\n\n' + d['ig']['hash'] + '\n', encoding='utf-8')
        b.close()

if __name__ == '__main__':
    main()
