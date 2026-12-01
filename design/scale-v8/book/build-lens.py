"""Extract the Lens (the frisket: lift the porcelain mask off the owner's figure) from comp-final.src.html into lens.css and lens.js, generalised so every
quiz slip in the book and the home page use the same component. Class renames: .sheet->.sh8, scoped under .lens8. Run after editing the comp."""
import re
from pathlib import Path
H = Path(__file__).resolve().parents[1]; B = H / "book"
L = (H / "comp-final.src.html").read_text().split("\n")

raw = "\n".join(L[216:273])
raw = re.sub(r"/\*.*?\*/", "", raw, flags=re.S)
raw = raw.replace(".sheet{", ".sh8{").replace(".lens.both .sheet", ".lens8.both .sh8")
raw = re.sub(r"\[data-theme=[a-z]+\] \.(night|paper)-only\{display:none\}", "", raw)
raw = re.sub(r":root\[data-theme=(paper|night)\]\{--mask-src:[^}]*\}", "", raw)
raw = raw.replace(".lens.both", ".lens8.both").replace("#lensF", "")
out = []
for m in re.finditer(r"([^{}]+)\{([^{}]*)\}", raw):
    sel, body = m.group(1).strip(), m.group(2).strip()
    if not sel: continue
    sels = []
    for s in sel.split(","):
        s = s.strip()
        if s.startswith((".lens-sec", ".lens-h", ".lens-src", ".lens8")): sels.append(s)
        else: sels.append(".lens8 " + s)
    out.append(",".join(sels) + "{" + body + "}")
css = "\n".join(out)
css = css.replace("assets/comp/tex-paper.webp", "V8F/tex-paper.webp").replace("assets/comp/tex-obsidian.webp", "V8F/tex-obsidian.webp")
css = css.replace("var(--mask-src)", "var(--lm)").replace("url(assets/comp/fig-mask-in.webp)", "var(--lmi)")
css = css.replace("var(--read)", "var(--body)").replace("var(--verm-text)", "#A12C1A")
css = css.replace(".lens8 .fig-plate img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}", ".lens8 .fig-plate{background:var(--lb) center/cover no-repeat}")
css = css.replace(".lens8 .m-face img{position:absolute;inset:0;width:100%;height:100%;max-width:none}", ".lens8 .m-face{background:var(--lm) 0 0/100% 100% no-repeat}")
css = css.replace("var(--ink)", "#14110F").replace("var(--verm)", "#B0331F")
css = css.replace("padding:72px var(--gut-r) 56px var(--gut)", "padding:64px 22px 52px")
css = css.replace(".lens8 .sh8{position:relative;z-index:2;margin:18px -6px 0 -32px;", ".lens8 .sh8{position:relative;z-index:2;margin:18px -6px 0 -6px;")
css += """
:root{--lb:url(V8F/lens-bare-paper.webp);--lm:url(V8F/lens-mask-paper.webp);--lmi:url(V8F/lens-mask-in.webp)}
:root[data-theme=night]{--lb:url(V8F/lens-bare-night.webp);--lm:url(V8F/lens-mask-night.webp)}
@media (prefers-color-scheme:dark){:root:not([data-theme=paper]){--lb:url(V8F/lens-bare-night.webp);--lm:url(V8F/lens-mask-night.webp)}}
.lens-sec{width:100vw;margin-left:calc(50% - 50vw);max-width:none;z-index:1;color:#ECDEC4}
.lens-sec .lens-in{max-width:30rem;margin:0 auto}
.lens-sec .lens-h{font-family:var(--display)}
.lens-sec .lens-src a{color:inherit}
.lens8{position:relative;background:#1E1B18 var(--obs,url(V8F/tex-obsidian.webp));background-size:420px;color:#ECDEC4;padding:26px 22px 22px;margin:1.6rem 0;border:2px solid #14110F;box-shadow:4px 4px 0 #14110F;overflow:hidden}
.lens-sec .lens8{background:none;border:0;box-shadow:none;padding:0;margin:0;overflow:visible}
.lens8 .lens-foot .l8-btn{min-height:48px;padding:0 18px;border:2px solid #F3E6CC;border-radius:2px;background:#F3E6CC;color:#14110F;font:400 1.02rem/1 var(--display);cursor:pointer;box-shadow:0 2px 0 #000,0 8px 14px -8px #000;font-synthesis:none}
.lens8 .lens-foot .l8-btn:active{transform:translateY(2px)}
.lens8 .lens-read{color:#CDBB9C}
.lens8 .grip:focus-visible,.lens8 .l8-btn:focus-visible{outline:3px solid #EC7C60;outline-offset:3px}
.lens8 .says .imp-ink{display:block}
body[data-quiet] .lens8 .says .imp-ink{filter:none}
.lens8 .m-face,.lens8 .m-rim,.lens8 .m-in{pointer-events:none}
/* no script: both lines are shown (the mask never hides the plain meaning) */
html:not(.js) .lens8 .frisket,html:not(.js) .lens8 .m-shadow{transform:none;opacity:1}
html:not(.js) .lens8 .grip{display:none}
html:not(.js) .lens8 .says{position:static;opacity:1;transform:none;margin:14px 0 0}
html:not(.js) .lens8 .sh8{padding-bottom:12px}
@media (forced-colors:active){.lens8,.lens-sec{background:Canvas;border:2px solid CanvasText;box-shadow:none;color:CanvasText}.lens8 .sh8{background:Canvas}.lens-sec .lens-h,.lens-sec .lens-src,.lens8 .lens-read{color:CanvasText}}
@media print{.lens8,.lens-sec{background:#fff;color:#000;box-shadow:none}.lens8 .fig-plate,.lens8 .frisket,.lens8 .m-shadow,.lens8 .grip,.lens8 .lens-foot{display:none}.lens8 .says{position:static;opacity:1;color:#000}}
[data-discreet] .lens8 .fig-plate,[data-discreet] .lens8 .frisket,[data-discreet] .lens8 .m-shadow,[data-discreet] .lens8 .grip{display:none}
[data-discreet] .lens8{background:none;border:1px solid currentColor;color:inherit}
[data-discreet] .lens8 .says{position:static;opacity:1;transform:none;background:none;color:inherit;margin:8px 0 0}
[data-discreet] .lens8 .lens-foot{display:none}
@media (prefers-reduced-motion:reduce){.lens8 *{transition:none!important}}
"""
(B / "lens.css").write_text(css)

helpers = "\n".join(L[683:706])
helpers = helpers.replace("function dragger(el,axis,size,spring,opt){", "function dragger(el,axis,size,spring,opt){")
js = '''(function(){"use strict";var D=document,R=D.documentElement,reduce=matchMedia("(prefers-reduced-motion: reduce)");
var clamp=function(v,a,b){return v<a?a:v>b?b:v};function rb(o,d){return o*d*.55/(d+.55*Math.abs(o))}function project(v){return v*.998/(1-.998)/1000}
var sm=function(a,b,x){x=clamp((x-a)/(b-a),0,1);return x*x*(3-2*x)};
''' + helpers + '''
function lens(root){var says=root.querySelector('.says'),stage=root.querySelector('.lens-stage'),fr=root.querySelector('.frisket'),msh=root.querySelector('.m-shadow'),grip=root.querySelector('.grip'),both=root.querySelector('[data-both]'),sh=root.querySelector('.sh8');
  var tilt=0,W=1,stamped=false,stampAnim=null,T={vt0:grip.getAttribute('data-vt0'),vt1:grip.getAttribute('data-vt1'),vtn:grip.getAttribute('data-vtn'),on:both.getAttribute('data-on'),off:both.textContent};
  function measure(){W=stage.getBoundingClientRect().width||1}
  function stamp(on,instant){if(on===stamped&&!instant)return;stamped=on;if(stampAnim){stampAnim.cancel();stampAnim=null}
    if(instant||reduce.matches||!says.animate){says.style.opacity=on?1:0;says.style.transform='rotate(-1.4deg)';return}
    says.style.opacity=on?1:0;says.style.transform='rotate(-1.4deg)';
    stampAnim=on?says.animate([{opacity:0,transform:'rotate(-1.4deg) translateY(-10px) scale(1.07)'},{opacity:1,transform:'rotate(-1.4deg) translateY(2px) scale(.985)',offset:.62},{opacity:1,transform:'rotate(-1.4deg) translateY(0) scale(1)'}],{duration:230,easing:'cubic-bezier(.3,.0,.2,1)'})
      :says.animate([{opacity:1,transform:'rotate(-1.4deg) translateY(0)'},{opacity:0,transform:'rotate(-1.4deg) translateY(-6px)'}],{duration:130,easing:'ease-in'})}
  function render(s){var p=s.x<0?rb(s.x,1):s.x>1?1+rb(s.x-1,1):s.x,pc=clamp(p,0,1);
    var lift=sm(0,.12,pc),ang=12*lift+148*clamp(p,-.08,1.04),z=34*lift+26*pc;
    var tt=clamp(s.v*2.4,-5,5);tilt+=(tt-tilt)*.25;
    var sw=sm(.06,.55,pc);
    fr.style.transform='translate('+(-18*sw).toFixed(2)+'%,'+(-lift*3+pc*4).toFixed(2)+'%) translateZ('+z.toFixed(1)+'px) rotateY('+ang.toFixed(2)+'deg) rotateZ('+(-tilt-pc*8).toFixed(2)+'deg)';
    var mo=1-sm(.8,1,p);fr.style.setProperty('--mo',mo.toFixed(3));
    fr.style.setProperty('--so',((1-sm(.16,.42,pc))*mo).toFixed(3));
    var r=ang*Math.PI/180,cx=Math.max(.06,Math.abs(Math.cos(r)));
    msh.style.transform='translate('+(6+30*lift+30*pc).toFixed(1)+'px,'+(9+20*lift+26*pc).toFixed(1)+'px) scaleX('+cx.toFixed(3)+') rotateZ('+(-tilt-pc*8).toFixed(2)+'deg)';
    msh.style.opacity=((.7-.25*lift)*(1-sm(.25,.5,pc))).toFixed(3);
    if(!root.classList.contains('both')){if(pc>=.55)stamp(true);else if(pc<.5)stamp(false)}
    grip.style.transform='translateX('+((W-64)*clamp(p,-.06,1.06)).toFixed(1)+'px) rotate('+(-tilt).toFixed(2)+'deg)';
    var n=Math.round(pc*100);grip.setAttribute('aria-valuenow',n);grip.setAttribute('aria-valuetext',n===0?T.vt0:n===100?T.vt1:T.vtn.replace('{n}',n))}
  var S=Spring({x:0,k:150,z:.8,render:render});
  var off=function(){return root.classList.contains('both')};
  dragger(stage,'x',function(){return W*.75},S,{render:render,lockAxis:true,disabled:off,ignore:'.grip'});
  dragger(grip,'x',function(){return W-64},S,{render:render,disabled:off,stop:true});
  grip.addEventListener('keydown',function(e){var st={ArrowRight:.1,ArrowUp:.1,ArrowLeft:-.1,ArrowDown:-.1,PageUp:.25,PageDown:-.25}[e.key];var t=S.tg;
    if(st!==undefined)t=clamp(Math.round((t+st)*100)/100,0,1);else if(e.key==='Home')t=0;else if(e.key==='End')t=1;else return;e.preventDefault();S.to(t)});
  both.addEventListener('click',function(){var on=!root.classList.contains('both');root.classList.toggle('both',on);both.setAttribute('aria-pressed',String(on));both.textContent=on?T.on:T.off;stage.style.paddingBottom=on?(says.offsetHeight+24)+'px':'';if(!on){measure();render(S)}});
  addEventListener('resize',function(){measure();render(S)});
  measure();render(S);
  if(reduce.matches)both.click()}
[].slice.call(D.querySelectorAll('.lens8')).forEach(lens);
})();
'''
(B / "lens.js").write_text(js)
print(len(css), len(js))
