'use strict';
const toggle=document.querySelector('#theme-toggle');
function setTheme(theme){document.documentElement.dataset.theme=theme;if(toggle){toggle.setAttribute('aria-pressed',String(theme==='dark'));toggle.textContent=theme==='dark'?'Light mode':'Dark mode';}}
let saved;try{saved=localStorage.getItem('portfolio-theme')}catch{}
setTheme(saved||'light');
if(toggle)toggle.addEventListener('click',()=>{const theme=document.documentElement.dataset.theme==='dark'?'light':'dark';setTheme(theme);try{localStorage.setItem('portfolio-theme',theme)}catch{}});
const filters=document.querySelectorAll('[data-filter]');const rows=document.querySelectorAll('.project-row');const projectCount=document.querySelector('#project-count');
filters.forEach(b=>b.addEventListener('click',()=>{let count=0;filters.forEach(x=>x.setAttribute('aria-pressed',String(x===b)));rows.forEach(row=>{const categories=(row.dataset.categories||'').split(/\s+/);row.hidden=b.dataset.filter!=='all'&&!categories.includes(b.dataset.filter);if(!row.hidden)count++});if(projectCount)projectCount.textContent=`${count} ${count===1?'project':'projects'}`;}));


// Opt-in hover previews; posters remain visible without motion or JS.
if(!window.matchMedia('(prefers-reduced-motion: reduce)').matches){document.querySelectorAll('.feature-card video').forEach(video=>{const card=video.closest('.feature-card');card.addEventListener('pointerenter',()=>video.play().catch(()=>{}));card.addEventListener('pointerleave',()=>{video.pause();video.currentTime=0});});}

// Preserve the homepage navigation in the new text-only masthead.
const brand=document.querySelector('.site-brand');
const homeLink=document.querySelector('.portrait-link');
if(brand&&homeLink){const a=document.createElement('a');a.href=homeLink.href;a.textContent=brand.textContent;a.setAttribute('aria-label','Sean Lin — Home');brand.replaceChildren(a);document.body.classList.add('brand-ready');}
