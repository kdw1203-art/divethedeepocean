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
