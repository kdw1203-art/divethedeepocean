/* ================= 149: 로그북에서 골라서 여러 개 지우기 =================
   목록 머리의 '선택'(예전 '여러 개 서명 받기')으로 고르기 모드에 들어가 줄을 체크한 뒤 아래 막대의 '지우기'.
   서명 받은 기록도 고를 수 있음(서명 요청 때만 자동으로 빠짐). 지운 로그는 '최근 지운 로그'에 30일 동안 남고 바로 '되돌리기'도 됨 */
(function(){var st=document.createElement('style');st.textContent='.lbselbar .lbdel149{color:#d93036!important;border-color:rgba(217,48,54,.45)!important}.lbselbar .lbdel149:disabled,.lbselbar [data-lbsel=go]:disabled{opacity:.45}.lbselbar{gap:8px!important}.lbselbar .btn{padding-left:12px!important;padding-right:12px!important;white-space:nowrap}.lbselbar span{min-width:0}';document.head.appendChild(st);})();
function lbDelete149(){var ids=Object.keys(state.lbSel||{});if(!ids.length)return;
  if(!confirm(LANG==='en'?'Delete '+ids.length+' selected logs? You can restore them from "Recently deleted" for 30 days.':'고른 로그 '+ids.length+'개를 지울까요?\n30일 동안 \'최근 지운 로그\'에서 되살릴 수 있어요.'))return;
  if(!BE.on||!BE.user)return needLogin('로그인 후에 쓸 수 있어요');
  var b=document.querySelector('[data-lbsel="del"]');if(b){b.disabled=true;b.textContent=LANG==='en'?'Deleting…':'지우는 중…';}
  var num=ids.filter(function(x){return /^\d+$/.test(x);}).map(Number);
  BE.sb.from('dive_logs').select('*').in('id',num).eq('owner',BE.user.id).then(function(r){var rows=r.data||[];
    return BE.sb.from('dive_logs').delete().in('id',num).eq('owner',BE.user.id).then(function(x){if(x.error){toast('지우지 못했어요');if(b){b.disabled=false;b.textContent='지우기';}return;}
      try{var tr=LS.get('logTrash',[]);rows.forEach(function(row){tr.unshift({at:Date.now(),row:row});});LS.set('logTrash',tr.filter(function(t){return Date.now()-t.at<30*864e5;}).slice(0,200));}catch(e){}
      lbSelOn128(false);state.lbSt=null;BE.pull();
      undoBar(rows.length+'개 로그를 지웠어요',function(){var back=rows.map(function(row){var c=Object.assign({},row);delete c.id;return c;});BE.sb.from('dive_logs').insert(back).then(function(y){if(y.error){toast('되돌리지 못했어요');return;}
        try{var ids2={};rows.forEach(function(r0){ids2[r0.id]=1;});LS.set('logTrash',LS.get('logTrash',[]).filter(function(t){return !(t.row&&ids2[t.row.id]);}));}catch(e){}toast('되돌렸어요');BE.pull();});});});});}
if(LANG==='en'){['선택','지우기','서명 요청','여러 개 골라서 지우거나 서명 요청'].forEach(function(k,i){EN_D[k]=['Select','Delete','Request signature','Select several to delete or request signatures'][i];});}
