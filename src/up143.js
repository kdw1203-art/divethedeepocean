/* ================= 143: 포인트 전체 목록 연결 · 도장/서명 이미지 크기 줄여 저장 · 애드센스 자리(승인 전까지 꺼짐) · 백업 내려받기 ================= */

/* ---------- 1) 화면 하단에 '포인트 전체 목록'(앱 밖에서도 읽히는 정적 페이지) 링크 ---------- */
if(typeof foot==='function'){var _foot143=foot;foot=function(){var h=_foot143.apply(this,arguments),en=LANG==='en';if(h.indexOf('data-spotidx')>=0)return h;
  return h.replace('<a href="#terms">','<a href="'+(en?'/en/spot':'/spot')+'" data-spotidx>'+(en?'All spots':'포인트 전체 목록')+'</a> · <a href="#terms">');};}

/* ---------- 2) 도장·서명 이미지는 가로 320px 안으로 줄여서 보내요 (DB가 무거워지지 않게) ---------- */
function shrink143(url,maxw){return new Promise(function(res){if(typeof url!=='string'||url.indexOf('data:image/')!==0||url.length<60000)return res(url);var im=new Image();
  im.onload=function(){try{if(im.width<=maxw)return res(url);var h=Math.round(im.height*maxw/im.width),c=document.createElement('canvas');c.width=maxw;c.height=h;var g=c.getContext('2d');g.imageSmoothingQuality='high';g.drawImage(im,0,0,maxw,h);var o=c.toDataURL('image/png');res(o.length<url.length?o:url);}catch(e){res(url);}};im.onerror=function(){res(url);};im.src=url;});}
(function(){var KEYS={stamp_save:'p_image',instr_sign_save:'p_img'};var hook=function(){if(!BE.on||!BE.sb||BE.sb.rpc._s143)return;var _rpc=BE.sb.rpc.bind(BE.sb);
  BE.sb.rpc=function(name,args,opt){var k=KEYS[name];if(!k||!args||typeof args[k]!=='string'||args[k].length<60000)return _rpc(name,args,opt);
    var p=shrink143(args[k],320).then(function(v){var a=Object.assign({},args);a[k]=v;return _rpc(name,a,opt);});return {then:function(ok,no){return p.then(ok,no);},catch:function(no){return p.catch(no);}};};BE.sb.rpc._s143=1;};
  hook();var _a=after;after=function(){hook();_a();};})();

/* ---------- 3) 애드센스 광고 자리: 승인 후 광고 단위 번호(slot)를 넣고 on을 true로 바꾸면 켜져요 ----------
   처리방침·약관·가입·로그인·결제·운영자·문의·입력 화면에는 넣지 않아요. 자리를 미리 잡아 화면이 밀리지 않게 해요. */
var ADS143={on:false,client:'ca-pub-6291134577962996',slots:{home:'',spot:'',list:''},
  block:/^(privacy|terms|refund|signup|login|admin|admpay|pay|help|security|verify|account|biz|sell|gearreg|ads|notice|sign|signs|stamp)$/};
function ad143(kind){var s=ADS143.slots[kind];if(!ADS143.on||!s||ADS143.block.test(cur()))return '';
  return '<div class="ad143" aria-label="'+(LANG==='en'?'Advertisement':'광고')+'"><span class="small">'+(LANG==='en'?'Ad':'광고')+'</span><ins class="adsbygoogle" style="display:block;min-height:100px" data-ad-client="'+ADS143.client+'" data-ad-slot="'+s+'" data-ad-format="auto" data-full-width-responsive="true"></ins></div>';}
(function(){var st=document.createElement('style');st.textContent='.ad143{margin:4px 0;min-height:120px;display:flex;flex-direction:column;gap:4px}.ad143 .small{color:var(--sub)}';document.head.appendChild(st);
  function put(h,html,where){if(!html)return h;if(where==='foot'){var k=h.lastIndexOf('<div class="foot">');return k<0?h+html:h.slice(0,k)+html+h.slice(k);}
    var n=0,i=-1,re=/<div class="panel/g,m;while((m=re.exec(h))){n++;if(n===3){i=m.index;break;}}return i<0?h+html:h.slice(0,i)+html+h.slice(i);}
  if(V.home){var _h=V.home;V.home=function(){return put(_h.apply(this,arguments),ad143('home'),'third');};}
  if(V.spot){var _s=V.spot;V.spot=function(){return put(_s.apply(this,arguments),ad143('spot'),'foot');};}
  ['pools','resorts','community'].forEach(function(k){if(!V[k])return;var _v=V[k];V[k]=function(){return put(_v.apply(this,arguments),ad143('list'),'foot');};});
  var _a=after;after=function(){_a();if(!ADS143.on)return;document.querySelectorAll('#main ins.adsbygoogle:not([data-adsbygoogle-status])').forEach(function(){try{(window.adsbygoogle=window.adsbygoogle||[]).push({});}catch(e){}});};})();

/* ---------- 4) 운영자 화면: 주간 백업 기록과 최신 백업 내려받기 (5분 동안만 열리는 링크) ---------- */
state.admBk=null;
if(V.admin){var _vAdm143=V.admin;V.admin=function(){var h=_vAdm143.apply(this,arguments);if(!BE.on||!state.me||!state.me.admin||state.aal!=='aal2')return h;
  if(!state.admBk&&!V.admin.k143){V.admin.k143=1;BE.sb.from('backup_runs').select('file,bytes,tables,rows,verified,note,created_at').order('id',{ascending:false}).limit(5).then(function(r){V.admin.k143=0;state.admBk=r.error?[]:(r.data||[]);if(cur()==='admin')rerender();});}
  var B=state.admBk,mb=function(b){return b?(b/1048576).toFixed(1)+'MB':'';};
  var p='<div class="panel"><h2>주간 백업 <span class="small">매주 일요일 04:13 · 4주 보관</span></h2>'+(B?(B.length?'<div class="list">'+B.map(function(x){return '<div class="item"><span class="tx"><span>'+tags([[x.verified?'복원 확인':'확인 실패',x.verified?'ok':'fr']])+' '+String(x.created_at).slice(0,16).replace('T',' ')+'</span><b style="font-weight:500">'+esc(x.file)+' · '+mb(x.bytes)+' · 테이블 '+x.tables+' · '+x.rows+'행'+(x.verified?'':' · '+esc(x.note||''))+'</b></span></div>';}).join('')+'</div>':'<p class="empty" style="margin:0">아직 백업 기록이 없어요.</p>'):'<p class="empty" style="margin:0">불러오는 중이에요.</p>')+
    '<div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:10px"><button class="btn btn-line" type="button" data-bk143>최신 백업 내려받기</button></div><p class="small" style="margin:8px 0 0">가끔 내려받아 다른 곳에 보관해 두면, Supabase 프로젝트에 문제가 생겨도 되살릴 수 있어요. 되살리는 방법은 tools/restore_backup.py에 적어 뒀어요. 로그인 계정과 사진 파일은 이 백업에 없어요.</p></div>';
  var k=h.lastIndexOf('<div class="foot">');return k<0?h+p:h.slice(0,k)+p+h.slice(k);};}
document.addEventListener('click',function(e){var t=e.target.closest('[data-bk143]');if(!t)return;t.disabled=true;
  BE.sb.functions.invoke('backup-download',{body:{}}).then(function(r){t.disabled=false;var d=r&&r.data;if(r.error||!d||!d.url)return toast(d&&d.error==='none'?'아직 백업이 없어요':'링크를 만들지 못했어요. 2단계 인증으로 다시 로그인해 주세요');location.href=d.url;toast('내려받기를 시작했어요 · '+d.name);});});

/* ---------- 5) 홈 맨 아래 '홈 화면 편집' 옆에 '홈 화면에 추가' 버튼 (항상 보임. 이미 홈 화면 앱으로 열었으면 눌렀을 때 그렇다고 알려 줌) ---------- */
(function(){var st=document.createElement('style');st.textContent='.hed138{display:flex;justify-content:center;gap:8px;flex-wrap:wrap}';document.head.appendChild(st);
  function put(){if(cur()!=='home')return;var w=document.querySelector('#main .view > .hed138');if(!w||w.querySelector('[data-a2hs143]'))return;
    var b=document.createElement('button');b.type='button';b.className='chip';b.setAttribute('data-a2hs143','');b.textContent=LANG==='en'?'Add to home screen':'홈 화면에 추가';w.appendChild(b);}
  document.addEventListener('click',function(e){if(!e.target.closest('[data-a2hs143]'))return;e.preventDefault();
    if(typeof a2hsOn127==='function'&&!a2hsOn127())return toast(LANG==='en'?'Already added — you are using the home screen app.':'이미 홈 화면에 추가되어 있습니다. 지금 홈 화면 앱으로 보고 계십니다.');
    if(typeof a2hsSheet127==='function')a2hsSheet127();});
  var _a=after;after=function(){_a();put();setTimeout(put,800);};})();
