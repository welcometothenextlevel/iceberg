(function(){'use strict';
var $=function(s,c){return(c||document).querySelector(s)},$$=function(s,c){return[].slice.call((c||document).querySelectorAll(s))};
var root=document.documentElement,reduce=matchMedia('(prefers-reduced-motion:reduce)').matches;
var top=$('.top');function sc(){top.classList.toggle('sc',scrollY>8)}addEventListener('scroll',sc,{passive:true});sc();
/* menu */
var menu=$('#menu'),bg=$('.burger');function ms(o){menu.classList.toggle('on',o);menu.inert=!o;bg.setAttribute('aria-expanded',o);bg.setAttribute('aria-label',o?'Fermer le menu':'Menu');bg.innerHTML=o?'<svg class="ic" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6 6 18"/></svg>':'<svg class="ic" viewBox="0 0 24 24"><path d="M3 7h18M3 12h18M3 17h18"/></svg>';document.body.style.overflow=o?'hidden':''}
bg.onclick=function(){ms(!menu.classList.contains('on'))};$$('a',menu).forEach(function(a){a.addEventListener('click',function(){ms(false)})});
/* opening status, Swiss time */
try{var p={};new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/Zurich',weekday:'short',hour:'2-digit',minute:'2-digit',hour12:false}).formatToParts(new Date()).forEach(function(x){p[x.type]=x.value});
 var m=(+p.hour%24)*60+ +p.minute,d=p.weekday,e=d==='Fri'?990:1080,t='Bureau fermé, dépannage 24h/24 au 079 726 11 11';
 if(!/Sat|Sun/.test(d)){if(m>=450&&m<720)t='Ouvert jusqu’à 12h00';else if(m>=810&&m<e)t='Ouvert jusqu’à '+(e===990?'16h30':'18h00');else if(m>=720&&m<810)t='Pause, réouverture à 13h30'}
 $$('[data-status]').forEach(function(x){x.textContent=t})}catch(er){}
$$('[data-year]').forEach(function(x){x.textContent=new Date().getFullYear()});
/* WhatsApp */
var wa=$('#wa'),box=$('.wa-box'),fab=$('.wa-fab');function ws(o){wa.classList.toggle('open',o);box.inert=!o;fab.setAttribute('aria-expanded',o)}
fab.onclick=function(){ws(!wa.classList.contains('open'))};$('.wa-h button').onclick=function(){ws(false);fab.focus()};
document.addEventListener('click',function(e){if(wa.classList.contains('open')&&!wa.contains(e.target))ws(false)});
addEventListener('keydown',function(e){if(e.key==='Escape'){if(wa.classList.contains('open')){ws(false);fab.focus()}if(menu.classList.contains('on'))ms(false)}});
document.addEventListener('focusin',function(e){if(/INPUT|TEXTAREA|SELECT/.test(e.target.tagName))root.classList.add('kb')});document.addEventListener('focusout',function(){root.classList.remove('kb')});
/* lightbox */
var lb=$('.lb');
if(lb){var W=JSON.parse($('#works').textContent),w,i=0,M=$('.lb-m'),op;
 function show(){var it=w.m[i],n=w.m.length;M.innerHTML='';
  if(it.indexOf('video:')===0){var a=it.split(':'),v=document.createElement('video');v.src='assets/video/'+a[1]+'.mp4';v.poster='assets/img/'+a[2]+'.webp';v.controls=v.playsInline=v.loop=v.muted=true;v.autoplay=true;M.appendChild(v)}
  else{var g=new Image();g.src='assets/img/'+it+'.webp';g.alt=w.t+', photo '+(i+1)+' sur '+n;M.appendChild(g)}
  $('.lb-p').hidden=$('.lb-x2').hidden=n<2;$('.lb-h').textContent=w.t+', '+w.y;$('.lb-c').textContent=w.cap;$('.lb-i').textContent=n>1?(i+1)+' / '+n:'';$('.lb-l').href='https://www.instagram.com/p/'+w.ig+'/'}
 function st(d){var n=w.m.length;if(n<2)return;i=(i+d+n)%n;show()}
 $$('[data-work]').forEach(function(b){b.addEventListener('click',function(ev){ev.preventDefault();op=b;w=W[+b.dataset.work];i=0;show();lb.showModal();document.body.style.overflow='hidden'})});
 lb.addEventListener('close',function(){M.innerHTML='';document.body.style.overflow='';if(op)op.focus({preventScroll:true})});
 $('.lb-x').onclick=function(){lb.close()};$('.lb-p').onclick=function(){st(-1)};$('.lb-x2').onclick=function(){st(1)};
 lb.addEventListener('click',function(e){if(e.target===lb)lb.close()});lb.addEventListener('keydown',function(e){if(e.key==='ArrowLeft')st(-1);if(e.key==='ArrowRight')st(1)});
 var sx;M.addEventListener('touchstart',function(e){sx=e.touches[0].clientX},{passive:true});M.addEventListener('touchend',function(e){var d=e.changedTouches[0].clientX-sx;if(Math.abs(d)>45)st(d<0?1:-1)})}
/* form → e-mail or WhatsApp */
var f=$('#form');
if(f){var er=$('.err',f);$$('[data-send]',f).forEach(function(b){b.onclick=function(){var bad=$$('[required]',f).filter(function(x){return!x.value.trim()})[0],tel=f.elements['Téléphone'].value.replace(/\D/g,'');
  if(bad||tel.length<9){er.textContent=bad?'Merci de compléter le champ « '+bad.name+' ».':'Merci de vérifier le numéro de téléphone.';er.hidden=false;(bad||f.elements['Téléphone']).focus();return}er.hidden=true;
  var l=['Bonjour, je souhaite une offre.',''];new FormData(f).forEach(function(v,k){if(String(v).trim())l.push(k+' : '+v)});var t=l.join('\n');
  if(b.dataset.send==='wa')window.open('https://wa.me/41797261111?text='+encodeURIComponent(t),'_blank','noopener');else location.href='mailto:info@iceberg-sarl.ch?subject='+encodeURIComponent('Demande d’offre : '+f.elements['Prestation'].value)+'&body='+encodeURIComponent(t)}})}
/* motion */
if(reduce||!window.gsap)return;gsap.registerPlugin(ScrollTrigger);root.classList.add('gs');
$$('.ph').forEach(function(p){if(p.closest('.hero'))return;var v=$('.veil',p),im=$('img,video',p);
 gsap.timeline({scrollTrigger:{trigger:p,start:'top 88%'}}).to(v,{xPercent:112,duration:1.15,ease:'power3.inOut'}).from(im,{scale:1.12,duration:1.4,ease:'power3.out'},.3)});
$$('[data-r]').forEach(function(e){gsap.from(e,{y:26,opacity:0,duration:.9,ease:'power2.out',scrollTrigger:{trigger:e,start:'top 90%'}})});
$$('.bars i').forEach(function(e,k){gsap.from(e,{scaleX:0,duration:1.3,delay:k*.15,ease:'power3.inOut',scrollTrigger:{trigger:e,start:'top 92%'}})});
$$('.urg>.facets,.foot>.facets').forEach(function(e){gsap.from(e,{xPercent:30,opacity:0,duration:1.4,ease:'power3.out',scrollTrigger:{trigger:e.parentNode,start:'top 75%'}})});
addEventListener('load',function(){ScrollTrigger.refresh()});
})();
