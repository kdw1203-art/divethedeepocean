/* ================= 144: 로딩 화면 — 앱 첫 화면이 그려지면 걷어 냄 (처음 열 때는 로고·이름이 보이도록 최소 0.9초, 같은 탭에서 다시 열 때는 바로) ================= */
(function(){
  function done(){var e=document.getElementById('splash');if(!e||e.dataset.done)return;e.dataset.done='1';
    var min=window.__spQuick?0:900,el=Date.now()-(window.__sp0||Date.now()),w=Math.max(0,min-el);
    setTimeout(function(){e.classList.add('out');[].forEach.call(document.querySelectorAll('meta[name=theme-color][data-o]'),function(m){m.content=m.getAttribute('data-o');m.removeAttribute('data-o');});setTimeout(function(){if(e.parentNode)e.parentNode.removeChild(e);document.documentElement.removeAttribute('data-sp');},420);},w);}
  var _a=after;after=function(){_a();done();};
  window.addEventListener('load',function(){setTimeout(done,2500);});
})();
