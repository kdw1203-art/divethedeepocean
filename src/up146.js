/* ================= 146: 화면별 로딩 — 화면을 열었을 때 0.25초 넘게 비어 있으면 그 화면에 맞는 문구로 로딩 화면을 보여 줌 ================= */
var LD146={
  map:['지도를 불러오는 중','Loading the map'],spot:['포인트 정보를 불러오는 중','Loading spot info'],
  log:['로그북을 불러오는 중','Loading your logbook'],logstats:['기록 통계를 계산하는 중','Crunching your stats'],dive:['다이브 기록을 불러오는 중','Loading the dive'],logimport:['기록 가져오기를 준비하는 중','Getting import ready'],year:['올해 결산을 계산하는 중','Adding up your year'],
  community:['소모임을 불러오는 중','Loading meetups'],meet:['모임을 불러오는 중','Loading the meetup'],club:['클럽을 불러오는 중','Loading the club'],clubs:['클럽을 불러오는 중','Loading clubs'],board:['게시판을 불러오는 중','Loading the board'],feed:['피드를 불러오는 중','Loading the feed'],job:['구인구직을 불러오는 중','Loading jobs'],
  resorts:['리조트를 불러오는 중','Loading resorts'],pools:['잠수풀을 불러오는 중','Loading dive pools'],biz:['업체 정보를 불러오는 중','Loading the business'],edu:['교육 정보를 불러오는 중','Loading courses'],
  gear:['장비를 불러오는 중','Loading your gear'],item:['판매글을 불러오는 중','Loading the listing'],life:['도감을 불러오는 중','Loading species'],cards:['바다 카드를 불러오는 중','Loading sea cards'],
  profile:['내 정보를 불러오는 중','Loading your profile'],notice:['알림을 불러오는 중','Loading notifications'],news:['공지를 불러오는 중','Loading news'],trip:['여행 정보를 불러오는 중','Loading trip info'],tools:['도구를 준비하는 중','Getting tools ready'],
  admin:['운영자 화면을 불러오는 중','Loading admin']};
(function(){
  var st=document.createElement('style');st.textContent=[
    '#ld146{position:fixed;left:0;right:0;top:calc(60px + env(safe-area-inset-top));bottom:calc(64px + env(safe-area-inset-bottom));z-index:55;background:var(--bg);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;opacity:0;transition:opacity .2s ease;pointer-events:none}',
    '#ld146.on{opacity:1;pointer-events:auto}',
    '#ld146 svg{overflow:visible}',
    '#ld146 .l{opacity:0;transform:translateY(-16px);animation:ld146d .45s cubic-bezier(.2,.8,.2,1) forwards,ld146s 1.6s .9s ease-in-out infinite}',
    '#ld146 .l:nth-child(2){animation-delay:.07s,1s}#ld146 .l:nth-child(3){animation-delay:.14s,1.1s}#ld146 .l:nth-child(4){animation-delay:.21s,1.2s}',
    '#ld146 p{margin:0;font-size:15px;font-weight:600;color:var(--ink)}#ld146 p i{font-style:normal;display:inline-block;animation:ld146b 1.2s infinite}#ld146 p i:nth-child(2){animation-delay:.2s}#ld146 p i:nth-child(3){animation-delay:.4s}',
    '#ld146 .bar{width:96px;height:3px;border-radius:2px;background:var(--line);overflow:hidden}#ld146 .bar b{display:block;width:40%;height:100%;border-radius:2px;background:var(--sea);animation:ld146r 1.2s ease-in-out infinite}',
    '@keyframes ld146d{to{opacity:1;transform:none}}@keyframes ld146s{0%,100%{transform:translateX(-3px)}50%{transform:translateX(3px)}}@keyframes ld146b{0%,100%{opacity:.2}50%{opacity:1}}@keyframes ld146r{0%{transform:translateX(-110%)}100%{transform:translateX(260%)}}',
    '@media (prefers-reduced-motion:reduce){#ld146 *{animation:none!important}#ld146 .l{opacity:1;transform:none}}'].join('');
  document.head.appendChild(st);
  var W='<svg viewBox="0 0 120 120" width="64" height="64" aria-hidden="true">'+[['28','#5CC8F0'],['50','#2C8FC4'],['72','#0A5C8A'],['94','#0B1F2E']].map(function(x){return '<path class="l" d="M10 '+x[0]+' q12.5 -11 25 0 t25 0 t25 0 t25 0" fill="none" stroke="'+x[1]+'" stroke-width="9" stroke-linecap="round"/>';}).join('')+'</svg>';
  var el=null,route='',t0=0,showT=0,poll=0,okN=0;
  function box(){if(el&&document.body.contains(el))return el;el=document.createElement('div');el.id='ld146';el.setAttribute('role','status');el.setAttribute('aria-live','polite');document.body.appendChild(el);return el;}
  function busy(r){var m=document.querySelector('#main .view');if(!m)return true;var H=window.innerHeight*1.2,re=/^(.{0,16})(불러오는 중|계산하는 중|Loading)/;
    var L=m.querySelectorAll('.empty,p,span,div,b');for(var i=0;i<L.length;i++){var e=L[i];if(e.children.length>2)continue;var t=(e.textContent||'').trim();if(t.length>40||!re.test(t)||!e.offsetParent)continue;var b=e.getBoundingClientRect();if(b.top<H&&b.bottom>0)return true;}
    var Q=window.__ifq,sp=m.getBoundingClientRect().height<window.innerHeight*.75;if(Q&&sp)for(var k in Q){if(Q[k]>=t0-150)return true;}
    var mp=m.querySelector('.leaflet-container');if(mp&&mp.getBoundingClientRect().top<H&&!mp.querySelector('.leaflet-tile-loaded'))return true;
    return false;}
  function hide(){clearTimeout(showT);clearInterval(poll);if(el){el.classList.remove('on');}}
  function key(r){var h=(location.hash||'').replace(/^#/,'').split(/[\/?&=]/)[0];return LD146[h]?h:r;}
  function show(r){var x=LD146[key(r)];if(!x)return;var en=LANG==='en',b=box();b.innerHTML=W+'<p>'+(en?x[1]:x[0])+'<i>.</i><i>.</i><i>.</i></p><div class="bar" aria-hidden="true"><b></b></div>';
    var mn=document.getElementById('main');if(mn){var mr=mn.getBoundingClientRect();b.style.left=Math.max(0,mr.left)+'px';b.style.right=Math.max(0,window.innerWidth-mr.right)+'px';}
    requestAnimationFrame(function(){b.classList.add('on');});}
  /* 아래 탭 4곳(로그북·지도·모임·내 정보)은 옮길 때마다 로딩 화면을 잠깐(최소 0.6초) 보여 주어 화면이 바뀌는 과정을 가려 줌 */
  var ALW={log:1,map:1,community:1,profile:1},MIN=600;
  function sig(){var v=document.querySelector('#main .view');if(!v)return '';var a=[Math.round(v.scrollHeight)],c=v.children;for(var i=0;i<c.length&&i<40;i++){a.push(c[i].offsetTop,c[i].offsetHeight);}return a.join(',');}
  function start(r){hide();route=r;if(!LD146[r])return;if(document.getElementById('splash')){showT=setTimeout(function(){route='';if(cur()===r)start(r);},300);return;}t0=Date.now();okN=0;var al=!!ALW[r],ls='';
    if(al)show(r);else showT=setTimeout(function(){if(cur()!==r)return;if(busy(r))show(r);},250);
    poll=setInterval(function(){if(cur()!==r){hide();return;}var ok=!busy(r);if(al){var g=sig();if(g!==ls){ls=g;ok=false;}}if(ok){okN++;if(okN>=2&&(!al||Date.now()-t0>=MIN))hide();}else okN=0;if(Date.now()-t0>(r==='map'?1800:3500))hide();},150);}
  document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('#tabbar a[href]');if(!a)return;var r=(a.getAttribute('href')||'').slice(1);if(ALW[r]&&r!==cur()&&!document.getElementById('splash'))show(r);},true);
  var _a=after;after=function(){_a();var r=cur();if(r!==route)start(r);};
  window.addEventListener('hashchange',function(){var r=cur();if(r!==route)start(r);});
})();

/* 146-2: 화면을 옮길 때 깜박임·흔들림 줄이기 — 새 화면은 배치가 멈출 때까지(최대 0.35초) 투명하게 두었다가 한 번에 부드럽게 보여 줌. 같은 화면 안의 갱신에는 적용하지 않음 */
(function(){var st=document.createElement('style');st.textContent='#main .view{transition:opacity .16s ease}body.st146 #main .view{opacity:0;transition:none}@media (prefers-reduced-motion:reduce){#main .view{transition:none}}';document.head.appendChild(st);
  var on=0,tm=0,last='',same=0,t0=0,rt='';
  function sig(){var v=document.querySelector('#main .view');if(!v)return '';var a=[Math.round(v.scrollHeight)],c=v.children;for(var i=0;i<c.length&&i<40;i++){a.push(c[i].offsetTop,c[i].offsetHeight);}return a.join(',');}
  function reveal(){clearInterval(tm);on=0;document.body.classList.remove('st146');}
  function settle(r){if(document.getElementById('splash'))return;clearInterval(tm);document.body.classList.add('st146');on=1;t0=Date.now();last='';same=0;
    tm=setInterval(function(){if(cur()!==r||Date.now()-t0>350){reveal();return;}var s=sig();if(s&&s===last){if(++same>=2)reveal();}else{same=0;last=s;}var L=document.getElementById('ld146');if(L&&L.classList.contains('on'))reveal();},60);}
  var _a=after;after=function(){var r=cur();if(r!==rt){rt=r;settle(r);}_a();};
})();
