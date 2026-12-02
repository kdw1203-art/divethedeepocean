/* ================= 148: 로그 옮길 때 겹치는 다이브 걸러 내기 =================
   파일(UDDF·FIT·Subsurface·CSV·건강 앱)이나 종이 로그북에서 옮길 때, 로그북에 이미 있는 다이브와
   같은 파일 안에서 두 번 들어간 다이브를 찾아 빼고 새 다이브만 저장함.
   같은 다이브로 보는 기준
   - 두 기록 모두 입수 시각이 있으면: 입수 시각 차이 15분 이내 (같은 날 여러 번 들어간 다이브는 시각으로 구분)
   - 시각이 한쪽이라도 없으면: 같은 날짜 + 최대 수심 차이 1m(또는 5%) 이내 + 잠수 시간 차이 3분 이내
     (수심·시간이 둘 다 없으면 같은 날짜 + 같은 포인트 이름일 때만)
   저장 직전에 서버의 최신 로그북과 한 번 더 맞춰 봄. 겹친다고 표시된 줄을 직접 체크하면 그 줄은 저장함 */
function dupT148(s){if(!s)return null;var m=String(s).match(/^(\d{4})-(\d\d)-(\d\d)[T ](\d\d):(\d\d)/);return m?Date.UTC(+m[1],+m[2]-1,+m[3],+m[4],+m[5])/6e4:null;}
function dupNorm148(x){return {date:String(x.date||x.dive_date||'').slice(0,10),t:dupT148(x.start||x.start_at),d:x.depth!=null&&x.depth!==''?+x.depth:(x.max_depth!=null?+x.max_depth:null),m:x.time!=null&&x.time!==''?+x.time:(x.minutes!=null?+x.minutes:null),s:String(x.site||'').replace(/\s+/g,'').toLowerCase()};}
function dupDay148(a,b){return Math.abs((Date.parse(a)-Date.parse(b))/864e5);}
function dupSame148(a,b){if(a.t!=null&&b.t!=null)return Math.abs(a.t-b.t)<=15;
  if(!a.date||a.date!==b.date)return false;
  var hasD=a.d!=null&&b.d!=null&&!isNaN(a.d)&&!isNaN(b.d),hasM=a.m!=null&&b.m!=null&&!isNaN(a.m)&&!isNaN(b.m);
  if(hasD&&Math.abs(a.d-b.d)>Math.max(1,Math.max(a.d,b.d)*.05))return false;
  if(hasM&&Math.abs(a.m-b.m)>3)return false;
  if(hasD||hasM)return true;
  return !!a.s&&a.s===b.s;}
function dupRich148(o){return (o.profile?100:0)+(o.start?10:0)+(o.temp!=null?2:0)+(o.lat!=null?2:0)+(o.depth!=null?1:0)+(o.time!=null?1:0);}
/* 로그북에 있는 다이브 목록 (가져올 날짜 범위만, 앞뒤 하루 여유) */
function dupHave148(list){var ds=list.map(function(o){return String(o.date||o.dive_date||'').slice(0,10);}).filter(function(d){return /^\d{4}-\d\d-\d\d$/.test(d);}).sort();
  var local=(state.userLogs||[]).map(function(l){return {date:l.date,start:l.start||l.start_at,depth:l.depth,time:l.time,site:l.site,id:l.id};});
  if(!ds.length||!BE.on||!BE.user||!BE.sb)return Promise.resolve(local);
  var lo=new Date(Date.parse(ds[0])-864e5).toISOString().slice(0,10),hi=new Date(Date.parse(ds[ds.length-1])+864e5).toISOString().slice(0,10);
  return BE.sb.from('dive_logs').select('id,dive_date,start_at,max_depth,minutes,site').eq('owner',BE.user.id).gte('dive_date',lo).lte('dive_date',hi).limit(5000).then(function(r){return r.error?local:(r.data||[]);},function(){return local;});}
/* 표시: o.dup = 'have'(로그북에 이미 있음) | 'self'(이번 파일 안에서 겹침), o.dupOf = 겹친 기록 설명 */
function dupMark148(list){return dupHave148(list).then(function(H){var HN=H.map(function(h){return {n:dupNorm148(h),h:h};});
  list.forEach(function(o){o.dup=null;o.dupOf=null;var n=dupNorm148(o);for(var i=0;i<HN.length;i++){if(dupSame148(n,HN[i].n)){o.dup='have';var h=HN[i].h;o.dupOf=[String(h.dive_date||h.date||'').slice(5,10),h.start_at?String(h.start_at).slice(11,16):'',(h.max_depth!=null?h.max_depth:h.depth)!=null?(h.max_depth!=null?h.max_depth:h.depth)+'m':'',(h.minutes!=null?h.minutes:h.time)!=null?(h.minutes!=null?h.minutes:h.time)+'분':''].filter(Boolean).join(' · ');break;}}});
  /* 이번에 가져온 것끼리: 정보가 더 많은 쪽(곡선·시각이 있는 쪽)을 남김 */
  var keep=[];list.slice().sort(function(a,b){return dupRich148(b)-dupRich148(a);}).forEach(function(o){if(o.dup)return;var n=dupNorm148(o);for(var i=0;i<keep.length;i++){if(dupSame148(n,keep[i])){o.dup='self';o.dupOf='같은 다이브가 이번 파일에 두 번 있어요';return;}}keep.push(n);});
  return list;});}
function dupWhy148(o){return o.dup==='have'?'이미 로그북에 있음'+(o.dupOf?' ('+o.dupOf+')':''):o.dup==='self'?'이번 파일 안에서 겹침':'';}
if(LANG==='en'){['이미 로그북에 있음','이번 파일 안에서 겹침','같은 다이브가 이번 파일에 두 번 있어요','이미 있음','파일 안 중복'].forEach(function(k,i){EN_D[k]=['Already in your logbook','Duplicate in this file','The same dive appears twice in this file','Already logged','Duplicate'][i];});}
