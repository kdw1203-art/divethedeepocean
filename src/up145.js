/* ================= 145: 로그북 화면 정리 — 머리 버튼 줄 맞춤 · 월간 리포트 겉테두리 정리 · 선택 상태 바로잡기 ================= */
(function(){var st=document.createElement('style');st.textContent=[
  /* 머리: 제목 | 2026 결산 / 아래 줄에 기록하기(넓게) + 안내(!) — 높이 48px로 맞춤 */
  'body[data-r137="log"] #main .view > .vh{display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:center;column-gap:12px;row-gap:14px}',
  'body[data-r137="log"] #main .view > .vh > div:first-child{grid-column:1;grid-row:1;min-width:0}',
  'body[data-r137="log"] #main .view > .vh > #yrIn129{grid-column:2;grid-row:1;align-self:center!important;min-height:40px;display:inline-flex;align-items:center}',
  'body[data-r137="log"] #main .view > .vh > .dgbtns{grid-column:1/-1;grid-row:2;display:flex;align-items:center;gap:10px;margin:0}',
  'body[data-r137="log"] #main .view > .vh > .dgbtns .lbnb{flex:1 1 auto;justify-content:center;min-height:48px;margin:0}',
  'body[data-r137="log"] #main .view > .vh > .dgbtns .dgi{order:2;flex:none;width:48px;height:48px;margin:0}',
  'body[data-r137="log"] #main .view > .vh > #csvBtn{grid-column:1/-1}',
  /* 월간 리포트: 바깥 흰 카드 겹침 없애고, 선택된 달이 밝게 보이도록 */
  '#i6Rep.panel{background:none;border:0;box-shadow:none;padding:0}',
  '.i6rep{padding:18px 18px 20px}',
  '.i6rep > div:first-child{align-items:center}.i6rep h3{margin:0}',
  '.i6rep .chips{gap:6px}',
  '.i6rep .chip[data-i6rk]{background:transparent;color:#fff;border:1px solid rgba(255,255,255,.4);min-height:36px}',
  '.i6rep .chip[data-i6rk][aria-pressed="true"]{background:#fff;color:#0A5C8A;border-color:#fff;font-weight:700}',
  '.i6rep .i6g{margin:14px 0 12px}',
  '.i6rep .i6g > div:last-child:nth-child(odd){grid-column:1/-1}',
  '.i6rep .i6g + p::before{content:var(--i6lab,"다녀온 곳 · ");opacity:.7}',
  /* 다이브 목록 머리: 접기 버튼을 맨 오른쪽 끝으로, 서명·통계는 그 왼쪽에 */
  '#lbBox .lbh{position:relative;padding-right:52px!important}',
  '#lbBox .lbh .fright{position:absolute;right:12px;top:50%;transform:translateY(-50%);margin:0}',
  /* 다이브 줄: 도장·서명이 글자 위에 겹치지 않게 제목 아래 칸으로 */
  '#lbBox a.dv.dvst>.lbseal,#lbBox a.dv>.lbseal{position:relative!important;right:auto;top:auto;transform:none;grid-column:2;grid-row:2;width:112px;height:56px;margin:-2px 0 0;z-index:0}',
  '#lbBox a.dv.dvst{row-gap:4px}' 
].join('');document.head.appendChild(st);
  document.documentElement.style.setProperty('--i6lab',LANG==='en'?'"Sites · "':'"다녀온 곳 · "');})();

/* 기록하기 · 안내(!) 줄을 요약 카드 바로 아래, '기록 분석' 칸 위로 (같은 order 4에서 기록 분석 앞에 둠). 화면에 그려지기 전에 옮겨 흔들림이 없게 함 */
(function(){var st=document.createElement('style');st.textContent='body[data-r137=log] #main .view>.vh>.dgbtns,body[data-r137=log] #main .view>.vh>[data-lbnewsheet]{display:none!important}#lbAct145{order:4;display:flex;align-items:center;gap:10px}#lbAct145 .dgbtns{display:flex;align-items:center;gap:10px;flex:1;margin:0}#lbAct145 .lbnb{flex:1 1 auto;justify-content:center;min-height:48px;margin:0}#lbAct145 .dgi{order:2;flex:none;width:48px;height:48px;margin:0}';document.head.appendChild(st);
  function place(){if(cur()!=='log')return;var v=document.querySelector('#main .view');if(!v)return;var vh=v.querySelector(':scope > .vh'),g=vh&&vh.querySelector(':scope > .dgbtns'),box=document.getElementById('lbAct145');
    if(!box){box=document.createElement('div');box.id='lbAct145';box.style.setProperty('order','4','important');}
    var nb=vh&&vh.querySelector(':scope > [data-lbnewsheet]'),has=box.querySelector('.dgbtns [data-lbnewsheet]');
    if(has){if(g)g.remove();if(nb)nb.remove();}
    else if(g){box.appendChild(g);}
    else if(nb){g=document.createElement('span');g.className='dgbtns';var di=document.createElement('button');di.type='button';di.className='dgi';di.dataset.devg='sw';di.setAttribute('aria-label',LANG==='en'?'How to upload dive computer logs':'다이브 컴퓨터 기록 올리는 법');di.textContent='!';g.appendChild(di);g.appendChild(nb);box.appendChild(g);}
    var all=box.querySelectorAll('.dgbtns');for(var i=1;i<all.length;i++)all[i].remove();
    [].forEach.call(document.querySelectorAll('#lbAct145'),function(o){if(o!==box)o.remove();});
    if(!box.querySelector('.dgbtns'))return;
    var lx=document.getElementById('lxBox');if(lx&&lx.parentNode===v){if(box.nextSibling!==lx)lx.before(box);}else if(box.parentNode!==v)v.appendChild(box);}
  function need(){if(cur()!=='log')return false;if(document.querySelector('#main .view > .vh > .dgbtns, #main .view > .vh > [data-lbnewsheet]'))return true;var b=document.getElementById('lbAct145'),lx=document.getElementById('lxBox');return !!(b&&lx&&b.nextSibling!==lx);}
  var mn=document.getElementById('main');if(mn&&window.MutationObserver)new MutationObserver(function(){if(need())place();}).observe(mn,{childList:true,subtree:true});
  var _a=after;after=function(){_a();place();setTimeout(place,600);setTimeout(place,1800);};})();
