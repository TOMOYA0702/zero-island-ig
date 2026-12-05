// Threads 予約ランナー（threads.com のページで実行）
// 使い方：
//   1) localStorage.zi_tq5 に tq.json の配列（[y,m,d,"H:MM",本文,トピック]）を入れる
//   2) localStorage.zi_tdone5 に済みの番号の配列を入れる（例 "[0,1,...,22]"）
//   3) localStorage.zi_trun5 にこのファイルの中身（下の (async(N)=>{...}) 部分）を入れる
//   4) const R=eval(localStorage.zi_trun5);await R(4)   ← 1回4件まで（45秒で切れるため）
// 注意：Threads は「予約できるのは25件まで」。超えると「スレッドを日時設定できません」が出て NGclose で止まる。
//       そのときは OK → キャンセル → 保存しない で閉じる。
(async(N)=>{const sl=ms=>new Promise(r=>setTimeout(r,ms));
const rc=el=>{const r=el.getBoundingClientRect();const o={bubbles:true,cancelable:true,view:window,clientX:r.x+r.width/2,clientY:r.y+r.height/2,pointerId:1,isPrimary:true,button:0,pointerType:'mouse'};for(const t of ['pointerover','pointerenter','mouseover','pointerdown','mousedown','pointerup','mouseup','click']){el.dispatchEvent(t.startsWith('pointer')?new PointerEvent(t,o):new MouseEvent(t,o));}};
const vis=e=>e&&e.getBoundingClientRect().width>0;
const byText=(t,root=document)=>[...root.querySelectorAll('[role=button],[role=menuitem],[role=option],button,a,div,span')].filter(e=>vis(e)&&e.textContent.trim()===t);
const q=JSON.parse(localStorage.zi_tq5);const done=JSON.parse(localStorage.zi_tdone5||'[]');const log=[];
const WD=['日','月','火','水','木','金','土'];
for(let i=0;i<q.length&&log.length<N;i++){if(done.includes(i))continue;
 const [y,m,d,t,b,tp]=q[i];const [h,mi]=t.split(':').map(Number);
 const nb=byText('新しいスレッド').pop();rc(nb.closest('[role=button],a,div')||nb);await sl(1500);
 let dlg=document.querySelector('[role=dialog]');if(!dlg){log.push(i+' NGdlg');break;}
 const ed=dlg.querySelector('[contenteditable=true]');ed.focus();
 const dt=new DataTransfer();dt.setData('text/plain',b);ed.dispatchEvent(new ClipboardEvent('paste',{clipboardData:dt,bubbles:true,cancelable:true}));await sl(800);
 const inp=dlg.querySelector('input[type=search]');inp.focus();const st=Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set;st.call(inp,tp);inp.dispatchEvent(new Event('input',{bubbles:true}));await sl(2000);
 const opt=[...document.querySelectorAll('[role=option]')].find(o=>vis(o)&&o.textContent.trim().startsWith(tp)&&!o.textContent.includes('メンバー'));
 if(!opt){log.push(i+' NGtopic');break;}rc(opt);await sl(800);
 const more=dlg.querySelector('[aria-label="もっと見る"]');rc(more.closest('[role=button]')||more);await sl(800);
 const mi1=[...document.querySelectorAll('[role=button],[role=menuitem],div,span')].filter(e=>vis(e)&&/^日時を指定/.test(e.textContent.trim())&&e.textContent.trim().length<10).pop();
 if(!mi1){log.push(i+' NGmenu');break;}rc(mi1.closest('[role=button],[role=menuitem]')||mi1);await sl(900);
 let cal=document.querySelector('[aria-label="翌月"]');while(cal&&!/完了/.test(cal.innerText||''))cal=cal.parentElement;
 if(!cal){log.push(i+' NGcal');break;}
 for(let k=0;k<3&&!cal.innerText.includes(y+'年'+m+'月');k++){rc(cal.querySelector('[aria-label="翌月"]'));await sl(600);}
 if(!cal.innerText.includes(y+'年'+m+'月')){log.push(i+' NGmonth');break;}
 const leaves=[...cal.querySelectorAll('span')].filter(e=>e.children.length===0&&e.textContent.trim()===String(d));
 const leaf=d<=15?leaves[0]:leaves[leaves.length-1];rc(leaf.closest('[role=gridcell]'));await sl(500);
 const [hh,mm]=[...cal.querySelectorAll('input')];
 hh.focus();st.call(hh,String(h).padStart(2,'0'));hh.dispatchEvent(new Event('input',{bubbles:true}));
 mm.focus();st.call(mm,String(mi).padStart(2,'0'));mm.dispatchEvent(new Event('input',{bubbles:true}));mm.blur();await sl(400);
 const dn=[...cal.querySelectorAll('*')].filter(e=>vis(e)&&e.textContent.trim()==='完了').pop();rc(dn.closest('[role=button]')||dn);await sl(900);
 dlg=document.querySelector('[role=dialog]');const ban=(dlg.innerText.match(/[^\n]*に投稿予定/)||[''])[0];
 const tm=h+':'+String(mi).padStart(2,'0');const wd=WD[new Date(y,m-1,d).getDay()]+'曜日';
 const okb=ban.includes(tm)&&(ban.includes(m+'月'+d+'日')||ban.includes(wd));
 const okt=ed.innerText.replace(/\s/g,'')===b.replace(/\s/g,'');const okp=dlg.innerText.includes(tp)||((dlg.querySelector('input[type=search]')||{}).value===tp);
 if(!okb||!okt||!okp){log.push(i+' NGcheck '+ban+' t'+okt+' p'+okp);break;}
 const sb=[...dlg.querySelectorAll('[role=button],div')].filter(e=>vis(e)&&e.textContent.trim()==='日時を指定').pop();rc(sb.closest('[role=button]')||sb);await sl(2500);
 if(document.querySelector('[role=dialog]')){log.push(i+' NGclose');break;}
 done.push(i);localStorage.zi_tdone5=JSON.stringify(done);log.push(i+' ok '+m+'/'+d+' '+t+' '+ban);}
return log.join('\n')+'\n done='+done.length;})
