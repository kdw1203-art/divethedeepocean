/* ================= 142: 포인트 상세 화면 덧씌우기 한 곳 (up2 · up4 · up5 · up15 · up17 · up25 · up138에서 순서 그대로 옮김) ================= */
/* from up2.js */
var _spot2=V.spot;V.spot=function(id){var h=_spot2(id),s=spot(state.sel),R=state.rv[s.id];
  h=h.replace('<button class="chip" type="button" data-share=',visBtn(s.id)+'<button class="chip" type="button" data-share=');
  var avg=R&&R.length?(R.reduce(function(a,r){return a+r.rating;},0)/R.length):0;
  if(avg)h=h.replace('<span class="en">'+EN[s.id]+'</span> · ','<span class="stars">★ '+avg.toFixed(1)+'</span> 후기 '+R.length+' · <span class="en">'+EN[s.id]+'</span> · ');
  var mine=R&&BE.user?R.filter(function(r){return r.owner===BE.user.id;})[0]:null;
  var box='<div class="panel" id="rvBox"><h2>다녀온 다이버 후기 '+(R?R.length:'')+(avg?' <span class="stars">★ '+avg.toFixed(1)+'</span>':'')+'</h2>'+
   (!BE.on?'<p class="empty">실제 서비스에서 후기를 볼 수 있어요.</p>':R===undefined?'<p class="empty">불러오는 중이에요.</p>':(R.length?R.map(function(r){return '<div class="rv"><span><span class="stars">'+'★★★★★'.slice(0,r.rating)+'<span style="color:var(--line)">'+'★★★★★'.slice(r.rating)+'</span></span> <b>'+esc(r.author_nick)+'</b> <span class="small">'+(r.dived_on?esc(r.dived_on)+' 다이빙':'')+'</span></span><span style="white-space:pre-wrap">'+esc(r.body)+'</span>'+(BE.user&&r.owner===BE.user.id?'<span><button class="chip" type="button" data-rvdel="'+r.id+'" style="min-height:30px;height:30px">삭제</button></span>':'')+'</div>';}).join(''):'<p class="empty">아직 후기가 없어요. 다녀오셨다면 첫 후기를 남겨 주세요.</p>')+
   (mine?'':'<form id="rvForm" class="form" style="margin-top:12px" novalidate><div style="grid-column:1/-1"><span class="small">별점</span><div class="starpick" role="radiogroup" aria-label="별점">'+[1,2,3,4,5].map(function(n){return '<button type="button" data-star="'+n+'" class="'+((state.rvStar||0)>=n?'on':'')+'" aria-label="'+n+'점">★</button>';}).join('')+'</div></div><label for="rvDate">다이빙한 날<input id="rvDate" type="date"></label><label for="rvBody" style="grid-column:1/-1">후기<textarea id="rvBody" rows="3" maxlength="1000" placeholder="시야, 조류, 만난 생물, 센터 브리핑 등"></textarea></label><div style="grid-column:1/-1"><button class="btn btn-pri" type="submit">후기 남기기</button></div></form>'))+'</div>';
  return h.replace('<div class="panel" id="obsBox">',box+'<div class="panel" id="obsBox">');};
/* from up4.js */
var _spot4=V.spot;V.spot=function(id){var h=_spot4(id),s=spot(state.sel);if(!s)return h;
  var add='<div class="cols"><div class="panel prof"><h2>수심 프로필</h2>'+profSvg(s)+'<p class="small" style="margin:6px 0 0">'+esc(s.depth)+' · 실제 지형은 포인트마다 달라요. 권장 수심은 난이도('+esc(s.lv)+') 기준이에요.</p></div><div class="panel tide" id="tideBox"><h2>조석 (해수면 높이)</h2><p class="empty" style="margin:0">불러오는 중이에요.</p></div></div>';
  h=h.replace('<div class="panel" id="seaToday">',add+'<div class="panel" id="seaToday">');
  var i=h.lastIndexOf('</div>');return h.slice(0,i)+emgPanel(s)+h.slice(i);};
/* from up5.js */
var _spot5=V.spot;V.spot=function(id){var h=_spot5(id),s=spot(state.sel);if(!s||!BE.on)return h;var L=pb2().filter(function(b){return b.spot===s.id;}),rows=[];
  L.forEach(function(b){(b.price_list||[]).forEach(function(x){if(/렌탈|대여|rent/i.test(x.n||''))rows.push([b,x]);});});
  if(!rows.length)return h;var p='<div class="panel"><h2>렌탈 가격 비교</h2><div class="list">'+rows.map(function(r){return item({href:'#biz-d'+r[0].id,t:esc(r[1].n),s:esc(r[0].name),r:esc(r[1].p)});}).join('')+'</div><p class="small" style="margin:8px 0 0">입점 업체가 올린 가격표 기준이에요.</p></div>';
  return h.replace('<div class="panel" id="obsBox">',p+'<div class="panel" id="obsBox">');};
/* from up15.js */
var _spot15=V.spot;V.spot=function(id){var h=_spot15(id);var p='<p class="small" style="margin:8px 0 0">정보 기준: 2026년 11월 · 수심·시즌·가는 길은 현지 다이빙 센터 안내와 공개 자료를 모아 정리했어요. 현지 사정과 다르면 \'수정 제안하기\'로 알려 주세요.</p>';
  return h.replace('<div class="panel"><h2>정보가 틀렸나요?</h2>','<div class="panel"><h2>정보가 틀렸나요?</h2>'+p);};
/* from up17.js */
var _spot17=V.spot;V.spot=function(id){var h=_spot17(id),s=spot(id);if(!s)return h;var fv=!!state.favs[id],vs=!!(state.visited[id]||logVisited()[id]);
  var bar='<div class="sbar" role="group" aria-label="빠른 동작"><button class="chip" type="button" data-fav="'+id+'" aria-pressed="'+fv+'">'+(fv?'♥ 찜함':'♡ 찜')+'</button><button class="chip" type="button" data-visit="'+id+'" aria-pressed="'+vs+'">'+(vs?'✓ 다녀옴':'다녀왔어요')+'</button><button class="chip" type="button" data-emg="1">응급</button><a class="btn btn-pri" href="#resorts" data-near="'+id+'">근처 업체</a></div>';
  var k=h.lastIndexOf('<div class="foot">');return (k<0?h+bar:h.slice(0,k)+bar+h.slice(k)).replace('<div class="vh">','<div class="vh hasbarmark">');};
/* from up25.js */
var _spot25=V.spot;V.spot=function(id){var h=_spot25(id),s=spot(id);if(!s)return h;var p=subPanel(s);if(!p)return h;var k=h.indexOf('<div class="panel" id="seaToday">');if(k<0)k=h.lastIndexOf('<div class="sbar"');if(k<0)k=h.lastIndexOf('<div class="foot">');return k<0?h+p:h.slice(0,k)+p+h.slice(k);};
/* from up138.js */
(function(){var _s=V.spot;V.spot=function(){var h=_s.apply(this,arguments);var R=state.rv&&state.rv[state.sel];if(R&&R.length)R.forEach(function(r){if(!r.photo)return;var k='<span style="white-space:pre-wrap">'+esc(r.body)+'</span>';var i=h.indexOf(k);if(i<0)return;var u=pubUrl(r.photo);h=h.slice(0,i+k.length)+'<a class="rvph138" href="'+esc(u)+'" target="_blank" rel="noopener"><img src="'+esc(u)+'" alt="'+L138('후기 사진','Review photo')+'" loading="lazy"></a>'+h.slice(i+k.length);});return h;};})();
/* from up138.js */
(function(){var _s=V.spot;V.spot=function(){var h=_s.apply(this,arguments);var R=state.rv&&state.rv[state.sel],me=BE.user&&BE.user.id;if(R&&R.length&&me)R.forEach(function(r){if(r.owner===me)return;var k='<span style="white-space:pre-wrap">'+esc(r.body)+'</span>';var i=h.indexOf(k);if(i<0)return;var j=h.indexOf('</div>',i);if(j<0)return;h=h.slice(0,j)+'<span><button class="chip" type="button" data-report="review" data-rid="'+r.id+'" style="min-height:28px;height:28px;font-size:12px">'+L138('신고','Report')+'</button></span>'+h.slice(j);});return h;};})();
