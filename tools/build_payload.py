"""週の原稿md → note_payload.json（第4週で使ったものを汎用化）
使い方: python3 build_payload.py <原稿.md> <出力note_payload.json>
原稿の形は templates/week04_猫背_原稿見本.md と同じ（先頭「# 第N週…」の見出し＋13本。
朝7本→夜6本の順。各記事に「（公開：12月7日・月 7:00）」の行）。
キーは朝= 日番号（例 29〜35）、夜= n1〜n6。図 fig_<キー>.png・見出し画像 ec_<キー>.png を同じフォルダに置く。
"""
import re,json,pathlib,html,sys
src=pathlib.Path(sys.argv[1]).read_text()
parts=[p for p in re.split(r'\n(?=# )',src) if p.startswith('# ') and not re.match(r'# 第\d+週',p)]
assert len(parts)==13,len(parts)
def inline(t):
    t=html.escape(t,quote=False); return re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',t)
def tohtml(body):
    out=[]
    for b in re.split(r'\n\s*\n',body.strip()):
        b=b.strip()
        if not b or b.startswith('---'): continue
        ls=b.split('\n')
        if ls[0].startswith('|'):
            rows=[[c.strip() for c in l.strip('|').split('|')] for l in ls if not re.match(r'^\|[-|\s]+\|$',l)]
            out.append('<ul>'+''.join(f'<li>{inline(r[0])} → <b>{inline(r[1])}</b></li>' for r in rows[1:])+'</ul>');continue
        if re.fullmatch(r'\*\*[^*]+\*\*',ls[0]) and len(ls[0])<30:
            out.append('<h3>'+html.escape(ls[0].strip('*'))+'</h3>'); ls=ls[1:]
            if not ls: continue
        if all(re.match(r'\d+\. ',l) for l in ls):
            out.append('<ol>'+''.join('<li>'+inline(re.sub(r'^\d+\. ','',l))+'</li>' for l in ls)+'</ol>');continue
        out.append('<p>'+'<br>'.join(inline(l) for l in ls)+'</p>')
    return ''.join(out)
res=[]
for i,p in enumerate(parts):
    title=p.split('\n',1)[0][2:].strip(); body=p.split('\n',1)[1]
    m=re.search(r'（公開：(\d+)月(\d+)日・.\s*(\d+:\d+)）',body)
    body=re.sub(r'（公開：[^）]*）\n','',body)
    if i<7:
        k=re.search(r'(\d+)日目',title).group(1)
    else:
        k='n%d'%(i-6)
    if '**この話の裏づけ**' in body: a,b=body.split('**この話の裏づけ**',1); b='**この話の裏づけ**'+b
    else:
        bl=re.split(r'\n\s*\n',body.strip(),maxsplit=1); a,b=bl[0],(bl[1] if len(bl)>1 else '')
    a,b=tohtml(a),tohtml(b)
    if not a.count('<p>') and b.startswith('<p>'):
        m2=re.match(r'(<p>.*?</p>)',b); a+=m2.group(1); b=b[m2.end():]
    res.append(dict(k=k,title=title,mon=int(m.group(1)),day=int(m.group(2)),time=m.group(3),a=a,b=b))
pathlib.Path(sys.argv[2]).write_text(json.dumps(res,ensure_ascii=False))
for r in res: print(r['k'],r['mon'],r['day'],r['time'],r['title'][:30],len(r['a']),len(r['b']))
