/* ---------- 156) 화면 흔들림 줄이기 · 로그 생물 ↔ 내 도감 · 도감 오류 신고 ---------- */

/* 156-1) 화면을 그린 직후 0.8초 안에 예약된 정리 작업(버튼 접기, 내 도감 칸, 시즌 칸 등)을
   같은 순간에 한 번 먼저 실행 → 화면이 그려진 뒤 뒤늦게 칸이 끼어들며 밀리는 일을 막음. 예약된 원래 실행도 그대로 둠. */
(function(){var _a=after,busy=0;after=function(){if(busy)return _a();var Q=[],st=window.setTimeout;
  window.setTimeout=function(f,ms){var id=st.apply(window,arguments);if(typeof f==='function'&&ms>=40&&ms<=800&&Q.length<80)Q.push([ms,f]);return id;};
  try{_a();}finally{window.setTimeout=st;}
  if(!Q.length)return;busy=1;Q.sort(function(a,b){return a[0]-b[0];});
  try{Q.forEach(function(q){try{q[1]();}catch(e){}});}finally{busy=0;}};})();

/* 156-2) 도감: 사진 도감 자료를 받는 동안 자리를 미리 잡고, 받자마자 '내 도감'·'사진으로 찾기' 칸을 바로 붙임 */
function lifeHold156(){if(cur()!=='life')return;var box=document.getElementById('dexBox');if(!box){var v=document.querySelector('#main .view');if(!v)return;box=document.createElement('div');box.className='panel';box.id='dexBox';box.innerHTML='<h2 style="margin:0">'+(LANG==='en'?'Photo guide':'사진 도감')+'</h2><p class="small">'+(LANG==='en'?'Loading…':'불러오는 중…')+'</p>';var vh=v.querySelector(':scope > .vh');if(vh)vh.after(box);else v.prepend(box);}
  if(typeof DEX==='undefined'||!DEX||!DEX.length){box.style.minHeight='2400px';
    if(!document.getElementById('dxBd')){var p=document.createElement('div');p.className='panel';p.id='dxBd';p.setAttribute('data-ph156','1');p.style.minHeight='176px';box.before(p);}}
  else box.style.minHeight='';}
(function(){var _db=typeof dexBadge==='function'?dexBadge:null;if(_db){dexBadge=function(){var ph=document.querySelector('#dxBd[data-ph156]');if(ph&&typeof DEX!=='undefined'&&DEX&&DEX.length)ph.remove();_db();var n=document.getElementById('dxBd'),ai=document.getElementById('aiId');if(n&&ai&&(n.compareDocumentPosition(ai)&2))ai.before(n);};}
  if(typeof dexPaint==='function'){var _dp=dexPaint;dexPaint=function(){var r=_dp.apply(this,arguments);try{lifeHold156();if(typeof dexBadge==='function')dexBadge();if(typeof aiBox==='function')aiBox();}catch(e){}return r;};}
  var _a=after;after=function(){_a();lifeHold156();};})();

/* 156-3) 로그에 적은 생물 이름을 도감과 맞출 때 한국어 이름뿐 아니라 영어 이름·학명·다른 이름도 봄 */
(function(){if(typeof dxSeenAll!=='function')return;var _s=dxSeenAll,IX=null,IXn=0;
  var key=function(t){return String(t||'').toLowerCase().replace(/[\s·\-_'’.,()]/g,'');};
  dxSeenAll=function(){var S=_s();if(typeof DEX==='undefined'||!DEX||!DEX.length)return S;
    if(!IX||IXn!==DEX.length){IX={};IXn=DEX.length;DEX.forEach(function(d){[d.ko,d.en,d.sci].concat(d.alt||[]).forEach(function(n){var k=key(n);if(k&&!IX[k])IX[k]=d;});});}
    Object.keys(S).forEach(function(k){if(k.slice(0,2)!=='n:')return;var d=IX[key(k.slice(2))];if(d){S[d.sci]=1;if(d.ko)S['n:'+d.ko]=1;}});return S;};})();

/* 156-4) 로그 고치기: '본 생물' 칸 아래에 그 포인트에서 자주 기록된 생물을 눌러서 넣기 */
var SX156={};
function lgSpot156(name){name=String(name||'').trim();if(!name||typeof SPOTS==='undefined')return null;var n=name.replace(/\s/g,'');
  return SPOTS.filter(function(s){return s.name.replace(/\s/g,'')===n||(typeof EN!=='undefined'&&EN[s.id]===name);})[0]||SPOTS.filter(function(s){var a=s.name.replace(/\s/g,'');return n.length>=2&&(a.indexOf(n)>=0||n.indexOf(a)>=0);})[0]||null;}
function lgSug156(){var inp=document.getElementById('le_sp');if(!inp)return;var site=(document.getElementById('le_s')||{}).value||'',s=lgSpot156(site),box=document.getElementById('lgSug156');
  if(!box){box=document.createElement('div');box.id='lgSug156';box.style.cssText='grid-column:1/-1;margin:-4px 0 4px';var lab=inp.closest('label')||inp;lab.after(box);}
  if(!s){box.innerHTML='';box.dataset.k='';return;}var dt=(document.getElementById('le_d')||{}).value||'',mo=dt?(+dt.slice(5,7)||0):(new Date().getMonth()+1),k=s.id+'|'+mo;if(box.dataset.k===k)return;box.dataset.k=k;
  var paint=function(d){if(!d||!d.life||!d.life.top){box.innerHTML='';return;}var top=d.life.top,by={};top.forEach(function(x){by[x.id]=x;});var L=[];
    var bm=d.life.bym&&d.life.bym[String(mo)];if(bm)bm.forEach(function(p){if(by[p[0]]&&L.length<12)L.push(by[p[0]]);});top.forEach(function(x){if(L.length<12&&L.indexOf(x)<0)L.push(x);});
    var nm=function(x){return (typeof SX153!=='undefined'&&SX153.ko[x.sci])||x.ko||(LANG==='en'?x.en:'')||x.en||x.sci;};
    box.innerHTML='<p class="small" style="margin:0 0 6px">'+esc(s.name)+(bm?' · '+mo+'월':'')+'에 자주 기록된 생물 (눌러서 넣기)</p><div class="chips">'+L.map(function(x){return '<button type="button" class="chip" data-lgsp156="'+esc(nm(x))+'">'+esc(nm(x))+'</button>';}).join('')+'</div>';};
  if(SX156[s.id]!==undefined)paint(SX156[s.id]);else fetch('/assets/spotx/'+encodeURIComponent(s.id)+'.json').then(function(r){return r.ok?r.json():null;}).catch(function(){return null;}).then(function(d){SX156[s.id]=d;paint(d);});}
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-lgsp156]');if(!b)return;e.preventDefault();var inp=document.getElementById('le_sp');if(!inp)return;
  var L=inp.value.split(/[,，]/).map(function(x){return x.trim();}).filter(Boolean),n=b.dataset.lgsp156;if(L.indexOf(n)<0)L.push(n);inp.value=L.join(', ');b.setAttribute('aria-pressed','true');b.style.opacity='.55';});
document.addEventListener('change',function(e){if(e.target&&(e.target.id==='le_s'||e.target.id==='le_d'))lgSug156();},true);
(function(){try{new MutationObserver(function(){if(document.getElementById('le_sp')&&!document.getElementById('lgSug156'))lgSug156();}).observe(document.body,{childList:true,subtree:true});}catch(e){}})();

/* 156-5) 도감 상세: '사진·이름이 틀렸어요' 신고 → 관리자 신고 목록(처리할 일)에 쌓임 */
function dxRep156(sci){var x=(DEX||[]).filter(function(d){return d.sci===sci;})[0];if(!x)return;if(typeof BE==='undefined'||!BE.on)return toast('실제 서비스에서 보낼 수 있어요.');if(!BE.user)return needLogin('알려 주시려면 로그인해 주세요');
  var n=(x.ph||[]).length,en=LANG==='en',T=function(k,e2){return en?e2:k;};
  var box=sheet('<div class="dxr156"><h2 style="margin:0 0 4px">'+T('도감 정보가 틀렸나요?','Something wrong here?')+'</h2><p class="small" style="margin:0 0 12px">'+esc(x.ko||x.en||x.sci)+' · <i>'+esc(x.sci)+'</i></p>'+
    '<fieldset style="border:0;padding:0;margin:0 0 10px"><legend class="small" style="margin-bottom:6px">'+T('무엇이 문제인가요','What is wrong')+'</legend>'+
    [['photo',T('사진 속 생물이 이 종이 아니에요','A photo shows a different species')],['bad',T('사진이 흐리거나 물속 사진이 아니에요','A photo is blurry or not underwater')],['name',T('이름이 틀렸어요','The name is wrong')],['info',T('수심·분류 등 정보가 틀렸어요','Depth or other facts are wrong')]].map(function(o,i){return '<label style="display:flex;gap:8px;align-items:center;padding:6px 0"><input type="radio" name="dxr" value="'+o[0]+'"'+(i===0?' checked':'')+'>'+o[1]+'</label>';}).join('')+'</fieldset>'+
    (n>1?'<label class="small" style="display:block;margin-bottom:8px">'+T('몇 번째 사진인가요','Which photo')+' <select id="dxrN" style="margin-left:6px"><option value="">'+T('사진과 관계없음','Not a photo')+'</option>'+Array.apply(null,Array(n)).map(function(_,i){return '<option value="'+(i+1)+'">'+(i+1)+' / '+n+'</option>';}).join('')+'</select></label>':'')+
    '<label class="small" style="display:block">'+T('알고 계신 내용 (선택)','What you know (optional)')+'<textarea id="dxrT" rows="3" maxlength="200" style="width:100%;margin-top:6px" placeholder="'+T('예: 3번 사진은 흰동가리가 아니라 클라크흰동가리예요','e.g. photo 3 is a different clownfish')+'"></textarea></label>'+
    '<div style="display:flex;gap:8px;margin-top:12px"><button type="button" class="btn btn-pri" id="dxrGo">'+T('보내기','Send')+'</button><button type="button" class="btn btn-line" onclick="closeSheet()">'+T('취소','Cancel')+'</button></div></div>');
  var go=document.getElementById('dxrGo');if(!go)return;go.addEventListener('click',function(){var k=(document.querySelector('.dxr156 input[name="dxr"]:checked')||{}).value||'photo',pn=(document.getElementById('dxrN')||{}).value||'',t=((document.getElementById('dxrT')||{}).value||'').trim();
    var lab={photo:'다른 생물 사진',bad:'흐림·물밖 사진',name:'이름 틀림',info:'정보 틀림'}[k],ph=pn&&x.ph[+pn-1]?(' #'+pn+' '+String(x.ph[+pn-1][0]).split('/photos/')[1]):'';
    go.disabled=true;BE.sb.from('reports').insert({target_type:'species',target_id:+x.id,reason:('[도감] '+x.sci+(x.ko?' ('+x.ko+')':'')+' · '+lab+ph+(t?' · '+t:'')).slice(0,300)}).then(function(r){go.disabled=false;if(r.error)return toast(T('보내지 못했어요. 잠시 뒤 다시 시도해 주세요.','Could not send. Try again later.'));closeSheet();toast(T('고마워요. 확인해서 고칠게요.','Thanks — we will check it.'));});});}
(function(){if(typeof dexSheet!=='function')return;var _ds=dexSheet;dexSheet=function(sci){var r=_ds.apply(this,arguments);var add=function(){var b=document.querySelector('#sheetbg .dexs2');if(!b||b.querySelector('[data-dxr156]'))return;var src=b.querySelector('.dxsrc');var a=document.createElement('button');a.type='button';a.className='chip';a.setAttribute('data-dxr156',sci);a.style.marginTop='10px';a.textContent=LANG==='en'?'Report a wrong photo or name':'사진·이름이 틀렸어요';(src||b).after?(src?src.after(a):b.appendChild(a)):b.appendChild(a);};add();setTimeout(add,700);setTimeout(add,1600);return r;};})();
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-dxr156]');if(!b)return;e.preventDefault();dxRep156(b.getAttribute('data-dxr156'));});

/* 156-6) 지도: 프로그램 4개와 지도 모양·장소 목록을 한꺼번에 받기 시작 (실행 순서는 그대로) */
(function(){if(typeof loadLeaflet!=='function')return;var _ll=loadLeaflet;loadLeaflet=function(){try{if(!(window.L&&window.L.markerClusterGroup)&&window.__mapPre)window.__mapPre();}catch(e){}return _ll.apply(this,arguments);};
  document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href^="#map"],[data-nav="map"]');if(a&&window.__mapPre)try{window.__mapPre();}catch(x){}},true);})();
/* 156-7) 화면 밖에 있는 긴 목록은 보일 때 그리기 (지도 아래 장소 목록, 접힌 옛 목록) */
(function(){var st=document.createElement('style');st.textContent='#main .view > .panel.rcl,#main .view > details.lfold,#main .view > .panel.lfold{content-visibility:auto;contain-intrinsic-size:auto 1600px}';document.head.appendChild(st);})();
/* 156-8) 지도: 데이터가 늦게 도착해 화면을 다시 그릴 때, 조건(지역·난이도·표시 항목)이 같으면 이미 만든 지도를 그대로 옮겨 씀 (지도를 지웠다 다시 만들던 몇 초를 아낌) */
function mapKey156(){try{return SPOTS.filter(function(s){return vis(s)&&lvlOk(s);}).length+'|'+state.mode+'|'+state.region+'|'+state.lvl+'|'+state.osm;}catch(e){return String(Math.random());}}
(function(){if(typeof mapAfter!=='function'||typeof rerender!=='function')return;
  var _ma=mapAfter;mapAfter=function(){if(window.__keep156)return;_ma.apply(this,arguments);var el=document.getElementById('lmap');if(el)el._k156=mapKey156();};
  var _rr=rerender;rerender=function(){var el=document.getElementById('lmap');
    if(cur()!=='map'||!el||!el._m||el._k156!==mapKey156())return _rr.apply(this,arguments);
    var ph=document.createElement('div');el.replaceWith(ph);window.__keep156=1;
    try{_rr.apply(this,arguments);}finally{window.__keep156=0;}
    if(ph.isConnected){ph.replaceWith(el);return;}var nw=document.getElementById('lmap');if(nw){nw.replaceWith(el);try{el._m.invalidateSize(false);}catch(e){}}else{try{el._m.off();el._m.remove();}catch(e){}}};})();
/* 156-9) 지도: 다이빙 포인트(221곳)와 지도부터 먼저 보여 주고, 업체·포인트 8천여 곳은 지도가 뜬 뒤 쉬는 틈에 얹음 */
function sitesLayer156(m){if(!window.L||!L.markerClusterGroup||!DB.sites)return;var cl=L.markerClusterGroup({chunkedLoading:true,maxClusterRadius:50,showCoverageOnHover:false});var C=['#475467','#0A5C8A','#B4530A'],N=['다이빙 센터·샵','다이빙 포인트','리조트·숙소'];
  var M=DB.sites.map(function(x){return L.circleMarker([x[0],x[1]],{radius:5,color:'#fff',weight:1,fillColor:C[x[3]]||C[0],fillOpacity:.9}).bindPopup(function(){return '<b>'+esc(x[2])+'</b><br><span style="font-size:12px">'+N[x[3]]+(x[4]?' · '+esc(x[4]):'')+'</span><br><a href="https://www.google.com/maps/search/?api=1&query='+x[0]+','+x[1]+'" target="_blank" rel="noopener">길찾기</a> · <a href="#" data-site="'+x[0]+','+x[1]+'">업체 정보 · 강사</a>';});});
  cl.addLayers(M);if(typeof state!=='undefined'&&state.mx&&state.mx.centers===false)m._mxCl=cl;else m.addLayer(cl);
  m.eachLayer(function(l){try{var p=l.getPopup&&l.getPopup(),c=p&&p.getContent();if(typeof c==='string'&&c.indexOf('#spot-')>=0&&l.bringToFront)l.bringToFront();}catch(e){}});}
(function(){if(typeof initMap!=='function')return;var _im=initMap;initMap=function(el,opt){
  if(!opt||!opt.sites||opt.near||(DB.sites&&DB.sites.length<1500))return _im.apply(this,arguments);
  var o={},k;for(k in opt)o[k]=opt[k];o.sites=false;var r=_im.call(this,el,o),tries=0;
  (function wait(){if(!document.body.contains(el))return;var m=el._m;if(!m||!window.L||!L.markerClusterGroup||!DB.sites){if(++tries<400)setTimeout(wait,100);return;}
    m.whenReady(function(){(window.requestIdleCallback||function(f){setTimeout(f,300);})(function(){if(document.body.contains(el)&&el._m===m&&!m._sites156){m._sites156=1;sitesLayer156(m);}},{timeout:1200});});})();return r;};})();

/* 156-10) 관리자: GitHub 자동 작업(데이터 수집·점검) 실패 목록 → '처리할 일'에 잡힘 */
var WF156={'spot-enrich':'포인트 생물·수온·숙소 수집','species-photos':'도감 사진 채우기','osm-refresh':'지도 업체·포인트 갱신','kr-places':'국내 업체·숙소 갱신','tour-places':'관광공사 숙소 갱신','life-photos':'생물 사진 갱신','smoke':'배포 뒤 화면 점검','indexnow':'검색엔진 새 글 알림'};
function wfAdm156(){if(cur()!=='admin'||typeof BE==='undefined'||!BE.on||!BE.user||!(state.me&&state.me.admin))return;var v=document.querySelector('#main .view');if(!v||v._wf156)return;v._wf156=1;
  var since=new Date(Date.now()-14*864e5).toISOString();
  BE.sb.from('client_errors').select('id,at,msg').eq('src','workflow').gte('at',since).order('at',{ascending:false}).limit(40).then(function(r){var L=r.data||[];if(!L.length||!v.isConnected)return;
    var p=document.createElement('div');p.className='panel';p.id='wf156';p.dataset.atab='help';
    p.innerHTML='<h2>자동 작업 실패 확인 대기 '+L.length+'건</h2><p class="small" style="margin:0 0 8px">GitHub에서 정해진 날 돌아가는 자료 수집·점검 작업이 실패했어요. 대부분 외부 서버가 잠깐 느려서 생기고 다음 실행 때 저절로 채워져요. 같은 작업이 계속 실패하면 알려 주세요.</p>'+
      '<ul class="small" style="margin:0 0 10px;padding-left:18px;line-height:1.7">'+L.slice(0,10).map(function(x){var m=/자동 작업 실패 · ([^·]+) · (\S+)/.exec(x.msg||''),n=m?m[1].trim():'',u=m?m[2]:'';return '<li>'+esc(String(x.at).slice(5,16).replace('T',' '))+' · '+esc(WF156[n]||n||x.msg)+(u?' · <a href="'+esc(u)+'" target="_blank" rel="noopener">기록 보기</a>':'')+'</li>';}).join('')+'</ul>'+
      '<button class="btn btn-line" type="button" data-wf156>확인했어요 (기록 지우기)</button>';
    var foot=v.querySelector(':scope > .foot');if(foot)foot.before(p);else v.appendChild(p);if(typeof aShow==='function')aShow();if(typeof aWorkPaint147==='function')aWorkPaint147();});}
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-wf156]');if(!b)return;b.disabled=true;
  BE.sb.from('client_errors').delete().eq('src','workflow').then(function(r){if(r.error){b.disabled=false;return toast('지우지 못했어요');}var p=document.getElementById('wf156');if(p)p.remove();if(typeof aWorkPaint147==='function')aWorkPaint147();toast('기록을 지웠어요');});});
(function(){var _a=after;after=function(){_a();if(cur()==='admin')setTimeout(wfAdm156,900);};})();
