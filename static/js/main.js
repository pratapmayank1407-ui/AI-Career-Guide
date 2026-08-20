document.addEventListener('DOMContentLoaded',()=>{
 const observer=new IntersectionObserver(entries=>entries.forEach(e=>{if(e.isIntersecting){e.target.classList.add('show');const bar=e.target.querySelector('.progress-bar');if(bar&&bar.dataset.width)bar.style.width=bar.dataset.width;observer.unobserve(e.target)}}),{threshold:.12});
 document.querySelectorAll('.reveal').forEach(el=>observer.observe(el));
 document.querySelectorAll('.counter').forEach(el=>{const io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting||el.dataset.done)return;el.dataset.done='1';const target=Number(el.dataset.target),start=performance.now(),duration=1000;function tick(now){const p=Math.min((now-start)/duration,1);el.textContent=Math.floor(target*(1-Math.pow(1-p,3)));if(p<1)requestAnimationFrame(tick);else el.textContent=target}requestAnimationFrame(tick)}),{threshold:.6});io.observe(el)});
 const progress=document.getElementById('siteProgress');window.addEventListener('scroll',()=>{const h=document.documentElement.scrollHeight-window.innerHeight;progress.style.width=(h>0?(window.scrollY/h)*100:0)+'%'});
 const navLinks=document.querySelectorAll('.nav-link');const path=location.pathname;navLinks.forEach(a=>{if(a.getAttribute('href')===path)a.classList.add('active')});
 document.querySelectorAll('a[href^="#"]').forEach(a=>a.addEventListener('click',e=>{const t=document.querySelector(a.getAttribute('href'));if(t){e.preventDefault();t.scrollIntoView({behavior:'smooth'})}}));
});
