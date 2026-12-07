/* ---------- 155) 보안 정책(CSP)이 HTML 속 onclick을 막아서 '닫기' 같은 버튼이 안 눌리던 문제: 같은 동작을 클릭 위임으로 처리 ---------- */
document.addEventListener('click',function(e){var el=e.target.closest&&e.target.closest('[onclick]');if(!el)return;var a=el.getAttribute('onclick')||'';
  if(a.indexOf('closeSheet()')>=0){var h=el.tagName==='A'?(el.getAttribute('href')||''):'';if(!h||h==='#')e.preventDefault();if(typeof closeSheet==='function')closeSheet();else if(window.closeSheet)window.closeSheet();return;}
  if(a.indexOf("this.parentElement.classList.add('all')")>=0){var p=el.parentElement;if(p)p.classList.add('all');el.remove();return;}
  if(a.indexOf('location.reload()')>=0){location.reload();return;}
  if(a.indexOf('needLogin')>=0){var m=/needLogin\('([^']*)'\)/.exec(a);if(typeof needLogin==='function')needLogin(m?m[1]:undefined);return;}
  if(a.indexOf('window.print()')>=0){document.body.classList.add('prrep');window.print();setTimeout(function(){document.body.classList.remove('prrep');},500);}});
