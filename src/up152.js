/* ================= 152: 메일 발송 실패 기록·알림, 운영자 중복 로그 정리 ================= */
/* 1) 비밀번호 찾기·가입 확인·이메일 변경 메일이 서버에서 실패하면 기록 (운영자 화면 '처리할 일'과 알림으로 이어짐) */
(function(){if(!BE.on||!BE.sb||!BE.sb.auth)return;var A=BE.sb.auth;
  ['resetPasswordForEmail','signUp','updateUser','resend','signInWithOtp'].forEach(function(k){var f=A[k];if(typeof f!=='function'||f._m152)return;
    var w=function(){var p=f.apply(A,arguments);try{p.then(function(r){var e=r&&r.error;if(e&&/smtp|sending|confirmation email|recovery email|535|not accepted/i.test(e.message||''))mailFail152(k,e.message);},function(){});}catch(x){}return p;};w._m152=1;A[k]=w;});})();
function mailFail152(kind,msg){var K={resetPasswordForEmail:'비밀번호 찾기',signUp:'가입 확인',updateUser:'이메일 변경',resend:'메일 다시 보내기',signInWithOtp:'로그인 링크'};
  try{if(typeof ceLog==='function'){if(typeof CE==='object'&&CE.seen)delete CE.seen['메일 발송 실패 · '+(K[kind]||kind)+' · '+msg];ceLog('메일 발송 실패 · '+(K[kind]||kind)+' · '+msg,'mail');}}catch(e){}}

/* 2) 운영자: 메일 발송 실패 칸(처리할 일) · 중복 의심 로그 칸(통계) */
function adm152(){if(cur()!=='admin'||!BE.on||!BE.user||!(state.me&&state.me.admin))return;var v=document.querySelector('#main .view');if(!v||v._a152)return;v._a152=1;
  var foot=v.querySelector(':scope > .foot');function put(el){if(foot)foot.before(el);else v.appendChild(el);if(typeof aShow==='function')aShow();if(typeof aWorkPaint147==='function')aWorkPaint147();}
  var since=new Date(Date.now()-7*864e5).toISOString();
  BE.sb.from('client_errors').select('id,at,msg').eq('src','mail').gte('at',since).order('at',{ascending:false}).limit(50).then(function(r){var L=r.data||[];if(!L.length||!v.isConnected)return;
    var p=document.createElement('div');p.className='panel';p.id='mail152';p.dataset.atab='help';
    p.innerHTML='<h2>메일 발송 실패 확인 대기 '+L.length+'건</h2><p class="small" style="margin:0 0 8px">회원이 비밀번호 찾기 등을 눌렀는데 메일이 나가지 않았어요. 대부분 메일 계정 비밀번호가 바뀌어 생깁니다. <b>Supabase → Authentication → Emails → SMTP Settings</b>에서 발신 메일 계정 비밀번호(네이버라면 애플리케이션 비밀번호)를 다시 넣어 주세요.</p>'+
      '<ul class="small" style="margin:0 0 10px;padding-left:18px">'+L.slice(0,8).map(function(x){return '<li>'+esc(String(x.at).slice(5,16).replace('T',' '))+' · '+esc(String(x.msg).replace(/^메일 발송 실패 · /,'').slice(0,90))+'</li>';}).join('')+'</ul>'+
      '<button class="btn btn-line" type="button" data-mail152>설정을 고쳤어요 (기록 지우기)</button>';
    put(p);});
  BE.sb.rpc('admin_dup_logs').then(function(r){var G=r.data;if(r.error||!G||!G.length||!v.isConnected)return;state.dup152=G;
    var p=document.createElement('div');p.className='panel';p.id='dup152';p.dataset.atab='data';
    p.innerHTML='<h2>중복 의심 로그 <span class="small">'+G.length+'묶음</span></h2><p class="small" style="margin:0 0 10px">같은 회원의 날짜·최대 수심·시간·입수 시각이 똑같은 로그예요. 같은 날 같은 조건으로 두 번 들어갔을 수도 있으니 확인 후 지워 주세요. 지운 로그는 서버에 백업되어 바로 되살릴 수 있고, 서명 받은 로그와 마지막 한 개는 지워지지 않아요.</p>'+
      G.map(function(g,gi){return '<div style="border:1px solid var(--line);border-radius:12px;padding:10px 12px;margin:0 0 8px"><b>'+esc(g.nick||'회원')+'</b> <span class="small">· '+esc(g.dive_date)+' · '+(g.depth!=null?g.depth+'m':'수심 없음')+' · '+(g.minutes!=null?g.minutes+'분':'시간 없음')+(g.start_at?' · '+esc(String(g.start_at).slice(11,16)):'')+'</span>'+
        (g.items||[]).map(function(it,ii){return '<div class="small" style="display:flex;align-items:center;gap:8px;margin-top:6px"><span style="flex:1">'+(ii===0?'처음 올린 것':'나중에 올린 것')+' · '+esc(String(it.created_at).slice(0,16).replace('T',' '))+(it.source?' · '+esc(it.source):'')+(it.site?' · '+esc(it.site):'')+(it.profile?' · 수심 곡선':'')+(it.signed?' · 서명됨':'')+'</span>'+(it.signed?'':'<button class="chip" type="button" data-dup152="'+it.id+'">지우기</button>')+'</div>';}).join('')+'</div>';}).join('');
    put(p);});}
document.addEventListener('click',function(e){
  var m=e.target.closest('[data-mail152]');if(m){if(!confirm('메일 설정을 고치셨나요? 실패 기록을 지울게요.'))return;m.disabled=true;BE.sb.from('client_errors').delete().eq('src','mail').then(function(r){if(r.error){m.disabled=false;return toast('지우지 못했어요');}var p=document.getElementById('mail152');if(p)p.remove();toast('기록을 지웠어요. 회원께 비밀번호 찾기를 다시 해 달라고 전해 주세요.');if(typeof aShow==='function')aShow();if(typeof aWorkPaint147==='function')aWorkPaint147();});return;}
  var d=e.target.closest('[data-dup152]');if(!d)return;var id=+d.dataset.dup152;if(!confirm('이 로그를 지울까요? 서버에 백업되어 바로 되살릴 수 있어요.'))return;d.disabled=true;
  BE.sb.rpc('admin_dup_delete',{p_id:id}).then(function(r){var s=r.data;if(r.error||s!=='ok'){d.disabled=false;return toast(s==='signed'?'서명 받은 로그라 지우지 않았어요':s==='not_dup'?'똑같은 로그가 더 없어 지우지 않았어요':s==='gone'?'이미 지워진 로그예요':'지우지 못했어요');}
    var row=d.closest('div');if(row)row.style.opacity='.4';d.remove();
    undoBar('중복 로그를 지웠어요',function(){BE.sb.rpc('admin_dup_restore',{p_log:id}).then(function(x){toast(x.data==='ok'?'되살렸어요':'되살리지 못했어요');if(x.data==='ok'&&row)row.style.opacity='';});});});});
(function(){var _a=after;after=function(){_a();if(cur()==='admin'){setTimeout(adm152,700);setTimeout(adm152,2500);}};})();

/* 3) 내 로그를 끝까지 가져오기: 서버가 한 번에 1,000개까지만 주므로 1,000개씩 나눠 받음 (기록 분석·연간 결산·내보내기 등)
   make()는 매번 새 질의를 만들어 돌려주는 함수. 결과는 supabase와 같은 {data, error} */
function allRows152(make){var out=[],step=1000;function page(i){var q=make().order('id',{ascending:true}).range(i,i+step-1);return q.then(function(r){if(r.error)return out.length?{data:out,error:null}:r;var d=r.data||[];out=out.concat(d);return (d.length===step&&i<50000)?page(i+step):{data:out,error:null};});}
  try{return page(0);}catch(e){return Promise.resolve({data:[],error:e});}}

