"""問いかけ型（1枚目＝クイズ、2枚目＝答え）の試作。12/7 反り腰。"""
import sys, importlib.util, pathlib
from playwright.sync_api import sync_playwright
sp = importlib.util.spec_from_file_location('m', str(pathlib.Path(__file__).parent / 'ig_make.py')); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
GOLD, NAVY, CREAM, ACC = M.GOLD, M.NAVY, M.CREAM, M.ACC
CORAL, MINT, SKY = '#E8735A', '#5DB7A0', '#6AA6D8'

# オリジナルの案内役：灯台の「トウロ」（ZERO ISLAND の灯台）
def touro(x, y, s=1.0, mood='q'):
    mouth = '<path d="M-14 58 q14 12 28 0" stroke="#1B2340" stroke-width="5" fill="none" stroke-linecap="round"/>' if mood == 'smile' else '<ellipse cx="0" cy="62" rx="8" ry="10" fill="#1B2340"/>'
    return f'''<g transform="translate({x} {y}) scale({s})">
      <path d="M-60 -40 l120 0 l-8 -30 l-104 0z" fill="{NAVY}"/>
      <rect x="-40" y="-118" width="80" height="50" rx="10" fill="#FFE38A" stroke="{NAVY}" stroke-width="6"/>
      <path d="M-50 -118 q50 -50 100 0z" fill="{CORAL}" stroke="{NAVY}" stroke-width="6"/>
      <path d="M-62 -40 l124 0 l26 200 l-176 0z" fill="#FFFFFF" stroke="{NAVY}" stroke-width="7" stroke-linejoin="round"/>
      <path d="M-58 0 l116 0 l8 50 l-132 0z" fill="{CORAL}"/>
      <path d="M-49 100 l98 0 l6 40 l-110 0z" fill="{CORAL}"/>
      <circle cx="-22" cy="28" r="9" fill="{NAVY}"/><circle cx="22" cy="28" r="9" fill="{NAVY}"/>
      <circle cx="-19" cy="25" r="3" fill="#fff"/><circle cx="25" cy="25" r="3" fill="#fff"/>
      <ellipse cx="-38" cy="46" rx="9" ry="5" fill="#F7A99A"/><ellipse cx="38" cy="46" rx="9" ry="5" fill="#F7A99A"/>
      {mouth}
      <path d="M-40 -93 l-70 -20 M40 -93 l70 -20" stroke="#FFE38A" stroke-width="10" stroke-linecap="round"/>
    </g>'''

# 横から見た立ち姿。腰のカーブを金で強調
FIG = f'''<svg viewBox="0 0 420 640" style="position:absolute;left:60px;bottom:160px;width:330px;height:500px">
  <circle cx="230" cy="70" r="46" fill="none" stroke="{NAVY}" stroke-width="9"/>
  <path d="M222 118 q-30 90 -10 170 q22 70 -22 150" fill="none" stroke="{NAVY}" stroke-width="9" stroke-linecap="round"/>
  <path d="M212 290 q24 72 -18 150" fill="none" stroke="{GOLD}" stroke-width="22" stroke-linecap="round" opacity=".9"/>
  <path d="M190 440 q60 10 70 -30" fill="none" stroke="{NAVY}" stroke-width="9" stroke-linecap="round"/>
  <path d="M215 445 l10 180 M215 445 l-20 180" stroke="{NAVY}" stroke-width="9" stroke-linecap="round"/>
  <path d="M230 170 q50 70 30 150" fill="none" stroke="{NAVY}" stroke-width="9" stroke-linecap="round"/>
  <text x="300" y="380" font-size="34" font-weight="900" fill="{CORAL}" font-family="Noto Sans CJK JP">ここ</text>
  <path d="M296 370 l-50 -4" stroke="{CORAL}" stroke-width="6" stroke-linecap="round"/>
</svg>'''

CSS2 = f'''<style>
.kick{{display:inline-block;font-size:44px;font-weight:900;color:{NAVY};letter-spacing:4px;margin-top:10px}}
.q{{font-size:104px;line-height:1.25;font-weight:900;margin-top:26px;letter-spacing:2px}}
.q ruby rt{{font-size:30px;font-weight:700;letter-spacing:0}}
.opts{{position:absolute;right:84px;top:640px;width:500px}}
.op{{display:flex;align-items:center;gap:24px;background:#fff;border:5px solid {NAVY};border-radius:999px;padding:22px 30px;margin-bottom:26px;font-size:46px;font-weight:900;box-shadow:8px 8px 0 {NAVY}}}
.op i{{font-style:normal;width:66px;height:66px;border-radius:50%;color:#fff;display:flex;align-items:center;justify-content:center;font-size:40px;flex:none}}
.hint{{position:absolute;right:84px;top:1110px;width:500px;font-size:34px;font-weight:700;text-align:right}}
.ans{{font-size:56px;font-weight:900;margin-top:40px}}
.ans b{{display:inline-block;background:{MINT};color:#fff;border-radius:18px;padding:6px 30px;margin-left:10px;font-size:76px}}
.ansx{{font-size:84px;font-weight:900;line-height:1.25;margin-top:30px}}
</style>'''

IMG = pathlib.Path('/tmp/trial')
import base64
def du(f): return 'data:image/png;base64,'+base64.b64encode((IMG/f).read_bytes()).decode()
def s1():
    return f'''<div class="s" style="background:{CREAM}">
      <img src="{du('misaki_think_cut.png')}" style="position:absolute;right:-40px;bottom:130px;height:900px">
      <div class="tag">反り腰｜3秒クイズ</div><div class="pg">1/4</div>
      <div class="kick">＼ あなたはどれだと思う？ ／</div>
      <div class="q" style="font-size:92px">反り腰の人は<br><ruby>腰痛<rt>ようつう</rt></ruby>に<br>なりやすい？</div>
      <div class="opts" style="left:84px;right:auto;top:700px;width:560px">
        <div class="op"><i style="background:{CORAL}">A</i>なりやすい</div>
        <div class="op"><i style="background:{MINT}">B</i>差がない</div>
        <div class="op"><i style="background:{SKY}">C</i>なりにくい</div>
      </div>
      <div class="hint" style="left:84px;right:auto;top:1140px;text-align:left">答えは次のページへ →</div>
      <div class="ft" style="background:{CREAM}"><span>零島灯路｜ZERO ISLAND</span><span>@reijima_toji</span></div></div>'''

def s2():
    return f'''<div class="s" style="background:{NAVY};color:{CREAM}">
      <div class="tag" style="color:{GOLD}">反り腰｜3秒クイズ</div><div class="pg">2/4</div>
      <div style="position:absolute;right:84px;top:150px;width:360px;height:470px;border-radius:24px;overflow:hidden;background:#F3EBDD"><img src="{du('lumbar.png')}" style="width:100%;height:100%;object-fit:cover;object-position:50% 30%"></div>
      <div class="ans">答えは<b>B</b></div>
      <div class="ansx" style="font-size:76px">差は<br>ありません<br>でした</div>
      <div style="position:absolute;left:84px;right:84px;top:640px">
        <div class="st">腰痛のある人とない人を比べた<b>43</b>の研究のまとめで、立ったときの腰の反りに差はなし。</div>
        <div class="st">背骨のカーブと健康を調べた<b>54</b>の研究でも、はっきりした関係は見つかりませんでした。</div>
      </div>
      <div class="src">出典：Laird 2014／Christensen 2008</div>
      <div class="ft"><span>零島灯路｜ZERO ISLAND</span><span>@reijima_toji</span></div></div>'''

if __name__ == '__main__':
    out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    w = M.load('w5_6'); g = [d for d in w if d['d'] == (12, 7)][0]['ig']
    base = M.slides(g)
    sl = [s1(), s2(), base[2], base[3]]
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width':1080,'height':1350})
        for i, h in enumerate(sl, 1):
            pg.set_content('<html><head><meta charset="utf-8">' + M.CSS + CSS2 + '</head><body>' + h + '</body></html>'); pg.wait_for_timeout(150)
            pg.screenshot(path=str(out / f'{i}.jpg'), type='jpeg', quality=92)
        b.close()
