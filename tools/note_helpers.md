# note 予約の JS（editor.note.com のタブで使う。第4週で13本を予約した実績のあるコード）

editor.note.com は CSP で await のあとの eval が止まるので、関数は localStorage に文字列で置き、
各JSの冒頭（await より前）で `const f=eval(localStorage.zi_fill);await f(0)` の形で呼ぶ。

## 1. 登録（1回だけ。W は assets のフォルダ名 例 'w5'、TAGS は6語）

```js
const W='w5', TAGS=['ピラティス','運動指導','反り腰','姿勢','インストラクター','理学療法士'];
localStorage.zi_W=W; localStorage.zi_TAGS=JSON.stringify(TAGS);
localStorage.zi_fill=`(async(I)=>{const R='https://raw.githubusercontent.com/TOMOYA0702/zero-island-ig/main/assets/'+localStorage.zi_W+'/';const sl=ms=>new Promise(r=>setTimeout(r,ms));
const P=await fetch(R+'note_payload.json?x='+Date.now()).then(r=>r.json());const it=P[I];
const o=HTMLInputElement.prototype.click;HTMLInputElement.prototype.click=function(){if(this.type==='file'){window.__fi=this;return;}return o.call(this)};
const ta=document.querySelector('textarea');const set=Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype,'value').set;set.call(ta,it.title);ta.dispatchEvent(new Event('input',{bubbles:true}));
const ed=document.querySelector('.ProseMirror');ed.focus();const paste=(dt)=>ed.dispatchEvent(new ClipboardEvent('paste',{clipboardData:dt,bubbles:true,cancelable:true}));
const h=it.a+it.b;let dt=new DataTransfer();dt.setData('text/html',h);dt.setData('text/plain',h.replace(/<[^>]+>/g,''));paste(dt);await sl(1200);
const tmp=document.createElement('div');tmp.innerHTML=it.a;const el=ed.children[tmp.children.length-1];const sel=getSelection();const r=document.createRange();r.selectNodeContents(el);r.collapse(false);sel.removeAllRanges();sel.addRange(r);await sl(300);
let blob=await fetch(R+'fig_'+it.k+'.png').then(r=>r.blob());dt=new DataTransfer();dt.items.add(new File([blob],'f.png',{type:'image/png'}));paste(dt);await sl(5000);
window.scrollTo(0,0);ed.blur();await sl(500);
let fi=null;for(let t=0;t<3&&!fi;t++){window.__fi=null;const b=document.elementFromPoint(512,120)?.closest('button');b&&b.click();await sl(800);const u=[...document.querySelectorAll('button,li,div[role]')].find(x=>x.innerText&&x.innerText.trim().startsWith('画像をアップロード'));u&&u.click();await sl(500);fi=window.__fi;}
if(!fi)throw new Error('nofi');
blob=await fetch(R+'ec_'+it.k+'.png').then(r=>r.blob());const d=new DataTransfer();d.items.add(new File([blob],'ec.png',{type:'image/png'}));fi.files=d.files;fi.dispatchEvent(new Event('change',{bubbles:true}));await sl(2500);const sv=[...document.querySelectorAll('button')].find(b=>b.innerText.trim()==='保存');if(!sv)throw new Error('nosave');sv.click();await sl(4000);
return it.title+' / '+[...ed.children].map(c=>c.tagName).join(',')+' / '+location.pathname+' / '+it.mon+'-'+it.day+' '+it.time;})`;
localStorage.zi_pub=`(async()=>{const sl=ms=>new Promise(r=>setTimeout(r,ms));
const inp=[...document.querySelectorAll('input')].find(i=>(i.placeholder||'').includes('ハッシュタグ'));if(!inp)throw new Error('notag');
const set=Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set;
for(const t of JSON.parse(localStorage.zi_TAGS)){inp.focus();set.call(inp,t);inp.dispatchEvent(new Event('input',{bubbles:true}));await sl(200);inp.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',code:'Enter',keyCode:13,bubbles:true}));await sl(400);}
const rows=[...document.querySelectorAll('*')].filter(e=>e.children.length<8&&e.innerText&&e.innerText.includes('ZERO ISLAND')&&[...e.querySelectorAll('button')].some(b=>/^追加/.test(b.innerText.trim())));const row=rows.sort((a,b)=>a.innerText.length-b.innerText.length)[0];
const ab=[...row.querySelectorAll('button')].find(b=>/^追加/.test(b.innerText.trim()));if(ab.innerText.trim()==='追加'){ab.click();await sl(1000);}
let db=[...document.querySelectorAll('button')].find(b=>b.innerText.trim()==='日時の設定');if(db){db.scrollIntoView({block:'center'});await sl(400);db.click();await sl(1000);}
let hdr=[...document.querySelectorAll('*')].find(e=>e.children.length===0&&/^20\\d\\d年\\d+月$/.test((e.textContent||'').trim()));
if(!hdr){const dd=[...document.querySelectorAll('button')].find(b=>/^20\\d\\d年/.test(b.innerText.trim()));dd&&dd.click();await sl(1000);}
return 'ok';})`;
localStorage.zi_pick=`(async(mon,day,time)=>{const sl=ms=>new Promise(r=>setTimeout(r,ms));
const hdr=()=>[...document.querySelectorAll('*')].find(e=>e.children.length===0&&/^20\\d\\d年\\d+月$/.test((e.textContent||'').trim()));
let h=hdr();if(!h)throw new Error('nocal');
for(let t=0;t<3&&!(h.textContent||'').includes(mon+'月');t++){[...document.querySelectorAll('button')].find(b=>b.getAttribute('aria-label')==='次の月').click();await sl(600);h=hdr();}
if(!(h.textContent||'').includes(mon+'月'))throw new Error('month '+h.textContent);
const cell=[...document.querySelectorAll('button')].find(b=>b.innerText.trim()===String(day)&&!b.disabled&&b.className.includes('h-9'));if(!cell)throw new Error('noday');cell.click();await sl(600);
const e=[...document.querySelectorAll('li,button,div')].filter(e=>e.children.length===0&&(e.textContent||'').trim()===time);if(!e.length)throw new Error('notime');e[0].scrollIntoView({block:'center'});e[0].click();await sl(800);
const bs=[...document.querySelectorAll('button')].map(b=>b.innerText.trim());return bs.find(t=>/^20\\d\\d年/.test(t));})`;
localStorage.zi_go=`(async(exp)=>{const bs=[...document.querySelectorAll('button')].map(b=>b.innerText.trim());const d=bs.find(t=>/^20\\d\\d年/.test(t));const tags=JSON.parse(localStorage.zi_TAGS).map(t=>'#'+t).filter(t=>bs.includes(t));if(d!==exp||tags.length!==6||!bs.includes('追加済'))throw new Error('check '+d+' '+tags.length);
const t=[...document.querySelectorAll('button')].find(b=>b.innerText.trim()==='予約投稿'&&b.getBoundingClientRect().y<60);t.click();await new Promise(r=>setTimeout(r,3500));return (document.body.innerText.match(/投稿時間：[^\\n]+/)||['none'])[0]+' '+location.pathname;})`;
'set'
```

## 2. 1本ずつ（I=0〜12。browser_batch でまとめてよい）

1. `location.href='https://editor.note.com/new'` → 7秒待つ
2. `const f=eval(localStorage.zi_fill);await f(I)`（題名・本文・図・見出し画像）
3. `[...document.querySelectorAll('button')].find(b=>b.innerText.trim()==='公開に進む').click()` → 4秒
4. `const f=eval(localStorage.zi_pub);await f()`（タグ6つ・マガジン ZERO ISLAND・日時ピッカーを開く）
5. `const f=eval(localStorage.zi_pick);await f(月,日,'07:00')`
6. `const f=eval(localStorage.zi_go);await f('2026年12月7日 07:00')`（日時・タグ・マガジンを照合してから「予約投稿」。合わないと止まる）

「投稿する」（即時公開）は絶対に押さない。zi_go は表示が「予約投稿」のときだけ押す。
最初の1本は zoom／screenshot で画面を見て確かめてから、残りを流す。

## 3. 確認

`https://note.com/api/v3/notes/<key>`（credentials:'include'）で status・publish_at・題名・本文を13本とも照合する。
予約一覧は `/api/v2/note_list/contents?page=N`（reservedPublishAt）。
