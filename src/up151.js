/* ================= 151: 화면 맨 아래에 지역별 다이빙 안내(정적 페이지) 링크 — 검색엔진이 앱 안에서도 안내 페이지를 찾아가게 ================= */
(function(){var _f=foot;foot=function(){var h=_f.apply(this,arguments),en=LANG==='en',p=en?'/en':'';
  var L=en?[['/en/dive','Diving guides'],['/en/dive/jeju','Jeju'],['/en/dive/east-sea','East Sea'],['/en/dive/philippines','Philippines'],['/en/dive/indonesia','Indonesia'],['/en/dive/japan','Japan'],['/en/spot','All dive spots']]
    :[['/dive','지역별 다이빙'],['/dive/jeju','제주'],['/dive/east-sea','동해'],['/dive/south-sea','남해'],['/dive/philippines','필리핀'],['/dive/indonesia','인도네시아'],['/dive/japan','일본'],['/dive/taiwan','대만'],['/dive/thailand','태국'],['/spot','전체 포인트'],['/life','해양생물 도감'],['/pools','국내 잠수풀'],['/logbook','다이브 로그북']];
  var nav='<div class="foot151">'+L.map(function(x){return '<a href="'+x[0]+'">'+x[1]+'</a>';}).join(' · ')+'</div>';
  return h.indexOf('foot151')>=0?h:h.replace('<div>© Dive the deep ocean</div>',nav+'<div>© Dive the deep ocean</div>');};})();
(function(){var st=document.createElement('style');st.textContent='.foot151{line-height:1.9}.foot151 a{white-space:nowrap}';document.head.appendChild(st);})();
