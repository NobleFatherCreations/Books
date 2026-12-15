/* The rail's theme button: Paper or Night in one tap, with the circular reveal from the tap point (the core does the change, the address and the reveal). Nothing stored. */
(function(){"use strict";var b=document.querySelector('.rb[data-themer]');if(!b)return;var H=document.documentElement;
function cur(){var t=H.getAttribute('data-theme');return t||(matchMedia('(prefers-color-scheme: dark)').matches?'night':'paper')}
function label(){var n=cur()==='night';b.setAttribute('data-v',n?'paper':'night');b.setAttribute('aria-label',b.getAttribute(n?'data-lp':'data-ln'));b.removeAttribute('aria-pressed');var sp=b.querySelector('span');if(sp)sp.textContent=n?'Paper':'Night';b.classList.toggle('is-night',n)}
document.addEventListener('click',function(e){if(e.target.closest&&e.target.closest('.rb[data-themer]'))label()},true);
new MutationObserver(label).observe(H,{attributes:true,attributeFilter:['data-theme']});matchMedia('(prefers-color-scheme: dark)').addEventListener&&matchMedia('(prefers-color-scheme: dark)').addEventListener('change',label);
label();setTimeout(label,0);
})();
