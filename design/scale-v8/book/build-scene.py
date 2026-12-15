"""Extract the pinned balance scene from comp-final.src.html into the book: scene.css (scoped under .scene8), scene.js, scene.svg.
Run after editing the comp. Class and id renames keep it clear of the core: .scene->.scene8, .scene-pin->.sp8, .ledger->.lg8, .counter->.ct8, .now->.now8, .slip->.sl8."""
import re
from pathlib import Path
H = Path(__file__).resolve().parents[1]; B = H / "book"
L = (H / "comp-final.src.html").read_text().split("\n")

def ren(s):
    for a, b in ((r"\.scene-pin", ".sp8"), (r"\.scene(?![-\w])", ".scene8"), (r"\.ledger", ".lg8"), (r"\.counter", ".ct8"), (r"\.now-t", ".now8-t"), (r"\.now(?![-\w])", ".now8"), (r"\.slip-p", ".sl8-p"), (r"\.slip(?![-\w])", ".sl8")):
        s = re.sub(a, b, s)
    return s

raw = "\n".join(L[47:53] + L[162:215])          # svg helper rules (48-53) + the scene section (163-215)
raw = re.sub(r"/\*.*?\*/", "", raw, flags=re.S)
raw = ren(raw)
out = []
for m in re.finditer(r"([^{}]+)\{([^{}]*)\}", raw):
    sel, body = m.group(1).strip(), m.group(2).strip()
    if not sel: continue
    sels = []
    for s in sel.split(","):
        s = s.strip()
        if s.startswith(".scene8"): sels.append(s)
        elif s.startswith(("body", "html", ":root", "*", "img", "a{", "a ")): continue
        else: sels.append(".scene8 " + s)
    if sels: out.append(",".join(sels) + "{" + body + "}")
css = "\n".join(out)
css = css.replace("var(--read)", "var(--body)").replace("var(--soft)", "var(--ink2)").replace("var(--card)", "var(--sf)").replace("var(--verm-text)", "var(--acc)").replace("var(--ease-out)", "cubic-bezier(.23,1,.32,1)")
css = css.replace("var(--rail-h)", "var(--rail)")
css += """
.scene8{--gut:46px;--gut-r:16px;--paper:var(--sf);--ghost:rgba(20,17,15,.2);--blind:rgba(20,17,15,.09);width:100vw;margin-left:calc(50% - 50vw);max-width:none;position:relative;z-index:1}
:root[data-theme=night] .scene8{--ghost:rgba(236,222,196,.24);--blind:rgba(236,222,196,.09)}
@media (prefers-color-scheme:dark){:root:not([data-theme=paper]) .scene8{--ghost:rgba(236,222,196,.24);--blind:rgba(236,222,196,.09)}}
@media (min-width:900px){.scene8{--gut:136px;--gut-r:56px}}
.scene8 .lg-n::before,.scene8 .lg-t::before,.scene8 .lg-v::before,.scene8 .sc-run::before,.scene8 .ct-w::before{content:attr(data-t)}
.scene8 .lg-v{font-style:italic;font-weight:650}
.scene8 .pan-img{image-rendering:auto}
html:not(.js) .scene8{display:none}
body:has(.scene8)::before{left:22px}
@media (min-width:900px){body:has(.scene8)::before{left:102px}}
"""
(B / "scene.css").write_text(css)

js = "\n".join(L[788:845])                       # the balance engine, steps, ledger placement (789-845)
js = js.replace("'#scaleWrap svg'", "'#scaleWrap8 svg'").replace("D.getElementById('nowT')", "D.getElementById('nowT8')").replace("'#ledger li:not(.lg-head)'", "'#ledger8 li'")
js = js.replace("D.getElementById('ledger')", "D.getElementById('ledger8')").replace("D.getElementById('lwin')", "D.getElementById('lwin8')").replace("D.getElementById('gradient')", "D.getElementById('gradient8')")
js = js.replace("'.slip'", "'.sl8'").replace("classList.contains('still')", "classList.contains('still')")
js = js.replace("COMP.scaleTo=function(i){cur=-1;setIdx(i,true)};", "").replace("ease:'bounce.out'", "ease:'power4.out'")
js = js.replace("scaleSvg.querySelectorAll('.slip')", "scaleSvg.querySelectorAll('.sl8')")
pre = ('(function(){"use strict";var D=document,reduce=matchMedia("(prefers-reduced-motion: reduce)"),COMP={};var clamp=function(v,a,b){return v<a?a:v>b?b:v};\n'
       'var scene=D.getElementById("gradient8");if(!scene)return;\n')
post = '''
D.fonts&&D.fonts.ready.then(function(){nowT.style.fontSize=fitSize(NAMES[cur])+'px';sizeScene();if(window.ScrollTrigger)ScrollTrigger.refresh()});
addEventListener('resize',function(){sizeScene()});
sizeScene();
if(window.gsap&&window.ScrollTrigger){gsap.registerPlugin(ScrollTrigger);var mm=gsap.matchMedia();
 mm.add({motion:'(prefers-reduced-motion: no-preference)',still:'(prefers-reduced-motion: reduce)',wide:'(min-width: 900px)'},function(ctx){var c=ctx.conditions;
  if(c.still){scene.classList.add('still');rows.forEach(function(li){li.querySelector('.ink').style.clipPath='none'});
   rows.forEach(function(li,i){if(li.querySelector('.mini'))return;var s=scaleSvg.cloneNode(true);s.classList.add('mini');s.setAttribute('aria-hidden','true');
    s.querySelectorAll('[id]').forEach(function(n){n.id=n.id+'-m'+i});s.innerHTML=s.innerHTML.replace(/url\\(#(c[a-z0-9]+)\\)/g,'url(#$1-m'+i+')');
    li.querySelector('.ink').appendChild(s);ScaleEngine(s).jump(ANG(i));panState(s,i);[].slice.call(s.querySelectorAll('.sl8')).forEach(function(w,n){w.style.opacity=n<i?1:0});[].slice.call(s.querySelectorAll('.notch')).forEach(function(w,n){w.classList.toggle('on',n===i)})});
   return function(){scene.classList.remove('still');rows.forEach(function(li){var s=li.querySelector('.mini');if(s)s.remove()})}}
  var st=gsap.timeline({onUpdate:function(){setIdx(Math.round(this.time()))},scrollTrigger:{id:'gradient8',trigger:scene,start:'top top',end:function(){return '+='+Math.round(innerHeight*(c.wide?4.2:3.6))},pin:true,scrub:.4,snap:{snapTo:'labels',inertia:false,duration:{min:.2,max:.5},delay:.05,ease:'power2.inOut'}}});
  for(var i=0;i<7;i++)st.addLabel('p'+i,i);st.to({},{duration:6})});
 addEventListener('load',function(){ScrollTrigger.refresh()})}
else{scene.classList.add('still')}
})();
'''
(B / "scene.js").write_text(pre + js + post)

svg = (H / "scale-engraved.svg.txt").read_text()
svg = svg.replace("assets/comp/", "{F}/").replace('class="slip-p"', 'class="sl8-p"').replace('class="slip"', 'class="sl8"').replace('class="slips"', 'class="sl8s"')
svg = re.sub(r'\srole="img"\saria-label="[^"]*"', "", svg, count=1)
(B / "scene.svg").write_text(svg)
print(len(css), len(js), len(svg))
