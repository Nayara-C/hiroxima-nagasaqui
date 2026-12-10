(() => {
 const root=document.querySelector('main'); if(!root)return;
 const hazards={heat:['LUZ E CALOR','A pele perde a sua proteção.','O calor intenso da explosão pode queimar a pele e incendiar materiais. Uma queimadura extensa abre portas a infeções e provoca perda de líquidos.',['Destruição da pele e de tecidos mais profundos.','Infeções e alterações da circulação.','Cicatrizes permanentes e dificuldade em mover articulações.','O fumo dos incêndios também pode lesar as vias respiratórias.']],blast:['ONDA DE CHOQUE','A pressão também fere por dentro.','A alteração violenta da pressão do ar pode lesar órgãos. O desabamento de edifícios e os destroços provocam outros traumatismos.',['Cortes por vidros e fragmentos.','Fraturas, esmagamentos e traumatismos cranianos.','Hemorragias internas.','Lesões nos ouvidos e nos pulmões.']],radiation:['RADIAÇÃO IONIZANTE','Uma lesão pode começar sem se ver.','A radiação pode danificar moléculas essenciais dentro das células. Alguns efeitos aparecem cedo; outros só se manifestam muito mais tarde.',['Danos diretos e indiretos no ADN.','Morte celular ou perda da capacidade de divisão.','Lesão de tecidos, sobretudo com doses elevadas.','Aumento do risco de alguns cancros ao longo do tempo.']]};
 root.querySelectorAll('[data-hazard]').forEach(b=>b.addEventListener('click',()=>{const key=b.dataset.hazard;const [label,title,copy,items]=hazards[key];root.querySelectorAll('[data-hazard]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));root.querySelector('.hazard-art').dataset.mode=key;root.querySelector('.hazard-label').textContent=label;root.querySelector('#hazard-title').textContent=title;root.querySelector('#hazard-text').textContent=copy;const list=root.querySelector('#hazard-list');list.replaceChildren(...items.map(t=>{const li=document.createElement('li');li.textContent=t;return li;}));}));
 const cells={cell:['Pequenas unidades, muitas tarefas.','O corpo é formado por células. A membrana delimita cada célula; no interior, o citoplasma contém água e estruturas que ajudam a mantê-la a funcionar.'],nucleus:['Uma biblioteca dentro da célula.','No núcleo encontra-se a maior parte do ADN de uma célula humana. O ADN organiza-se em cromossomas. As mitocôndrias também contêm uma pequena quantidade de ADN.'],dna:['As instruções no centro da história.','O ADN guarda informação genética. Um gene é uma região do ADN; muitos genes contêm informação para produzir proteínas, enquanto outros originam ARN com diferentes funções.']};
 root.querySelectorAll('[data-cell]').forEach(b=>b.addEventListener('click',()=>{root.querySelectorAll('[data-cell]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));root.querySelector('.cell-scene').dataset.focus=b.dataset.cell;root.querySelector('#cell-title').textContent=cells[b.dataset.cell][0];root.querySelector('#cell-text').textContent=cells[b.dataset.cell][1];}));
 const damage={normal:['Imagina uma escada de corda.','As laterais representam as cadeias de açúcar e fosfato. Os degraus representam os pares de bases. É um modelo simplificado para perceber onde podem surgir danos.'],base:['Uma «letra» pode ficar danificada.','Uma alteração química numa base pode interferir com a leitura ou a cópia do ADN. A célula pode remover a base danificada e substituí-la. Se um erro persistir, pode originar uma mutação.'],single:['Uma lateral da escada foi cortada.','Imagina uma escada de corda com apenas a corda esquerda cortada. A direita continua inteira: a célula pode usar a cadeia intacta como referência para ajudar a reparar o dano e unir a parte interrompida. Muitas destas quebras são reparadas, mas o sucesso não é garantido, sobretudo quando existem outras lesões próximas.'],double:['As duas laterais foram cortadas.','Agora imagina as duas cordas cortadas em pontos próximos: a continuidade da escada perdeu-se. A célula pode reunir e ligar as extremidades ou, quando está disponível, consultar uma cópia correspondente do ADN. É como usar uma cópia de segurança. Podem ocorrer erros ou perda de informação; fechar a quebra não garante que tudo ficou igual.']};
 root.querySelectorAll('button[data-damage]').forEach(b=>b.addEventListener('click',()=>{root.querySelectorAll('button[data-damage]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));root.querySelector('.ladder').dataset.damage=b.dataset.damage;root.querySelector('.ladder').setAttribute('aria-label',damage[b.dataset.damage][0]);root.querySelector('#damage-title').textContent=damage[b.dataset.damage][0];root.querySelector('#damage-text').textContent=damage[b.dataset.damage][1];}));
 const ns='http://www.w3.org/2000/svg';const rungs=root.querySelector('#dna-rungs');
 // Stylised ladder steps, not an atomic model.
 const wave=y=>90*Math.cos((y-25)/450*Math.PI*3);
 const paths=[...root.querySelectorAll('.dna-display svg>path')];
 paths.forEach((path,index)=>{let d='';for(let y=25;y<=475;y+=3){d+=`${y===25?'M':'L'}${210+(index?-1:1)*wave(y)},${y} `;}path.setAttribute('d',d);});
 for(let i=0;i<19;i++){const y=30+i*24;const off=wave(y);const l=document.createElementNS(ns,'line');l.setAttribute('x1',210-off);l.setAttribute('x2',210+off);l.setAttribute('y1',y);l.setAttribute('y2',y);l.setAttribute('stroke',i%2?'#d4aa7f':'#8bb8af');l.setAttribute('stroke-width','3');rungs.append(l);}
 root.querySelectorAll('.load-science-video').forEach(b=>b.addEventListener('click',()=>{const slot=b.closest('[data-video]');if(location.protocol==='file:'){window.open(`https://www.youtube.com/watch?v=${slot.dataset.video}`,'_blank','noopener');return;}const frame=document.createElement('iframe');frame.src=`https://www.youtube-nocookie.com/embed/${slot.dataset.video}?cc_load_policy=1&cc_lang_pref=pt-PT&rel=0`;frame.title=slot.dataset.video==='gG7uCskUOrA'?'From DNA to protein — yourgenome':'How does cancer happen? — CDC';frame.allow='encrypted-media; picture-in-picture; fullscreen';frame.allowFullscreen=true;frame.referrerPolicy='strict-origin-when-cross-origin';slot.replaceChildren(frame);frame.focus();}));
 const reveal=new IntersectionObserver(entries=>entries.forEach(e=>{if(e.isIntersecting){e.target.classList.add('visible');reveal.unobserve(e.target);}}),{threshold:.08});
 root.querySelectorAll('.rad-block h2,.damage-paths article,.cell-fates article,.effects-clock article,.organ-grid article,.care-stat,.science-video').forEach(e=>{e.classList.add('rad-rise');reveal.observe(e);});
 const active=new IntersectionObserver(entries=>entries.forEach(e=>e.target.classList.toggle('rad-active',e.isIntersecting)),{threshold:.1});root.querySelectorAll('.hazard-art,.cell-fates').forEach(e=>active.observe(e));
})();

(() => {
 document.querySelectorAll('.journey-track').forEach(track=>{
 const steps=[...track.querySelectorAll('.journey-step')];
 const layers=[...track.querySelectorAll('.j-layer')];
 const clamp=n=>Math.max(0,Math.min(1,n));
 const rays=[...track.querySelectorAll('.j-beam path,.j-dna-ray path')];
 rays.forEach(p=>{const length=p.getTotalLength();p.dataset.length=length;p.style.strokeDasharray=length;p.style.strokeDashoffset=length;});
 let queued=false;
 const draw=()=>{
  queued=false;
  const reduced=document.documentElement.classList.contains('reduce-motion')||matchMedia('(prefers-reduced-motion: reduce)').matches;
  const mobile=innerWidth<=680;
  // Use the actual text positions, not the article height: long copy and
  // mobile padding must not reveal the following illustration early.
  const line=innerHeight*(mobile?.85:.75);
  const starts=steps.map(step=>step.querySelector('h3').getBoundingClientRect().top);
  let position=0;
  starts.forEach((top,i)=>{if(top<=line)position=i;});
  const index=Number(steps[position].dataset.step);
  const span=position<starts.length-1?starts[position+1]-starts[position]:steps[position].getBoundingClientRect().height;
  const phase=clamp((line-starts[position])/Math.max(1,span));
  const targets=[[374,270,7],[520,350,5],[335,335,4],[400,380,1],[410,370,3],[400,380,1],[400,380,1],[400,380,1]];
  // The transition starts only AFTER the destination heading arrives.
  // Both scenes share a camera, preserving a continuous inward movement.
  const t=reduced?1:clamp(phase/.22);
  const scenes=[0,1,2,3,4,5,5,5,5,6,7,7,7,7];
  const scene=scenes[index],prior=scenes[Number(steps[Math.max(0,position-1)].dataset.step)];
  const [fx,fy,magnification]=targets[prior];
  const zoom=Math.pow(magnification,t);
  const tx=(400-fx)*(zoom-1)/(magnification===1?1:magnification-1)*magnification;
  const ty=(380-fy)*(zoom-1)/(magnification===1?1:magnification-1)*magnification;
  const reveal=clamp((t-.72)/.28);
  const dissolve=reveal*reveal*(3-2*reveal);
  const transitioning=scene!==prior&&!reduced&&t<1;
  layers.forEach((layer,layerIndex)=>{
   const i=Number(layer.dataset.scene ?? layerIndex);
   const current=i===scene,previous=transitioning&&i===prior;
   layer.style.transformOrigin='400px 380px';
   if(previous){
    layer.style.opacity=1-dissolve;
    layer.style.transform=`translate(${tx}px,${ty}px) scale(${zoom})`;
   }else if(current){
    layer.style.opacity=transitioning?dissolve:1;
    layer.style.transform=transitioning?`translate(${(fx-400)*zoom+tx}px,${(fy-380)*zoom+ty}px) scale(${zoom/magnification})`:'none';
   }else{layer.style.opacity=0;layer.style.transform='none';}
   layer.querySelectorAll('.j-labels,.j-focus-ring').forEach(label=>{
    label.style.opacity=current?(transitioning?dissolve:1):previous?1-clamp(t*3):0;
   });
  });
  // Each illustration has its own text block; crossfade only after its heading arrives.
  const detail=steps[position].dataset.detail;
  const oldDetail=steps[Math.max(0,position-1)].dataset.detail;
  const blend=reduced?1:clamp((line-starts[position])/Math.min(180,innerHeight*.22));
  const smooth=blend*blend*(3-2*blend);
  if(detail||oldDetail){
   layers.forEach((layer,layerIndex)=>{
   const i=Number(layer.dataset.scene ?? layerIndex);
    layer.style.transform='none';
    layer.style.opacity=detail?(oldDetail?0:(i===prior?1-smooth:0)):(i===scene?smooth:0);
   });
  }
  track.querySelectorAll('.body-injury-detail').forEach(group=>{
   const current=group.dataset.injury===detail,previous=group.dataset.injury===oldDetail;
   group.style.opacity=current?smooth:previous?1-smooth:0;
   group.querySelectorAll('text').forEach(label=>label.style.opacity=current?clamp((blend-.5)*2):previous?clamp(1-blend*3):0);
   group.style.transform=`translateY(${current?(1-smooth)*12:0}px)`;
  });
  const injuryProgress=clamp(phase/.65);
  track.querySelector('.smoke-particles').style.transform=`translateY(${reduced?25:injuryProgress*65}px)`;
  track.querySelector('.airway-inflammation').style.opacity=reduced?1:.3+injuryProgress*.7;
  track.querySelector('.wound-microbes').style.transform=`translateY(${reduced?10:injuryProgress*25}px)`;
  track.querySelector('.journey-meter b').style.width=`${(position+phase)/steps.length*100}%`;
  const radiation=reduced?1:index===4?clamp(phase/.65):index>4?1:0;
  track.querySelectorAll('.j-beam path').forEach(p=>p.style.strokeDashoffset=p.dataset.length*(1-radiation));
  track.querySelector('.j-radicals').style.opacity=clamp((radiation-.35)*2);
  track.querySelector('.j-hit').style.opacity=clamp((radiation-.6)*2)*.8;
  const arrival=reduced?1:clamp((phase-.24)/.5);
  const damage=index<5?0:index===5?arrival:1;
  const repair=index===7?(reduced?1:clamp(phase/.6)):index===8?1:0;
  const rejoin=index===8?(reduced?1:clamp(phase/.7)):index>8?1:0;
  const ray=track.querySelector('.j-dna-ray path');ray.style.strokeDashoffset=ray.dataset.length*(1-damage);
  ray.style.opacity=index===5?1:0;
  track.querySelector('.j-dna-intact').style.opacity=1-clamp((damage-.5)*3);
  track.querySelector('.j-break-mark').style.opacity=clamp((damage-.5)*3)*(1-rejoin);
  const gap=clamp((damage-.5)*3)*(1-rejoin)*22;
  track.querySelector('.j-dna-upper').style.transform=`translateY(${-gap}px)`;
  track.querySelector('.j-dna-lower').style.transform=`translateY(${gap}px)`;
  track.querySelector('.j-repair').style.opacity=repair*(1-rejoin*.85);
  track.querySelector('.repair-left').style.transform=`translateX(${(repair-1)*160}px)`;
  track.querySelector('.repair-right').style.transform=`translateX(${(1-repair)*160}px)`;
  track.querySelector('.j-rejoined').style.opacity=rejoin;

  const growth=index<12?0:index===12?(reduced?1:clamp(phase/.8)):1;
  const invasion=index===13?(reduced?1:clamp(phase/.8)):0;
  track.querySelectorAll('.growth-cell').forEach((cell,i)=>{
   const appear=i===0?1:clamp(growth*31-i+1);
   cell.style.opacity=appear;
   const x=Number(cell.dataset.x)*growth,y=Number(cell.dataset.y)*growth;
   cell.style.transform=`translate(${x}px,${y+((i%4===0)?invasion*180:0)}px)`;
  });
  track.querySelector('.growth-stop').style.opacity=index===11?1:0;
  track.querySelector('.stop-failed').style.opacity=index===11?(reduced?1:clamp(phase/.6)):0;
  track.querySelector('.cancer-sequence').style.opacity=index===10?1:.2;
  track.querySelector('.tissue-boundary').style.opacity=index===13?1:0;

 };
 const schedule=()=>{if(!queued){queued=true;requestAnimationFrame(draw);}};
 addEventListener('scroll',schedule,{passive:true});addEventListener('resize',schedule);
 new MutationObserver(schedule).observe(document.documentElement,{attributes:true,attributeFilter:['class']});
 matchMedia('(prefers-reduced-motion: reduce)').addEventListener('change',schedule);
 draw();
 });
})();

(() => {
 const workshop=document.querySelector('.base-workshop');if(!workshop)return;
 const pairs={A:['T','Adenina + timina',2],T:['A','Timina + adenina',2],G:['C','Guanina + citosina',3],C:['G','Citosina + guanina',3]};
 workshop.querySelectorAll('[data-base]').forEach(button=>button.addEventListener('click',()=>{
  const base=button.dataset.base,[partner,names,count]=pairs[base];
  workshop.querySelectorAll('[data-base]').forEach(b=>b.setAttribute('aria-pressed',String(b===button)));
  workshop.querySelector('.base-selected').textContent=base;
  workshop.querySelector('.base-partner').textContent=partner;
  workshop.querySelector('.base-bonds path').setAttribute('d',count===2?'M478 156H522M478 184H522':'M478 150H522M478 170H522M478 190H522');
  workshop.querySelector('.base-feedback').textContent=`${names}. ${base}–${partner}: ${count===2?'duas':'três'} ligações de hidrogénio entre as bases.`;
  workshop.querySelector('svg').setAttribute('aria-label',`Nucleótido com fosfato, açúcar e base ${base}, emparelhada com ${partner}`);
 }));
})();

(() => {
 const block=document.querySelector('.protein-explainer');if(!block)return;
 const svg=block.querySelector('.molecular-stage'),ns='http://www.w3.org/2000/svg';
 const clamp=n=>Math.max(0,Math.min(1,n)),smooth=n=>{n=clamp(n);return n*n*(3-2*n);};
 const pairGroup=svg.querySelector('.mol-pairs'),baseGroup=svg.querySelector('.mol-rna-bases'),protein=svg.querySelector('.mol-protein');
 const make=(tag,parent,attrs)=>{const el=document.createElementNS(ns,tag);Object.entries(attrs).forEach(([k,v])=>el.setAttribute(k,v));parent.append(el);return el;};
 const pairs=Array.from({length:26},(_,i)=>make('path',pairGroup,{stroke:i%2?'#cca780':'#91bfb5','stroke-width':4,fill:'none'}));
 const letters=Array.from({length:18},(_,i)=>{const el=make('text',baseGroup,{'text-anchor':'middle',fill:'#ffdda3','font-size':16});el.textContent='AUGGCUUACGAGAACUGC'[i];return el;});
 const beads=Array.from({length:12},()=>make('circle',protein,{r:10,fill:'url(#molAmino)',stroke:'#efd2a2','stroke-width':1}));
 const articles=[...block.querySelectorAll('[data-protein-step]')];
 const captions=['O ADN abre localmente; as cadeias não são cortadas.','A ARN polimerase constrói a cópia.','O ARN processado atravessa um poro nuclear.','ARN de transferência traz aminoácidos ao ribossoma.'];
 const render=()=>{
  const line=innerHeight*(innerWidth<=680?.82:.65),starts=articles.map(a=>a.querySelector('h3').getBoundingClientRect().top);
  let step=0;starts.forEach((y,i)=>{if(y<=line)step=i;});
  const span=step<3?starts[step+1]-starts[step]:articles[step].getBoundingClientRect().height;
  let phase=clamp((line-starts[step])/span);
  const reduced=document.documentElement.classList.contains('reduce-motion')||matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(reduced)phase=1;
  const opening=step===0?smooth(phase/.7):step===1?1:step===2?1-smooth(phase/.2):0;
  const copying=step<1?0:step===1?clamp(phase/.8):1;
  const exit=step<2?0:step===2?smooth(phase/.8):1;
  const translation=step<3?0:clamp(phase/.8);
  const center=step===1?210+copying*200:step>=2?410:210;
  let left='',right='';const points=[];
  for(let i=0;i<101;i++){
   const y=145+i*3.6,wave=Math.sin(i/100*Math.PI*5)*42;
   const bubble=opening*Math.exp(-Math.pow((y-center)/48,2));
   const x1=245+wave*(1-bubble)-65*bubble,x2=245-wave*(1-bubble)+65*bubble;
   left+=`${i?'L':'M'}${x1},${y} `;right+=`${i?'L':'M'}${x2},${y} `;points.push([x1,x2,y,bubble]);
  }
  svg.querySelector('.left').setAttribute('d',left);svg.querySelector('.right').setAttribute('d',right);
  pairs.forEach((el,i)=>{const [x1,x2,y,bubble]=points[i*4];el.setAttribute('d',`M${x1} ${y}L${x2} ${y}`);el.style.opacity=1-bubble;});
  const polymerase=svg.querySelector('.mol-polymerase');polymerase.setAttribute('transform',`translate(245 ${center})`);polymerase.style.opacity=step===1?1:0;
  const rnaPoints=Array.from({length:18},(_,i)=>{const u=i/17;const travel=clamp(exit*1.6-(1-u)*.6);const a=smooth(travel*2),b=smooth((travel-.5)*2);return [(285+u*80)*(1-a)+434*a+(475+u*245-434)*b,(205+u*210)*(1-a)+326*a+24*b];});
  let rna='';rnaPoints.forEach(([x,y],i)=>{if(i/18<=copying)rna+=`${i?'L':'M'}${x} ${y} `;letters[i].setAttribute('x',x);letters[i].setAttribute('y',y-12);letters[i].style.opacity=copying>i/18?1:0;});
  svg.querySelector('.mol-rna').setAttribute('d',rna);svg.querySelector('.mol-rna').style.opacity=step>=1?1:0;
  svg.querySelector('.mol-rna-label').style.opacity=exit;svg.querySelector('.mol-pore-label').style.opacity=step===2?1:0;
  const rx=500+translation*165,ry=350;
  const ribo=svg.querySelector('.mol-ribosome');ribo.setAttribute('transform',`translate(${rx} ${ry})`);ribo.style.opacity=exit;
  const transfer=svg.querySelector('.mol-transfer');transfer.setAttribute('transform',`translate(${rx+30} ${ry-20-(1-(translation*6%1))*90})`);transfer.style.opacity=step===3&&translation<1?1:0;
  let chain='';beads.forEach((el,i)=>{const visible=translation*12>i;const x=rx-10+Math.sin(i*.7)*24,y=ry-65-i*16;el.setAttribute('cx',x);el.setAttribute('cy',y);el.style.opacity=visible?1:0;if(visible)chain+=`${i?'L':'M'}${x} ${y}`;});svg.querySelector('.mol-protein-link').setAttribute('d',chain);
  block.querySelector('.protein-caption').textContent=captions[step];block.querySelectorAll('[data-protein-go]').forEach(b=>b.setAttribute('aria-pressed',String(Number(b.dataset.proteinGo)===step)));
 };
 block.querySelectorAll('[data-protein-go]').forEach(b=>b.addEventListener('click',()=>articles[Number(b.dataset.proteinGo)].scrollIntoView({behavior:'smooth',block:'start'})));
 let queued=false;const schedule=()=>{if(!queued){queued=true;requestAnimationFrame(()=>{queued=false;render();});}};
 addEventListener('scroll',schedule,{passive:true});addEventListener('resize',schedule);new MutationObserver(schedule).observe(document.documentElement,{attributes:true,attributeFilter:['class']});render();
 block.closest('details')?.addEventListener('toggle',schedule);
 const compare=document.querySelector('.division-compare');if(!compare)return;
 compare.querySelectorAll('.division-dots').forEach(panel=>{const count=panel.classList.contains('altered')?30:6;for(let i=0;i<count;i++){const dot=document.createElement('i');dot.style.setProperty('--x',`${12+(i%5)*16}%`);dot.style.setProperty('--y',`${12+Math.floor(i/5)*13}%`);dot.style.setProperty('--delay',`${i*.12}s`);panel.append(dot);}});
 new IntersectionObserver(entries=>entries.forEach(e=>{if(e.isIntersecting)compare.classList.add('is-playing');}),{threshold:.4}).observe(compare);
 compare.querySelector('button').addEventListener('click',()=>{compare.classList.remove('is-playing');setTimeout(()=>compare.classList.add('is-playing'),450);});
})();

(() => {
 const story=document.querySelector('.cancer-story');if(!story)return;
 const svg=story.querySelector('svg'),ns='http://www.w3.org/2000/svg',clamp=x=>Math.max(0,Math.min(1,x));
 const ease=x=>{x=clamp(x);return x*x*(3-2*x);};
 const make=(tag,parent,attrs)=>{const el=document.createElementNS(ns,tag);Object.entries(attrs).forEach(([k,v])=>el.setAttribute(k,v));parent.append(el);return el;};
 const descendants=Array.from({length:31},(_,i)=>{const g=make('g',svg.querySelector('.cc-lineage'),{});make('ellipse',g,{rx:33,ry:29,fill:'url(#ccChanged)',stroke:'#d4aaa0','stroke-width':2});make('circle',g,{r:12,fill:'url(#ccNucleus)'});make('path',g,{d:'m-7-3 7-4 7 9',fill:'none',stroke:'#ffd09b','stroke-width':3});return g;});
 const steps=[...story.querySelectorAll('[data-cancer-step]')];
 let queued=false;
 function draw(){queued=false;const reduced=document.documentElement.classList.contains('reduce-motion')||matchMedia('(prefers-reduced-motion: reduce)').matches;
 const line=innerHeight*(innerWidth<=680?.82:.65),tops=steps.map(s=>s.querySelector('h3').getBoundingClientRect().top);let step=0;tops.forEach((y,i)=>{if(y<=line)step=i;});
 const span=step<5?tops[step+1]-tops[step]:steps[step].getBoundingClientRect().height;
 const phase=reduced?1:clamp((line-tops[step])/Math.max(1,span));
 const mutation=step===1?ease(phase/.55):step>1?1:0;
 const failure=step===2?ease(phase/.6):step>2?1:0;
 const growth=step===3?clamp(phase/.8):step>3?1:0;
 const invasion=step===4?ease(phase/.8):step>4?1:0;
 const spread=step===5?clamp(phase/.8):0;
 const main=svg.querySelector('.cc-main');const scale=1.6-.9*growth;
 main.setAttribute('transform',`translate(400 ${240+growth*20}) scale(${scale})`);
 svg.querySelector('.cc-membrane').setAttribute('fill',mutation>.4?'url(#ccChanged)':'url(#ccCell)');
 svg.querySelector('.cc-mutation').style.opacity=mutation;
 svg.querySelector('.cc-dna-inset').style.opacity=step===1?1:0;
 svg.querySelector('.cc-code').textContent=mutation>.5?'A · T · A · C':'A · T · G · C';
 svg.querySelector('.cc-control-label').textContent=failure>.5?'Sinais de paragem ignorados':'Divisão sob controlo';
 svg.querySelector('.cc-stop-cross').style.opacity=failure;
 descendants.forEach((cell,i)=>{
 const generation=Math.floor(Math.log2(i+2)),within=i-(2**generation-2),count=2**generation;
 const birth=clamp(growth*5-(generation-1));
 const angle=(i+1)*2.399963,r=50+Math.sqrt(i)*23;
 const x=Math.cos(angle)*r,y=Math.sin(angle)*r*.7;
 const parentX=x*.45,parentY=y*.45;
 const separation=ease(birth);
 const invade=i%5===0?invasion*(165+Math.max(0,-y)):0;
 cell.setAttribute('transform',`translate(${400+parentX+(x-parentX)*separation} ${260+parentY+(y-parentY)*separation+invade}) scale(${.2+.8*separation})`);
 cell.style.opacity=birth;
 });
 svg.querySelector('.cc-neighbours').style.opacity=.65-growth*.3;
 svg.querySelector('.cc-boundary').style.opacity=step>=3?1:0;
 svg.querySelector('.cc-vessel').style.opacity=step>=5?1:0;
 const traveler=svg.querySelector('.cc-traveller');let x=400,y=430;
 if(spread<.3)y=430+103*(spread/.3);else if(spread<.7){x=400+300*((spread-.3)/.4);y=533;}else{x=700;y=533-413*((spread-.7)/.3);}
 traveler.setAttribute('transform',`translate(${x} ${y})`);traveler.style.opacity=step===5?1:0;
 svg.querySelector('.cc-destination').style.opacity=clamp((spread-.7)/.3);
 story.querySelector('.cancer-caption').textContent=steps[step].dataset.caption;
 story.querySelectorAll('[data-cancer-go]').forEach(b=>b.setAttribute('aria-pressed',String(Number(b.dataset.cancerGo)===step)));
 }
 const schedule=()=>{if(!queued){queued=true;requestAnimationFrame(draw);}};
 story.querySelectorAll('[data-cancer-go]').forEach(b=>b.addEventListener('click',()=>steps[Number(b.dataset.cancerGo)].querySelector('h3').scrollIntoView({behavior:document.documentElement.classList.contains('reduce-motion')?'instant':'smooth',block:'start'})));
 addEventListener('scroll',schedule,{passive:true});addEventListener('resize',schedule);new MutationObserver(schedule).observe(document.documentElement,{attributes:true,attributeFilter:['class']});matchMedia('(prefers-reduced-motion: reduce)').addEventListener('change',schedule);draw();
})();

// Two replications: damaged G recruits A; that A later templates T.
(() => {
 const root=document.querySelector('.guanine-story');if(!root)return;
 const articles=[...root.querySelectorAll('[data-guanine-step]')],svg=root.querySelector('svg');
 const q=s=>svg.querySelector(s),clamp=x=>Math.max(0,Math.min(1,x)),ease=x=>{x=clamp(x);return x*x*(3-2*x);};
 const media=matchMedia('(prefers-reduced-motion: reduce)');
 const reduced=()=>media.matches||document.documentElement.classList.contains('reduce-motion');
 const opacity=(s,v)=>q(s).style.opacity=v;
 let queued=false;
 function draw(){queued=false;
  const line=innerHeight*(innerWidth<=680?.82:.65),tops=articles.map(a=>a.querySelector('h4').getBoundingClientRect().top);
  let step=0;tops.forEach((y,i)=>{if(y<=line)step=i;});
  const span=step<3?tops[step+1]-tops[step]:articles[step].offsetHeight;
  const phase=reduced()?1:clamp((line-tops[step])/Math.max(1,span));
  const damage=step===1?ease(phase/.18):step>1?1:0;
  const wrong=step===1?ease((phase-.18)/.35):step>1?1:0;
  const copy=step===2?ease(phase/.5):step>2?1:0;
  opacity('.gu-oxidation',damage);opacity('.gu-star',damage);opacity('.gu-c',1-wrong);
  q('.gu-c').setAttribute('transform',`translate(${wrong*90} ${-wrong*60})`);
  opacity('.gu-a',wrong);q('.gu-a').setAttribute('transform',`translate(${(1-wrong)*95} ${(1-wrong)*50})`);
  opacity('.gu-error',wrong*(1-copy));
  // Keep A at the same position as it becomes the template; remove the damaged strand.
  opacity('.gu-original',1);opacity('.gu-left',1-ease(copy*2));
  opacity('.gu-a',wrong*(1-ease((copy-.5)*2)));opacity('.gu-copy',ease((copy-.5)*2));
  q('.gu-left').setAttribute('transform',`translate(${-copy*110} 0)`);
  q('.gu-t').setAttribute('transform',`translate(${-100*(1-copy)} 0)`);
  const labels=['Par original','Primeira cópia · possível erro','Cópia posterior · A serve de molde','Uma das cópias conserva T–A'];
  q('.gu-scene-title').textContent=labels[step];
  q('.gu-bottom').textContent=step===0?'Guanina · Citosina':step===1?'G* permanece guanina danificada':step===2?'A emparelha agora com T':'Antes: G–C → Depois: T–A';
  root.querySelector('.guanine-caption').textContent=['O par habitual é G–C.','A guanina alterada pode levar à entrada de A em vez de C.','Se escapar à reparação, o erro pode ficar fixado numa cópia posterior.','Uma mutação não significa, por si só, que vá surgir cancro.'][step];
  root.querySelectorAll('[data-guanine-go]').forEach(b=>b.setAttribute('aria-pressed',String(+b.dataset.guanineGo===step)));
  root.dataset.step=step;
 }
 const schedule=()=>{if(!queued){queued=true;requestAnimationFrame(draw);}};
 root.querySelectorAll('[data-guanine-go]').forEach(b=>b.addEventListener('click',()=>articles[+b.dataset.guanineGo].querySelector('h4').scrollIntoView({behavior:reduced()?'instant':'smooth',block:'start'})));
 addEventListener('scroll',schedule,{passive:true});addEventListener('resize',schedule);media.addEventListener('change',schedule);new MutationObserver(schedule).observe(document.documentElement,{attributes:true,attributeFilter:['class']});draw();
})();

// Keep the heat examples together with the heat tab.
(() => {
 const examples=document.querySelector('.heat-examples'),strip=document.querySelector('.skin-strip');
 document.querySelectorAll('[data-hazard]').forEach(b=>b.addEventListener('click',()=>{const heat=b.dataset.hazard==='heat';if(examples)examples.hidden=!heat;if(strip)strip.hidden=!heat;}));
 const observer=new IntersectionObserver(entries=>entries.forEach(e=>e.target.classList.toggle('is-seen',e.isIntersecting)),{threshold:.2});
 document.querySelectorAll('.fn-card').forEach(card=>observer.observe(card));
})();

// Late effects: reversible scroll-driven light propagation and cell division.
(() => {
 const diagrams=[...document.querySelectorAll('.late-diagram')];
 if(diagrams.length!==4)return;
 const ns='http://www.w3.org/2000/svg',clamp=x=>Math.max(0,Math.min(1,x));
 const make=(tag,attrs,parent)=>{const el=document.createElementNS(ns,tag);Object.entries(attrs).forEach(([k,v])=>el.setAttribute(k,v));parent.append(el);return el;};
 const eyes=diagrams.slice(2).map((svg,index)=>{
  const old=svg.querySelector('g[stroke="#f1cf84"]');old.remove();
  const layer=make('g',{'aria-hidden':'true'},svg);
  return [100,125,150].map((y,i)=>{
   const end=index?[[355,45],[355,130],[355,215]][i]:[365,130];
   const d=`M12 ${y}H175L${end[0]} ${end[1]}`;
   make('path',{d,fill:'none',stroke:'#f1cf84','stroke-width':2,opacity:.12},layer);
   const path=make('path',{d,fill:'none',stroke:'#f1cf84','stroke-width':3,'stroke-linecap':'round'},layer);
   const dot=make('circle',{r:4,fill:'#fff0bc'},layer);
   return {path,dot,length:path.getTotalLength()};
  });
 });
 const tumor=diagrams[1];
 tumor.querySelectorAll('circle[fill="#a77592"],circle[fill="#523b62"]').forEach(c=>c.remove());
 const layer=make('g',{'aria-hidden':'true'},tumor);
 const positions=[[[240,115]],[[213,115],[267,115]],[[213,88],[213,142],[267,88],[267,142]],[[193,92],[224,70],[200,137],[230,157],[259,72],[291,98],[259,150],[287,138]]];
 const cells=Array.from({length:8},()=>{const g=make('g',{},layer);make('circle',{r:23,fill:'#a77592',stroke:'#edc0d7','stroke-width':2},g);make('circle',{r:9,fill:'#523b62'},g);return g;});
 const media=matchMedia('(prefers-reduced-motion: reduce)');
 const progress=svg=>clamp((innerHeight*.87-svg.getBoundingClientRect().top)/(innerHeight*.52));
 let queued=false;
 const draw=()=>{
  queued=false;const reduced=media.matches||document.documentElement.classList.contains('reduce-motion');
  eyes.forEach((rays,i)=>{const p=reduced?1:progress(diagrams[i+2]);rays.forEach(({path,dot,length})=>{path.style.strokeDasharray=`${length}`;path.style.strokeDashoffset=`${length*(1-p)}`;const point=path.getPointAtLength(length*p);dot.setAttribute('cx',point.x);dot.setAttribute('cy',point.y);dot.style.opacity=p>0&&p<1?'1':'0';});});
  const p=reduced?1:progress(tumor),step=Math.min(2,Math.floor(p*3)),t=clamp(p*3-step),smooth=t*t*(3-2*t),parents=positions[step],children=positions[step+1];
  cells.forEach((g,i)=>{g.style.display=i<children.length?'':'none';if(i>=children.length)return;const a=parents[Math.floor(i/2)],b=children[i];const x=a[0]+(b[0]-a[0])*smooth,y=a[1]+(b[1]-a[1])*smooth;g.setAttribute('transform',`translate(${x} ${y}) scale(${1-.12*Math.sin(Math.PI*t)})`);});
 };
 const schedule=()=>{if(!queued){queued=true;requestAnimationFrame(draw);}};
 addEventListener('scroll',schedule,{passive:true});addEventListener('resize',schedule);media.addEventListener('change',schedule);
 new MutationObserver(schedule).observe(document.documentElement,{attributes:true,attributeFilter:['class']});draw();
})();
