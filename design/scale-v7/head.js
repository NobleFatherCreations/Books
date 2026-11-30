/* head.js: runs before first paint. URL parameters carry the reader's choices; nothing is stored anywhere. */
(function(){
var d=document.documentElement,q=new URLSearchParams(location.search);
d.className+=' js';
['theme','size','space','contrast'].forEach(function(k){var v=q.get(k);if(v)d.setAttribute('data-'+k,v)});
if(q.has('steps'))d.className+=' steps';
if(q.has('discreet')){d.setAttribute('data-discreet','');document.title='Notes'}
var t=d.getAttribute('data-theme');
if(t){document.querySelectorAll('meta[name=theme-color]').forEach(function(m){m.removeAttribute('media');m.content=t=='night'?'#111214':'#edf0f2'})}
})();
