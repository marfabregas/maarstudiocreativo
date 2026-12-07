/* Maar Studio Creativo · interacciones (sin dependencias) */
(function(){
var d=document,root=d.documentElement,RM=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
root.classList.add('js');

/* Hora de Mallorca */
(function(){var t=d.querySelectorAll('[data-clock]');if(!t.length)return;var f=new Intl.DateTimeFormat('es-ES',{hour:'2-digit',minute:'2-digit',second:'2-digit',timeZone:'Europe/Madrid'});function u(){var s=f.format(new Date());t.forEach(function(x){x.textContent=s})}u();setInterval(u,1000);})();

/* Menú a pantalla completa */
(function(){var m=d.getElementById('menu');if(!m)return;var openers=d.querySelectorAll('[data-menu-open]'),last;
function open(){last=d.activeElement;m.hidden=false;requestAnimationFrame(function(){m.classList.add('is-open')});d.body.classList.add('menu-open');openers.forEach(function(b){b.setAttribute('aria-expanded','true')});var c=m.querySelector('[data-menu-close]');c&&c.focus()}
function close(){m.classList.remove('is-open');d.body.classList.remove('menu-open');openers.forEach(function(b){b.setAttribute('aria-expanded','false')});setTimeout(function(){if(!m.classList.contains('is-open'))m.hidden=true},RM?0:700);last&&last.focus()}
openers.forEach(function(b){b.addEventListener('click',open)});m.querySelectorAll('[data-menu-close],a').forEach(function(x){x.addEventListener('click',close)});
d.addEventListener('keydown',function(e){if(e.key==='Escape'&&m.classList.contains('is-open'))close()});})();

/* Palabras que se iluminan */
var words=[];d.querySelectorAll('[data-words]').forEach(function(el){
  if(RM)return;
  (function walk(n){[].slice.call(n.childNodes).forEach(function(c){if(c.nodeType===3){var f=d.createDocumentFragment();c.textContent.split(/(\s+)/).forEach(function(p){if(!p)return;if(/^\s+$/.test(p)){f.appendChild(d.createTextNode(p))}else{var s=d.createElement('span');s.className='w';s.textContent=p;f.appendChild(s)}});n.replaceChild(f,c)}else if(c.nodeType===1)walk(c)})})(el);
  words.push({el:el,w:el.querySelectorAll('.w')});
});

/* Efectos ligados al scroll */
var par=[].slice.call(d.querySelectorAll('[data-parallax]')),sc=[].slice.call(d.querySelectorAll('[data-scalein]'));
var hs=d.querySelector('.hs'),track=hs&&hs.querySelector('.hs__track'),head=hs&&hs.querySelector('.hs__head'),n=track?track.children.length:0;

var fab=d.querySelector('.fab'),home=d.body.classList.contains('home');
function clamp(v){return v<0?0:v>1?1:v}
function frame(){
  var vh=innerHeight,y=scrollY;
  if(fab)fab.classList.toggle('is-on',y>(home?vh*.9:240)&&innerWidth>=1000||y>(home?vh*.9:240)&&innerWidth<1000);
  if(!RM){
    words.forEach(function(o){var r=o.el.getBoundingClientRect(),p=clamp((vh*.85-r.top)/(r.height+vh*.25)),k=Math.round(p*o.w.length);for(var i=0;i<o.w.length;i++)o.w[i].classList.toggle('on',i<k)});
    par.forEach(function(el){var r=el.parentNode.getBoundingClientRect();if(r.bottom<0||r.top>vh)return;var p=(r.top+r.height/2-vh/2)/vh;el.style.transform='translate3d(0,'+(p*parseFloat(el.dataset.parallax)*-100)+'%,0)'});
    sc.forEach(function(el){var r=el.getBoundingClientRect();if(r.bottom<0||r.top>vh)return;var p=clamp((vh-r.top)/(vh*.9));var im=el.firstElementChild;if(im)im.style.transform='scale('+(1.14-.14*p)+')'});
    if(hs&&track&&hs.classList.contains('is-js')){var r=hs.getBoundingClientRect(),total=hs.offsetHeight-vh,p=clamp(-r.top/total),a=.22;
      var g=clamp(p/a),s=.34+.66*(1-Math.pow(1-g,3));var x=p<a?0:(p-a)/(1-a)*(n-1)*innerWidth;
      track.style.transform='translate3d('+(-x)+'px,0,0) scale('+s+')';track.style.clipPath=p<a?'inset(0 '+((n-1)/n*100)+'% 0 0)':'none';track.style.transformOrigin=(innerWidth/2+x)/ (n*innerWidth)*100+'% 50%';
      if(head)head.style.opacity=String(1-clamp(g*1.6));hs.style.setProperty('--g',Math.pow(g,4).toFixed(3));}
  }
  ticking=false;
}
var ticking=false;function req(){if(!ticking){ticking=true;requestAnimationFrame(frame)}}
addEventListener('scroll',req,{passive:true});addEventListener('resize',req);frame();

/* Pestañas de redes con avance automático */
d.querySelectorAll('[data-tabs]').forEach(function(ul){var tabs=[].slice.call(ul.querySelectorAll('.tab')),scr=d.querySelectorAll('.phone__screen'),i=0,timer;
  function go(k){i=k;tabs.forEach(function(t,j){t.classList.toggle('is-on',j===k);t.querySelector('button').setAttribute('aria-expanded',j===k)});scr.forEach(function(s,j){s.classList.toggle('is-on',j===k);var v=s.querySelector('video');if(v){if(j===k){v.play().catch(function(){})}else{v.pause()}}})}
  function auto(){clearInterval(timer);if(!RM)timer=setInterval(function(){go((i+1)%tabs.length)},5000)}
  tabs.forEach(function(t,j){t.querySelector('button').addEventListener('click',function(){go(j);auto()})});
  ul.addEventListener('mouseenter',function(){clearInterval(timer)});ul.addEventListener('mouseleave',auto);auto();});

/* Carrusel de prensa */
(function(){var sl=d.querySelectorAll('.press__slide');if(!sl.length)return;var i=0;d.querySelectorAll('[data-press]').forEach(function(b){b.addEventListener('click',function(){sl[i].classList.remove('is-on');i=(i+parseInt(b.dataset.press,10)+sl.length)%sl.length;sl[i].classList.add('is-on')})})})();

/* Contadores */
(function(){var els=d.querySelectorAll('[data-count]');if(!els.length||!('IntersectionObserver' in window)||RM)return;var io=new IntersectionObserver(function(es){es.forEach(function(en){if(!en.isIntersecting)return;io.unobserve(en.target);var el=en.target,N=+el.dataset.count,t0=null;function st(ts){if(!t0)t0=ts;var p=Math.min((ts-t0)/1600,1);el.textContent=Math.round(N*(1-Math.pow(1-p,3)));if(p<1)requestAnimationFrame(st)}el.textContent='0';requestAnimationFrame(st)})},{threshold:.6});els.forEach(function(el){io.observe(el)})})();

/* Entrada suave de bloques */
(function(){if(!('IntersectionObserver' in window)||RM)return;var els=d.querySelectorAll('.pcard,.acc,.why2__list li,.counter,.team__card,.tile,.project,.sblocks .sblock,.split>div,.steps li,.why li,.card');root.classList.add('reveal-on');var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){en.target.classList.add('is-in');io.unobserve(en.target)}})},{rootMargin:'0px 0px -8% 0px'});els.forEach(function(el){el.classList.add('reveal');io.observe(el)})})();
})();

/* Consentimiento de cookies: no carga Google Analytics ni Meta Pixel hasta que la persona acepta */
(function(){var b=document.getElementById('cookies');if(!b)return;var K='maar-consent',MAX=365*864e5;
var ga=b.getAttribute('data-ga'),px=b.getAttribute('data-pixel'),opts=b.querySelector('.ck__opts'),cfg=b.querySelector('[data-ck="config"]'),cfgTxt=cfg.textContent;
function read(){try{var c=JSON.parse(localStorage.getItem(K));if(c&&Date.now()-c.t<MAX)return c}catch(e){}return null}
function load(c){
 if(c.a&&ga&&!window.gtag){var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id='+encodeURIComponent(ga);document.head.appendChild(s);window.dataLayer=window.dataLayer||[];window.gtag=function(){dataLayer.push(arguments)};gtag('js',new Date());gtag('config',ga,{anonymize_ip:true})}
 if(c.m&&px&&!window.fbq){!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');fbq('init',px);fbq('track','PageView')}}
function save(a,m){var c={a:!!a,m:!!m,t:Date.now(),v:1};try{localStorage.setItem(K,JSON.stringify(c))}catch(e){}b.hidden=true;opts.hidden=true;cfg.textContent=cfgTxt;
 if((!a&&window.gtag)||(!m&&window.fbq)){location.reload();return}load(c)}
function open(){var c=read();b.querySelector('[name="analytics"]').checked=!!(c&&c.a);b.querySelector('[name="marketing"]').checked=!!(c&&c.m);b.hidden=false}
b.addEventListener('click',function(e){var t=e.target.closest('[data-ck]');if(!t)return;var k=t.getAttribute('data-ck');
 if(k==='accept')save(1,1);else if(k==='reject')save(0,0);
 else if(opts.hidden){opts.hidden=false;cfg.textContent=cfg.getAttribute('data-save')}
 else save(b.querySelector('[name="analytics"]').checked,b.querySelector('[name="marketing"]').checked)});
document.querySelectorAll('[data-ck-open]').forEach(function(x){x.addEventListener('click',function(){open();opts.hidden=false;cfg.textContent=cfg.getAttribute('data-save')})});
var c=read();if(c)load(c);else b.hidden=false})();

/* Carrusel de sectores: flechas y deslizamiento lateral */
(function(){var RM=matchMedia('(prefers-reduced-motion: reduce)').matches;document.querySelectorAll('.car').forEach(function(c){var t=c.querySelector('.car__track'),pv=c.querySelector('.car__btn--prev'),nx=c.querySelector('.car__btn--next'),ci=c.querySelector('.car__i'),n=t.children.length;
  function idx(){return Math.round(t.scrollLeft/t.clientWidth)}
  function upd(){var k=idx();if(ci)ci.textContent=k+1;c.classList.toggle('is-light',!!t.children[k]&&t.children[k].classList.contains('panel--alt'));pv.disabled=k<=0;nx.disabled=k>=n-1}
  function go(k){t.scrollTo({left:Math.max(0,Math.min(n-1,k))*t.clientWidth,behavior:RM?'auto':'smooth'})}
  pv.addEventListener('click',function(){go(idx()-1)});nx.addEventListener('click',function(){go(idx()+1)});
  t.addEventListener('keydown',function(ev){if(ev.key==='ArrowRight'){ev.preventDefault();go(idx()+1)}if(ev.key==='ArrowLeft'){ev.preventDefault();go(idx()-1)}});
  var tm;t.addEventListener('scroll',function(){clearTimeout(tm);tm=setTimeout(upd,60)},{passive:true});upd();
});})();
/* Analytics: clics en WhatsApp (solo si la persona aceptó la analítica) */
document.addEventListener('click',function(ev){var a=ev.target.closest&&ev.target.closest('a[href*="wa.me"]');if(!a||!window.gtag)return;
  var sec=a.closest('section,footer,header');
  window.gtag('event','whatsapp_click',{page_path:location.pathname,page_language:document.documentElement.lang,link_location:a.classList.contains('wa-float')||a.classList.contains('fab')?'boton_flotante':(sec&&sec.id)||(sec&&sec.tagName.toLowerCase())||'otro',transport_type:'beacon'});
},true);
