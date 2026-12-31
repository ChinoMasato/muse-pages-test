const T=window.SHRINE_I18N, LANG=window.SHRINE_LANG;
const $=id=>document.getElementById(id);
let state=null, step=0, amount=5, audio=null, bgm=null, soundOn=false;
const steps=['stepTorii','stepBell','stepBow1','stepBow2','stepClap1','stepClap2','stepBowLast'];
const ASSET='../../assets/shrine-2027/';const icons=['torii-pixel.png','suzu-bell.png','miko-clean-3.png','miko-clean-3.png','suzu-bell.png','suzu-bell.png','miko-clean-3.png'].map(f=>'<img class="stepIcon" src="'+ASSET+f+'?v=v13-20261231-2329" alt="">');
async function api(a,body){if(window.__previewApi)return window.__previewApi(a,body);const r=await fetch('/shrine-api.php?a='+a,{method:body?'POST':'GET',headers:{'Content-Type':'application/json'},body:body?JSON.stringify(body):undefined});return r.json();}
function esc(s){const d=document.createElement('div');d.textContent=s;return d.innerHTML;}
function renderEma(list,mineId){const w=$('emaWall');if(!list||!list.length){w.innerHTML='<p class="note">'+esc(T.emaEmpty)+'</p>';return;}
 w.innerHTML=list.map(e=>{const n=String(e.wish||'').length;const cls=n<=14?' emaShort':n<=34?' emaMid':n>58?' emaLong':'';return '<article class="ema'+(e.id===mineId?' mine':'')+'" id="ema-'+e.id+'"><div class="emaWishText'+cls+'">'+esc(e.wish)+'</div>'+(e.name?'<div class="name">'+esc(e.name)+'</div>':'')+'<button data-report="'+e.id+'" aria-label="'+esc(T.report)+'">⚑</button></article>';}).join('');
 w.querySelectorAll('[data-report]').forEach(b=>b.onclick=async()=>{await api('report',{id:b.dataset.report});b.textContent='✓';});
 if(mineId){const el=$('ema-'+mineId);if(el)el.scrollIntoView({behavior:'smooth',block:'center'});}}
let lastOmikuji=null;
function fortuneMsg(f){return {daikichi:T.msgDaikichi,kichi:T.msgKichi,chukichi:T.msgChukichi,shokichi:T.msgShokichi,suekichi:T.msgSuekichi,kyo:T.msgKyo}[f]||T.msgKichi;}
function fortuneName(f){return {daikichi:T.fortuneDaikichi,kichi:T.fortuneKichi,chukichi:T.fortuneChukichi,shokichi:T.fortuneShokichi,suekichi:T.fortuneSuekichi,kyo:T.fortuneKyo}[f];}
function shareText(extra){const base=T.shareNewYear;const url='https://gogashare.com/'+LANG+'/shrine/';
 return (extra?base+' '+extra:base)+' '+url;}
function shareButtons(el,text){if(!el)return;const url='https://gogashare.com/'+LANG+'/shrine/';
 const enc=encodeURIComponent(text);
 el.innerHTML='<button class="shareBtn" data-share="x">X</button><button class="shareBtn" data-share="line">LINE</button><button class="shareBtn" data-share="fb">Facebook</button><button class="shareBtn" data-share="copy">🔗 '+esc(T.copyLink)+'</button><button class="shareBtn" data-share="device">📣 '+esc(T.deviceShare)+'</button>';
 el.querySelectorAll('[data-share]').forEach(b=>b.onclick=async()=>{const k=b.dataset.share;
  if(k==='x')window.open('https://twitter.com/intent/tweet?text='+enc,'_blank','noopener');
  else if(k==='line')window.open('https://social-plugins.line.me/lineit/share?url='+encodeURIComponent(url)+'&text='+enc,'_blank','noopener');
  else if(k==='fb')window.open('https://www.facebook.com/sharer/sharer.php?u='+encodeURIComponent(url),'_blank','noopener');
  else if(k==='copy'){try{await navigator.clipboard.writeText(text);}catch(e){}b.textContent='✓ '+T.copied;}
  else if(navigator.share){try{await navigator.share({title:T.title,text:text,url:url});}catch(e){}}
  else{try{await navigator.clipboard.writeText(text);}catch(e){}b.textContent='✓ '+T.copied;}});}
function comboText(o){const C=window.SHRINE_COMBO;if(!C||!o.combo)return{line:'',seed:'',count:'',title:''};
 const theme=C.themes[o.combo.theme%C.themes.length],genre=C.genres[o.combo.genre%C.genres.length],mechanic=C.mechanics[o.combo.mechanic%C.mechanics.length];
 const fill=(t)=>t.replace('{theme}',theme).replace('{genre}',genre).replace('{mechanic}',mechanic)
  .replace('{themes}',C.themes.length).replace('{genres}',C.genres.length).replace('{mechanics}',C.mechanics.length)
  .replace('{total}',(C.themes.length*C.genres.length*C.mechanics.length).toLocaleString());
 return{title:C.templates.comboTitle,line:fill(C.templates.comboLine),seed:fill(C.templates.comboSeed),count:fill(C.templates.comboCount)};}
function renderOmikuji(o){if(!o)return;lastOmikuji=o;const names=fortuneName(o.fortune);const text=fortuneMsg(o.fortune);
 const f=o.fortune;const row=(label,key)=>'<div><b>'+esc(label)+'</b><span>'+esc(T['omi_'+f+'_'+key]||'')+'</span></div>';
 const el=$('omikujiResult');el.hidden=false;el.classList.remove('tied');el.classList.add('opening');
 el.innerHTML='<div class="fortune">'+esc(names)+'</div><p class="overall"><b>'+esc(T.overallLuck)+'</b><br>'+esc(T['omi_'+f+'_overall']||text)+'</p><div class="luck">'+
  row(T.luckDev,'dev')+row(T.luckFeedback,'feedback')+row(T.luckBug,'bug')+row(T.luckFriends,'friends')+row(T.luckWaiting,'waiting')+row(T.luckLost,'lost')+'</div>'+
  '<p class="todayAdvice"><b>'+esc(T.todayAdvice)+'</b><br>'+esc(T['omi_'+f+'_today']||text)+'</p>'+
  (comboText(o).line?'<div class="combo"><b>'+esc(comboText(o).title)+'</b><p>'+esc(comboText(o).line)+'</p><p>'+esc(comboText(o).seed)+'</p><p class="comboCount">'+esc(comboText(o).count)+'</p></div>':'')+
  '<a class="bigbtn" style="text-align:center;text-decoration:none" href="/?lang='+LANG+'">'+esc(T.playToday)+'</a>'+
  (o.fortune==='kyo'?'<button class="bigbtn" id="tieBtn">'+esc(T.tieOmikuji)+'</button>':'')+
  '<div class="shareRow" id="omikujiShare"></div>';
 $('drawBtn').disabled=true;$('drawBtn').textContent=T.alreadyDrawn;
 shareButtons($('omikujiShare'),shareText(names+' '+text+' '+comboText(o).line));
 const tie=$('tieBtn');if(tie)tie.onclick=()=>{SE.wood();el.classList.add('tied');tie.disabled=true;tie.textContent=T.tiedOmikuji;};}
function setOpenUI(open){const eo=$('entryOmikujiBtn'),ee=$('entryEmaBtn');if(eo)eo.disabled=!open;if(ee)ee.disabled=!open;const w=$('entryWait');if(w)w.hidden=open;
 if(open){const jan7=new Date('2027-01-08T00:00:00+09:00');const after=Date.now()>=jan7;
  $('newYear').textContent=after?T.shrineGreeting:T.newYearTitle;$('newYearLead').hidden=after;
  const vt=$('videoTitle');if(vt)vt.textContent=T.videoTitle;}}
async function load(){state=await api('state');const open=state.open;setOpenUI(open);
 $('waiting').hidden=open;$('main').hidden=!open;
 if(!open){const tick=()=>{const ms=new Date(state.opens_at)-Date.now();if(ms<=0){load();return;}
   const s=Math.floor(ms/1000);$('countdown').textContent=Math.floor(s/3600)+':'+String(Math.floor(s/60)%60).padStart(2,'0')+':'+String(s%60).padStart(2,'0');};
  tick();setInterval(tick,1000);return;}
 $('visitors').textContent=state.visitors;$('emaCount').textContent=state.ema_count;$('offerTotal').textContent=state.offer_total+' GC';
 renderEma(state.ema);renderOmikuji(state.omikuji);shareButtons($('shareRow'),shareText(lastOmikuji?fortuneName(lastOmikuji.fortune)+' '+fortuneMsg(lastOmikuji.fortune):''));if(state.gc_ready===false)$('guestOffer').textContent=T.gcNotReady;
 if(state.balance!==null&&state.balance!==undefined)$('balance').textContent=T.balance+' '+state.balance+' GC';
 if(!state.member&&state.gc_ready!==false)$('guestOffer').textContent=T.guestOffer;
}
function ctx(){if(!audio)audio=new(window.AudioContext||window.webkitAudioContext)();if(audio.state==='suspended')audio.resume();return audio;}
function tone(f,t,d,g,type){try{const a=ctx(),o=a.createOscillator(),v=a.createGain();o.type=type||'sine';o.frequency.value=f;v.gain.setValueAtTime(g,a.currentTime+t);v.gain.exponentialRampToValueAtTime(.0001,a.currentTime+t+d);o.connect(v).connect(a.destination);o.start(a.currentTime+t);o.stop(a.currentTime+t+d);}catch(e){}}
function noise(t,d,g,f){try{const a=ctx(),b=a.createBuffer(1,a.sampleRate*d,a.sampleRate),ch=b.getChannelData(0);for(let i=0;i<ch.length;i++)ch[i]=(Math.random()*2-1)*(1-i/ch.length);
 const s=a.createBufferSource();s.buffer=b;const fl=a.createBiquadFilter();fl.type='bandpass';fl.frequency.value=f;const v=a.createGain();v.gain.value=g;s.connect(fl).connect(v).connect(a.destination);s.start(a.currentTime+t);}catch(e){}}
const SE={bell:()=>{tone(1568,0,1.6,.12);tone(2093,0,1.2,.07);tone(2637,.02,.8,.04);},
 clap:()=>{noise(0,.09,.5,1800);noise(.03,.07,.3,2400);if(navigator.vibrate)navigator.vibrate(25);},
 coin:()=>{tone(2093,0,.25,.1,'triangle');tone(2637,.07,.35,.09,'triangle');noise(0,.05,.15,5000);},
 paper:()=>{noise(0,.35,.18,3200);noise(.18,.3,.12,2400);},
 wood:()=>{tone(220,0,.16,.25,'triangle');noise(0,.06,.25,900);}};
$('soundBtn').onclick=async()=>{soundOn=!soundOn;$('soundBtn').textContent=soundOn?'🔇 '+T.soundOff:'🔔 '+T.soundOn;
 if(soundOn){ctx();SE.bell();if(!bgm){bgm=new Audio('../../assets/shrine-2027/bgm.mp3?v=v13-20261231-2329');bgm.loop=true;bgm.volume=.22;bgm.preload='none';}
  try{await bgm.play();}catch(e){}}else if(bgm)bgm.pause();};
function renderSteps(){$('steps').innerHTML=steps.map((k,i)=>'<button class="bigbtn'+(i<step?' done':'')+'" data-step="'+i+'" '+(i!==step?'disabled':'')+'>'+icons[i]+' '+esc(T[k])+'</button>').join('');
 $('steps').querySelectorAll('button').forEach(b=>b.onclick=async()=>{const i=+b.dataset.step;
  if(i===1)SE.bell();if(i===4||i===5)SE.clap();step++;renderSteps();
  if(step===steps.length){const r=await api('visit',{});$('visitors').textContent=r.visitors;
   $('visitMsg').textContent=T.newYearTitle+' '+T.visitDone;}});}
renderSteps();
document.querySelectorAll('.amount').forEach(b=>b.onclick=()=>{amount=+b.dataset.amount;document.querySelectorAll('.amount').forEach(x=>x.classList.toggle('sel',x===b));});
$('offerBtn').onclick=async()=>{const idem=(crypto.randomUUID?crypto.randomUUID().replaceAll('-',''):Date.now()+''+Math.random()).slice(0,32);
 $('offerBtn').disabled=true;const r=await api('offer',{amount,idem});$('offerBtn').disabled=false;
 if(r.ok){SE.coin();$('offerMsg').textContent=T.offerThanks;if(r.balance!==null&&r.balance!==undefined)$('balance').textContent=T.balance+' '+r.balance+' GC';$('offerTotal').textContent=r.offer_total+' GC';}
 else $('offerMsg').textContent=(r.error==='gc_not_ready'?T.gcNotReady:(r.error==='login_required'?T.guestOffer:T.notEnough));};
$('drawBtn').onclick=async()=>{$('drawBtn').disabled=true;const stage=$('mikujiStage'),tube=$('mikujiTube');
 stage.hidden=false;tube.classList.add('shaking');for(let i=0;i<5;i++)setTimeout(()=>noise(0,.07,.22,2600),i*180);
 if(navigator.vibrate)navigator.vibrate([60,40,60,40,60]);
 const wait=new Promise(r=>setTimeout(r,950));const req=api('omikuji',{});await wait;
 tube.classList.remove('shaking');tube.classList.add('stickOut');SE.wood();await new Promise(r=>setTimeout(r,560));
 SE.paper();const r=await req;renderOmikuji(r.omikuji);
 shareButtons($('shareRow'),shareText(fortuneName(r.omikuji.fortune)+' '+fortuneMsg(r.omikuji.fortune)));};
$('emaForm').onsubmit=async e=>{e.preventDefault();const wishText=$('emaWish').value;const r=await api('ema',{wish:wishText,name:$('emaName').value});
 if(r.ok){SE.wood();$('emaMsg').textContent=T.emaHung;$('emaWish').value='';renderEma(r.ema,r.id);$('emaCount').textContent=r.ema.length;}
 else $('emaMsg').textContent=T.emaNote;if(r.ok)shareButtons($('shareRow'),shareText(wishText));};
load();
/* game like motion v3 */
(function(){const reduced=matchMedia('(prefers-reduced-motion: reduce)').matches;
const hero=document.querySelector('.hero');if(hero&&!hero.querySelector('.sunray')){const r=document.createElement('div');r.className='sunray';hero.prepend(r);}
if(!reduced){const snow=document.createElement('div');snow.className='snow';snow.setAttribute('aria-hidden','true');
for(let i=0;i<42;i++){const f=document.createElement('i');const s=3+Math.random()*6;f.style.width=f.style.height=s+'px';f.style.left=Math.random()*100+'vw';f.style.animationDuration=(6+Math.random()*8)+'s';f.style.animationDelay=(-Math.random()*10)+'s';f.style.setProperty('--drift',(Math.random()*16-8)+'vw');snow.appendChild(f);}document.body.appendChild(snow);}
window.shrineFx={
 sparks(x,y,n){if(reduced)return;for(let i=0;i<(n||18);i++){const s=document.createElement('div');s.className='spark';s.style.left=x+'px';s.style.top=y+'px';const a=Math.random()*Math.PI*2,d=50+Math.random()*130;s.style.setProperty('--dx',Math.cos(a)*d+'px');s.style.setProperty('--dy',(Math.sin(a)*d-50)+'px');document.body.appendChild(s);setTimeout(()=>s.remove(),1000);}},
 ripple(x,y){if(reduced)return;const r=document.createElement('div');r.className='ripple';r.style.left=x+'px';r.style.top=y+'px';document.body.appendChild(r);setTimeout(()=>r.remove(),850);},
 coin(fromEl){if(reduced||!fromEl)return;const a=fromEl.getBoundingClientRect(),b=$('offerTotal').getBoundingClientRect();const c=document.createElement('div');c.className='coinfly';c.textContent='GC';c.style.left=(a.left+a.width/2-19)+'px';c.style.top=(a.top-10)+'px';document.body.appendChild(c);requestAnimationFrame(()=>{c.style.transform='translate('+(b.left+b.width/2-a.left-a.width/2)+'px,'+(b.top-a.top-70)+'px) rotate(540deg) scale(.45)';c.style.opacity='.25';});setTimeout(()=>c.remove(),900);}
};
document.addEventListener('click',e=>{const b=e.target.closest('#steps button');if(!b)return;const i=+b.dataset.step;const x=e.clientX,y=e.clientY;
 if(i===0&&hero){hero.classList.add('through');hero.scrollIntoView({behavior:reduced?'auto':'smooth',block:'center'});shrineFx.sparks(innerWidth/2,180,26);}
 if(i===1){const ba=$('bellArt');if(ba){ba.classList.remove('bellshake');void ba.offsetWidth;ba.classList.add('bellshake');}const m=document.querySelector('.miko');if(m){m.classList.remove('bellshake');void m.offsetWidth;m.classList.add('bellshake');}shrineFx.sparks(x,y,24);shrineFx.ripple(x,y);}
 if(i===4||i===5){shrineFx.ripple(x,y);shrineFx.sparks(x,y,20);}
 if(i===2||i===3||i===6)shrineFx.sparks(x,y,10);});
const offer=$('offerBtn');if(offer)offer.addEventListener('click',()=>shrineFx.coin(offer));
const draw=$('drawBtn');if(draw)draw.addEventListener('click',()=>{const r=draw.getBoundingClientRect();setTimeout(()=>shrineFx.sparks(r.left+r.width/2,r.top,22),980);});
})();
/* 新年の動画 v7 音なしで自動で流れ押すと音が出る */
(function(){
const v=document.getElementById('prVideo');if(!v)return;
const t=window.SHRINE_I18N||{};
const soundBtn=document.getElementById('videoSoundBtn');
const stopBtn=document.getElementById('videoStopBtn');
const sp=window.matchMedia('(max-width:700px)').matches;
v.poster=sp?v.dataset.posterSp:v.dataset.posterPc;
let userStopped=false,started=false;
function labels(){
 if(soundBtn)soundBtn.textContent=(v.muted?'🔊 ':'🔇 ')+(v.muted?(t.videoSound||'音を出す'):(t.videoMute||'音を消す'));
 if(stopBtn)stopBtn.textContent=(v.paused?'▶ ':'⏸ ')+(v.paused?(t.videoPlay||'動画を流す'):(t.videoStop||'動画を止める'));
}
function start(){
 if(started)return;started=true;
 v.src=sp?v.dataset.sp:v.dataset.pc;
 if(window.matchMedia('(prefers-reduced-motion: reduce)').matches){labels();return;}
 v.muted=true;
 const p=v.play();if(p&&p.catch)p.catch(function(){});
 labels();
}
if('IntersectionObserver' in window){
 const io=new IntersectionObserver(function(es){es.forEach(function(e){
   if(e.isIntersecting){start();if(started&&!userStopped&&v.paused&&!document.hidden){const p=v.play();if(p&&p.catch)p.catch(function(){});}}
   else if(started&&!v.paused){v.pause();}
   labels();
 });},{threshold:.25});
 io.observe(v);
}else{start();}
document.addEventListener('visibilitychange',function(){
 if(document.hidden&&!v.paused)v.pause();
 else if(!document.hidden&&started&&!userStopped){const p=v.play();if(p&&p.catch)p.catch(function(){});}
 labels();
});
if(soundBtn)soundBtn.addEventListener('click',function(){
 start();v.muted=!v.muted;userStopped=false;
 if(v.paused){const p=v.play();if(p&&p.catch)p.catch(function(){});}
 labels();
});
if(stopBtn)stopBtn.addEventListener('click',function(){
 start();
 if(v.paused){userStopped=false;const p=v.play();if(p&&p.catch)p.catch(function(){});}
 else{userStopped=true;v.pause();}
 labels();
});
v.addEventListener('click',function(){if(soundBtn)soundBtn.click();});
v.addEventListener('play',labels);v.addEventListener('pause',labels);
labels();
})();

const _eo=$('entryOmikujiBtn');if(_eo)_eo.onclick=()=>{const t=$('omikujiSection');if(t)t.scrollIntoView({behavior:'smooth',block:'start'});const d=$('drawBtn');if(d)setTimeout(()=>d.focus({preventScroll:true}),600);};
const _ee=$('entryEmaBtn');if(_ee)_ee.onclick=()=>{const t=$('emaSection');if(t)t.scrollIntoView({behavior:'smooth',block:'start'});const w=$('emaWish');if(w)setTimeout(()=>w.focus({preventScroll:true}),600);};
