/* ================= 140: 처리방침 한 곳 정리 · 이전 방침 보관 · 공지 고정 기한 · 변경 안내 띠 · 1기 다이버 · 영어 주소/업체명 · 알림 안내 시점 ================= */

/* ---------- 1) 개인정보 처리방침: 흩어진 덧씌우기(up · up3 · up9 · up13 · up139)를 한 곳으로 ----------
   항목마다 v(처음 들어간 시행본)를 달아 두고, 시행본을 골라 그대로 다시 그려요. 새 시행본을 만들 때는 PP140.ver에 날짜를 더하고 항목에 v를 달면 돼요. */
var PP140={ver:[['20261207','2026년 12월 7일'],['20261112','2026년 11월 12일']]};
function ppNow140(){var d=new Date(Date.now()+9*3600e3).toISOString().slice(0,10).replace(/-/g,'');var V=PP140.ver;for(var i=0;i<V.length;i++)if(d>=V[i][0])return V[i][0];return V[V.length-1][0];}
function ppLabel140(v){var r=PP140.ver.filter(function(x){return x[0]===v;})[0];return r?r[1]:v;}
function ppHtml140(v){var on=function(since){return v>=since;},N='20261207',O='20261112',secs=[],li=function(L){L=L.filter(function(x){return on(x[0]);});return L.length?'<ul>'+L.map(function(x){return '<li>'+x[1]+'</li>';}).join('')+'</ul>':'';};
  secs.push(['모으는 정보',li([[O,'가입: 이메일, 비밀번호(암호화 저장), 닉네임, 이름, 생년월일, 성별, 연락처, 주소, 다이빙 종류·자격, 가입 목적'],[O,'선택 입력: 다이빙 종류, 자격, 단체, 로그 수, 관심사, 추천인 코드'],[O,'이용 중 올린 것: 로그, 로그북 사진, 장비, 게시물, 댓글, 판매글, 모임'],[O,'업체 신청: 담당자 이름, 연락처, 사업자 정보와 서류'],[O,'건강 정보(선택 동의한 경우만): 연결한 기기의 수면·심박 값'],
    [N,'후기 사진: 포인트 후기에 붙인 사진 1장. 후기와 함께 공개돼요.'],[N,'화면 오류 기록: 오류 내용, 생긴 화면, 브라우저 종류, 앱 버전. 누구인지는 남기지 않아요.'],[N,'이용 통계: 화면별 방문 수와 처음 연 화면의 속도를 날짜별 합계로만 모아요. 회원 계정과 연결하지 않아요.'],[N,'알림: 알림을 켜면 기기 알림 주소, 관심 표시한 모임, 알림을 켠 장비, 보낸 알림 기록을 저장해요.'],[N,'위치: \'내 근처\'를 누른 경우에만 위치를 읽어요. 약 1km 단위로 줄여 이 기기에만 저장하고 서버로 보내지 않아요.'],[N,'정보 수정 제안: 포인트·잠수풀 정보가 다를 때 보낸 내용과 확인한 곳 링크']])]);
  secs.push(['쓰는 곳','<p>로그인, 기록 보관, 커뮤니티 표시, 업체 심사, 부정 이용 방지, 문의 응대에만 써요. 광고 동의를 한 경우에만 특가·출항 알림을 보내요.</p>'+li([[N,'모임 일정, 대기 → 참가 확정, 관심 모임 자리 임박, 장비 정비 시기 알림. 내 정보 → 자동 알림에서 종류별로 끌 수 있어요.'],[N,'서비스 개선: 느리거나 자주 나가는 화면을 찾고 오류를 고치는 데 써요.']])]);
  secs.push(['보관 기간','<p>탈퇴하면 바로 지워요. 법에 따라 남겨야 하는 거래 기록은 정해진 기간(전자상거래 계약·결제 기록 5년 등) 동안만 따로 보관해요.</p>'+li([[N,'화면 오류 기록은 30일, 이용 통계 · 화면 속도 합계는 90일, 보낸 알림 기록은 보낸 뒤 90일이 지나면 자동으로 지워요.'],[N,'같은 접속지에서 통계를 부풀리는 것을 막기 위해, 접속 주소를 날마다 바뀌는 암호화 값(해시)으로만 10분 동안 보관해요. 원래 주소는 저장하지 않아요.'],[N,'장애에 대비한 백업본은 비공개 저장소에 4주 동안 보관한 뒤 지워요. 탈퇴한 회원의 정보도 백업본에는 최대 4주 남아 있다가 함께 지워져요.']])]);
  secs.push(['맡기는 곳','<ul><li>Supabase Inc. (회원 인증, 데이터 저장) — 서울 리전</li><li>Vercel Inc. (웹 호스팅)</li></ul>']);
  if(on(N)){secs.push(['국외 이전',tbl(['받는 곳','나라','옮기는 정보','목적','보관 기간'],[['Vercel Inc.','미국','접속 기록(IP 주소, 브라우저 정보, 요청 시각)','웹사이트 전송·보안','최대 30일 (Vercel 정책)'],['Supabase Inc.','대한민국(서울 리전) 저장, 운영 지원은 미국','회원 정보와 올린 자료 전체','회원 인증, 데이터 저장','탈퇴 때까지']].concat(on('20261207')?[['Google LLC','미국','광고 쿠키·광고 식별자, 기기·브라우저 정보, 방문한 페이지 주소','광고 표시와 효과 측정','Google 정책에 따름']]:[]))+'<p>서비스를 쓰면 접속할 때마다 네트워크로 옮겨져요. 국외 이전을 원하지 않으면 가입하지 않거나 탈퇴할 수 있지만, 그 경우 서비스를 쓸 수 없어요.</p>']);
    secs.push(['외부 자료 호출','<p>바다 예보(Open-Meteo)와 생물 관찰 기록(iNaturalist)은 우리 서버를 거쳐 받아 와요. 이때 보내는 것은 다이빙 포인트의 좌표뿐이고 회원 정보는 보내지 않아요.</p>']);}
  secs.push(['사진 위치 정보','<p>사진은 올리기 전에 기기에서 다시 저장해, 사진 속 위치(EXIF) 정보가 서버로 가지 않아요.</p>']);
  secs.push(['내 권리','<p>내 정보 → 계정 관리에서 내 데이터 받기, 정보 수정, 탈퇴를 직접 할 수 있어요.</p>']);
  secs.push(['쿠키와 기기 저장','<p>'+(on('20261207')?'우리 서비스가 직접 만드는 광고·추적 쿠키는 없어요(광고 쿠키는 아래 \'광고\' 조항 참고). ':'광고·추적 쿠키는 쓰지 않아요. ')+'로그인 유지, 다크모드, 저장한 포인트, 작성 중인 글은 브라우저 저장공간(localStorage)에 보관해요. 브라우저 설정에서 언제든 지울 수 있어요.</p>'+li([[N,'인터넷이 없을 때 보여줄 내 로그 사본, 홈 화면 편집 설정, 같은 광고를 하루 8번까지만 보여주기 위한 노출 횟수, \'내 근처\' 위치(약 1km 단위)도 이 기기에 저장해요.'],[N,'로그아웃하면 로그 사본은 바로 지워져요.']])]);
  if(on('20261207'))secs.push(['광고 (Google 애드센스)','<p>화면 일부에 Google 애드센스 광고가 나와요. 이때 Google과 광고 파트너가 쿠키·광고 식별자로 방문 기록을 읽어, 관심사에 맞는 광고(맞춤형 광고)를 보여주고 광고 효과를 잴 수 있어요. 우리는 이 정보를 받지 않아요.</p><ul><li>모으는 정보: 광고 쿠키·광고 식별자, 기기·브라우저 정보, 방문한 페이지 주소, 대략적인 위치(IP 기준)</li><li>모으는 방법: 광고가 있는 화면을 열 때 브라우저가 Google 서버에 자동으로 보내요.</li><li>보관 기간: Google 정책에 따라요 (policies.google.com/technologies/ads)</li><li>거부 방법: Google 광고 설정(adssettings.google.com)에서 맞춤형 광고를 끄거나, 브라우저 설정에서 쿠키를 막을 수 있어요. 막아도 서비스는 그대로 쓸 수 있고, 관심사와 상관없는 광고가 나와요.</li></ul>']);
  if(on(N)){secs.push(['동의 기록','<p>어느 버전의 약관에 언제 동의했는지 기록해요. 현재 버전은 '+(typeof TERMS_V!=='undefined'?esc(TERMS_V):'')+'예요.</p>']);
    secs.push(['1:1 문의','<p>문의할 때 적은 이메일과 내용은 답변과 분쟁 대응을 위해 3년 동안 보관한 뒤 지워요.</p>']);
    secs.push(['침해 신고와 상담','<p>개인정보 침해로 상담이나 신고가 필요하면 아래 기관에 문의할 수 있어요.</p><ul><li>개인정보침해신고센터 (국번 없이) 118 · privacy.kisa.or.kr</li><li>개인정보분쟁조정위원회 1833-6972 · www.kopico.go.kr</li><li>대검찰청 1301 · 경찰청 182</li></ul>']);}
  var off=on(N)?'개인정보 보호책임자: 고대웅 (대표) · nuguzip@naver.com':(typeof COMPANY==='object'&&COMPANY&&COMPANY.privacy?esc(COMPANY.privacy):'개인정보 보호책임자 정보는 사업자 등록 정보와 함께 곧 적어 둘게요.');
  secs.push(['책임자','<p>'+off+'</p>']);
  var body=secs.map(function(s,i){return '<h2>'+(i+1)+'. '+s[0]+'</h2>'+s[1];}).join('');
  var auto=[['폼 열람·제출 기록 (어디서 이탈하는지 보는 통계)','180일',O],['업체 페이지 조회수','400일',O],['모임 참가자 채팅','모임 날짜로부터 180일',O],['처리가 끝난 신고·제보','1년',O],['화면 오류 기록','30일',N],['화면별 방문 수 · 화면 속도 합계','90일',N],['통계 부풀리기 방지용 접속 해시','10분',N],['보낸 알림 기록','보낸 뒤 90일',N],['처리가 끝난 정보 수정 제안','1년',N],['장애 대비 백업본','4주',N]].filter(function(r){return on(r[2]);});
  var del='<div class="panel"><h2>자동으로 지우는 기록</h2><div class="list">'+auto.map(function(r){return item({t:r[0],r:r[1]});}).join('')+'</div><p class="small" style="margin:8px 0 0">매일 한 번 자동으로 지워요. 로그·게시물·메시지처럼 회원님이 직접 남긴 기록은 회원님이 지우거나 탈퇴할 때 지워져요.</p></div>';
  return {body:body,del:del};}
V.privacy=function(arg){setTitle('개인정보 처리방침');var now=ppNow140(),v=/^\d{8}$/.test(String(arg||''))&&PP140.ver.some(function(x){return x[0]===arg;})?arg:PP140.ver[0][0];
  var p=ppHtml140(v),isLatest=v===PP140.ver[0][0],upcoming=isLatest&&now<v,others=PP140.ver.filter(function(x){return x[0]!==v;});
  var head='<p>시행일 '+ppLabel140(v)+(upcoming?' <span class="small">(지금은 '+ppLabel140(now)+' 시행본이 적용 중이에요)</span>':'')+'</p>';
  var top='';
  if(!isLatest)top='<div class="notice" style="margin-bottom:14px"><b>'+(v===now?'지금 적용 중인 방침이에요.':'이전 방침이에요.')+'</b> '+(v===now?ppLabel140(PP140.ver[0][0])+'부터는 새 방침이 적용돼요.':'더 이상 적용되지 않아요.')+' <a href="#privacy">'+(v===now?'바뀔 방침 보기':'현재 방침 보기')+'</a></div>';
  else if(v==='20261207')top='<div class="notice" style="margin-bottom:14px"><b>2026년 12월 7일부터 바뀌는 점</b><br>새로 적은 항목: 후기 사진, 화면 오류 기록, 이용 통계, 알림, \'내 근처\' 위치(기기에만 저장), 기기에 저장하는 항목. 정보 수정 제안, 장애 대비 백업본(4주). Google 애드센스 광고와 광고 쿠키 안내, 국외 이전(Google 포함) · 외부 자료 호출 · 동의 기록 · 1:1 문의 · 침해 신고 안내 조항을 더했고, 보호책임자를 적었어요.</div>';
  var hist='<div class="panel"><h2>시행본 목록</h2><div class="list">'+PP140.ver.map(function(x){return item({href:'#privacy-'+x[0],t:x[1]+' 시행'+(x[0]===now?' · 지금 적용 중':x[0]>now?' · 시행 예정':''),r:x[0]===v?'보는 중':'보기'});}).join('')+'</div></div>';
  return '<div class="vh"><div><h1>개인정보 처리방침</h1>'+head+'</div></div><div class="panel doc">'+top+p.body+'</div>'+p.del+(others.length?hist:'')+foot();};

/* ---------- 2) 공지 고정 기한: 날짜가 지나면 서버가 매시간 고정을 풀고, 화면도 바로 고정 표시를 빼요 ---------- */
(function(){
  function exp(n){return n&&n.pinned&&n.pinned_until&&Date.parse(n.pinned_until)<Date.now();}
  function addPu(){var f=document.getElementById('nwForm');if(!f||document.getElementById('nw_pu'))return;var p=document.getElementById('nw_p'),lab=p&&p.closest('label');if(!lab)return;
    var id=+f.dataset.id||0,n=(state.news||[]).filter(function(x){return x.id===id;})[0]||{},d=n.pinned_until?new Date(Date.parse(n.pinned_until)+9*3600e3).toISOString().slice(0,10):'';
    var w=document.createElement('label');w.setAttribute('for','nw_pu');w.innerHTML='고정 끝나는 날 (선택, 이 날 밤까지 맨 위에 둬요)<input id="nw_pu" type="date" value="'+d+'">';lab.after(w);}
  var _a=after;after=function(){_a();if(Array.isArray(state.news))state.news.forEach(function(n){if(exp(n))n.pinned=false;});};
  var _sh=sheet;sheet=function(){var r=_sh.apply(this,arguments);addPu();return r;};
  var hook=function(){if(!BE.on||!BE.sb||BE.sb.from._nw140)return;var _from=BE.sb.from.bind(BE.sb);BE.sb.from=function(t){var q=_from(t);if(t!=='site_notices')return q;
      ['insert','update'].forEach(function(m){var o=q[m].bind(q);q[m]=function(row){if(row&&!Array.isArray(row)&&'title' in row){var e=document.getElementById('nw_pu');if(e){var v=e.value;row=Object.assign({},row,{pinned_until:(row.pinned&&v)?v+'T23:59:59+09:00':null});}}return o(row);};});return q;};BE.sb.from._nw140=1;};
  hook();var _b=after;after=function(){hook();_b();};
})();

/* ---------- 3) 처리방침 변경 안내 띠: 로그인한 회원에게 시행 1주 뒤까지, 닫으면 다시 안 떠요 ---------- */
(function(){var KEY='pp140seen',V0='20261207',END=Date.parse('2026-12-14T23:59:59+09:00');
  var st=document.createElement('style');st.textContent='#pp140{position:fixed;left:12px;right:12px;bottom:calc(78px + env(safe-area-inset-bottom));z-index:70;display:flex;align-items:center;gap:10px;padding:11px 12px;border-radius:14px;background:var(--panel);border:1px solid var(--line);box-shadow:0 6px 24px rgba(0,0,0,.14);font-size:14px;line-height:1.4;max-width:560px;margin:0 auto}#pp140 span{flex:1}#pp140 a{font-weight:700;color:var(--sea);white-space:nowrap}#pp140 button{flex:none;border:0;background:none;color:var(--muted,#888);font-size:18px;padding:2px 6px;cursor:pointer}';document.head.appendChild(st);
  function show(){var b=document.getElementById('pp140'),r=cur();var want=BE.user&&Date.now()<END&&LS.get(KEY,'')!==V0&&r!=='privacy'&&r!=='signup'&&r!=='login'&&!document.getElementById('offBar138');
    if(!want){if(b)b.remove();return;}if(b)return;b=document.createElement('div');b.id='pp140';b.setAttribute('role','status');
    b.innerHTML='<span>'+(LANG==='en'?'Our privacy policy changes on Dec 7, 2026.':'12월 7일부터 개인정보 처리방침이 바뀌어요.')+'</span><a href="#privacy" data-pp140>'+(LANG==='en'?'See changes':'바뀐 점 보기')+'</a><button type="button" aria-label="'+(LANG==='en'?'Close':'닫기')+'" data-pp140x>×</button>';document.body.appendChild(b);}
  document.addEventListener('click',function(e){if(e.target.closest('[data-pp140],[data-pp140x]')){LS.set(KEY,V0);var b=document.getElementById('pp140');if(b)b.remove();}});
  var _a=after;after=function(){_a();setTimeout(show,1200);};
})();

/* ---------- 4) 1기 다이버: 12월 18일까지 가입한 회원에게 배지, 모집이 끝나면 홈에 감사 카드 ---------- */
var BETA140={end:Date.parse('2026-12-18T23:59:59+09:00'),thanksTo:Date.parse('2026-12-31T23:59:59+09:00')};
function beta140(){var u=BE.user;return !!(u&&u.created_at&&Date.parse(u.created_at)<=BETA140.end);}
(function(){var st=document.createElement('style');st.textContent='.b140{display:inline-flex;align-items:center;gap:4px;font:700 12px Sora,sans-serif;color:#0b5c7a;background:#dff3fb;border:1px solid #b5e2f3;border-radius:999px;padding:3px 9px;margin:6px 0 0;vertical-align:middle}[data-theme=dark] .b140,.dark .b140{color:#bfe9f8;background:#0f3a4a;border-color:#1d5b72}.t140{display:flex;gap:12px;align-items:center}.t140 b{display:block;font-size:15px}.t140 .btn{flex:none}';document.head.appendChild(st);})();
if(V.profile){var _vProf140=V.profile;V.profile=function(a){var h=_vProf140.apply(this,arguments);if(!beta140()||h.indexOf('class="b140"')>=0)return h;var i=h.indexOf('</h1>');if(i<0)return h;
  return h.slice(0,i+5)+'<span class="b140" title="'+(LANG==='en'?'Joined during the first diver recruitment (Nov 22 – Dec 18, 2026)':'첫 번째 다이버 모집(2026.11.22~12.18) 때 함께한 회원')+'">🌊 '+(LANG==='en'?'1st-gen diver':'1기 다이버')+'</span>'+h.slice(i+5);};}
/* 홈 화면 덧씌우기는 up141.js 한 곳에서 해요 */
document.addEventListener('click',function(e){if(e.target.closest('[data-thx140]')){LS.set('thx140',1);var b=document.getElementById('thx140');if(b)b.remove();}});

/* ---------- 5) 영어 화면: 한글 주소는 로마자 표기(영문 주소 순서), 영문명이 없는 국내 업체명은 로마자로 ---------- */
var ROM140=(function(){var I=['g','kk','n','d','tt','r','m','b','pp','s','ss','','j','jj','ch','k','t','p','h'],M=['a','ae','ya','yae','eo','e','yeo','ye','o','wa','wae','oe','yo','u','wo','we','wi','yu','eu','ui','i'],
  F=['','k','k','k','n','n','n','t','l','k','m','l','l','l','p','l','m','p','p','t','t','ng','t','t','k','t','p','t'],
  LIA={1:'g',2:'kk',4:'n',7:'d',8:'r',16:'m',17:'b',19:'s',20:'ss',22:'j',23:'ch',24:'k',25:'t',26:'p'};
  return function(s){var out='',a=Array.from(String(s)),nextInit=null;for(var i=0;i<a.length;i++){var c=a[i].charCodeAt(0)-0xAC00;if(c<0||c>11171){out+=a[i];nextInit=null;continue;}
    var ini=Math.floor(c/588),med=Math.floor(c%588/28),fin=c%28,nx=i+1<a.length?a[i+1].charCodeAt(0)-0xAC00:-1,nIni=nx>=0&&nx<=11171?Math.floor(nx/588):-1;
    var init=nextInit!=null?nextInit:I[ini],f=F[fin];nextInit=null;
    if(fin&&nIni===11&&LIA[fin]){nextInit=LIA[fin];f='';}
    else if((fin===8||fin===4)&&nIni===5){f='l';nextInit='l';}
    else if((fin===21||fin===16)&&nIni===5){nextInit='n';}
    else if((fin===1||fin===24)&&nIni===5){f='ng';nextInit='n';}
    else if((fin===17||fin===26)&&nIni===5){f='m';nextInit='n';}
    else if((fin===1||fin===24)&&(nIni===2||nIni===6)){f='ng';}
    else if((fin===17||fin===26)&&(nIni===2||nIni===6)){f='m';}
    out+=init+M[med]+f;}
    return out;};})();
function cap140(w){return w?w.charAt(0).toUpperCase()+w.slice(1):w;}
var ADDR140={'서울':'Seoul','부산':'Busan','대구':'Daegu','인천':'Incheon','광주':'Gwangju','대전':'Daejeon','울산':'Ulsan','세종':'Sejong','경기':'Gyeonggi-do','강원':'Gangwon-do','충북':'Chungcheongbuk-do','충남':'Chungcheongnam-do','전북':'Jeonbuk-do','전남':'Jeollanam-do','경북':'Gyeongsangbuk-do','경남':'Gyeongsangnam-do','제주':'Jeju-do','Gyeonggi':'Gyeonggi-do','Gangwon':'Gangwon-do','Gyeongnam':'Gyeongsangnam-do','Gyeongbuk':'Gyeongsangbuk-do','Chungbuk':'Chungcheongbuk-do','Chungnam':'Chungcheongnam-do','Jeonnam':'Jeollanam-do','Jeonbuk':'Jeonbuk-do','Jeju':'Jeju-do'};
var WORD140=[['스쿠버다이빙','Scuba Diving'],['프리다이빙','Freediving'],['리브어보드','Liveaboard'],['스포츠센터','Sports Center'],['종합운동장','Sports Complex'],['올림픽공원','Olympic Park'],['아카데미','Academy'],['스테이션','Station'],['다이빙','Diving'],['다이브','Dive'],['스쿠버','Scuba'],['리조트','Resort'],['수영장','Swimming Pool'],['마리나','Marina'],['센터','Center'],['클럽','Club'],['스쿨','School'],['코리아','Korea'],['마린','Marine'],['오션','Ocean'],['블루','Blue'],['레저','Leisure'],['투어','Tours'],['하우스','House'],['월드','World'],['아일랜드','Island'],['스포츠','Sports'],['딥','Deep'],['샵','Shop'],['팀','Team']];
function nameEn140(s){var t=String(s||'');if(!/[가-힣]/.test(t))return t;WORD140.forEach(function(w){t=t.split(w[0]).join(' '+w[1]+' ');});
  return t.replace(/[가-힣]+/g,function(k){return ' '+cap140(ROM140(k))+' ';}).replace(/\(\s*/g,'(').replace(/\s*\)/g,')').replace(/\s+/g,' ').trim();}
var DESC140=[['데이트립 요트','day-trip yacht'],['확인 필요','unconfirmed'],['게스트하우스','guesthouse'],['리프트 보트','lift boat'],['전용 보트','private boat'],['중국어 응대','Chinese spoken'],['해외투어','overseas tours'],['주말 투어','weekend tours'],['강사 교육','instructor courses'],['자체 풀','own pool'],['테크니컬','technical'],['머메이드','mermaid'],['잠수풀','dive pool'],['가두리','pen'],['왕돌초','Wangdolcho reef'],['숙박','lodging'],['식당','restaurant'],['카페','café'],['체험','intro dives'],['보트','boat'],['스쿠버','scuba'],['프리','free'],['다이브 리조트','Dive Resort'],['리조트','Resort'],['센터','Center'],['5스타','5 Star'],['풀','pool'],['명',' people']];
function descEn140(t){t=String(t||'');DESC140.forEach(function(w){t=t.split(w[0]).join(w[1]);});return t.replace(/\(\s*/g,' (').replace(/\s+\(/g,' (').replace(/[가-힣]+/g,function(k){return cap140(ROM140(k));}).replace(/\s+/g,' ').trim();}
var ADRE140=/^(서울|부산|대구|인천|광주|대전|울산|세종|경기|강원|충북|충남|전북|전남|경북|경남|제주|Seoul|Busan|Daegu|Incheon|Gwangju|Daejeon|Ulsan|Sejong|Gyeonggi|Gangwon|Chungbuk|Chungnam|Jeonbuk|Jeonnam|Gyeongbuk|Gyeongnam|Jeju)(특별시|광역시|특별자치시|특별자치도|도)?\s+[가-힣A-Za-z]+(시|군|구)(\s|$)/;
function addrEn140(s){var t=String(s||'').trim(),paren='';var m=t.match(/\s*\(([^)]*)\)\s*$/);if(m){paren=m[1];t=t.slice(0,m.index);}
  var tok=t.split(/\s+/),units=[],road='',num='';
  tok.forEach(function(w,i){if(i===0){units.push(ADDR140[w.replace(/(특별시|광역시|특별자치시|특별자치도|도)$/,'')]||ADDR140[w]||cap140(ROM140(w)));return;}
    if(/^[\d-]+$/.test(w)){num=num?num+' '+w:w;return;}
    var g=w.match(/^(.*?)(\d*)(대로|번길|로|길)$/);if(g&&!road){var stem=g[1],n=g[2];road=(stem?cap140(ROM140(stem)):'')+(n?(stem?' ':'')+n:'')+'-'+({'대로':'daero','번길':'beon-gil','로':'ro','길':'gil'})[g[3]];return;}
    var u=w.match(/^(.+?)(시|군|구|읍|면|동|리)$/);if(u&&/[가-힣]/.test(u[1])){units.push(cap140(ROM140(u[1]))+'-'+({'시':'si','군':'gun','구':'gu','읍':'eup','면':'myeon','동':'dong','리':'ri'})[u[2]]);return;}
    units.push(/[가-힣]/.test(w)?cap140(ROM140(w)):w);});
  var p=paren?paren.replace(/(\d+)동\s*/g,'Bldg $1, ').replace(/지하\s*(\d+)층/g,'B$1F').replace(/(\d+)층/g,'$1F').replace(/제(\d+)/g,'No. $1 '):'';
  if(p)p=nameEn140(p);
  var head=[num&&road?num+' '+road:(road||num)].filter(Boolean);
  return head.concat(units.slice(1).reverse(),units.slice(0,1)).join(', ')+(p?' ('+p+')':'');}
var COND140={"Busan 3호선 종합운동장역":"Busan Metro Line 3, Sports Complex Station","Busan 사직종합운동장 안 수심 5m 다이빙풀. Busan·Gyeongnam 다이버가 교육에 써요. 이용 시간과 요금, 자격 조건은 시설마다 달라서 가기 전에 확인하세요.":"A 5m dive pool inside Sajik Sports Complex, Busan, used for training by divers from Busan and Gyeongnam. Hours, prices and entry rules vary, so check before you go.","13~14시 입장 불가": "No entry 1–2 PM", "2인 이상, 자격증(미소지자 강사 인솔), 네이버 예약": "2+ people, certified (uncertified divers with an instructor), book on Naver", "강사 동반, 사전 예약": "With an instructor, booking required", "강사 이상 자격자만 예약, 1인당 5명": "Only instructors can book, up to 5 divers each", "명시 없음": "Not stated", "무자격 강사 동반(1:5), 유자격 2인 이상": "Uncertified divers with an instructor (1:5), certified divers in pairs", "무자격자 이용 어려움, 문의": "Hard to use without a certification — ask first", "문의": "Ask the pool", "미자격자 강사 동반, 마스터 미만은 마스터+ 동반": "Uncertified divers with an instructor; below Master level, with a Master or higher", "미확인": "Unconfirmed", "미확인 (3시간 이용)": "Unconfirmed (3-hour sessions)", "사전예약, 강사 동반": "Booking required, with an instructor", "사전예약한 강사 동반 팀, 2~8명": "Pre-booked instructor-led groups of 2–8", "예약제, 프리 AIDA2+ 버디(35m는 레벨4/강사), 스쿠버 어드밴스드+": "Booking required. Free: AIDA 2+ with a buddy (35 m: level 4 or instructor). Scuba: Advanced+", "오픈워터 이하 강사 동반, 어드밴스드+ 버디": "Open Water and below with an instructor, Advanced+ with a buddy", "유자격 2인 이상, 사전 예약": "Certified, 2+ people, booking required", "입장 시 자격 확인": "Certification checked at entry", "자격 보유자, 예약, 거주지별 요금": "Certified divers, booking required, prices depend on residence", "자격증 소지자, 앱 사전예약": "Certified divers, book in the app", "자격증 인증 회원만 예약": "Only members with a verified certification can book", "자격증 필수, 유자격 2인 버디, 무자격은 강사 인솔": "Certification required, certified buddy pairs; uncertified divers with an instructor", "전화 문의": "Call to ask", "전화 문의 (수심 확인 필요)": "Call to ask (confirm the depth)", "전화 예약, 2시간": "Book by phone, 2 hours", "전화 예약, 유자격 버디 또는 강사 동반": "Book by phone, with a certified buddy or an instructor", "전화 확인": "Call to confirm", "주말·공휴일만, 카톡 예약": "Weekends and holidays only, book on KakaoTalk", "카카오채널 문의": "Ask on the KakaoTalk channel", "프리 AIDA2+ 버디, 스쿠버 어드밴스드+, 강사 인솔 시 제한 없음": "Free: AIDA 2+ with a buddy. Scuba: Advanced+. No limits with an instructor", "프리 레벨1+ 2인 버디": "Free: level 1+ in buddy pairs", "프리 레벨2+, 스쿠버 오픈워터+ (강사 미동반 기준)": "Free: level 2+, Scuba: Open Water+ (without an instructor)", "홈페이지 예약, 만 10세+, 교육은 수중레저 교육업 등록 필요, 월 휴관": "Book online, age 10+, teaching needs a registered dive school, closed Mondays", "홈페이지 회원가입 후 시간대 예약": "Sign up on the website, then book a time slot", "확인 필요": "Needs checking", "회원제(멤버십)": "Members only", "회원제·사전예약, 2인 이상, 해경 등록 단체 강사만 교육": "Members only, booking required, 2+ people; only Coast Guard-registered instructors may teach"};
if(LANG==='en'){(function(){
  function run(root){if(!root)return;
    var w0=document.createTreeWalker(root,NodeFilter.SHOW_TEXT),n0,L0=[];while((n0=w0.nextNode()))if(/[가-힣]/.test(n0.nodeValue)&&!n0.parentElement.closest('[data-noen],.post,.m4i,textarea'))L0.push(n0);
    L0.forEach(function(n){var t=n.nodeValue,o=t;if(COND140[t.trim()]){n.nodeValue=t.replace(t.trim(),COND140[t.trim()]);return;}o=o.replace(/(Conditions: )([^.]*[가-힣][^.]*)(\.)/,function(m,a,b,c){return COND140[b.trim()]?a+COND140[b.trim()]+c:m;});if(o!==t)n.nodeValue=o;});
    root.querySelectorAll('.pool td,.poolx td,#px136 td,.rx136i .small,[data-addr]').forEach(function(td){if(td.closest('[data-noen]'))return;var w=document.createTreeWalker(td,NodeFilter.SHOW_TEXT),n,L=[];while((n=w.nextNode()))L.push(n);
      L.forEach(function(n){var t=n.nodeValue.trim();if(ADRE140.test(t)&&/[가-힣]/.test(t)){if(!n.parentElement.title)n.parentElement.title=t;n.nodeValue=addrEn140(t);}});});
    root.querySelectorAll('.rx136i>b,.rx136h').forEach(function(b){var t=b.textContent.trim();if(!/[가-힣]/.test(t))return;if(b.classList.contains('rx136h')){var a=t==='(확인 필요)'?'Unconfirmed':ADDR140[t];if(a)b.textContent=a.replace(/-do$/,'');return;}b.title=t;b.textContent=nameEn140(t);});
    root.querySelectorAll('.rx136i .small').forEach(function(s){var f=s.firstChild;if(!f||f.nodeType!==3||!/[가-힣]/.test(f.nodeValue))return;f.nodeValue=f.nodeValue.split(' · ').map(function(p,i){if(!/[가-힣]/.test(p))return p;return /[()]|리조트|센터|요트|확인/.test(p)||i>0?descEn140(p):nameEn140(p);}).join(' · ');});}
  var _a=after;after=function(){_a();run(document.getElementById('main'));setTimeout(function(){run(document.getElementById('main'));},1700);};
})();}

/* ---------- 6) 알림 켜기 안내: 첫 모임 참가 · 첫 장비 등록 직후에 한 번만 ---------- */
function pushAsk140(kind){if(!BE.user||typeof pushOK!=='function'||!pushOK()||!('Notification' in window)||Notification.permission!=='default'||LS.get('pushAsk140',0)||(LS.get('pushOn',false)))return;LS.set('pushAsk140',Date.now());
  var en=LANG==='en',t=kind==='gear'?(en?'Get a reminder when this gear is due for service?':'정비 시기가 되면 알려 드릴까요?'):(en?'Get a reminder the day before the meetup?':'모임 전날 일정과 준비물을 알려 드릴까요?');
  sheet('<button class="chip x" type="button" data-xsheet>'+(en?'Close':'닫기')+'</button><h2 style="margin:0 0 6px">'+t+'</h2><p class="small" style="margin:0 0 14px">'+(en?'Meetup reminders, waitlist confirmations and gear service dates come to this device. You can turn each type off in Notifications.':'모임 하루 전 안내, 대기 → 참가 확정, 장비 정비 시기를 이 기기로 받아요. 알림 화면에서 종류별로 끌 수 있어요.')+'</p><button class="btn btn-pri" type="button" id="pushOn" style="width:100%;justify-content:center">'+(en?'Turn on notifications':'알림 켜기')+'</button><button class="btn btn-line" type="button" data-xsheet style="width:100%;justify-content:center;margin-top:8px">'+(en?'Later':'나중에')+'</button>');}
document.addEventListener('click',function(e){if(e.target.closest('#sheetbg #pushOn'))setTimeout(function(){if(typeof closeSheet==='function'&&Notification.permission!=='default')closeSheet();},2500);});
(function(){var hook=function(){if(!BE.on||!BE.sb||BE.sb.from._pa140)return;var _from=BE.sb.from.bind(BE.sb);BE.sb.from=function(t){var q=_from(t);if(t!=='meetup_members'&&t!=='gear')return q;var o=q.insert.bind(q);
    q.insert=function(row){var b=o(row);if(!b||typeof b.then!=='function')return b;var _t=b.then.bind(b);b.then=function(ok,no){return _t(function(r){if(r&&!r.error)setTimeout(function(){pushAsk140(t==='gear'?'gear':'meet');},1200);return ok?ok(r):r;},no);};return b;};return q;};BE.sb.from._pa140=1;};
  hook();var _a=after;after=function(){hook();_a();};})();
