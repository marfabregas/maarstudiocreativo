// Menú móvil
(function(){var b=document.querySelector('.menu-toggle'),n=document.getElementById('nav');if(!b||!n)return;b.addEventListener('click',function(){var o=n.classList.toggle('is-open');b.setAttribute('aria-expanded',o)});})();
// Vídeo de portada: solo se reproduce si el usuario no pide menos movimiento
(function(){var v=document.querySelector('.hero video');if(!v)return;if(window.matchMedia('(prefers-reduced-motion: reduce)').matches){v.removeAttribute('autoplay');v.pause();}})();
