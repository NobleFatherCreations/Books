"""Extract the approved cover (tissue guard) from comp-final.src.html into the book's own files. Run after editing the comp.
Writes book/cover.css, book/cover.js, book/cover.html. Classes are renamed so they cannot collide with the core: .cover->.cv8, .plate->.cplate, .title->.ctitle."""
import re
from pathlib import Path
H = Path(__file__).resolve().parents[1]
B = H / "book"
L = (H / "comp-final.src.html").read_text().split("\n")
lqip = (H / "lqip.txt").read_text().strip()

def ren(s):
    s = re.sub(r"\.cover(?![-\w])", ".cv8", s)
    s = re.sub(r"\.plate(?![-\w])", ".cplate", s)
    s = re.sub(r"\.title(?![-\w])", ".ctitle", s)
    s = re.sub(r"\.seg(?=[-\s,{:.>)\[])", ".tseg", s)      # core owns .seg (the settings button group)
    return s

css = "\n".join(L[60:134])                       # section 1 of the comp CSS (lines 61-134)
css = css.replace("{{LQIP}}", lqip).replace("assets/comp/tex-paper.webp", "V8F/tex-paper.webp")
css = css.replace("var(--ground)", "var(--bg)").replace("var(--soft)", "var(--ink2)").replace("var(--read)", "var(--body)")
css = css.replace(".btn.red", ".btn-red")
css = css.replace("right:14px;top:calc(100% - 12px)", "right:22px;top:calc(100% - 12px)")                      # jury: cover tab 8 px further in
# jury / design hook: the plate's inner edge shade is neutral black, not a warm glow
css = css.replace("inset 0 0 26px 2px rgba(40,20,8,.35)", "inset 0 0 26px 2px rgba(0,0,0,.35)")
css = ren(css)
wide = """
@media (min-width:900px){
  .cv8{--gut:136px;--gut-r:56px;grid-template-columns:minmax(0,5fr) minmax(0,6fr);grid-template-rows:auto 1fr;column-gap:64px;row-gap:0;align-content:stretch;padding-top:26px;padding-bottom:64px;--tfs:200px}
  .ctitle{grid-column:1/3;grid-row:1}
  .cover-copy{grid-column:1;grid-row:2;align-self:end;margin-top:40px;gap:24px;max-width:36rem}
  .tagline{font-size:clamp(3.2rem,6.4vh,5rem);line-height:1}
  .cv8 .lede{font-size:1.4rem}
  .tip{position:absolute;top:0;right:0;left:calc(var(--gut) + (100% - var(--gut) - var(--gut-r) - 64px) * 5 / 11 + 64px);width:auto;height:100svh;min-height:600px;margin:0;aspect-ratio:auto;transform:none}
  .tip::before{display:none}
  .lift-tab{top:calc(100% - 74px);right:40px;border-top:1px solid rgba(40,25,10,.35)}
}
.cv8{--gut:46px;--gut-r:16px;--rail-h:var(--rail);--ease-out:cubic-bezier(.23,1,.32,1);--fib:url(V8F/glassine.webp);width:100vw;margin-left:calc(50% - 50vw);max-width:none}
.cv8 .cover-copy .lede{margin:0}
.cv8 .tagline{display:block;margin:0 0 14px;font:italic 600 clamp(1.6rem,6.4vw,2.6rem)/1.08 var(--body);color:var(--ink)}
.cv8 .cta{margin-top:6px;display:flex;flex-wrap:wrap;gap:10px}
.cv8 .cta a{flex:1 1 9.5rem;min-width:0;text-align:center}
.cv8 .o-set{position:static;margin:0}
.cv8 .o-set button{margin:0}
body:has(.cv8)::before{left:22px}
@media (min-width:900px){body:has(.cv8)::before{left:102px}}
@media (forced-colors:active){.ctitle,.ctitle .the,.ctitle .w{-webkit-text-stroke:0;color:CanvasText;filter:none;paint-order:normal}.cv8 .tip{forced-color-adjust:auto}}
@media (prefers-reduced-motion:reduce){.cv8 .lyr img,.cv8 .thru img{transition:none}}
"""
(B / "cover.css").write_text(css + wide)

js = "\n".join(L[683:777])                       # spring helpers + tissue + title fit (lines 684-777)
js = js.replace("COMP.hint","COMP_hint").replace("tabPark=Math.max(12,innerWidth>=900?24:t.bottom-r.top+10)","tabPark=Math.max(12,innerWidth>=900?24:t.bottom-r.top+20)").replace("up?'Lower the tissue':'Lift the tissue'","up?liftBtn.dataset.dn:liftBtn.dataset.up")
pre = ('(function(){"use strict";var D=document,R=D.documentElement,reduce=matchMedia("(prefers-reduced-motion: reduce)"),COMP={};var COMP_hint=null;\n'
       'var clamp=function(v,a,b){return v<a?a:v>b?b:v};function rb(o,d){return o*d*.55/(d+.55*Math.abs(o))}function project(v){return v*.998/(1-.998)/1000}\n')
hint = """
/* the corner lift: once, the free corner lifts off the plate a little and settles, so the hand knows the tissue lifts (instant stop on touch; none under reduced motion) */
(function(){if(reduce.matches)return;var t0=0,id=0,dead=false;function out(p){return 1-Math.pow(1-p,3)}function inout(p){return p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2}
function stop(){dead=true;cancelAnimationFrame(id);if(TS.x===0&&!TS.drag)cornerLift(0)}
tip.addEventListener("pointerdown",stop);liftBtn.addEventListener("click",stop);
function frame(t){if(dead)return;var e=t-t0,a=0;if(e<420)a=.075*out(e/420);else if(e<1120)a=.075;else if(e<2020)a=.075*(1-inout((e-1120)/900));else{cornerLift(0);return}
 if(TS.x===0&&!TS.drag)cornerLift(a);id=requestAnimationFrame(frame)}
COMP.ready.then(function(){setTimeout(function(){if(dead||TS.x!==0||TS.drag)return;t0=performance.now();id=requestAnimationFrame(frame)},180)})})();
"""
(B / "cover.js").write_text(pre + js + hint + "\n})();\n")

html = "\n".join(L[467:497])                       # <section class="cover"> ... </section>
html = html.replace('class="seg ', 'class="tseg ').replace('class="seg-in"', 'class="tseg-in"')
(B / "cover.html.src").write_text(html)
print(len(css), len(js))
