(function(){
  fetch('/stats.json',{cache:'no-cache'}).then(function(r){return r.json();}).then(function(s){
    var el=document.getElementById('stat-dl');
    if(!el||!s||!s.downloads) return;
    var m=String(s.downloads).match(/^([\d.,]+)(.*)$/);
    if(!m) return;
    el.textContent=m[1];
    if(m[2]){var sp=document.createElement('span');sp.textContent=m[2];el.appendChild(sp);}
  }).catch(function(){});
})();
