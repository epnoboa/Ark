(function(){
  var WA='https://wa.me/593963970803', d=document;
  function link(a,m){a.href=WA+'?text='+encodeURIComponent(m);a.target='_blank';a.rel='noopener'}
  d.querySelectorAll('a.wa[data-m]').forEach(function(a){link(a,'Hola, leí su blog y quiero consultar sobre: '+a.dataset.m+'.')});

  // índice: en escritorio siempre abierto a la izquierda; en móvil, barra fija con el subtema actual
  var ind=d.querySelector('.indice');
  if(ind){(function(){
    var det=ind.querySelector('details'), mq=matchMedia('(min-width:64rem)'), sub=ind.querySelector('.sub'), cn=ind.querySelector('.cta-n');
    var ls=[].slice.call(ind.querySelectorAll('a')), hs=ls.map(function(a){return d.getElementById(a.hash.slice(1))});
    var avs=d.querySelectorAll('.avance'), txt=d.querySelector('.txt'), t=false, ult=-2;
    function modo(){det.open=mq.matches} modo(); mq.addEventListener('change',modo);
    ls.forEach(function(a){a.addEventListener('click',function(){if(!mq.matches)det.open=false})});
    d.addEventListener('click',function(e){if(!mq.matches&&det.open&&!ind.contains(e.target))det.open=false});
    d.addEventListener('keydown',function(e){if(e.key==='Escape'&&!mq.matches&&det.open){det.open=false;ind.querySelector('summary').focus()}});
    function pinta(){t=false;
      var r=txt.getBoundingClientRect(), p=Math.max(0,Math.min(1,(innerHeight*.4-r.top)/r.height)), k=-1, corte=mq.matches?innerHeight*.3:120;
      avs.forEach(function(a){a.style.transform='scaleX('+p+')'});
      hs.forEach(function(h,i){if(h&&h.getBoundingClientRect().top<corte)k=i});
      if(innerHeight+scrollY>=d.documentElement.scrollHeight-4)k=hs.length-1;
      if(k===ult)return; ult=k;
      ls.forEach(function(a,i){i===k?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current')});
      sub.textContent=k<0?'En esta guía':ls[k].textContent;
      cn.textContent=k<0?ls.length+' temas':(k+1)+' de '+ls.length;
      if(k>=0&&mq.matches&&ind.scrollHeight>ind.clientHeight){var a=ls[k];ind.scrollTop=a.offsetTop-ind.clientHeight/2}
    }
    addEventListener('scroll',function(){if(!t){t=true;requestAnimationFrame(pinta)}},{passive:true}); addEventListener('resize',pinta); pinta();
  })()}

  // la barra móvil se retira cuando ya se ve otro botón de WhatsApp
  var fija=d.querySelector('.fija'), vis=new Set();
  if('IntersectionObserver' in window&&fija){var io=new IntersectionObserver(function(es){es.forEach(function(e){e.isIntersecting?vis.add(e.target):vis.delete(e.target)});fija.classList.toggle('fuera',vis.size>0)});
    d.querySelectorAll('.fin,.tool,.abre h1,.hub h1').forEach(function(e){io.observe(e)})}

  // herramienta: qué trámite corresponde
  var f=d.querySelector('.tool'); if(!f)return; f.hidden=false;
  var num=f.querySelector('[type=number]'), ran=f.querySelector('[type=range]'), caja=f.querySelector('.m2'), et=f.querySelector('.et'), res=f.querySelector('.res');
  function v(m){return m<=350?'3 años':m<=1000?'4 años':'5 años'}
  function calc(){
    var o=f.querySelector('[name=obra]:checked').value, m=Math.max(1,parseInt(num.value,10)||0), h, li, q;
    caja.hidden=o==='dentro'||o==='hecha';
    et.textContent=o==='nueva'?'¿Cuántos metros vas a construir en total?':'¿Cuántos metros vas a aumentar?';
    if(o==='nueva'){
      q='una casa nueva de '+m+' m²';
      if(m<=350){h='Permiso automático (registro de construcción)';li=['Puedes empezar cuando el sistema lo emite.','No pasa por una revisión técnica previa: comprueba antes retiros y altura.']}
      else if(m<=1000){h='Permiso provisional y luego definitivo';li=['El provisional se llama registro preliminar: vale 60 días y te permite empezar.','Mientras tanto, el Municipio revisa el proyecto.']}
      else{h='Permiso con revisión previa de los planos';li=['Empiezas cuando te entregan el certificado.']}
      li.push('Vigencia: '+v(m)+'.');
    }else if(o==='ampliar'){
      q='ampliar mi casa '+m+' m²';
      if(m<=40){h='Puede ser una obra menor';li=['Solo una vez, sin cambiar uso, número de viviendas ni fachada.','Lo ya construido debe estar registrado en su totalidad.','Pides la solicitud en línea antes de empezar.','No aplica en propiedad horizontal.']}
      else{h='Registro por aumento o remodelación';li=['Necesitas planos y responsable técnico.','Lo ya construido sin permiso se resuelve primero.','Vigencia: '+v(m)+'.']}
    }else if(o==='dentro'){q='remodelar por dentro';h='Obra menor, si no tocas la estructura';li=['Pides la solicitud en línea antes de empezar.','Si cambias columnas, vigas o losas, necesitas registro de construcción.']}
    else{q='una obra que ya construí sin permiso';h='Revisa si entra en la regularización';li=['Obra terminada hasta el 3 de agosto de 2022: puedes acogerte hasta el 30 de junio de 2027, salvo los casos excluidos.','Obra posterior: hay que revisar el caso con el Municipio.']}
    res.querySelector('.r1').textContent=h;
    res.querySelector('ul').innerHTML=li.map(function(x){return '<li>'+x+'</li>'}).join('');
    link(res.querySelector('a'),'Hola, leí su guía del permiso de construcción y quiero consultar sobre '+q+' en Guayaquil.');
  }
  ran.addEventListener('input',function(){num.value=ran.value;calc()});
  num.addEventListener('input',function(){ran.value=num.value;calc()});
  f.querySelectorAll('[name=obra]').forEach(function(r){r.addEventListener('change',function(){if(r.value==='ampliar'){num.value=ran.value=30}else if(r.value==='nueva'){num.value=ran.value=120}calc()})});
  calc();
})();
