/* Iceberg assistant: text chat with an ElevenLabs agent, opened only on request. */
(function(){'use strict';
var box=document.getElementById('ai');if(!box)return;
var $=function(s,c){return(c||document).querySelector(s)},$$=function(s,c){return[].slice.call((c||document).querySelectorAll(s))};
var log=$('.ai-log',box),form=$('.ai-f',box),q=$('#ai-q'),send=$('button',form),openers=$$('.ai-open'),fab=$('.ai-fab');
var AGENT=box.dataset.agent,OFFER=box.dataset.offer,KEY='iceberg-ai',mobile=matchMedia('(max-width:720px)');
var hist=[],ws=null,ready=null,busy=false,cur=null,curText='',timer=0,lastOpener=null;
try{hist=JSON.parse(sessionStorage.getItem(KEY)||'[]')}catch(e){}

function save(){try{sessionStorage.setItem(KEY,JSON.stringify(hist.slice(-30)))}catch(e){}}
function esc(t){return t.replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function fmt(t){
 t=esc(t.replace(/\*\*?/g,''));
 t=t.replace(/(?:\+41\s?|0)(\d{2})\s?(\d{3})\s?(\d{2})\s?(\d{2})/g,function(m,a,b,c,d){return'<a href="tel:+41'+a+b+c+d+'">0'+a+' '+b+' '+c+' '+d+'</a>'});
 t=t.replace(/[\w.+-]+@[\w-]+\.[\w.]+\w/g,function(m){return'<a href="mailto:'+m+'">'+m+'</a>'});
 t=t.replace(/(«\s?)?(Demander une offre|formulaire de (?:contact|demande)|formulaire)(\s?»)?/i,function(m){return'<a href="'+OFFER+'" data-close>'+m+'</a>'});
 return t}
function bubble(r,t){var p=document.createElement('p');p.className='ai-m '+(r==='u'?'ai-u-m':'ai-a');if(r==='u')p.textContent=t;else p.innerHTML=fmt(t);log.appendChild(p);return p}
function down(){log.scrollTop=log.scrollHeight}
function render(){if(!hist.length)return;var sg=$('.ai-sg',log);if(sg)sg.remove();hist.forEach(function(m){bubble(m.r,m.t)});down()}
render();

/* open / close */
function setOpen(o,from){
 box.classList.toggle('open',o);box.inert=!o;document.documentElement.classList.toggle('ai-on',o);
 openers.forEach(function(b){b.setAttribute('aria-expanded',o)});
 if(o){lastOpener=from||fab;var wa=document.getElementById('wa');if(wa&&wa.classList.contains('open'))$('.wa-fab').click();
  if(mobile.matches)document.body.style.overflow='hidden';else setTimeout(function(){q.focus()},60);fit();down()}
 else{document.body.style.overflow='';if(lastOpener&&lastOpener.offsetParent)lastOpener.focus()}
}
openers.forEach(function(b){b.addEventListener('click',function(e){e.stopPropagation();setOpen(!box.classList.contains('open'),b)})});
var wf=$('.wa-fab');if(wf)wf.addEventListener('click',function(){if(box.classList.contains('open'))setOpen(false)});
$('.ai-x',box).addEventListener('click',function(){setOpen(false)});
addEventListener('keydown',function(e){if(e.key==='Escape'&&box.classList.contains('open'))setOpen(false)});
log.addEventListener('click',function(e){var a=e.target.closest('[data-close]');if(a)setOpen(false);var s=e.target.closest('.ai-sg button');if(s)ask(s.textContent)});

/* keep the panel above the on-screen keyboard on phones */
var vv=window.visualViewport;
function fit(){if(!vv||!mobile.matches){box.style.height='';box.style.top='';return}box.style.height=vv.height+'px';box.style.top=vv.offsetTop+'px';down()}
if(vv){vv.addEventListener('resize',fit);vv.addEventListener('scroll',fit)}

/* input */
function grow(){q.style.height='auto';q.style.height=Math.min(q.scrollHeight,120)+'px';send.disabled=busy||!q.value.trim()}
q.addEventListener('input',grow);grow();
q.addEventListener('keydown',function(e){if(e.key==='Enter'&&!e.shiftKey&&!e.isComposing){e.preventDefault();form.requestSubmit?form.requestSubmit():form.dispatchEvent(new Event('submit',{cancelable:true}))}});
form.addEventListener('submit',function(e){e.preventDefault();var t=q.value.trim();if(t&&!busy){q.value='';grow();ask(t)}});

/* connection: opened on the first question only */
function connect(){
 if(ready)return ready;
 ready=new Promise(function(res,rej){
  var s;try{s=new WebSocket('wss://api.elevenlabs.io/v1/convai/conversation?agent_id='+AGENT)}catch(e){rej(e);return}
  var ok=false;
  s.onopen=function(){s.send(JSON.stringify({type:'conversation_initiation_client_data',conversation_config_override:{conversation:{text_only:true}}}))};
  s.onmessage=function(ev){var m;try{m=JSON.parse(ev.data)}catch(e){return}
   if(m.type==='ping'){s.send(JSON.stringify({type:'pong',event_id:m.ping_event.event_id}));return}
   if(m.type==='conversation_initiation_metadata'){ok=true;ws=s;
    var prev=hist.slice(0,-1).slice(-10);
    if(prev.length)s.send(JSON.stringify({type:'contextual_update',text:'Échanges précédents avec ce visiteur sur le site :\n'+prev.map(function(x){return(x.r==='u'?'Visiteur : ':'Assistant : ')+x.t}).join('\n')}));
    res(s);return}
   if(m.type==='agent_chat_response_part'){var p=m.text_response_part;if(p&&p.type==='delta'&&cur){curText+=p.text;cur.classList.remove('ai-wait');cur.innerHTML=fmt(curText);down()}return}
   if(m.type==='agent_response'){done(m.agent_response_event.agent_response)}
  };
  s.onerror=function(){};
  s.onclose=function(){ws=null;ready=null;if(!ok)rej(new Error('closed'));else if(busy)fail()};
 });
 return ready;
}
function ask(t){
 if(busy)return;busy=true;send.disabled=true;
 var sg=$('.ai-sg',log);if(sg)sg.remove();
 bubble('u',t);hist.push({r:'u',t:t});save();
 cur=bubble('a','');cur.classList.add('ai-wait');cur.innerHTML='<span class="ai-dots" aria-label="Réponse en cours"><i></i><i></i><i></i></span>';curText='';down();
 clearTimeout(timer);timer=setTimeout(fail,20000);
 connect().then(function(s){s.send(JSON.stringify({type:'user_message',text:t}))},function(){fail()});
}
function done(t){
 if(!busy)return;clearTimeout(timer);t=(t||curText).trim();
 if(!t){fail();return}
 cur.classList.remove('ai-wait');cur.innerHTML=fmt(t);hist.push({r:'a',t:t});save();
 busy=false;cur=null;grow();down();
}
function fail(){
 if(!busy)return;clearTimeout(timer);
 cur.classList.remove('ai-wait');cur.classList.add('ai-e');
 cur.innerHTML=fmt('Je ne peux pas répondre pour le moment. Appelez-nous au 021 626 11 11 ou, en urgence, au 079 726 11 11.');
 busy=false;cur=null;grow();down();
 if(ws){try{ws.close()}catch(e){}}ws=null;ready=null;
}
})();
