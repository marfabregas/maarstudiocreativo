// Menú móvil
(function(){var b=document.querySelector('.menu-toggle'),n=document.getElementById('nav');if(!b||!n)return;b.addEventListener('click',function(){var o=n.classList.toggle('is-open');b.setAttribute('aria-expanded',o)});})();
// Vídeo de portada: solo se reproduce si el usuario no pide menos movimiento
(function(){var v=document.querySelector('.hero video');if(!v)return;if(window.matchMedia('(prefers-reduced-motion: reduce)').matches){v.removeAttribute('autoplay');v.pause();}})();
// Entrada suave de imágenes y bloques al hacer scroll
(function(){if(!('IntersectionObserver' in window)||window.matchMedia('(prefers-reduced-motion: reduce)').matches)return;var els=document.querySelectorAll('.project,.tile,.sblock,.split>div,.wide,.steps li,.why li');document.documentElement.classList.add('reveal-on');var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){en.target.classList.add('is-in');io.unobserve(en.target)}})},{rootMargin:'0px 0px -8% 0px'});els.forEach(function(el){el.classList.add('reveal');io.observe(el)});})();
