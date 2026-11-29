/* ===== up138: 개선 30가지 ===== */

/* 1) 지도 화면 미리 받기: 홈이 다 뜬 뒤 쉬는 시간에 지도 프로그램을 미리 받아 두어 '지도'를 누르면 바로 열리게 */
(function(){var done=0;function pre(){if(done||!navigator.onLine)return;var c=navigator.connection;if(c&&(c.saveData||/2g/.test(c.effectiveType||'')))return;done=1;
  ['https://cdn.jsdelivr.net/npm/leaflet@1.9.4/dist/leaflet.js','https://cdn.jsdelivr.net/npm/maplibre-gl@4.7.1/dist/maplibre-gl.js'].forEach(function(u){var l=document.createElement('link');l.rel='prefetch';l.as='script';l.crossOrigin='anonymous';l.href=u;document.head.appendChild(l);});}
  window.addEventListener('load',function(){setTimeout(function(){(window.requestIdleCallback||function(f){setTimeout(f,500);})(pre,{timeout:6000});},4000);},{once:true});})();

/* 3) 인터넷이 없을 때도 내 로그북이 보이게: 마지막으로 받은 기록을 이 기기에 저장해 두었다가 연결이 없으면 그걸 보여줌 */
var OFF138={uid:function(){if(BE.user)return BE.user.id;/* 연결이 없어 로그인 확인을 못 했을 때: 로그인 기록이 남아 있으면 마지막 사용자 */try{var signed=Object.keys(localStorage).some(function(k){return /^sb-.*-auth-token$/.test(k);});return signed?(localStorage.getItem('dtdo.logs138.last')||''):'';}catch(e){return '';}},
  k:function(){return 'dtdo.logs138:'+OFF138.uid();}};
function offSave138(){if(!BE.user||!state.userLogs||!state.userLogs.length)return;try{localStorage.setItem('dtdo.logs138.last',BE.user.id);localStorage.setItem(OFF138.k(),JSON.stringify({t:Date.now(),L:state.userLogs.slice(0,300)}));}catch(e){}}
function offLoad138(){if(!OFF138.uid()||(state.userLogs&&state.userLogs.length))return false;try{var d=JSON.parse(localStorage.getItem(OFF138.k())||'null');if(d&&d.L&&d.L.length){state.userLogs=d.L;state.off138=d.t;return true;}}catch(e){}return false;}
(function(){var _p=BE.pull;BE.pull=function(){var r=_p.apply(this,arguments);if(r&&r.then){r.then(function(){if(!navigator.onLine){if(offLoad138())rerender();return;}state.off138=0;setTimeout(offSave138,3500);},function(){if(offLoad138())rerender();});}return r;};})();
window.addEventListener('offline',function(){if(offLoad138())rerender();offBar138();});window.addEventListener('online',function(){offBar138();});
function offBar138(){var b=document.getElementById('offBar138');if(navigator.onLine){if(b)b.remove();return;}if(!b){b=document.createElement('div');b.id='offBar138';b.setAttribute('role','status');document.body.appendChild(b);}
  b.textContent=(LANG==='en'?'Offline · showing what was saved on this device':'인터넷 연결이 없어요 · 이 기기에 저장된 내용을 보여드려요');}
(function(){var st=document.createElement('style');st.textContent='#offBar138{position:fixed;left:50%;transform:translateX(-50%);bottom:calc(76px + env(safe-area-inset-bottom));z-index:60;background:#3a2a10;color:#ffd58a;border:1px solid #6b4b16;padding:8px 14px;border-radius:999px;font-size:13px;box-shadow:0 6px 18px rgba(0,0,0,.25);max-width:92vw;text-align:center}';document.head.appendChild(st);})();
var _after138o=after;after=function(){if(!navigator.onLine&&offLoad138())setTimeout(rerender,0);_after138o();if(!navigator.onLine)offBar138();};
if(typeof doLogout==='function'){var _lo138=doLogout;doLogout=function(){try{Object.keys(localStorage).forEach(function(k){if(k.indexOf('dtdo.logs138')===0)localStorage.removeItem(k);});}catch(e){}return _lo138.apply(this,arguments);};}

/* 4) 오류 알림: 관리자 화면 맨 위에 '최근 24시간 같은 오류가 3번 넘게' 생긴 것만 빨간 줄로 바로 보여줌 (오류 기록 칸에도 같은 오류끼리 묶어 횟수 표시) */
function ceAlert138(){if(cur()!=='admin'||!BE.on||!BE.user||!state.me||!state.me.admin||ceAlert138.b)return;ceAlert138.b=1;setTimeout(function(){ceAlert138.b=0;},60000);
  var since=new Date(Date.now()-864e5).toISOString();
  BE.sb.from('client_errors').select('at,route,msg,ver').gte('at',since).order('at',{ascending:false}).limit(300).then(function(r){if(r.error)return;var G={};var me138=(function(){var sc=document.querySelector('script[src*="/assets/app."]'),m=sc&&/app\.([0-9a-f]+)\.js/.exec(sc.src);return m?m[1]:'';})();(r.data||[]).forEach(function(x){if(me138&&x.ver&&x.ver!==me138)return;/* 옛 버전 오류는 반복 오류로 세지 않음 */var k=String(x.msg||'').slice(0,120);(G[k]=G[k]||{n:0,r:{},last:x.at}).n++;G[k].r[x.route||'']=1;});
    var L=Object.keys(G).map(function(k){return [k,G[k]];}).sort(function(a,b){return b[1].n-a[1].n;});state.ce138=L;
    var v=document.querySelector('#main .view');if(!v)return;var old=document.getElementById('ceAl138');if(old)old.remove();var hot=L.filter(function(x){return x[1].n>=3;});
    if(hot.length){var d=document.createElement('div');d.id='ceAl138';d.className='panel';d.innerHTML='<b>⚠ 최근 24시간 반복된 오류 '+hot.length+'가지</b>'+hot.slice(0,3).map(function(x){return '<div class="small">'+x[1].n+'번 · '+esc(Object.keys(x[1].r).join(', '))+' · '+esc(x[0])+'</div>';}).join('');var vh=v.querySelector(':scope > .vh');if(vh)vh.after(d);else v.prepend(d);}
    var box=document.getElementById('ceBox');if(box&&L.length&&!box.querySelector('.ceg138')){var g=document.createElement('div');g.className='ceg138';g.innerHTML='<h3 style="margin:10px 0 6px;font-size:14px">최근 24시간 · 같은 오류끼리</h3>'+L.slice(0,8).map(function(x){return '<div class="small"><b>'+x[1].n+'번</b> · '+esc(x[0])+'</div>';}).join('');box.insertBefore(g,box.children[1]||null);}
  });}
(function(){var st=document.createElement('style');st.textContent='#ceAl138{border-color:#7a2b2b!important;background:rgba(229,72,77,.10)!important}#ceAl138 b{color:#ff8a8a}#ceAl138 .small{margin-top:4px;word-break:break-all}';document.head.appendChild(st);})();
var _after138e=after;after=function(){_after138e();if(cur()==='admin')setTimeout(ceAlert138,900);};

/* ===== 홈 ===== */
function L138(k,e){return LANG==='en'?e:k;}
function km138(a,b,c,d){var R=6371,r=Math.PI/180,x=Math.sin((c-a)*r/2),y=Math.sin((d-b)*r/2);return 2*R*Math.asin(Math.sqrt(x*x+Math.cos(a*r)*Math.cos(c*r)*y*y));}
function geo138(){try{var g=JSON.parse(localStorage.getItem('dtdo.geo138')||'null');return g&&g.la!=null?g:null;}catch(e){return null;}}
function isPool138(s){return /잠수풀|수영장|풀$/.test((s.kind||'')+' '+(s.name||''))||/^pool/.test(s.id);}
function near138(n,pools){var g=geo138();if(!g)return [];return SPOTS.filter(function(s){return s.lat!=null&&s.lon!=null&&(pools||!isPool138(s));}).map(function(s){return [s,km138(g.la,g.lo,s.lat,s.lon)];}).sort(function(a,b){return a[1]-b[1];}).slice(0,n);}
/* '내 바다' 고르기: 내 위치 → 로그에 가장 많이 남긴 곳 → 마지막으로 본 포인트 → 제주 */
function mySea138(){var n=near138(1);if(n[0])return n[0][0];
  var C={};(state.userLogs||[]).forEach(function(l){var t=String(l.site||'');if(!t)return;var s=SPOTS.filter(function(x){return !isPool138(x)&&(t.indexOf(x.name.split(' ').pop())>=0||x.name.indexOf(t)>=0);})[0];if(s)C[s.id]=(C[s.id]||0)+1;});
  var best=Object.keys(C).sort(function(a,b){return C[b]-C[a];})[0];if(best&&spot(best))return spot(best);
  try{var l=localStorage.getItem('dtdo.lastSpot138');if(l&&spot(l)&&!isPool138(spot(l)))return spot(l);}catch(e){}return spot('jeju')||SPOTS[0];}

/* 6) 홈 맨 위 '오늘 바다' 한 줄 + 7) 내 근처 포인트 */
function nm138(s){return (LANG==='en'&&typeof EN==='object'&&EN[s.id])?EN[s.id]:s.name;}
function sea138Html(){var c=null;try{c=JSON.parse(localStorage.getItem('dtdo.sea138')||'null');}catch(e){}var s=mySea138();
  var line=c&&c.id===s.id&&c.h?c.h:'<b>'+L138('오늘 바다','Today')+'</b> '+esc(nm138(s))+' <span class="mut">· '+L138('불러오는 중','loading')+'</span>';
  var N=near138(3,true);
  return '<div id="sea138" class="panel"><a class="s138l" href="#spot-'+esc(s.id)+'">'+line+'</a><button type="button" class="chip s138g" data-near138>'+(geo138()?L138('📍 다시 찾기','📍 Refresh'):L138('📍 내 근처','📍 Near me'))+'</button>'+
    (N.length?'<div class="s138n">'+N.map(function(x){return '<a class="chip" href="#spot-'+esc(x[0].id)+'">'+esc(nm138(x[0]))+' <span class="mut">'+(x[1]<10?x[1].toFixed(1):Math.round(x[1]))+'km</span></a>';}).join('')+'</div>':'')+'</div>';}
function sea138(){if(cur()!=='home')return;var v=document.querySelector('#main .view');if(!v)return;var vh=v.querySelector(':scope > .vh');if(!vh)return;var box=document.getElementById('sea138');
  var g=geo138(),key=mySea138().id+'|'+(g?g.la+','+g.lo:'');if(!box||box.dataset.k!==key){var w=document.createElement('div');w.innerHTML=sea138Html();var nb=w.firstChild;nb.dataset.k=key;if(box)box.replaceWith(nb);else vh.after(nb);box=nb;}else if(box.previousElementSibling!==vh)vh.after(box);
  var s=mySea138(),c=null;try{c=JSON.parse(localStorage.getItem('dtdo.sea138')||'null');}catch(e){}if(c&&c.id===s.id&&Date.now()-c.at<18e5)return;if(sea138.busy===s.id)return;sea138.busy=s.id;
  Promise.all([omGet('now2',s).catch(function(){return null;}),omGet('wx',s).catch(function(){return null;})]).then(function(r){sea138.busy=null;var m=r[0]&&r[0].current,w=r[1]&&r[1].current;if(!m&&!w)return;
    var wv=m&&m.wave_height,sst=m&&m.sea_surface_temperature,cu=m&&m.ocean_current_velocity,wd=w&&w.wind_speed_10m,sc=dciScore(wv,wd,cu),g=dciGrade(sc);
    var P=[];if(wv!=null)P.push(L138('파고 ','Waves ')+wv.toFixed(1)+'m');if(sst!=null)P.push(L138('수온 ','Water ')+sst.toFixed(1)+'℃');if(wd!=null)P.push(L138('바람 ','Wind ')+wd.toFixed(1)+'m/s');
    var line='<b>'+L138('오늘 바다','Today')+'</b> '+esc(nm138(s))+(P.length?' <span class="mut">· '+P.join(' · ')+'</span>':'')+(wv!=null?' <span class="s138s s138g'+g[0]+'">'+L138('다이빙 ','Diving ')+g[1]+'</span>':'');
    try{localStorage.setItem('dtdo.sea138',JSON.stringify({id:s.id,h:line,at:Date.now()}));}catch(e){}var a=document.querySelector('#sea138 .s138l');if(a&&cur()==='home')a.innerHTML=line;});}
document.addEventListener('click',function(e){var b=e.target.closest('[data-near138]');if(!b)return;e.preventDefault();if(!navigator.geolocation){toast(L138('이 기기에서는 위치를 쓸 수 없어요.','Location is not available on this device.'));return;}
  b.disabled=true;b.textContent=L138('위치 찾는 중…','Locating…');
  navigator.geolocation.getCurrentPosition(function(p){/* 위치는 이 기기에만, 소수 둘째 자리(약 1km)까지만 저장 */try{localStorage.setItem('dtdo.geo138',JSON.stringify({la:Math.round(p.coords.latitude*100)/100,lo:Math.round(p.coords.longitude*100)/100,t:Date.now()}));localStorage.removeItem('dtdo.sea138');}catch(x){}sea138();},
    function(){b.disabled=false;b.textContent=L138('📍 내 근처','📍 Near me');toast(L138('위치를 허용하면 가까운 바다를 보여드려요.','Allow location to see nearby spots.'));},{maximumAge:6e5,timeout:12000});});
var _after138h=after;after=function(){_after138h();var c=cur();if(c==='home'){try{sea138();}catch(e){}}if(c==='spot'&&state.sel){try{localStorage.setItem('dtdo.lastSpot138',state.sel);}catch(e){}}};
(function(){var st=document.createElement('style');st.textContent='body #main .view > #sea138{order:0!important}#sea138{display:flex;flex-wrap:wrap;align-items:center;gap:8px 10px;padding:10px 14px!important;min-height:52px;order:0}#sea138 .s138l{flex:1 1 200px;min-width:0;color:inherit;text-decoration:none;font-size:14px;line-height:1.45}#sea138 .s138l .mut{color:var(--sub)}#sea138 .s138g{flex:none;height:32px;font-size:12.5px}#sea138 .s138n{flex:1 1 100%;display:flex;gap:6px;overflow-x:auto;scrollbar-width:none}#sea138 .s138n::-webkit-scrollbar{display:none}#sea138 .s138n .chip{flex:none;font-size:12.5px;height:30px}#sea138 .s138n .mut{color:var(--sub);font-size:11.5px}.s138s{font-weight:700;white-space:nowrap}.s138s{background:none!important}#sea138 .s138s.s138g1{color:#2f9e6a}#sea138 .s138s.s138g2{color:#7fae1f}#sea138 .s138s.s138g3{color:#d48f22}#sea138 .s138s.s138g4{color:#e5484d}';document.head.appendChild(st);})();

/* 8) 홈 화면 편집: 칸 순서 바꾸기 · 숨기기 (이 기기에 저장). 광고 칸은 편집 대상이 아님 */
var HOME138=[['map','지도','Map',function(v){return v.querySelector(':scope > .panel:has(.wmap), :scope > .panel:has(#homemap)');}],
  ['cats','바로가기','Shortcuts',function(v){return v.querySelector(':scope > .cats');}],
  ['meet','다가오는 모임','Upcoming meetups',function(v){return v.querySelector(':scope > #mtRm');}],
  ['month','달마다 가기 좋은 바다 · 바다 날씨','Monthly picks · sea weather',function(v){return v.querySelector(':scope > #hbundle');}],
  ['cond','오늘의 컨디션','Today\'s condition',function(v){return [].filter.call(v.querySelectorAll(':scope > .cols'),function(e){return /오늘의 컨디션|Today/.test((e.querySelector('h2')||{}).textContent||'');})[0];}],
  ['season','이번 시즌 추천','Season picks',function(v){return [].filter.call(v.querySelectorAll(':scope > .panel.fold, :scope > .panel'),function(e){return /이번 시즌 추천|Season/.test((e.querySelector('h2,summary')||{}).textContent||'');})[0];}],
  ['news','공지사항','Notices',function(v){return v.querySelector(':scope > #nwHome');}]];
function home138Cfg(){try{var c=JSON.parse(localStorage.getItem('dtdo.home138')||'null');if(c&&c.o)return c;}catch(e){}return null;}
function home138Apply(){if(cur()!=='home')return;var v=document.querySelector('#main .view');if(!v)return;var c=home138Cfg();
  HOME138.forEach(function(d){var el=d[3](v);if(!el)return;if(!c){el.classList.remove('hid138');if(el.dataset.o138){el.style.order='';delete el.dataset.o138;}return;}
    var i=c.o.indexOf(d[0]);if(i<0)i=HOME138.length;el.style.order=10+i*2;el.dataset.o138=1;el.classList.toggle('hid138',c.h.indexOf(d[0])>=0);});
  var ad=v.querySelector(':scope > #adHome');if(ad&&c)ad.style.order=13;/* 광고는 두 번째 칸 뒤 */
  if(!v.querySelector(':scope > .hed138')){var b=document.createElement('div');b.className='hed138';b.innerHTML='<button type="button" class="chip" data-hed138>'+L138('홈 화면 편집','Edit home')+'</button>';v.appendChild(b);}}
function home138Sheet(){var c=home138Cfg()||{o:HOME138.map(function(d){return d[0];}),h:[]};var O=c.o.slice();HOME138.forEach(function(d){if(O.indexOf(d[0])<0)O.push(d[0]);});
  function row(k,i){var d=HOME138.filter(function(x){return x[0]===k;})[0];if(!d)return '';var on=c.h.indexOf(k)<0;return '<div class="he138r" data-k="'+k+'"><label><input type="checkbox" '+(on?'checked':'')+' data-hshow="'+k+'"> '+(LANG==='en'?d[2]:d[1])+'</label><span><button type="button" class="chip" data-hmv="-1" aria-label="위로"'+(i===0?' disabled':'')+'>↑</button><button type="button" class="chip" data-hmv="1" aria-label="아래로"'+(i===O.length-1?' disabled':'')+'>↓</button></span></div>';}
  sheet('<h2 style="margin:0 0 4px">'+L138('홈 화면 편집','Edit home')+'</h2><p class="small" style="margin:0 0 10px">'+L138('체크를 풀면 숨겨져요. 이 기기에만 저장돼요.','Uncheck to hide. Saved on this device only.')+'</p><div id="he138">'+O.map(row).join('')+'</div><div style="display:flex;gap:8px;margin-top:12px"><button type="button" class="btn btn-line" data-hreset>'+L138('처음대로','Reset')+'</button><button type="button" class="btn btn-pri" data-hsave style="flex:1">'+L138('저장','Save')+'</button></div>');
  home138Sheet.O=O;home138Sheet.c=c;}
document.addEventListener('click',function(e){var t=e.target;if(t.closest('[data-hed138]')){home138Sheet();return;}
  var mv=t.closest('[data-hmv]');if(mv){var r=mv.closest('.he138r'),k=r.dataset.k,O=home138Sheet.O,i=O.indexOf(k),j=i+(+mv.dataset.hmv);if(j<0||j>=O.length)return;O.splice(i,1);O.splice(j,0,k);
    var c=home138Sheet.c;c.h=[].filter.call(document.querySelectorAll('#he138 [data-hshow]'),function(x){return !x.checked;}).map(function(x){return x.dataset.hshow;});
    var box=document.getElementById('he138');var keep=document.createElement('div');box.innerHTML='';O.forEach(function(k2,i2){var d=HOME138.filter(function(x){return x[0]===k2;})[0];var on=c.h.indexOf(k2)<0;keep.innerHTML='<div class="he138r" data-k="'+k2+'"><label><input type="checkbox" '+(on?'checked':'')+' data-hshow="'+k2+'"> '+(LANG==='en'?d[2]:d[1])+'</label><span><button type="button" class="chip" data-hmv="-1"'+(i2===0?' disabled':'')+'>↑</button><button type="button" class="chip" data-hmv="1"'+(i2===O.length-1?' disabled':'')+'>↓</button></span></div>';box.appendChild(keep.firstChild);});return;}
  if(t.closest('[data-hsave]')){var h=[].filter.call(document.querySelectorAll('#he138 [data-hshow]'),function(x){return !x.checked;}).map(function(x){return x.dataset.hshow;});try{localStorage.setItem('dtdo.home138',JSON.stringify({o:home138Sheet.O,h:h}));}catch(x){}closeSheet();home138Apply();toast(L138('홈 화면을 바꿨어요.','Home updated.'));return;}
  if(t.closest('[data-hreset]')){try{localStorage.removeItem('dtdo.home138');}catch(x){}closeSheet();home138Apply();toast(L138('처음 순서로 돌렸어요.','Reset to default.'));}});
var _after138he=after;after=function(){_after138he();if(cur()==='home'){home138Apply();setTimeout(home138Apply,1500);setTimeout(home138Apply,4000);}};
(function(){var st=document.createElement('style');st.textContent='.hid138{display:none!important}.hed138{order:98;text-align:center}.he138r{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:8px 0;border-bottom:1px solid var(--line)}.he138r label{display:flex;align-items:center;gap:8px;font-size:14.5px}.he138r span{display:flex;gap:6px}.he138r .chip{width:38px;justify-content:center;padding:0}';document.head.appendChild(st);})();

/* 9) 달마다 바다 카드에 작은 사진 (작은 파일만 · 사진 출처 함께) */
function mrPhoto138(){var hb=document.getElementById('hbundle');if(!hb)return;var sl=hb.querySelector('.mslide.on');if(!sl||sl.dataset.p138)return;sl.dataset.p138=1;var s=spot(sl.dataset.sid);if(!s)return;var p=firstPhoto(s.id);if(!p)return;
  var bd=sl.querySelector('.bd');if(!bd)return;var f=document.createElement('a');f.className='mph138';f.href='#spot-'+s.id;f.innerHTML='<img src="'+esc(p.thumb||p.src)+'" alt="'+esc(s.name)+'" width="104" height="70" loading="lazy">';bd.prepend(f);
  var cr=document.createElement('div');cr.className='mcr138';cr.innerHTML=L138('사진 ','Photo ')+credit(p);bd.appendChild(cr);}
var _ms138=monthShow;monthShow=function(){var r=_ms138.apply(this,arguments);try{mrPhoto138();}catch(e){}return r;};
var _after138mp=after;after=function(){_after138mp();if(cur()==='home')setTimeout(function(){try{mrPhoto138();}catch(e){}},300);};
(function(){var st=document.createElement('style');st.textContent='#hbundle .mslide .bd{position:relative}#hbundle .mph138{float:right;margin:2px 0 6px 10px;width:104px;height:70px;border-radius:12px;overflow:hidden;background:var(--bg)}#hbundle .mph138 img{width:100%;height:100%;object-fit:cover;display:block}#hbundle .mcr138{clear:both;font-size:10.5px;color:var(--sub);margin-top:6px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}#hbundle .mcr138 a{color:inherit}';document.head.appendChild(st);})();

/* 10) 광고 노출 횟수 제한: 같은 광고는 한 기기에서 하루 8번까지만 (넘으면 다른 광고, 없으면 칸을 비움) */
var ADCAP138=8;function adCap138(){var d=new Date().toISOString().slice(0,10),c;try{c=JSON.parse(localStorage.getItem('dtdo.adcap138')||'null');}catch(e){}if(!c||c.d!==d)c={d:d,c:{}};return c;}
var _adPick138=adPick;adPick=function(where,region){var c=adCap138(),A=state.ads;if(!A||!A.length)return _adPick138.apply(this,arguments);var keep=state.ads;state.ads=A.filter(function(a){return (c.c[a.id]||0)<ADCAP138;});try{return state.ads.length?_adPick138.apply(this,arguments):null;}finally{state.ads=keep;}};
var _adHtml138=adHtml;adHtml=function(a,where){if(a){var s=adSlot.shown||{};if(!s[a.id+where]){var c=adCap138();c.c[a.id]=(c.c[a.id]||0)+1;try{localStorage.setItem('dtdo.adcap138',JSON.stringify(c));}catch(e){}}}return _adHtml138.apply(this,arguments);};

/* ===== 로그북 ===== */
/* 11) 기기 파일 더 받기: Suunto DM5(.sml) · Suunto 앱(.json) 기록도 읽어요 (기존: UDDF · Subsurface · Garmin FIT · CSV · 아이폰 건강) */
function parseSuunto138(txt,name){var out=[];if(!txt)return out;
  function push(dt,dur,maxd,site){if(!dt)return;var d=String(dt).slice(0,10);if(!/^\d{4}-\d{2}-\d{2}$/.test(d))return;out.push({date:d,depth:maxd!=null&&isFinite(maxd)?Math.round(maxd*10)/10:null,time:dur!=null&&isFinite(dur)?Math.round(dur/60):null,site:site||'Suunto 기록'});}
  if(/^\s*[\[{]/.test(txt)){try{var j=JSON.parse(txt),L=Array.isArray(j)?j:[j];L.forEach(function(o){var h=(o.DeviceLog&&o.DeviceLog.Header)||o.Header||o;if(!h)return;var dep=h.Depth&&h.Depth.Max!=null?h.Depth.Max:(h.MaxDepth!=null?h.MaxDepth:null);push(h.DateTime||h.StartTime||h.date,h.Duration!=null?+h.Duration:null,dep!=null?+dep:null,h.Location||h.Site);});}catch(e){}return out;}
  var doc=new DOMParser().parseFromString(txt,'application/xml');if(doc.querySelector('parsererror'))return out;
  [].forEach.call(doc.querySelectorAll('DeviceLog'),function(dl){var h=dl.querySelector('Header');if(!h)return;var g=function(s){var e=h.querySelector(s);return e?e.textContent.trim():null;};
    var md=g('Depth > Max');if(md==null){var mx=0;[].forEach.call(dl.querySelectorAll('Sample > Depth'),function(e){var v=+e.textContent;if(v>mx)mx=v;});md=mx||null;}push(g('DateTime'),g('Duration')!=null?+g('Duration'):null,md!=null?+md:null,g('Location'));});
  return out;}
if(typeof importFiles==='function'){var _imp138=importFiles;importFiles=function(files,say){var mine=[],rest=[];[].forEach.call(files,function(f){(/\.(sml|json)$/i.test(f.name)?mine:rest).push(f);});
  return Promise.all(mine.map(function(f){return readAs(f).then(function(t){try{return parseSuunto138(t||'',f.name);}catch(e){return [];}});})).then(function(A){var a=[].concat.apply([],A);return (rest.length?_imp138(rest,say):Promise.resolve([])).then(function(b){return a.concat(b);});});};}
(function(){var _a=after;after=function(){_a();if(cur()!=='log')return;var p=[].filter.call(document.querySelectorAll('#main .panel p'),function(x){return /Garmin/.test(x.textContent)&&/\.fit/.test(x.textContent)&&!x.dataset.s138;})[0];if(p){p.dataset.s138=1;p.insertAdjacentHTML('beforeend',' '+L138('Suunto <b>.sml · .json</b>도 돼요.','Suunto <b>.sml · .json</b> too.'));}};})();

/* ===== 지도·포인트 ===== */
/* 16) 포인트 후기에 사진 1장 붙이기 (내 폴더에만 올라감 · 1280px로 줄여서) */
var RVP138={path:null,busy:false};
(function(){var _a=after;after=function(){_a();if(cur()!=='spot')return;var rf=document.getElementById('rvForm');if(!rf||rf.querySelector('.rvp138'))return;var tb=document.getElementById('rvBody');if(!tb)return;
  var w=document.createElement('div');w.className='rvp138';w.style.gridColumn='1/-1';w.innerHTML='<label class="chip" style="cursor:pointer">📷 '+L138('사진 붙이기','Add photo')+'<input type="file" accept="image/*" hidden data-rvp138></label> <span class="small" data-rvp138s></span>';tb.closest('label').after(w);RVP138.path=null;};})();
document.addEventListener('change',function(e){var i=e.target.closest&&e.target.closest('[data-rvp138]');if(!i||!i.files[0])return;if(!BE.user){needLogin(L138('사진을 붙이려면 로그인해 주세요','Please log in to add a photo')).catch(function(){});return;}
  var s=document.querySelector('[data-rvp138s]');RVP138.busy=true;if(s)s.textContent=L138('올리는 중…','Uploading…');
  shrink(i.files[0],function(u){if(!u){RVP138.busy=false;if(s)s.textContent=L138('사진을 읽지 못했어요','Could not read the photo');return;}upload('media',dataUrlToBlob(u),'review.jpg').then(function(p){RVP138.path=p;RVP138.busy=false;if(s)s.innerHTML='<img src="'+esc(u)+'" alt="" style="height:44px;border-radius:8px;vertical-align:middle"> '+L138('붙였어요','Attached');},function(){RVP138.busy=false;if(s)s.textContent=L138('올리지 못했어요','Upload failed');});});});
(function(){var hook=function(){if(!BE.on||!BE.sb||BE.sb.from._rv138)return;var _from=BE.sb.from.bind(BE.sb);BE.sb.from=function(t){var q=_from(t);if(t==='spot_reviews'&&RVP138.path){var _ins=q.insert.bind(q);q.insert=function(row){if(row&&!Array.isArray(row)&&RVP138.path){row=Object.assign({},row,{photo:RVP138.path});RVP138.path=null;}return _ins(row);};}return q;};BE.sb.from._rv138=1;};hook();var _a=after;after=function(){hook();_a();};})();
(function(){var _s=V.spot;V.spot=function(){var h=_s.apply(this,arguments);var R=state.rv&&state.rv[state.sel];if(R&&R.length)R.forEach(function(r){if(!r.photo)return;var k='<span style="white-space:pre-wrap">'+esc(r.body)+'</span>';var i=h.indexOf(k);if(i<0)return;var u=pubUrl(r.photo);h=h.slice(0,i+k.length)+'<a class="rvph138" href="'+esc(u)+'" target="_blank" rel="noopener"><img src="'+esc(u)+'" alt="'+L138('후기 사진','Review photo')+'" loading="lazy"></a>'+h.slice(i+k.length);});return h;};})();
(function(){var st=document.createElement('style');st.textContent='.rvph138{display:block;margin-top:6px}.rvph138 img{max-width:100%;width:220px;height:150px;object-fit:cover;border-radius:12px;display:block}';document.head.appendChild(st);})();

/* 19) 난이도 표시 통일: 입문 · 초급 · 중급 · 상급 4단계 막대 + 권장 자격 (포인트 화면 · 비교표) */
function lvNorm138(lv){var t=String(lv||'').trim(),note=(t.match(/\(([^)]*)\)/)||[])[1]||'';t=t.replace(/\s*\(.*\)/,'');var I={'입문':0,'초급':1,'중급':2,'상급':3,'텍니컬':3};var m=t.match(/(입문|초급|중급|상급|텍니컬)/g)||[];if(!m.length)return null;
  var lo=I[m[0]],hi=m.length>1?I[m[m.length-1]]:(/~$|이상/.test(t)?3:lo);var tech=/텍니컬/.test(t);
  var cert=hi<=0?L138('체험 다이빙 가능','Try-dive OK'):lo<=1?(hi>=2?L138('오픈워터 이상 · 깊은 곳은 어드밴스드','Open Water+ · AOW for deeper'):L138('오픈워터 이상','Open Water+')):lo===2?L138('어드밴스드 권장','AOW recommended'):L138('어드밴스드 · 경험 많은 다이버','AOW · experienced');if(tech)cert=L138('어드밴스드 · 일부 텍니컬 구간','AOW · some technical');
  var N=LANG==='en'?['Intro','Beginner','Intermediate','Advanced']:['입문','초급','중급','상급'];var label=lo===hi?N[lo]:(hi===3&&/~$|이상/.test(t)?N[lo]+L138(' 이상','+'):N[lo]+'~'+N[hi]);
  return {lo:lo,hi:hi,label:label+(note?' ('+note+')':''),cert:cert};}
function lvBar138(n){return '<span class="lv138" title="'+esc(n.label)+'">'+[0,1,2,3].map(function(i){return '<i class="'+(i>=n.lo&&i<=n.hi?'on':'')+'"></i>';}).join('')+'</span>';}
(function(){var _a=after;after=function(){_a();if(cur()!=='spot')return;var s=spot(state.sel);if(!s)return;var vh=document.querySelector('#main .view > .vh');if(!vh||vh.querySelector('.lvr138'))return;var n=lvNorm138(s.lv);if(!n)return;
  var p=vh.querySelector('p');if(!p)return;var d=document.createElement('div');d.className='lvr138';d.innerHTML=lvBar138(n)+' <b>'+L138('난이도 ','Level ')+esc(n.label)+'</b> <span class="small">· '+esc(n.cert)+'</span>';p.after(d);};})();
if(typeof cmpSheet==='function'){var _cmp138=cmpSheet;cmpSheet=function(){_cmp138.apply(this,arguments);var tb=document.querySelector('.sheet table');if(!tb)return;[].forEach.call(tb.querySelectorAll('tr'),function(tr){var th=tr.querySelector('th');if(!th||!/난이도|Level/.test(th.textContent))return;var cells=[].slice.call(tr.querySelectorAll('td'));cells.forEach(function(td,i){var id=(state.cmp||[])[i],s=id&&spot(id),n=s&&lvNorm138(s.lv);if(n)td.innerHTML=lvBar138(n)+'<div>'+esc(n.label)+'</div><div class="small">'+esc(n.cert)+'</div>';});});};}
(function(){var st=document.createElement('style');st.textContent='.lvr138{display:flex;align-items:center;gap:6px;flex-wrap:wrap;margin:6px 0 2px;font-size:13.5px}.lvr138 .small{color:var(--sub)}.lv138{display:inline-flex;gap:3px;vertical-align:middle}.lv138 i{width:14px;height:6px;border-radius:3px;background:var(--line);display:block}.lv138 i.on{background:var(--sea,#1a86c7)}';document.head.appendChild(st);})();

/* ===== 모임 ===== */
/* 21) 모임 '관심' 표시: 자리가 1~2개 남으면 알림 (서버가 30분마다 확인) · 25) 모임 · 참가자 신고 / 차단 */
state.mw138=state.mw138||{};
function mtAct138(){if(cur()!=='meet')return;var id=mtId&&mtId();if(!id)return;var m=mtGet(id);if(!m)return;var v=document.querySelector('#main .view');if(!v)return;
  var row=[].filter.call(v.querySelectorAll('button,a'),function(b){return /^(달력에 추가|Add to calendar)$/.test(b.textContent.trim());})[0];row=row&&row.parentElement;if(!row||row.querySelector('.mw138'))return;
  var me=BE.user&&BE.user.id,host=me&&m.owner===me,M=(state.mem&&state.mem[id])||[],joined=me&&M.some(function(x){return x.user_id===me;}),past=m.meet_date&&m.meet_date<new Date().toISOString().slice(0,10);
  var h='';if(!host&&!joined&&!past)h+='<button type="button" class="btn btn-line mw138" data-mw138="'+id+'" aria-pressed="'+!!state.mw138[id]+'">'+(state.mw138[id]?L138('★ 관심 중','★ Watching'):L138('☆ 관심','☆ Watch'))+'</button>';
  if(!host)h+='<button type="button" class="btn btn-line mw138" data-mrep138="'+id+'">'+L138('신고 · 차단','Report · block')+'</button>';else h+='<span class="mw138" hidden></span>';
  row.insertAdjacentHTML('beforeend',h);
  if(me&&state.mw138[id]===undefined){state.mw138[id]=false;BE.sb.from('meetup_watch').select('meetup_id').eq('meetup_id',id).maybeSingle().then(function(r){if(r.data){state.mw138[id]=true;var b=document.querySelector('[data-mw138="'+id+'"]');if(b){b.setAttribute('aria-pressed','true');b.textContent=L138('★ 관심 중','★ Watching');}}});}}
document.addEventListener('click',function(e){var b=e.target.closest('[data-mw138]');if(b){if(!BE.user){needLogin(L138('관심 표시는 로그인 후에 할 수 있어요','Log in to watch')).catch(function(){});return;}var id=+b.dataset.mw138,on=!state.mw138[id];b.disabled=true;
    (on?BE.sb.from('meetup_watch').insert({meetup_id:id}):BE.sb.from('meetup_watch').delete().eq('meetup_id',id).eq('user_id',BE.user.id)).then(function(r){b.disabled=false;if(r.error&&!/duplicate/.test(r.error.message)){toast(L138('저장하지 못했어요','Could not save'));return;}state.mw138[id]=on;b.setAttribute('aria-pressed',String(on));b.textContent=on?L138('★ 관심 중','★ Watching'):L138('☆ 관심','☆ Watch');toast(on?L138('자리가 얼마 안 남으면 알려 드릴게요.','We\'ll tell you when only a few seats are left.'):L138('관심을 풀었어요.','Stopped watching.'));});return;}
  b=e.target.closest('[data-mrep138]');if(b){var id2=+b.dataset.mrep138,m=mtGet(id2)||{},me=BE.user&&BE.user.id,M=((state.mem&&state.mem[id2])||[]).filter(function(x){return x.user_id&&x.user_id!==me;});
    var P=[[m.owner,L138('모임장','Host')]].concat(M.map(function(x){return [x.user_id,x.nick||L138('다이버','Diver')];})).filter(function(x){return x[0]&&x[0]!==me;});
    sheet('<h2 style="margin:0 0 6px">'+L138('신고 · 차단','Report · block')+'</h2><p class="small" style="margin:0 0 10px">'+L138('운영자가 확인한 뒤 조치해요. 차단하면 그 사람의 글과 메시지가 내게 안 보여요.','We review every report. Blocking hides their posts and messages from you.')+'</p>'+
      '<button type="button" class="btn btn-line" data-report="meetup" data-rid="'+id2+'" style="width:100%;margin-bottom:10px">'+L138('이 모임 신고','Report this meetup')+'</button>'+
      P.map(function(x){return '<div style="display:flex;align-items:center;justify-content:space-between;gap:8px;padding:8px 0;border-top:1px solid var(--line)"><b>'+esc(x[1])+'</b><span style="display:flex;gap:6px"><button type="button" class="chip" data-report="user" data-rid="'+esc(x[0])+'">'+L138('신고','Report')+'</button>'+(typeof blockBtn==='function'?blockBtn(x[0],x[1]):'')+'</span></div>';}).join(''));
    [].forEach.call(document.querySelectorAll('.sheet [data-report]'),function(x){x.onclick=function(){report(x.dataset.report,x.dataset.rid);};});}});
var _after138mt=after;after=function(){_after138mt();if(cur()==="meet"){mtAct138();}};
/* 25) 포인트 후기도 신고할 수 있게 (내 후기 빼고) */
(function(){var _s=V.spot;V.spot=function(){var h=_s.apply(this,arguments);var R=state.rv&&state.rv[state.sel],me=BE.user&&BE.user.id;if(R&&R.length&&me)R.forEach(function(r){if(r.owner===me)return;var k='<span style="white-space:pre-wrap">'+esc(r.body)+'</span>';var i=h.indexOf(k);if(i<0)return;var j=h.indexOf('</div>',i);if(j<0)return;h=h.slice(0,j)+'<span><button class="chip" type="button" data-report="review" data-rid="'+r.id+'" style="min-height:28px;height:28px;font-size:12px">'+L138('신고','Report')+'</button></span>'+h.slice(j);});return h;};})();

/* ===== 운영 ===== */
/* 27) 광고 성과 리포트: 광고 통계 창에 주 단위 요약 (노출 · 클릭 · 클릭률 · 업체 페이지 방문 · 예약 문의) */
if(typeof adStatSheet==='function'){var _ast138=adStatSheet;adStatSheet=function(id){_ast138.apply(this,arguments);var a=(state.myAds||[]).filter(function(x){return x.id===id;})[0];if(!a)return;
  var since=new Date(Date.now()-27*864e5).toISOString().slice(0,10),biz=a.business_id;
  Promise.all([BE.sb.from('ad_daily').select('day,imp,clk,imp_b,clk_b').eq('ad_id',id).gte('day',since),biz?BE.sb.from('biz_views').select('day,n').eq('business_id',biz).gte('day',since):Promise.resolve({data:[]}),biz?BE.sb.from('bookings').select('created_at').eq('business_id',biz).gte('created_at',since):Promise.resolve({data:[]})]).then(function(R){
    var W=[0,1,2,3].map(function(){return {i:0,c:0,v:0,b:0};}),wk=function(d){var k=Math.floor((Date.now()-new Date(String(d).slice(0,10)+'T12:00:00').getTime())/(7*864e5));return Math.max(0,Math.min(3,k));};
    (R[0].data||[]).forEach(function(x){var w=W[wk(x.day)];w.i+=(x.imp||0)+(x.imp_b||0);w.c+=(x.clk||0)+(x.clk_b||0);});(R[1].data||[]).forEach(function(x){W[wk(x.day)].v+=x.n||0;});(R[2].data||[]).forEach(function(x){W[wk(x.created_at)].b++;});
    var box=document.getElementById('adStB');if(!box||box.querySelector('.adw138'))return;var lab=[L138('이번 주','This week'),L138('지난주','Last week'),L138('2주 전','2 weeks ago'),L138('3주 전','3 weeks ago')];
    var t='<div class="adw138"><h3 style="margin:14px 0 6px;font-size:15px">'+L138('주 단위 요약','Weekly summary')+'</h3><div style="overflow-x:auto"><table><tr><th></th><th>'+L138('노출','Views')+'</th><th>'+L138('클릭','Clicks')+'</th><th>'+L138('클릭률','CTR')+'</th>'+(biz?'<th>'+L138('업체 방문','Page visits')+'</th><th>'+L138('예약 문의','Inquiries')+'</th>':'')+'</tr>'+
      W.map(function(w,i){return '<tr><td>'+lab[i]+'</td><td>'+w.i.toLocaleString()+'</td><td>'+w.c.toLocaleString()+'</td><td>'+(w.i?(w.c/w.i*100).toFixed(1)+'%':'—')+'</td>'+(biz?'<td>'+w.v.toLocaleString()+'</td><td>'+w.b+'</td>':'')+'</tr>';}).join('')+'</table></div><p class="small" style="margin:6px 0 0">'+L138('같은 사람에게는 하루 8번까지만 보여줘요.','Each person sees an ad at most 8 times a day.')+'</p></div>';
    box.insertAdjacentHTML('beforeend',t);});};}

/* 30) 이용 통계: 화면별 방문 수만 날짜별로 셈 (누가 봤는지는 남기지 않음) · 관리자 화면에서 확인 */
var PV138={last:null,entry:false,cnt:0};
function pv138(kind,route){if(!BE.on||!BE.sb)return;route=String(route||'').toLowerCase().replace(/[^a-z0-9_]/g,'_').slice(0,24);if(!route)return;
  if(kind==='exit'){try{var u=BE.sb.supabaseUrl||BE.sb.restUrl,k=BE.sb.supabaseKey;if(u&&k){fetch(String(u).replace(/\/rest\/v1\/?$/,'')+'/rest/v1/rpc/pv_hit',{method:'POST',keepalive:true,headers:{'Content-Type':'application/json',apikey:k,Authorization:'Bearer '+k},body:JSON.stringify({p_route:route,p_kind:'exit'})}).catch(function(){});}}catch(e){}return;}
  BE.sb.rpc('pv_hit',{p_route:route,p_kind:kind}).then(function(){},function(){});}
var _after138pv=after;after=function(){_after138pv();var c=cur();if(!c||c===PV138.last)return;if(/bot|crawl|spider|lighthouse/i.test(navigator.userAgent))return;PV138.last=c;
  if(!PV138.entry){PV138.entry=true;try{if(!sessionStorage.getItem('dtdo.pv138')){sessionStorage.setItem('dtdo.pv138','1');pv138('entry',c);}}catch(e){}}if(++PV138.cnt>200)return;pv138('view',c);};
window.addEventListener('pagehide',function(){if(PV138.last&&!PV138.out){PV138.out=1;pv138('exit',PV138.last);}});
function pvAdmin138(){if(cur()!=='admin'||!state.me||!state.me.admin||document.getElementById('pvBox138'))return;var anchor=document.querySelector('#main [data-atab="data"]');if(!anchor)return;
  var d=document.createElement('div');d.className='panel';d.id='pvBox138';d.dataset.atab='data';d.style.display=anchor.style.display;d.innerHTML='<h2>이용 통계 <span class="small">최근 14일 · 화면별 방문 수만 셈</span></h2><p class="small">불러오는 중이에요.</p>';anchor.parentElement.insertBefore(d,anchor);
  var since=new Date(Date.now()-13*864e5).toISOString().slice(0,10);
  BE.sb.from('page_daily').select('day,route,views,entries,exits').gte('day',since).order('day').then(function(r){if(r.error){d.querySelector('p').textContent='불러오지 못했어요.';return;}var L=r.data||[];
    var byDay={},byR={};L.forEach(function(x){byDay[x.day]=(byDay[x.day]||0)+x.views;var o=byR[x.route]=byR[x.route]||{v:0,e:0,x:0};o.v+=x.views;o.e+=x.entries;o.x+=x.exits;});
    var days=[];for(var i=13;i>=0;i--){var k=new Date(Date.now()-i*864e5+9*3600e3).toISOString().slice(0,10);days.push([k,byDay[k]||0]);}var mx=Math.max.apply(null,days.map(function(x){return x[1];}))||1,tot=days.reduce(function(s,x){return s+x[1];},0);
    var R=Object.keys(byR).map(function(k){return [k,byR[k]];}).sort(function(a,b){return b[1].v-a[1].v;}).slice(0,15);
    d.innerHTML='<h2>이용 통계 <span class="small">최근 14일 · 화면별 방문 수만 셈 · 합계 '+tot.toLocaleString()+'회</span></h2>'+
      '<div class="pvb138">'+days.map(function(x){return '<div title="'+x[0]+' · '+x[1]+'회"><i style="height:'+Math.max(2,Math.round(x[1]/mx*80))+'px"></i><span>'+x[0].slice(8)+'</span></div>';}).join('')+'</div>'+
      (R.length?'<div style="overflow-x:auto"><table style="min-width:420px"><tr><th>화면</th><th>방문</th><th>들어온 곳</th><th>나간 곳</th><th>나간 비율</th></tr>'+R.map(function(x){var o=x[1];return '<tr><td>'+esc(x[0])+'</td><td>'+o.v.toLocaleString()+'</td><td>'+o.e+'</td><td>'+o.x+'</td><td>'+(o.v?Math.round(o.x/o.v*100)+'%':'—')+'</td></tr>';}).join('')+'</table></div><p class="small" style="margin:6px 0 0">나간 비율이 높은 화면부터 손보면 좋아요. 기록은 90일 지나면 지워져요.</p>':'<p class="small">아직 모인 기록이 없어요. 오늘부터 쌓여요.</p>');});}
var _after138pa=after;after=function(){_after138pa();if(cur()==='admin'){setTimeout(pvAdmin138,1000);setTimeout(pvAdmin138,2500);}};
(function(){var st=document.createElement('style');st.textContent='.pvb138{display:flex;align-items:flex-end;gap:4px;height:104px;margin:6px 0 12px}.pvb138 div{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;gap:4px}.pvb138 i{display:block;width:100%;max-width:22px;border-radius:4px 4px 0 0;background:var(--sea,#1a86c7)}.pvb138 span{font-size:10px;color:var(--sub)}';document.head.appendChild(st);})();

/* 모임 화면: 관심 · 신고 버튼은 '달력에 추가' 버튼이 붙는 그 순간에 같이 붙여서 줄이 늦게 늘어나며 아래가 밀리지 않게 */
(function(){var m=document.getElementById('main');if(!m||!window.MutationObserver)return;new MutationObserver(function(){if(cur()==='meet'&&!m.querySelector('.mw138'))mtAct138();}).observe(m,{childList:true,subtree:true});})();
