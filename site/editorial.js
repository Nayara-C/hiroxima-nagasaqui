(() => {
 const menu=document.querySelector('#chapter-menu'), toggle=document.querySelector('#chapter-toggle');
 if(menu&&toggle){
  const close=()=>{menu.hidden=true;toggle.setAttribute('aria-expanded','false');};
  toggle.addEventListener('click',()=>{menu.hidden=!menu.hidden;toggle.setAttribute('aria-expanded',String(!menu.hidden));});
  menu.addEventListener('click',e=>{if(e.target.closest('a'))close();});
  document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!menu.hidden){close();toggle.focus();}});
  document.addEventListener('click',e=>{if(!e.target.closest('.chapter-dock'))close();});
  const links=[...menu.querySelectorAll('a')], sections=links.map(a=>document.querySelector(a.hash));
  let queued=false;
  const update=()=>{queued=false;let current=0;sections.forEach((s,i)=>{if(s&&s.getBoundingClientRect().top<=innerHeight*.35)current=i;});links.forEach((a,i)=>i===current?a.setAttribute('aria-current','location'):a.removeAttribute('aria-current'));document.querySelector('#chapter-current').textContent=links[current].textContent;};
  const schedule=()=>{if(!queued){queued=true;requestAnimationFrame(update);}};
  addEventListener('scroll',schedule,{passive:true});addEventListener('resize',schedule);update();
 }
 const descriptions={
 heat:{1:'Perto do hipocentro, o calor podia causar queimaduras fatais em pessoas sem proteção. Uma parede ou outro obstáculo entre a pessoa e a explosão podia alterar muito a exposição.',2:'A esta distância ainda podiam ocorrer queimaduras graves na pele exposta. Taniguchi estava a cerca de 1,8 km em Nagasáqui: a sua história mostra por que razão estar afastado não significava estar protegido.',4:'O alcance das queimaduras térmicas variava entre as cidades e com a proteção. A RERF descreve queimaduras na pele exposta até cerca de 3,5 km em Hiroxima e 4 km em Nagasáqui. Os incêndios acrescentavam outros perigos.'},
 blast:{1:'A pressão e a destruição dos edifícios podiam causar esmagamentos e traumatismos graves. Os materiais e a resistência das construções influenciavam a proteção.',2:'Mesmo mais longe, os desabamentos e os destroços podiam provocar lesões graves. Em Nagasáqui, o relevo contribuiu para diferenças entre locais à mesma distância.',4:'A onda já era mais fraca, mas vidros e outros fragmentos ainda podiam ferir. A distância, por si só, não permite classificar os ferimentos como ligeiros.'},
 radiation:{1:'A radiação inicial podia depositar doses muito elevadas, sobretudo sem proteção. A dose no corpo dependia também dos edifícios, do abrigo e da posição da pessoa.',2:'A dose de radiação inicial diminuía acentuadamente com a distância. Era muito menor do que mais perto do hipocentro, mas variava com a cidade e a proteção.',4:'A contribuição da radiação inicial era muito reduzida em comparação com as zonas próximas. Isto não elimina os perigos do calor e dos destroços, nem descreve a exposição posterior a material radioativo.'}
 };
 let distance='1';
 const updateDistance=()=>{
  if(!document.querySelector('#distance-label'))return;
  const hazard=document.querySelector('[data-hazard][aria-pressed="true"]')?.dataset.hazard||'heat';
  const names={heat:'Calor',blast:'Onda de choque',radiation:'Radiação inicial'};
  document.querySelector('#distance-label').textContent=`${names[hazard]} · ${distance} km`;
  document.querySelector('#distance-copy').textContent=descriptions[hazard][distance];
  document.querySelector('#distance-person').setAttribute('transform',`translate(${{1:127,2:220,4:405}[distance]} 0)`);
  document.querySelector('#distance-ruler').setAttribute('aria-label',`Distância selecionada: ${distance} quilómetros`);
 };
 document.querySelectorAll('[data-distance]').forEach(b=>b.addEventListener('click',()=>{distance=b.dataset.distance;document.querySelectorAll('[data-distance]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));updateDistance();}));
 document.querySelectorAll('[data-hazard]').forEach(b=>b.addEventListener('click',updateDistance));
 document.querySelectorAll('[data-hazard-link]').forEach(a=>a.addEventListener('click',()=>{document.querySelector(`[data-hazard="${a.dataset.hazardLink}"]`).click();}));
 document.querySelectorAll('.photo-reveal').forEach(b=>b.addEventListener('click',()=>{const img=document.getElementById(b.getAttribute('aria-controls'));img.hidden=!img.hidden;b.setAttribute('aria-expanded',String(!img.hidden));b.textContent=img.hidden?'Mostrar fotografia de queimaduras graves':'Ocultar fotografia';}));
})();
