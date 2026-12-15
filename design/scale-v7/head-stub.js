(function(){
var d=document.documentElement;
/* torn stub (part 2): the page names its next chapter (data-next, only where a stub tile exists). Going forward the old page gives its tile's number and title the
   transition names; coming back, the page we return to does. This runs here, before first render, so it never races the deferred script. Reduced motion: nothing. */
var nx=d.getAttribute('data-next');
if(nx&&!matchMedia('(prefers-reduced-motion:reduce)').matches){
 addEventListener('pageswap',function(e){try{d.classList.remove('vt-back');var a=e.activation;if(e.viewTransition&&a&&a.entry&&new URL(a.entry.url).pathname===nx)d.classList.add('vt-fwd')}catch(x){}});
 addEventListener('pagereveal',function(e){try{var a=navigation.activation;if(e.viewTransition&&a&&a.navigationType==='traverse'&&a.from&&new URL(a.from.url).pathname===nx){d.classList.add('vt-back');e.viewTransition.finished.then(function(){d.classList.remove('vt-back')},function(){d.classList.remove('vt-back')})}}catch(x){}})}
})();
