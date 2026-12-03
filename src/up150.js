/* ================= 150: 내 정보에서 비밀번호 바꾸기 =================
   - 이메일로 가입한 회원: 내 정보의 '계정 관리' 옆에 '비밀번호 바꾸기' 버튼 → 지금 비밀번호 확인 후 새 비밀번호로 변경
   - 운영자가 임시 비밀번호를 준 회원(user_metadata.pw_temp)은 로그인하면 바로 바꾸라는 안내가 뜸. 바꾸면 표시가 지워짐
   - 계정 관리 화면의 비밀번호 칸도 같은 창을 쓰도록 (지금 비밀번호 확인을 거치게) */
function pwIsEmail150(){var u=BE.user;if(!u)return false;var a=u.app_metadata||{};return !a.provider||a.provider==='email'||(a.providers||[]).indexOf('email')>=0;}
function pwTemp150(){return !!(BE.user&&BE.user.user_metadata&&BE.user.user_metadata.pw_temp);}
function pwSheet150(){if(!BE.on||!BE.user)return needLogin('로그인 후에 쓸 수 있어요');pwSheet150.shown=1;
  var t=pwTemp150();
  sheet('<button class="chip x" type="button" data-xsheet>닫기</button><h2 style="margin:0 0 4px">비밀번호 바꾸기</h2>'+(t?'<p class="small" style="margin:0 0 12px;padding:8px 10px;border-radius:10px;background:#FFF4E5;color:#7a4a12">임시 비밀번호로 로그인했어요. 나만 아는 새 비밀번호로 바꿔 주세요.</p>':'<p class="small" style="margin:0 0 12px">'+esc(BE.user.email||'')+'</p>')+
    '<form class="form" id="pw150" novalidate style="grid-template-columns:1fr">'+
    '<label for="pw150c">지금 비밀번호'+(t?' (임시 비밀번호)':'')+'<span class="pwrap"><input id="pw150c" type="password" autocomplete="current-password"><button class="pwbtn" type="button" data-pw150t>보기</button></span></label>'+
    '<label for="pw150a">새 비밀번호<span class="pwrap"><input id="pw150a" type="password" autocomplete="new-password"><button class="pwbtn" type="button" data-pw150t>보기</button></span><span class="pwrules" id="pw150r"><span>✓ 8자 이상</span><span>✓ 영문</span><span>✓ 숫자</span></span></label>'+
    '<label for="pw150b">새 비밀번호 한 번 더<input id="pw150b" type="password" autocomplete="new-password"></label>'+
    '<button class="btn btn-pri" type="submit">바꾸기</button><p class="small" id="pw150m" role="status" style="margin:0;color:#c0392b"></p>'+
    '<p class="small" style="margin:0">지금 비밀번호가 기억나지 않으면 로그아웃한 뒤 로그인 화면의 <b>비밀번호 찾기</b>를 이용해 주세요.</p></form>');
  var box=document.querySelector('#sheetbg .sheet')||document;
  var f=box.querySelector('#pw150'),A=box.querySelector('#pw150a'),R=box.querySelector('#pw150r'),M=box.querySelector('#pw150m');
  [].forEach.call(box.querySelectorAll('[data-pw150t]'),function(b){b.onclick=function(){var i=b.parentNode.querySelector('input'),s=i.type==='password';i.type=s?'text':'password';b.textContent=s?'숨기기':'보기';};});
  A.oninput=function(){var r=PWRULE(A.value),s=R.children;s[0].classList.toggle('on',r.len);s[1].classList.toggle('on',r.let);s[2].classList.toggle('on',r.num);};
  setTimeout(function(){var c=box.querySelector('#pw150c');if(c)c.focus();},150);
  f.onsubmit=function(e){e.preventDefault();var c=box.querySelector('#pw150c').value,a=A.value,b=box.querySelector('#pw150b').value,r=PWRULE(a),btn=f.querySelector('button[type=submit]');M.textContent='';
    if(!c){M.textContent='지금 비밀번호를 넣어 주세요.';return;}
    if(!(r.len&&r.let&&r.num)){M.textContent='새 비밀번호는 8자 이상, 영문과 숫자를 함께 넣어 주세요.';return;}
    if(a!==b){M.textContent='새 비밀번호 두 칸이 서로 달라요.';return;}
    if(a===c){M.textContent='지금 비밀번호와 다른 비밀번호로 정해 주세요.';return;}
    btn.disabled=true;btn.textContent='확인하는 중…';
    var done=function(msg){btn.disabled=false;btn.textContent='바꾸기';if(msg)M.textContent=msg;};
    /* 지금 비밀번호가 맞는지 먼저 확인 */
    BE.sb.auth.signInWithPassword({email:BE.user.email,password:c}).then(function(x){if(x.error)return done(/invalid|credentials/i.test(x.error.message)?'지금 비밀번호가 맞지 않아요.':/rate|many/i.test(x.error.message)?'시도가 많아 잠시 뒤 다시 해 주세요.':'확인하지 못했어요: '+x.error.message);
      BE.sb.auth.updateUser({password:a,data:{pw_temp:null}}).then(function(y){if(y.error)return done(/different|same/i.test(y.error.message)?'지금 비밀번호와 다른 비밀번호로 정해 주세요.':/weak|pwned|leak/i.test(y.error.message)?'너무 쉽거나 유출된 적 있는 비밀번호예요. 다른 비밀번호로 정해 주세요.':/reauth/i.test(y.error.message)?'보안을 위해 다시 로그인한 뒤 바꿔 주세요.':'바꾸지 못했어요: '+y.error.message);
        if(y.data&&y.data.user)BE.user=y.data.user;var nb=document.getElementById('pwNag150');if(nb)nb.remove();closeSheet();toast('비밀번호를 바꿨어요');});});};}
document.addEventListener('click',function(e){if(e.target.closest('[data-pw150]')){e.preventDefault();pwSheet150();}});
(function(){var st=document.createElement('style');st.textContent='#pwNag150{display:flex;align-items:center;gap:10px;margin:0 0 14px;padding:12px 14px;border-radius:14px;background:#FFF4E5;color:#7a4a12;border:1px solid #F5D5A8}#pwNag150 span{flex:1;font-size:14px;line-height:1.5}#pwNag150 .btn{flex:none;min-height:38px;padding:0 14px}.pw150b{white-space:nowrap}';document.head.appendChild(st);})();
function pwPaint150(){if(!BE.on||!BE.user||!pwIsEmail150())return;var r=cur(),v=document.querySelector('#main .view');if(!v)return;
  if(r==='profile'){
    /* 계정 관리 옆 버튼 */
    if(!v.querySelector('[data-pw150]')){var ac=[].filter.call(v.querySelectorAll('a[href="#account"]'),function(a){return a.offsetParent!==null;})[0];if(ac){var b=document.createElement('button');b.type='button';b.className=(ac.className||'chip')+' pw150b';b.dataset.pw150='1';b.textContent='비밀번호 바꾸기';ac.after(b);}}
  }
  if(r==='account'){var fm=document.getElementById('acPw');if(fm&&!fm.dataset.p150){fm.dataset.p150=1;fm.innerHTML='<h2 style="grid-column:1/-1;margin:0">비밀번호 바꾸기</h2><p class="small" style="grid-column:1/-1;margin:0">지금 비밀번호를 확인한 뒤 새 비밀번호로 바꿔요.</p><div style="grid-column:1/-1"><button class="btn btn-line" type="button" data-pw150="1">비밀번호 바꾸기</button></div>';fm.onsubmit=function(e){e.preventDefault();};}}
  /* 임시 비밀번호 안내 */
  if(pwTemp150()&&(r==='profile'||r==='home'||r==='log')&&!document.getElementById('pwNag150')){var vh=v.querySelector(':scope > .vh');var n=document.createElement('div');n.id='pwNag150';n.setAttribute('role','alert');n.innerHTML='<span><b>임시 비밀번호로 로그인했어요.</b><br>나만 아는 새 비밀번호로 바꿔 주세요.</span><button class="btn btn-pri" type="button" data-pw150="1">지금 바꾸기</button>';if(vh)vh.after(n);else v.prepend(n);n.style.order='0';}
}
(function(){var _a=after;after=function(){_a();setTimeout(pwPaint150,60);setTimeout(pwPaint150,900);};
  if(BE.on&&BE.sb)BE.sb.auth.onAuthStateChange(function(ev,s){if((ev==='SIGNED_IN'||ev==='INITIAL_SESSION')&&s&&s.user&&s.user.user_metadata&&s.user.user_metadata.pw_temp&&!pwSheet150.shown){pwSheet150.shown=1;setTimeout(function(){if(BE.user&&pwTemp150()&&!document.querySelector('.sheet #pw150'))pwSheet150();},1200);}});})();
if(LANG==='en'){var D150={'비밀번호 바꾸기':'Change password','지금 비밀번호':'Current password','새 비밀번호':'New password','새 비밀번호 한 번 더':'Confirm new password','바꾸기':'Change','지금 바꾸기':'Change now','임시 비밀번호로 로그인했어요.':'You signed in with a temporary password.','나만 아는 새 비밀번호로 바꿔 주세요.':'Please set a new password only you know.'};for(var k in D150)EN_D[k]=D150[k];}
/* sheet()가 여러 번 감싸이면서 연 창을 돌려주지 않게 됨 → '로그 고치기' 등 box=sheet(...)를 쓰는 곳이 멈춤. 연 창을 다시 돌려주게 함 */
(function(){var _s=sheet;sheet=function(){var r=_s.apply(this,arguments);return r||document.querySelector('#sheetbg .sheet');};Object.keys(_s).forEach(function(k){sheet[k]=_s[k];});})();

/* ================= 150-2: 자동 로그인 1년 =================
   로그인 화면의 '로그인 상태 유지'를 기본으로 켜 두고(1년), 로그인한 날로부터 1년이 지나면 한 번 로그아웃해 다시 로그인하게 함.
   예전에 체크하지 않고 로그인해 '앱을 다시 열면 로그아웃'으로 묶인 기기도 1년 유지로 바꿈 */
(function(){var Y=365*864e5;
  try{var kf=FORMS.login.steps[0].f.filter(function(x){return x.k==='keep';})[0];if(kf)kf.l='로그인 상태 유지 (1년)';}catch(e){}
  var _l=V.login;V.login=function(){try{var st=fstate('login');if(st.v.keep==null)st.v.keep=true;}catch(e){}return _l.apply(this,arguments);};
  try{if(!localStorage.getItem('dtdo.keep150')){localStorage.removeItem('dtdo.sessOnly');localStorage.setItem('dtdo.keep150','1');}}catch(e){}
  if(BE.on&&BE.sb){BE.sb.auth.onAuthStateChange(function(ev,s){try{
    if(!s||!s.user){if(ev==='SIGNED_OUT')localStorage.removeItem('dtdo.loginAt');return;}
    var at=+localStorage.getItem('dtdo.loginAt')||0;
    if(ev==='SIGNED_IN'&&!at){localStorage.setItem('dtdo.loginAt',String(Date.now()));return;}
    if(!at){localStorage.setItem('dtdo.loginAt',String(Date.now()));return;}
    if(Date.now()-at>Y){localStorage.removeItem('dtdo.loginAt');BE.sb.auth.signOut().then(function(){toast('로그인한 지 1년이 지나 다시 로그인해 주세요');});}
  }catch(e){}});}
})();
