const media = matchMedia('(prefers-reduced-motion: reduce)');
const toggles = [...document.querySelectorAll('#motion, #motion-dock')];
const timeline = document.querySelector('.timeline');
const svg = timeline.querySelector('svg');
const basePath = svg.querySelector('path');
const trace = svg.querySelector('.timeline-trace');
const events = [...document.querySelectorAll('.event')];
const rewind = document.querySelector('.rewind');
const year = document.querySelector('.rewind-year');
const chapterTransitions = [...document.querySelectorAll('.chapter-transition')];
const progress = document.querySelector('.reading-progress');
const parallax = [...document.querySelectorAll('.hero-art, .event-visual, .people-gallery figure, .mission-photo, .return-grid>figure, .cloud-archive figure, .memory-pair figure, .nagasaki-archive figure, .bomb-archive')];
const cinematicSections=[...document.querySelectorAll('.manhattan-cover, .city-title, .city-bridge, .radiation-entry')];
let reduced = media.matches, ticking = false, pathLength = 0;
parallax.forEach(el=>el.classList.add('parallax-layer'));
document.querySelectorAll('.people-gallery figure, .centres article, .city-pair figure, .nagasaki-gallery>figure, .mission-photo, .intro-grid, .city-title, .city-account>p, .memory-heading, .memory-pair>div, .nagasaki-archive h3, .city-bridge, .radiation-entry h2, .radiation-entry>p').forEach(el=>el.classList.add('reveal'));
function applyMotion(){
 document.documentElement.classList.toggle('reduce-motion',reduced);
 document.documentElement.classList.toggle('js-motion',!reduced);
 toggles.forEach(t=>{t.setAttribute('aria-pressed',String(reduced));t.querySelector('span').textContent=reduced?'off':'on';});
 parallax.forEach(el=>el.style.removeProperty('--drift'));
 cinematicSections.forEach(el=>{el.style.setProperty('--scene-drift','0px');el.style.setProperty('--scene-progress','1');});
 schedule();
}
toggles.forEach(t=>t.addEventListener('click',()=>{reduced=!reduced;applyMotion();}));
media.addEventListener('change',e=>{reduced=e.matches;applyMotion();});
const observer=new IntersectionObserver(entries=>entries.forEach(e=>{
 if(e.isIntersecting){e.target.classList.add('visible');observer.unobserve(e.target);}
}),{threshold:.08});
document.querySelectorAll('.reveal').forEach(el=>observer.observe(el));
const clamp=(n,min=0,max=1)=>Math.min(max,Math.max(min,n));
function drawTimeline(){
 const rect=timeline.getBoundingClientRect();
 svg.setAttribute('viewBox',`0 0 ${rect.width} ${rect.height}`);
 const pts=[...timeline.querySelectorAll('.node')].map(n=>{return {x:n.offsetLeft,y:n.closest('.event').offsetTop+n.offsetTop};});
 let d='';pts.forEach((p,i)=>{if(!i){d=`M ${p.x} 0 L ${p.x} ${p.y}`;return;}const q=pts[i-1],bend=innerWidth>680?(i%2?80:-80):0;d+=` C ${q.x+bend} ${q.y+(p.y-q.y)*.3}, ${p.x+bend} ${q.y+(p.y-q.y)*.7}, ${p.x} ${p.y}`;});
 basePath.setAttribute('d',d);trace.setAttribute('d',d);
 pathLength=trace.getTotalLength();trace.style.strokeDasharray=String(pathLength);
 schedule();
}
function update(){
 ticking=false;
 const vh=innerHeight,max=document.documentElement.scrollHeight-vh;
 progress.style.width=`${max>0?scrollY/max*100:0}%`;
 const positions=events.map(e=>e.getBoundingClientRect());
 let active=0;positions.forEach((r,i)=>{if(r.top<vh*.55)active=i;});
 document.querySelector('#current-year').textContent=events[active].dataset.year;
 events.forEach((e,i)=>e.classList.toggle('is-current',i===active));
 const tr=timeline.getBoundingClientRect();
 const last=positions.at(-1);
 const end=last.top-tr.top+last.height/2;
 trace.style.strokeDashoffset=String(pathLength*(1-clamp((vh*.55-tr.top)/end)));
 const r=rewind.getBoundingClientRect();
 rewind.classList.toggle('in-view',r.top<=0&&r.bottom>=vh);
 const fraction=clamp(-r.top/Math.max(1,r.height-vh));
 year.textContent=String(reduced?1931:Math.round(1945-14*fraction));
 chapterTransitions.forEach(el=>{const b=el.getBoundingClientRect();const f=reduced?1:clamp(-b.top/Math.max(1,b.height-vh));el.style.setProperty('--chapter-progress',String(f));const from=Number(el.dataset.from),to=Number(el.dataset.to);el.querySelector('.chapter-date').textContent=String(Math.round(from+(to-from)*f));});
 rewind.style.setProperty('--rewind-progress',String(reduced?1:fraction));
 if(!reduced){
  cinematicSections.forEach(el=>{const b=el.getBoundingClientRect();if(b.bottom>0&&b.top<vh){const f=clamp((vh-b.top)/(vh+b.height));el.style.setProperty('--scene-progress',f.toFixed(3));el.style.setProperty('--scene-drift',`${((f-.5)*(innerWidth<=680?18:65)).toFixed(2)}px`);}});
  const amplitude=innerWidth<=680?8:24;
  parallax.forEach(el=>{const b=el.getBoundingClientRect();if(b.bottom>-100&&b.top<vh+100){const drift=clamp((vh/2-b.top-b.height/2)/vh,-1,1)*amplitude;el.style.setProperty('--drift',`${drift.toFixed(2)}px`);}});
 }
 document.querySelector('.motion-dock').classList.toggle('shown',scrollY>vh*.8);
}
function schedule(){if(!ticking){ticking=true;requestAnimationFrame(update);}}
addEventListener('scroll',schedule,{passive:true});
addEventListener('resize',drawTimeline);
new ResizeObserver(drawTimeline).observe(timeline);
applyMotion();drawTimeline();
function revealCredit(hash){if(hash.startsWith('#credito-')){const target=document.getElementById(hash.slice(1));const details=target?.closest('details');if(details)details.open=true;}}
document.addEventListener('click',e=>{const link=e.target.closest('a[href^="#credito-"]');if(link)revealCredit(link.getAttribute('href'));});
addEventListener('hashchange',()=>{revealCredit(location.hash);schedule();});revealCredit(location.hash);
// Play once, then move to the black question only if the viewer is still here.
const openingFilm=document.querySelector('#opening-film');
const openingSection=document.querySelector('.film-opening');
function finishOpening(){
 const b=openingSection.getBoundingClientRect();
 openingSection.classList.add('finished');
 if(b.top<=0&&b.bottom>Math.min(innerHeight,b.height)*.55){
  setTimeout(()=>document.querySelector('#pergunta').scrollIntoView({behavior:reduced?'instant':'smooth'}),reduced?0:700);
 }
}
openingFilm.addEventListener('ended',finishOpening);
openingFilm.addEventListener('play',()=>openingSection.classList.remove('finished'));
const filmVisibility=new IntersectionObserver(entries=>entries.forEach(e=>{
 openingSection.classList.toggle('is-visible',e.isIntersecting);
 if(!e.isIntersecting)openingFilm.pause();
}),{threshold:.15});
filmVisibility.observe(openingSection);
toggles.forEach(t=>t.addEventListener('click',()=>{if(reduced)openingFilm.pause();}));
media.addEventListener('change',()=>{if(media.matches)openingFilm.pause();});
if(!reduced&&(!location.hash||location.hash==='#inicio'))openingFilm.play().catch(()=>{});

function toggleFilm(){if(openingFilm.paused){if(openingFilm.ended)openingFilm.currentTime=0;openingFilm.play().catch(()=>{});}else openingFilm.pause();}
openingFilm.addEventListener('click',toggleFilm);
openingFilm.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();toggleFilm();}});

// Map enlargement is a reading control; reference URLs live in the bibliography.
document.querySelectorAll('[data-open-map]').forEach(button=>button.addEventListener('click',()=>window.open(button.dataset.openMap,'_blank','noopener')));
