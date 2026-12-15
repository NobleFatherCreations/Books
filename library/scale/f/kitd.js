(function(){"use strict";var a=document.querySelector('.cf8 a.ic8[href]'),d=document.getElementById('kitd');if(!a||!d||!d.showModal)return;
function open(){var rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
if(document.startViewTransition&&!rm){a.style.viewTransitionName='kitcard';
var t=document.startViewTransition(function(){a.style.viewTransitionName='';d.style.viewTransitionName='kitcard';d.showModal()});
var done=function(){d.style.viewTransitionName=''};t.finished.then(done,done)}
else d.showModal()}
a.addEventListener('click',function(e){if(e.metaKey||e.ctrlKey||e.shiftKey||e.altKey||e.button)return;e.preventDefault();open()});
d.addEventListener('click',function(e){if(e.target===d)d.close()});
d.addEventListener('close',function(){try{a.focus()}catch(x){}});
})();