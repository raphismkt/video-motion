// Motor do estilo Glossy 9:16. Uma timeline pausada; tudo depende so do tempo.
const M=gsap.timeline({paused:true}),$=s=>gsap.utils.toArray(s);
const Z=(s,a,b,t,d=.7,e="power3.out")=>M.fromTo(s,a,{...b,duration:d,ease:e,immediateRender:false},t);
// scenes([[inicio,fim],...]): corte em chicote de camera, com desfoque na saida e na entrada
const DIRS=[[0,-1],[-1,0],[0,-1],[1,0],[0,1]];
let SC=[];
const scenes=list=>{SC=list;list.forEach(([a,b],i)=>{const s="#s"+(i+1),w=s+" .wd",[dx,dy]=DIRS[i%5],last=i==list.length-1;M.set(s,{visibility:"visible"},a);if(!last)M.set(s,{visibility:"hidden"},b);
 if(i){const[px,py]=DIRS[(i-1)%5];Z(w,{x:-px*760,y:-py*1000,filter:"blur(26px)",scale:1.12},{x:0,y:0,filter:"blur(0px)",scale:1},a,.55,"power4.out")}
 M.to(w,{scale:1.055,duration:Math.max(.2,b-a-.75),ease:"none"},a+(i?.55:0));
 if(!last)M.to(w,{x:dx*620,y:dy*820,filter:"blur(24px)",duration:.2,ease:"power3.in"},b-.2)});
 // objetos sem id: entram pelo canto, desfocados, e seguem derivando
 $(".ob").forEach(o=>{if(o.id)return;const i=+o.closest(".sc").id.slice(1)-1,[a,b]=SC[i],k=parseFloat(o.style.left)<300?-1:1;if(!i)gsap.set(o,{opacity:1});Z(o,{opacity:i?0:1,x:k*(i?420:100),y:k*(i?200:60),scale:i?1.25:1},{opacity:1,x:0,y:0,scale:1},a+(i?.12:0),1,"power4.out");M.to(o,{x:k*46,y:k*38,duration:Math.max(.5,b-a-1.1),ease:"none"},a+1.13)})};
// say(id, inicioDaFala, fimDaFala, saida?): palavra por palavra, de borrada para nitida
const say=(id,a,b,out)=>{const w=$("#"+id+" .w"),sp=Math.max(.05,(b-a)*.8/w.length);w.forEach((e,i)=>Z(e,{opacity:0,y:44,x:14,rotation:4,filter:"blur(16px)"},{opacity:1,y:0,x:0,rotation:0,filter:"blur(0px)"},a+i*sp-.05,.5));if(out)M.to("#"+id,{opacity:0,y:-50,filter:"blur(14px)",duration:.22,ease:"power2.in"},out-.2)};
const pop=(s,t,from={},d=.75)=>Z(s,{opacity:0,scale:.5,y:80,rotation:-8,...from},{opacity:1,scale:1,y:0,rotation:0},t,d,"back.out(1.5)");
const rise=(s,t)=>Z(s,{opacity:0,y:260,rotationX:-50,filter:"blur(12px)"},{opacity:1,y:0,rotationX:0,filter:"blur(0px)"},t,.75);
const tilt=(s,t,d=3)=>Z(s,{rotationY:-26,rotationX:14,rotationZ:-10},{rotationY:12,rotationX:4,rotationZ:-4},t,d,"power2.out");
const ringTo=(id,t,to=100,d=1.2,e="power2.inOut")=>{gsap.set("#"+id+" circle",{strokeDasharray:"0 200"});M.set("#"+id,{opacity:1},t).to("#"+id+" circle",{strokeDasharray:to+" 200",duration:d,ease:e},t)};
const click=(s,t)=>M.to(s,{scale:.82,duration:.09,yoyo:true,repeat:1,transformOrigin:"40% 10%"},t);
const fly=(s,t,x=420,y=480,d=.6)=>M.set(s,{opacity:1},t).fromTo(s,{x,y},{x:0,y:0,duration:d,ease:"power3.out",immediateRender:false},t);
const check=(p,t)=>{M.to(`#${p}k`,{backgroundColor:getComputedStyle(document.documentElement).getPropertyValue("--b").trim(),duration:.12},t);Z(`#${p}k svg`,{opacity:0,scale:.2},{opacity:1,scale:1},t,.4,"back.out(2.2)")};
// rabisco a mao: 3 tracos parecidos que se alternam 7x por segundo
const SK=$(".scr").map((s,q)=>{let sd=q*77+91;const R=()=>(sd=(sd*16807)%2147483647)/2147483647-.5;return{s,p:s.querySelector("path"),k:{v:0},v:[0,1,2].map(()=>s.dataset.d.replace(/-?\d+(\.\d+)?/g,n=>(+n+R()*5).toFixed(1)))}});
const draw=(id,t,d=.5)=>{const k=SK.find(q=>q.s.id==id);M.set("#"+id,{opacity:1},t).fromTo(k.k,{v:0},{v:1,duration:d,ease:"power2.inOut",immediateRender:false},t)};
const count=(id,t,d,a,b,suf="%")=>{const n={v:a},e=document.getElementById(id);M.fromTo(n,{v:a},{v:b,duration:d,ease:"power1.in",immediateRender:false,onUpdate:()=>e.textContent=Math.round(n.v)+suf},t)};
// type(id,[[tempo,"texto"],...]): apaga e digita, um estado por tecla
const TY=[],type=(id,states)=>TY.push({e:document.getElementById(id),z:document.getElementById(id).textContent,states});
const N=50,C=10,OB=$(".ob");OB.forEach(o=>{o.style.backgroundImage=`url(assets/o_${o.dataset.n}.webp)`;o.style.backgroundSize=`${C*100}% ${N/C*100}%`});
// finish(duracao, mapa?): mapa=[[tempoNovo,tempoAntigo],...] ressincroniza o filme pronto com outra narracao
const finish=(dur,map)=>{const end=map?map.at(-1)[1]:dur,tick=()=>{const t=M.time(),b=Math.floor(t*7)%3;
 OB.forEach(o=>{const f=Math.floor(((t*+o.dataset.sp+ +o.dataset.ph)%1)*N);o.style.backgroundPosition=`${f%C/(C-1)*100}% ${Math.floor(f/C)/(N/C-1)*100}%`});
 SK.forEach(k=>{k.p.setAttribute("d",k.v[b]);const L=k.p.getTotalLength();k.p.style.strokeDasharray=L*k.k.v+" "+L*2});
 TY.forEach(y=>{let s=y.z;y.states.forEach(([a,x])=>{if(t>=a)s=x});y.e.textContent=s});$(".car").forEach(c=>c.style.opacity=t%.9<.5?1:0)};
 M.to({},{duration:end},0);M.eventCallback("onUpdate",tick);tick(); // depois dos filhos: previa e render iguais
 let out=M;
 if(map){out=gsap.timeline({paused:true});map.slice(1).forEach((k,i)=>out.fromTo(M,{time:map[i][1]},{time:k[1],duration:k[0]-map[i][0],ease:"none",immediateRender:false},map[i][0]))}
 window.__timelines=window.__timelines||{};window.__timelines.main=out;window.seek=t=>out.time(t)};
