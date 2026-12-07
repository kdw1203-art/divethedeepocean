/* ---------- 154) 사진 도감 확장: 가벼운 색인(/assets/dex/index.json) + 종별 상세(/assets/dex/<id>.json)
   사진은 iNaturalist 연구등급 관찰 사진(CC BY · CC BY-SA · CC0)만, 정보는 WoRMS(분류·서식 환경) · OBIS(수심·수온 기록) · IUCN(보전 등급) · 위키데이터(한국어 이름) ---------- */
var DXGK154={fish:'물고기',shark:'상어·가오리',turtle:'바다거북',whale:'고래·돌고래',ceph:'문어·오징어',nudi:'갯민숭달팽이',crust:'새우·게',echi:'불가사리·성게',coral:'산호·말미잘',jelly:'해파리',other:'그 밖의 생물'};
var DXIU154={LC:['관심대상','Least Concern'],NT:['준위협','Near Threatened'],VU:['취약','Vulnerable'],EN:['위기','Endangered'],CR:['위급','Critically Endangered'],EW:['야생절멸','Extinct in the Wild'],DD:['정보부족','Data Deficient']};
var DXD154={};
(function(){if(typeof DEXG==='undefined')return;DEXG.forEach(function(g){if(g[0]==='whale')g[1]='해양 포유류';});if(!DEXG.some(function(g){return g[0]==='other';}))DEXG.push(['other','그 밖의 생물']);})();
function dxObj154(a){var th='https://inaturalist-open-data.s3.amazonaws.com/photos/'+a[6];
  return {id:a[0],sci:a[1],ko:a[2],en:a[3],g:a[4],gk:DXGK154[a[4]]||'',r:a[5]?a[5].split(','):[],ph:[[th.replace('/small.','/medium.'),th,'','',null]],m:a[7]?a[7].split('').map(Number):null,kr:a[8]==='k',alt:a[9]?a[9].split('|'):[],fam:a[10]||'',iu:a[11]||'',_lite:1};}
dexLoad=function(){if(DEX||dexLoad.b)return;dexLoad.b=1;
  fetch('/assets/dex/index.json').then(function(r){return r.ok?r.json():null;}).then(function(d){if(d&&d.length){DEX=d.map(dxObj154);dexPaint();return;}throw 0;})
  .catch(function(){fetch('/assets/media/dex.json').then(function(r){return r.ok?r.json():[];}).then(function(d){DEX=d||[];dexPaint();}).catch(function(){DEX=[];});});};
/* 검색: 다른 이름 · 과 이름도, 국내 필터는 한국 관찰 기록 기준 */
(function(){var _dl=dexList;dexList=function(){var r=state.dexR||'',q=(state.dexQ||'').trim().toLowerCase();if(r!=='kr'&&!q)return _dl();
  var keepR=state.dexR,keepQ=state.dexQ;state.dexR=r==='kr'?'':r;state.dexQ='';var L=_dl();state.dexR=keepR;state.dexQ=keepQ;
  return L.filter(function(x){if(r==='kr'&&!(x.kr||(x.r||[]).some(function(k){return k==='jeju'||k==='korea_e';})))return false;
    if(q){var h=[x.ko,x.en,x.sci,x.gk,(x.alt||[]).join(' '),x.fam].join(' ').toLowerCase();if(!q.split(/\s+/).every(function(w){return h.indexOf(w)>=0;}))return false;}return true;});};})();
/* 상세: 처음 열 때 종별 파일을 읽어 합친 뒤 그리기 */
function dxFacts154(x){var d=DXD154[x.id];if(!d)return '';var en=LANG==='en',T=function(k,e){return en?e:k;},rows=[];
  var tx=d.tax||{},nm=function(a){return a?(en||!a[1]?a[0]:a[1]+' <span class="small">'+esc(a[0])+'</span>'):'';};
  if(tx.fam||tx.ord)rows.push([T('분류','Classification'),[tx.cls,tx.ord,tx.fam].filter(Boolean).map(function(a){return en||!a[1]?esc(a[0]):esc(a[1])+' <span class="small">'+esc(a[0])+'</span>';}).join(' › ')]);
  if(d.worms&&d.worms.env){var e=d.worms.env,L=[];if(e[0])L.push(T('바다','marine'));if(e[1])L.push(T('기수역(강어귀)','brackish'));if(e[2])L.push(T('민물','freshwater'));if(L.length)rows.push([T('사는 곳','Habitat'),esc(L.join(' · '))]);}
  if(d.depth){var dp=d.depth;rows.push([T('주로 기록된 수심','Typical depth'),(dp[0]===0&&dp[1]<=10?T('수면~10m','surface to 10 m'):dp[0]+'~'+dp[1]+'m')+' <span class="small">'+T('OBIS 기록 '+dp[2].toLocaleString()+'건 중 80%','80% of '+dp[2].toLocaleString()+' OBIS records')+'</span>']);}
  if(d.sst){rows.push([T('주로 기록된 수온','Typical water temp.'),d.sst[0]+'~'+d.sst[1]+'°C <span class="small">'+T('수면 기준','sea surface')+'</span>']);}
  if(d.iu&&DXIU154[d.iu]){var iu=DXIU154[d.iu];rows.push([T('보전 등급','Conservation'),'<span class="dxiu dxiu-'+d.iu+'">'+esc(en?iu[1]:iu[0])+' ('+d.iu+')</span> <span class="small">IUCN '+T('적색목록','Red List')+'</span>']);}
  if(d.kr)rows.push([T('한국 바다','Korean waters'),T('관찰 기록 있음','recorded')]);
  if(!en&&(d.alt||[]).length)rows.push(['다른 이름',esc(d.alt.join(', '))]);
  if(d.worms){rows.push([T('학명','Scientific name'),'<i>'+esc(d.sci)+'</i> '+esc(d.worms.auth||'')+(d.worms.valid?'<br><span class="small">'+T('WoRMS 기준 유효 학명: ','Accepted name in WoRMS: ')+'<i>'+esc(d.worms.valid)+'</i></span>':'')]);}
  var sp=(d.spots||[]).map(function(p){var s=typeof spot==='function'?spot(p[0]):null;return s?'<a class="chip" href="#spot-'+esc(s.id)+'" onclick="closeSheet()">'+esc(en?((typeof EN!=='undefined'&&EN[s.id])||s.name):s.name)+'</a>':'';}).filter(Boolean);
  var src=['<a href="https://www.inaturalist.org/taxa/'+d.id+'" target="_blank" rel="noopener">iNaturalist</a>'];
  if(d.worms)src.push('<a href="https://www.marinespecies.org/aphia.php?p=taxdetails&id='+d.worms.id+'" target="_blank" rel="noopener">WoRMS</a>');
  if(d.depth||d.sst)src.push('<a href="https://obis.org/taxon/'+encodeURIComponent(d.sci)+'" target="_blank" rel="noopener">OBIS</a>');
  var wk=en?(d.we||d.wk):(d.wk||d.we);if(wk)src.push('<a href="'+esc(wk)+'" target="_blank" rel="noopener">'+T('위키백과','Wikipedia')+'</a>');
  return '<div class="dxf154"><div class="dxh">'+T('기본 정보','Key facts')+'</div><dl>'+rows.map(function(r){return '<dt>'+r[0]+'</dt><dd>'+r[1]+'</dd>';}).join('')+'</dl>'+
    (sp.length?'<div class="dxh">'+T('많이 기록된 다이빙 포인트','Dive sites with most records')+'</div><div class="chips">'+sp.join('')+'</div>':'')+
    '<p class="small dxsrc">'+T('자료','Sources')+': '+src.join(' · ')+'<br>'+T('사진은 iNaturalist 연구등급(여러 사람이 이름을 확인한) 관찰에서 골랐어요. 수심·수온은 OBIS에 모인 조사·관찰 기록의 분포예요.','Photos come from research-grade iNaturalist observations (identifications confirmed by the community). Depth and temperature summarise OBIS survey and sighting records.')+'</p></div>';}
(function(){var _ds=dexSheet;dexSheet=function(sci){var x=(DEX||[]).filter(function(d){return d.sci===sci;})[0];if(!x)return;
  var paint=function(){_ds(sci);var box=document.querySelector('#sheetbg .dexs2');if(!box||box.querySelector('.dxf154'))return;var l=box.querySelector('.dxl');var h=dxFacts154(x);if(!h)return;if(l)l.insertAdjacentHTML('beforebegin',h);else box.insertAdjacentHTML('beforeend',h);};
  if(!x._lite){paint();return;}
  sheet('<div class="dexs2" style="padding:40px 0;text-align:center"><span class="small">'+(LANG==='en'?'Loading…':'불러오는 중…')+'</span></div>');
  fetch('/assets/dex/'+x.id+'.json').then(function(r){return r.ok?r.json():null;}).catch(function(){return null;}).then(function(d){
    if(d){DXD154[x.id]=d;['ph','ab','abu','ena','cs','gk','alt','r','kr','en','ko'].forEach(function(k){if(d[k]!==undefined&&d[k]!==null&&d[k]!=='')x[k]=d[k];});if(d.m&&d.m.length===12)x.m=d.m;}
    delete x._lite;var bg=document.getElementById('sheetbg');if(bg&&bg.querySelector('.dexs2'))paint();});};})();
/* 전체 도감 목록에서 사진 도감에 있는 생물은 사이트 안 상세로 열기 */
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('#main a.sp[href*="/taxa/"]');if(!a||e.metaKey||e.ctrlKey)return;var m=/\/taxa\/(\d+)/.exec(a.getAttribute('href')||'');if(!m||!DEX)return;
  var x=DEX.filter(function(d){return String(d.id)===m[1];})[0];if(!x)return;e.preventDefault();e.stopPropagation();dexSheet(x.sci);},true);
(function(){var st=document.createElement('style');st.textContent='.dxf154{margin:12px 0 4px}.dxf154 dl{display:grid;grid-template-columns:auto 1fr;gap:6px 12px;margin:6px 0 10px;font-size:14px;line-height:1.45}.dxf154 dt{color:var(--sub);white-space:nowrap}.dxf154 dd{margin:0;min-width:0;overflow-wrap:anywhere}.dxf154 .chips{margin:4px 0 10px}.dxsrc{line-height:1.6;margin:6px 0 0}.dxiu{font-weight:700}.dxiu-VU,.dxiu-NT{color:#B7791F}.dxiu-EN,.dxiu-CR,.dxiu-EW{color:#C53030}';document.head.appendChild(st);})();
/* 전체 도감: WoRMS에서 바다 생물이 아니라고 확인된 종(민물고기·육상 뱀 등)은 목록에서 뺌 */
(function(){if(typeof BE==='undefined')return;BE.species=function(q,g,page,per){var s=BE.sb.from('species').select('sci,ko,en,grp,obs,photo,inat_id'+(state.noAbout?'':',about,about_src'),{count:'estimated'}).order('obs',{ascending:false}).range(page*per,page*per+per-1);
  if(!state.noMarine154)s=s.or('marine.is.null,marine.eq.1');
  if(g>=0)s=s.eq('grp',g);q=q.toLowerCase().replace(/[%_,()*\\]/g,' ').trim();if(q){var qc=q.replace(/\s/g,'');s=/^[ㄱ-ㅎ]+$/.test(qc)?s.ilike('cho','%'+qc+'%'):s.ilike('search','%'+q+'%');}
  return s.then(function(r){if(r.error&&!state.noAbout&&/about/.test(r.error.message||'')){state.noAbout=true;return BE.species(q,g,page,per);}if(r.error&&!state.noMarine154&&/marine/.test(r.error.message||'')){state.noMarine154=true;return BE.species(q,g,page,per);}return r;});};})();
/* 영어 화면: 바뀐 도감 문구 */
(function(){var _a=after;after=function(){_a();if(LANG!=='en'||cur()!=='life')return;var fix=function(){var p=document.querySelector('#main .vh p');if(p){var m=/^사진 도감 (\d+)종/.exec(p.textContent);if(m)p.textContent=m[1]+' species with photos · where to see them · what you\'ve seen';}
  var w=document.querySelector('#dexBox [data-dexg="whale"]');if(w)w.textContent='Marine mammals';var o=document.querySelector('#dexBox [data-dexg="other"]');if(o)o.textContent='Other life';};fix();setTimeout(fix,500);};})();
