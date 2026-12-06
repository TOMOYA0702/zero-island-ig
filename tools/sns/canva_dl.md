# Canva の生成画像をフル解像度で取り込む手順（Instagram 問いかけ型）

1. generate-image（ミサキ：参照 MAHc5w2AYy4＋MAHc55L3wz4、解剖図：参照 MAHc5_a-T9M、PORTRAIT_3_4）。続けて6枚ほどで「credit usage is cooling down」になる。数分〜1時間あけて再開。
2. Claude in Chrome で https://www.canva.com/M/<任意のID> を開き、次をJSで登録：
```js
window.ziGet=async(ids)=>{const sl=ms=>new Promise(r=>setTimeout(r,ms));const out={};await Promise.all(ids.map(async id=>{const f=document.createElement('iframe');f.style.cssText='position:fixed;left:0;top:0;width:900px;height:900px;opacity:0.01';f.src='/M/'+id;document.body.appendChild(f);for(let k=0;k<40;k++){await sl(500);try{const im=[...f.contentDocument.images].find(i=>i.naturalWidth>900);if(im){out[id]=im.src;break;}}catch(e){}}f.remove();}));return out;};
window.ziP2=(r)=>Object.entries(r).map(([k,v])=>{const u=new URL(v);const p=u.pathname.match(/height:(\d+).*M%2F([0-9a-f-]+).*width:(\d+)/);const s=x=>(u.searchParams.get(x)||'').replace(/^A{20}/,'');return [k,p[1],p[3],p[2],s('csig'),u.searchParams.get('exp'),s('osig'),u.searchParams.get('token').slice(52)].join('|');}).join('\n');
```
3. `ziP2(await ziGet(['ID1','ID2','ID3','ID4']))`（1回4件まで。出力が長いと切れる）→ 出た行を `python3 tools/sns/canva_dl.py` に標準入力で渡す（/tmp/cv/<ID>.png に保存）。mkdir -p /tmp/cv を先に。
4. `python3 tools/sns/ig_put.py MMDD <ミサキID> <解剖図ID>` → assets/ig/MMDD_m.png（白背景を抜く）・MMDD_n.png。
5. `cd tools/sns && python3 ig_quiz.py ../../posts MM-DD ...` → posts の 1〜4.jpg を作り直す（caption.txt はそのまま）。縮小一覧で文字の重なりを確認してから push。
- 中身（問い・選択肢・答え・ミサキの動き・解剖図）は tools/sns/q5_9.py。第10週以降は同じ形でファイルを足す。
