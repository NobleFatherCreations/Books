"""The Loop's v6 skin: "the transparent instrument". Everything about this book that is its own (look, cover, crisis
lines, the reader's tools). Loaded by scripts/book/build_book.py with the engine's names already defined. Text never
lives here (words are in content/loop-v2/); the cover page, the call list, the notice and the labels of the reader's
tools are the exceptions every skin carries. The v1 skin ("Under glass", design/loop-v1/skin.py) stays in the repo:
point content/loop-v2/book.json build.skin back at it to return to v5.1's look.

Concept (design/loop-v6/DESIGN.md): the book takes the attention machine apart and holds each piece still; v6 also
shows what the page itself can see about you, in a ledger on the cover, read once in your browser and kept nowhere.
  - Two surfaces from one set of rules: Instrument (blue-black, signal blue) and Archival paper (warm paper, ink blue),
    both AAA. Default follows the device; Display > Surface overrides it for this page.
  - Reading scale (18px or 21px) and Calm (stops the cover dial, every transition and every texture). Calm turns on
    by itself under prefers-reduced-motion. Settings are carried between pages inside the address you follow
    (?s=&z=&c=), never in storage or a cookie.
  - Location only (owner, 15 Dec 2026): the bar and the index show where you are (part, chapter, section), never a
    percent, a bar or a time remaining. Book decisions LO5/LO7 stand: no streaks, no score, nothing saved.
  - Fraunces for reading, IBM Plex Mono for the machine's voice (specimen slips, readouts, controls). One accent.
"""
from pathlib import Path as _Path
from urllib.parse import quote as _quote

import shutil as _shutil
from pathlib import Path as _Path
from urllib.parse import quote as _quote

BOOK = {
    "slug": "loop", "title": "The Loop", "version": "v6.0",
    "published": "2026-08-05",          # the earliest dated release in sites.json (v2); v1's date was never recorded
    "description": ("A free book on how feeds, apps and ads are built to hold your attention: dark patterns, "
                    "data brokers, AI chatbots, kids online, and what you can change."),
    "genre": ["Technology", "Psychology", "Media studies"],
    "about": ["Algorithmic manipulation", "Dark patterns", "Attention economy", "Recommendation algorithms",
              "Persuasive technology", "Surveillance advertising", "Data brokers", "Kids and teens online"],
    "keywords": ["how algorithms manipulate you", "dark patterns", "why can't I stop scrolling", "attention economy",
                 "how does the algorithm work", "data brokers", "free book"],
    "notice_short": ("This is general information, not legal advice. It isn't therapy or medical advice either, and it doesn't replace a qualified professional. Laws differ by state and by country. "
                     "If you or someone else is in danger right now, call 911."),
}


# Two surfaces. "edge" is the line that has to be seen (controls, rules: >= 3:1), "line" the quiet rule. "warm" is the
# one safety ink (the call list, the safe note), "leave" the Leave fill (white text on it is AAA on both surfaces).
LIGHT = {"bg": "#f4efe4", "panel": "#eae3d3", "card": "#fbf8f0", "fg": "#1a1814", "fg2": "#4a443a", "line": "#d6ccb8",
         "edge": "#7a7060", "hatch": "#e0d8c6", "acc": "#194573", "warm": "#8a2432", "leave": "#8a2432"}
DARK = {"bg": "#0b0e12", "panel": "#111820", "card": "#141c26", "fg": "#e8ecf1", "fg2": "#a5afbc", "line": "#1f2a36",
        "edge": "#5d6c7e", "hatch": "#172029", "acc": "#8dbbf0", "warm": "#f0909b", "leave": "#962c3a"}
LEAVE_HOVER = "#7d2230"
GLOW = {"light": ("#194573", 0.04), "dark": ("#8dbbf0", 0.05)}
# One accent for the whole book (the thirteen part inks of v5.1 are gone). The contents list still asks for --a-<part>.
ACC = {k: ("#194573", "#8dbbf0") for k in ("start", "i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x", "xi", "back")}

SAFETY = "if-its-happening-right-now"
CRISIS = {SAFETY}                                                       # no byline or share line
HEAVY = {c["slug"] for c in PLAN["chapters"] if c.get("heavy")}
# Tap-to-call wherever a chapter gives a crisis number: the safety page, the heavy chapters, and any chapter whose
# source names a helpline or a text line (read from content/loop-v2 at build time, so a rewritten chapter is picked up).
_NUM = re.compile(r"1-8(?:00|33|44|55|66|77|88)-(?:\d{3}-\d{4}|[A-Z]{2,4}-[A-Z]{3,5})|844-878-2274|741741|678-678|838255"
                  r"|\b(?:call|text|dial)(?: or (?:call|text))? (?:911|988)\b", re.I)
TEL_PAGES = {SAFETY, "where-are-you-right-now", "how-to-use-this-book"} | HEAVY | {
    s for s, ch in SH.parse(SRC).items() if _NUM.search(ch["body"])}

# The engine's telify links 1-8xx numbers, 911/988 and "text START to 88788". The Loop's lines go further, so this
# wraps it (the engine's TELIFY switch): the text lines and the image abuse helpline become links, and the two letter
# numbers do too where no digits follow in brackets (those digits are already a link). 1-800-GAMBLER stays plain: the
# book names it only to say it is no longer the national line. Every US number is written tel:+1..., which dials from
# any phone, including one set to another country.
_TXT = [
    (re.compile(r"(\b[Tt]ext HOME to )(741741)\b"), r'\1<a class="tel" href="sms:741741?body=HOME">\2</a>'),
    (re.compile(r"(\b[Tt]ext START to )(678-678)(?![\w-])"), r'\1<a class="tel" href="sms:678678?body=START">\2</a>'),
    (re.compile(r"(\b[Tt]ext )(838255)\b"), r'\1<a class="tel" href="sms:838255">\2</a>'),
    (re.compile(r"(?<![\w-])(844-878-2274)(?![\w-])"), r'<a class="tel" href="tel:+18448782274">\1</a>'),
    (re.compile(r"(?<![\w-])(1-800-MY-RESET)(?![\w-])(?! \(1-8)"), r'<a class="tel" href="tel:+18006973738">\1</a>'),
    (re.compile(r"(?<![\w-])(1-800-CALL-FBI)(?![\w-])(?! \(1-8)"), r'<a class="tel" href="tel:+18002255324">\1</a>'),
]


def TELIFY(h):
    """telify, then the lines above (never inside a tag or an existing link), then tel:1800... as tel:+1800..."""
    out, in_a = [], 0
    for part in re.split(r"(<[^>]+>)", telify(h)):
        if part.startswith("<"):
            in_a += 1 if re.match(r"<a[\s>]", part) else (-1 if part.startswith("</a") else 0)
        elif not in_a:
            for rx, rep in _TXT:
                part = rx.sub(rep, part)
        out.append(part)
    return re.sub(r'href="tel:1(8\d{9})"', r'href="tel:+1\1"', "".join(out))


# ---------------------------------------------------------------- fonts: Fraunces (reading) and IBM Plex Mono (the machine)
FONT_DIR = _Path(__file__).with_name("f")
FONT_FILES = ["fraunces-roman.woff2", "fraunces-italic.woff2", "plexmono-400.woff2", "plexmono-500.woff2"]


def _sync_fonts():
    """Make the build's f/ hold exactly this skin's fonts (copied from design/loop-v6/f, never fetched)."""
    dest = OUT / "f"
    dest.mkdir(parents=True, exist_ok=True)
    for name in FONT_FILES:
        src, dst = FONT_DIR / name, dest / name
        if not dst.exists() or dst.read_bytes() != src.read_bytes():
            _shutil.copyfile(src, dst)
    for old in list(dest.glob("*.woff2")) + list(dest.glob("*.ttf")):
        if old.name not in FONT_FILES:
            old.unlink()


_sync_fonts()


def _face(fam, style, weight, file):
    return (f"@font-face{{font-family:'{fam}';font-style:{style};font-weight:{weight};font-display:swap;"
            f"src:url({BASE}/f/{file}) format('woff2')}}")


FONTS = "".join([_face("Fraunces", "normal", "400 700", "fraunces-roman.woff2"),
                 _face("Fraunces", "italic", "400 700", "fraunces-italic.woff2"),
                 _face("Plex Mono", "normal", "400", "plexmono-400.woff2"),
                 _face("Plex Mono", "normal", "500", "plexmono-500.woff2")])


def _vars(p):
    return ";".join(f"--{k}:{v}" for k, v in p.items())


def _rgba(hexcol, a):
    h = hexcol.lstrip("#")
    return f"rgba({int(h[0:2], 16)},{int(h[2:4], 16)},{int(h[4:6], 16)},{a})"


_ACC_VARS = ":root{" + ";".join(f"--a-{k}:var(--acc)" for k in ACC) + "}"


def _mask(svg):
    u = 'url("data:image/svg+xml,' + _quote(svg, safe="") + '")'
    return f"-webkit-mask:{u} center/contain no-repeat;mask:{u} center/contain no-repeat;"


# The loop, open: the v4 refresh mark (library/loop/index.html, LOGO). It sits in the bar and over the cover title.
LOOP_OPEN = ("<path d='M35 22a13 13 0 11-4.2-9.6'/><path d='M31.5 3.5V13h-9.4'/>"
             "<circle cx='22' cy='22' r='3.4' fill='black' stroke='none'/>")
MASK_MARK = _mask("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 44 44' fill='none' stroke='black' "
                  f"stroke-width='2.6' stroke-linecap='round' stroke-linejoin='round'>{LOOP_OPEN}</svg>")
MASK_SEARCH = _mask("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' "
                    "stroke-width='2' stroke-linecap='round'><circle cx='11' cy='11' r='7.5'/><path d='m20.5 20.5-4.2-4.2'/></svg>")
MASK_PRINT = mask("printer") if "printer" in ICONS else _mask(
    "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='1.75' "
    "stroke-linejoin='round'><path d='M6 9V3h12v6'/><rect x='3' y='9' width='18' height='8' rx='2'/><path d='M7 14h10v7H7z'/></svg>")

MASK_TUNE = _mask("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2' "
                  "stroke-linecap='round'><path d='M4 7h9M17 7h3M4 17h3M11 17h9'/><circle cx='15' cy='7' r='2'/><circle cx='9' cy='17' r='2'/></svg>")
MASK_LIST = _mask("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2' "
                  "stroke-linecap='round'><path d='M9 6h11M9 12h11M9 18h11M4 6h.01M4 12h.01M4 18h.01'/></svg>")

# The skin's CSS lives in design/loop-v6/loop.css (placeholders in %CAPS%; comments are stripped from the pages).
CSS = (_Path(__file__).with_name("loop.css")).read_text()
CSS = CSS.replace("/*SHELL_CSS*/", SH.SHELL_CSS)
CSS = CSS.replace("%LIGHT%", _vars(LIGHT)).replace("%DARK%", _vars(DARK)) \
    .replace("%LEAVE_HOVER%", LEAVE_HOVER) \
    .replace("%GLOW_L%", _rgba(*GLOW["light"])).replace("%GLOW_D%", _rgba(*GLOW["dark"])) \
    .replace("%MASK_ARROW%", mask("arrow")).replace("%MASK_MARK%", MASK_MARK).replace("%MASK_SEARCH%", MASK_SEARCH) \
    .replace("%MASK_TUNE%", MASK_TUNE).replace("%MASK_LIST%", MASK_LIST).replace("%MASK_PRINT%", MASK_PRINT)
CSS = _ACC_VARS + CSS
assert not re.search(r"%[A-Z_]{3,}%", CSS), "an unreplaced placeholder is left in the CSS"
CSS = re.sub(r"\s*\n\s*", "", re.sub(r"/\*.*?\*/", "", CSS, flags=re.S))

# ---------------------------------------------------------------- the reader's tools: scripts that only add, never hide
# Nothing here stores anything, counts anything or leaves the page. Each tool builds itself from what is already in
# the HTML, so with scripts off the page reads the same: every step of a list is there, there is no stop mark to place,
# and a sheet prints with the chapter. Labels and announcements are the only words here.
# WALK: the headings whose ordered list describes how a mechanism runs, step by step (not instructions to follow, and
# never a safety list: steps to take in a crisis are never put behind a button).
WALK = ["what-happens-in-the-second-before-a-post-appears", "what-are-the-eight-stages-on-a-platform",
        "what-happens-in-those-milliseconds", "how-do-i-follow-the-money", "where-did-the-pause-go",
        "why-does-the-app-push-parlays-so-hard", "how-does-a-feed-change-what-you-like"]
_RING = ('<svg viewBox="0 0 44 44" aria-hidden="true" focusable="false"><circle class="rg" cx="22" cy="22" r="13"/>'
         '<circle class="dot" cx="22" cy="22" r="3.4"/></svg>')
EXTRA_JS = (r"""<script>
(function(){var D=document,H=D.documentElement;if(!D.querySelector||!D.body||![].forEach||!Element.prototype.closest||!D.body.classList)return;
function el(t,c,x){var e=D.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
function btn(c,x){var b=el('button','lt-btn '+c,x);b.type='button';return b}
var live=el('p','sr');live.setAttribute('role','status');D.body.appendChild(live);
function say(t){live.textContent='';setTimeout(function(){live.textContent=t},60)}
var motion=!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches);
[].forEach.call(D.querySelectorAll('.tbl'),function(t){if(t.scrollWidth>t.clientWidth+1){t.tabIndex=0;t.setAttribute('role','region');t.setAttribute('aria-label','Table, scrolls sideways')}});
var art=D.querySelector('main>article');if(!art)return;
[].forEach.call(art.querySelectorAll('.dv-p>.dv:first-child .dv-t'),function(t){if(!/^[“"]/.test(t.textContent.trim()))t.classList.add('dv-desc')});
var WALK=%WALK%;
WALK.forEach(function(id){var h=D.getElementById(id);if(!h||h.parentNode!==art)return;var ol=h.nextElementSibling;
while(ol&&ol.tagName!=='OL'&&ol.tagName!=='H2')ol=ol.nextElementSibling;if(!ol||ol.tagName!=='OL')return;
var li=[].slice.call(ol.children),k=0;if(li.length<3)return;
var go=btn('walk-go','Step through it'),bar=el('div','walk-bar'),back=btn('walk-b','Back'),next=btn('walk-n','Next step'),all=btn('walk-a','Show all at once');
bar.setAttribute('role','group');bar.setAttribute('aria-label','Step through: '+h.textContent.trim());bar.hidden=true;
bar.appendChild(back);bar.appendChild(next);bar.appendChild(all);ol.parentNode.insertBefore(go,ol);ol.parentNode.insertBefore(bar,ol.nextSibling);
function show(){li.forEach(function(x,i){x.className=i===k?'on':'';if(i===k)x.setAttribute('aria-current','step');else x.removeAttribute('aria-current')});
back.setAttribute('aria-disabled',String(k===0));next.textContent=k===li.length-1?'Finish':'Next step';
var r=li[k].getBoundingClientRect();if(r.top<80||r.bottom>innerHeight-150)li[k].scrollIntoView({block:'center',behavior:motion?'smooth':'auto'});
say('Step '+(k+1)+' of the list. '+li[k].textContent.trim())}
function stop(t){ol.classList.remove('walking');li.forEach(function(x){x.className='';x.removeAttribute('aria-current')});bar.hidden=true;go.hidden=false;go.focus();say(t)}
go.onclick=function(){k=0;ol.classList.add('walking');bar.hidden=false;go.hidden=true;show();next.focus()};
back.onclick=function(){if(k>0){k--;show()}};
next.onclick=function(){if(k<li.length-1){k++;show()}else stop('That was the last step. All steps are shown.')};
all.onclick=function(){stop('All steps are shown.')}});
var hs=[].filter.call(art.children,function(x){return x.tagName==='H2'}),row=D.querySelector('.hrow');
if(row&&hs.length>2&&!D.querySelector('.callnow')){var d=el('details','stopat'),s=el('summary',0,'Pick a place to stop'),box=el('div','sa-in'),ul=el('ul'),mark=null;
box.appendChild(el('p',0,'Choose the last section you want to read now. A stop mark goes in the page after it. Nothing is saved: the mark is gone when you leave or reload.'));
hs.slice(0,-1).forEach(function(h,i){var b=el('button','sa-b','After “'+h.textContent.trim()+'”');b.type='button';b.onclick=function(){place(i)};var l=el('li');l.appendChild(b);ul.appendChild(l)});
box.appendChild(ul);d.appendChild(s);d.appendChild(box);row.appendChild(d);
function clear(){if(mark&&mark.parentNode)mark.parentNode.removeChild(mark);mark=null}
function place(i){clear();var t=hs[i].textContent.trim(),p=el('p'),rm=btn('sm-x','Remove this stop');mark=el('div','stopmark');mark.setAttribute('role','note');mark.setAttribute('aria-label','Your stop');
mark.innerHTML='%RING%';p.appendChild(el('b',0,'Your stop.'));p.appendChild(D.createTextNode(' You chose to stop after “'+t+'”.'));mark.appendChild(p);
rm.onclick=function(){clear();s.focus();say('Stop mark removed.')};mark.appendChild(rm);art.insertBefore(mark,hs[i+1]);d.open=false;s.focus();say('Stop mark placed after '+t+'.')}}
if(window.print){[].forEach.call(art.querySelectorAll('.blk-sheet'),function(sh){var b=btn('sh-print','Print this sheet');
b.onclick=function(){H.classList.add('print-one');sh.classList.add('printing');window.print()};sh.appendChild(b)});
addEventListener('afterprint',function(){H.classList.remove('print-one');[].forEach.call(D.querySelectorAll('.printing'),function(x){x.classList.remove('printing')})})}
})();
</script>""").replace("%WALK%", json.dumps(WALK)).replace("%RING%", _RING)


# ---------------------------------------------------------------- the instrument: display settings, chapter index, peek card,
# location readout, the ledger. Nothing here stores anything: no storage, no cookie, no request but the contents page
# (same site) for the index. Settings travel inside the link you follow (?s=&z=&c=) and are gone when you type an address.
TOOLS_JS = r"""<script>
(function(){var D=document,H=D.documentElement,B='%BASE%',LEAVE='https://google.com';
if(!D.querySelector||!D.body||!window.URLSearchParams||!HTMLDialogElement)return;
function el(t,c,x){var e=D.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
function mq(q){return !!(window.matchMedia&&matchMedia(q).matches)}
function go(){try{D.title='New Tab';D.body.innerHTML=''}catch(e){}location.replace(LEAVE)}
D.addEventListener('click',function(e){var t=e.target.closest&&e.target.closest('[data-leave]');if(t){e.preventDefault();e.stopImmediatePropagation();go()}},true);
D.addEventListener('keydown',function(e){if(e.key!=='Escape')return;if(D.querySelector('dialog[open]')){e.stopImmediatePropagation();return}if(!D.querySelector('.nf-open,[data-nf-open]')){e.stopImmediatePropagation();go()}},true);
var Q=new URLSearchParams(location.search),S={s:Q.get('s'),z:Q.get('z'),c:Q.get('c')},reduce=mq('(prefers-reduced-motion: reduce)');
function calm(){return S.c==='1'||(S.c!=='0'&&reduce)}
function apply(){S.s==='paper'||S.s==='instrument'?H.setAttribute('data-surface',S.s):H.removeAttribute('data-surface');
S.z==='large'?H.setAttribute('data-scale','large'):H.removeAttribute('data-scale');calm()?H.setAttribute('data-calm','on'):H.removeAttribute('data-calm')}
apply();
function carry(h){var u;try{u=new URL(h,location.href)}catch(e){return h}
if(u.origin!==location.origin||u.pathname.indexOf(B+'/')!==0&&u.pathname!==B)return h;
['s','z','c'].forEach(function(k){S[k]?u.searchParams.set(k,S[k]):u.searchParams.delete(k)});return u.pathname+u.search+u.hash}
D.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');if(!a||e.defaultPrevented||e.button||e.metaKey||e.ctrlKey||e.shiftKey||a.target)return;
if(S.s||S.z||S.c)a.setAttribute('href',carry(a.getAttribute('href')))});
function dlg(id,title){var d=el('dialog','ix');d.id=id;d.setAttribute('aria-labelledby',id+'-t');
var h=el('div','ix-h'),t=el('h2',0,title);t.id=id+'-t';var x=el('button','ix-x','Close');x.type='button';x.onclick=function(){d.close()};
h.appendChild(t);h.appendChild(x);d.appendChild(h);var b=el('div','ix-b');d.appendChild(b);
d.addEventListener('click',function(e){if(e.target===d)d.close()});D.body.appendChild(d);d.body=b;d.titleEl=t;return d}
function seg(parent,label,note,opts,get,set){var g=el('div','ix-grp'),h=el('h3',0,label);g.appendChild(h);if(note)g.appendChild(el('p',0,note));
var s=el('div','ix-seg'),bs=[];opts.forEach(function(o){var b=el('button',0,o[1]);b.type='button';b.onclick=function(){set(o[0]);sync()};bs.push([b,o[0]]);s.appendChild(b)});
function sync(){bs.forEach(function(p){p[0].setAttribute('aria-pressed',String(get()===p[1]))})}
sync();g.appendChild(s);parent.appendChild(g);return sync}
/* ---- display ---- */
var bar=D.querySelector('.bar'),dock=D.querySelector('.dock'),cal=null;
if(bar){cal=el('button','cal','Display');cal.type='button';cal.setAttribute('aria-haspopup','dialog');cal.setAttribute('aria-expanded','false');bar.appendChild(cal);
var cd=dlg('ix-cal','Display');var syncs=[];
syncs.push(seg(cd.body,'Surface','Instrument is dark and blue. Archival paper is warm and light. Both meet the highest contrast level.',
[['instrument','Instrument'],['paper','Archival paper'],['auto','Match my device']],function(){return S.s==='instrument'||S.s==='paper'?S.s:'auto'},
function(v){S.s=v==='auto'?null:v;apply()}));
syncs.push(seg(cd.body,'Reading size','Standard is 18 pixels. Large is 21.',[['std','Standard'],['large','Large']],function(){return S.z==='large'?'large':'std'},
function(v){S.z=v==='large'?'large':null;apply()}));
syncs.push(seg(cd.body,'Calm','Stops the cover dial and every transition. '+(reduce?'Your device asks for less motion, so Calm is on until you turn it off.':'It turns on by itself when your device asks for less motion.'),
[['on','Calm on'],['off','Calm off']],function(){return calm()?'on':'off'},function(v){S.c=v==='on'?'1':'0';apply()}));
var note=el('p','ix-st','These settings last until you type a new address or reload. Nothing is saved on this device.');cd.body.appendChild(note);
cal.onclick=function(){cd.showModal();cal.setAttribute('aria-expanded','true')};
cd.addEventListener('close',function(){cal.setAttribute('aria-expanded','false');cal.focus()});
var mqs=window.matchMedia&&matchMedia('(max-width:520px)');
function place(){var ft=D.querySelector('footer .wrap');if(mqs&&mqs.matches){if(dock){cal.className='';dock.insertBefore(cal,dock.querySelector('.leave'))}else if(ft){cal.className='lt-btn';ft.insertBefore(cal,ft.querySelector('.disc'))}}else{cal.className='cal';bar.appendChild(cal)}}
if(mqs){mqs.addEventListener?mqs.addEventListener('change',place):0}place()}
/* ---- the index, filled from the contents page; the peek card reads the same list ---- */
var data=null,loading=null,slug=location.pathname.replace(/\/$/,'').replace(/\.html$/,'').split('/').pop();
function load(){if(data)return Promise.resolve(data);if(loading)return loading;
loading=fetch(B+'/contents',{credentials:'omit'}).then(function(r){if(!r.ok)throw 0;return r.text()}).then(function(t){
var doc=new DOMParser().parseFromString(t,'text/html'),out=[];
[].forEach.call(doc.querySelectorAll('.path>li'),function(li){var h=li.querySelector('h3'),sm=h&&h.querySelector('small'),g={part:sm?sm.textContent.trim():'',name:h?h.textContent.replace(sm?sm.textContent:'','').trim():'',items:[]};
[].forEach.call(li.querySelectorAll('ol a'),function(a){var b=a.querySelector('b'),s=a.querySelector('span');
g.items.push({slug:a.getAttribute('href').replace(/\/$/,'').split('/').pop(),title:b?b.textContent.trim():a.textContent.trim(),q:s?s.textContent.trim():'',part:(g.part+' '+g.name).trim()})});out.push(g)});
data=out;return out}).catch(function(){loading=null;return null});return loading}
function flat(){var f=[];(data||[]).forEach(function(g){g.items.forEach(function(i){f.push(i)})});return f}
var xd=dlg('ix-index','Chapter index'),trig=null;
var qi=el('input','ix-q');qi.type='search';qi.id='ix-q';qi.autocomplete='off';qi.spellcheck=false;qi.setAttribute('aria-label','Filter chapters by title or question');qi.placeholder='Filter by a word or a question';
var st=el('p','ix-st');st.setAttribute('role','status');var nav=el('div','ix-seg'),list=el('div');
xd.body.appendChild(qi);xd.body.appendChild(st);xd.body.appendChild(nav);xd.body.appendChild(list);
function hi(node,text,w){node.textContent='';if(!w){node.textContent=text;return}var i=text.toLowerCase().indexOf(w);if(i<0){node.textContent=text;return}
node.appendChild(D.createTextNode(text.slice(0,i)));node.appendChild(el('mark',0,text.slice(i,i+w.length)));node.appendChild(D.createTextNode(text.slice(i+w.length)))}
function draw(){list.textContent='';nav.textContent='';var f=flat(),k=f.map(function(i){return i.slug}).indexOf(slug);
function step(lbl,i){var a=el('a',0,lbl+': '+i.title);a.href=carry(B+'/'+i.slug);a.className='ix-a';nav.appendChild(a)}
if(k>0)step('Previous',f[k-1]);if(k>=0&&k<f.length-1)step('Next',f[k+1]);
var words=qi.value.trim().toLowerCase().split(/\s+/).filter(Boolean),n=0;
(data||[]).forEach(function(g){var box=el('section','ix-g'),h=el('h3',0,g.part?g.part+' · '+g.name:g.name),ol=el('ol'),c=0;
g.items.forEach(function(i){var hay=(i.title+' '+i.q+' '+i.part).toLowerCase();if(!words.every(function(w){return hay.indexOf(w)>-1}))return;
var li=el('li'),a=el('a');a.href=carry(B+'/'+i.slug);var t=el('span');hi(t,i.title,words[0]);a.appendChild(t);var s=el('small',0,i.q);a.appendChild(s);
if(i.slug===slug)a.setAttribute('aria-current','location');li.appendChild(a);ol.appendChild(li);c++;n++});
if(c){box.appendChild(h);box.appendChild(ol);list.appendChild(box)}});
st.textContent=words.length?(n===1?'1 chapter matches.':n+' chapters match.'):'';
if(!n&&words.length){var m=el('p','ix-st','Nothing matches that. ');var a=el('a',0,'Search the full text');a.href=carry(B+'/search#'+encodeURIComponent(qi.value.trim()));m.appendChild(a);list.appendChild(m)}}
qi.addEventListener('input',draw);
function openIndex(e){if(e)e.preventDefault();trig=D.activeElement;
load().then(function(d){if(!d){location.href=carry(B+'/contents');return}draw();xd.showModal();qi.focus();var c=list.querySelector('[aria-current]');if(c)c.scrollIntoView({block:'center'})})}
xd.addEventListener('close',function(){if(trig&&trig.focus)trig.focus()});
var dc=dock&&[].filter.call(dock.querySelectorAll('a'),function(a){return /\/contents$/.test(a.getAttribute('href'))})[0];if(dc){dc.textContent='Index';dc.setAttribute('aria-haspopup','dialog');dc.onclick=openIndex}
/* ---- where you are: part, chapter, section. Never how far. ---- */
var hh=D.querySelector('h1'),loc=D.querySelector('.loc a');
if(bar&&hh&&loc){var co=el('button','coord');co.type='button';co.setAttribute('aria-haspopup','dialog');co.setAttribute('aria-label','Chapter index. You are in '+loc.textContent+', '+hh.textContent);
var lb=el('b',0,loc.textContent),ct=D.createTextNode(' / '+hh.textContent),sc=D.createTextNode('');co.appendChild(lb);co.appendChild(ct);co.appendChild(sc);bar.insertBefore(co,bar.querySelector('.leave'));co.onclick=openIndex;
var hs=[].slice.call(D.querySelectorAll('main>article>h2')),tk=0;
function spy(){tk=0;var cur=null;hs.forEach(function(h){if(h.getBoundingClientRect().top<160)cur=h});sc.nodeValue=cur?' / '+cur.textContent:''}
if(hs.length){addEventListener('scroll',function(){if(!tk)tk=requestAnimationFrame(spy)},{passive:true});spy()}}
/* ---- peek: a chapter link inside the text shows where it goes first, then you choose ---- */
var pk=el('dialog','ix');pk.id='ix-peek';pk.setAttribute('aria-labelledby','ix-peek-t');D.body.appendChild(pk);
pk.addEventListener('click',function(e){if(e.target===pk)pk.close()});
var art=D.querySelector('main>article'),pf=null;
if(art){addEventListener('load',function(){(window.requestIdleCallback||function(f){setTimeout(f,1500)})(function(){load()})});
art.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');if(!a||e.button||e.metaKey||e.ctrlKey||e.shiftKey||a.target||!data)return;
var p=a.getAttribute('href').split('#')[0].replace(/\/$/,'').split('/').pop(),it=flat().filter(function(i){return i.slug===p&&a.getAttribute('href').indexOf(B+'/')===0})[0];
if(!it||it.slug===slug||a.closest('.blk-bridge'))return;e.preventDefault();pf=a;pk.textContent='';
pk.appendChild(el('p','k',it.part));var t=el('h2',0,it.title);t.id='ix-peek-t';pk.appendChild(t);pk.appendChild(el('p','d',it.q));
var acts=el('div','acts'),go1=el('a',0,'Open it');go1.href=carry(a.getAttribute('href'));var kp=el('button',0,'Keep reading');kp.type='button';kp.onclick=function(){pk.close()};
acts.appendChild(go1);acts.appendChild(kp);pk.appendChild(acts);pk.showModal();kp.focus()});
pk.addEventListener('close',function(){if(pf&&pf.focus)pf.focus()})}
/* ---- the ledger, read once from this browser ---- */
var lg=D.querySelector('.ledger');
if(lg){function put(k,v,z){var d=lg.querySelector('[data-k="'+k+'"]');if(!d)return;d.textContent=v;if(z)d.parentNode.className+=' zero'}
var n=0,ck=0;try{n=localStorage.length+sessionStorage.length}catch(e){}try{ck=D.cookie?D.cookie.split(';').length:0}catch(e){}
var ref='';try{ref=D.referrer?new URL(D.referrer).hostname:''}catch(e){}
put('screen',innerWidth+' × '+innerHeight+' px at '+(devicePixelRatio||1)+'×');
put('pointer',(mq('(pointer: fine)')?'Mouse or trackpad':'Touch')+(mq('(hover: hover)')?', can hover':', cannot hover'));
put('scheme',mq('(prefers-color-scheme: dark)')?'Dark':'Light');
put('motion',reduce?'Asks for less motion':'No preference');
put('lang',navigator.language||'unknown');
try{put('tz',Intl.DateTimeFormat().resolvedOptions().timeZone)}catch(e){put('tz','unknown')}
put('ref',ref||'Nothing (no referring page)');
put('kept',n+' items in storage, '+ck+' cookies',!n&&!ck);
var fg=D.querySelector('.cover figure'),rt=D.querySelector('.reticle');
if(fg&&rt){var o=rt.querySelector('output');fg.addEventListener('pointermove',function(e){var r=fg.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top;
rt.style.transform='translate('+x+'px,'+y+'px)';var a=Math.round((Math.atan2(x-r.width/2,r.height/2-y)*180/Math.PI+360)%360);o.textContent=a+'°'})}}
})();
</script>"""


def _dial():
    import math
    c, tick = 300, []
    for i in range(120):
        a = math.radians(i * 3)
        r1, r2 = (258, 290) if i % 10 == 0 else (276, 290)
        tick.append(f"M{c + r1 * math.sin(a):.1f} {c - r1 * math.cos(a):.1f}L{c + r2 * math.sin(a):.1f} {c - r2 * math.cos(a):.1f}")
    return ('<svg class="dial" viewBox="0 0 600 600" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true" focusable="false">'
            f'<path class="ticks" d="{"".join(tick)}"/><circle cx="300" cy="300" r="236"/>'
            '<circle class="sweep" cx="300" cy="300" r="236" stroke-width="3" stroke-dasharray="150 1333" stroke-linecap="round"/>'
            '<circle cx="300" cy="300" r="150" stroke-dasharray="2 10"/>'
            f'<g class="mk" transform="translate(222 222) scale(3.55)" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{LOOP_OPEN}</g></svg>')


EXTRA_JS = EXTRA_JS + TOOLS_JS.replace("%BASE%", BASE)


def part_vars(part):
    """(theme colour, :root properties). One accent for the whole book, so nothing per part."""
    return LIGHT["bg"], ""


PROGRESS = False          # LO5: no scroll progress bar (the engine drops div.prog)
POSITION = False          # LO5: no "chapter k of n" position counter (the engine drops it from the location line)
# Leave is first in every page's tab order and is a real link: with scripts on it blanks the page (as How to use this
# book says); with scripts off it opens a search page, which is nowhere you were.
LEAVE_HREF = "https://google.com"
LEAVE_LABEL = "Leave now"
LEAVE_REL = "noopener noreferrer"
LEAVE_FIRST = True
SEARCH_NOSCRIPT = (f'Search needs JavaScript, which is off in this browser. Every chapter is listed on '
                   f'<a href="{BASE}/contents">the contents page</a>, by part, with the question it answers.')
TELIFY_ALL = True         # the one-page book (all.html, for reading offline) gets the same tappable lines
ALL_UNIQUE_IDS = True     # the one-page book: each chapter's heading ids carry its slug, so no two share an id
OG_ALT = "The Loop by Shae Stovell: the machine that learns you. A free book on how apps and feeds hold attention"
HELP_SLUG = SAFETY
ABOUT_SLUG = "how-to-use-this-book"
WHOLE_DESC = True   # pass B, 13 Dec: meta descriptions in whole sentences, never cut with "…"
# pass B, 13 Dec: one line on the last page naming sibling books, plain links (no counters, nothing tracked)
HELP_FOOT = True   # owner, round 4 (13 Dec 2026): one small help line (911, 988, the DV hotline) in every page's footer
RELATED_LINE = ('If this book was useful, two others of mine go with it: <a href="https://noblefathercreations.com/fracture">The Fracture</a>, on where the money ends up, and <a href="https://noblefathercreations.com/fractal">The Fractal</a>, on the same manipulation pattern at every scale.')
ABOUT_LABEL = "How to use this book"
PRELOAD = ["fraunces-roman", "plexmono-400"]
TERMS_SLUG, TERMS_NAME = "terms-and-who-coined-them", "Attention, algorithm and dark-pattern terms"
PARTS_HEADING = ("the-parts", "The parts")
CONTENTS_DESC = ("Every chapter of The Loop, a free book on how feeds, apps and ad systems are built to hold "
                 "attention, by part.")



def part_accent(pid):
    """Used inline in the contents list (style="--pa:..."): a variable, so the dark paper gets its own ink."""
    return f"var(--a-{pid})"


# VERIFY BEFORE FREEZE: every number and service name below is to be checked on the service's own site and must match
# the safety chapter's own wording (content/loop-v2/00-start.md, "If it's happening right now"), which is where each of
# these seven lines and its digits were copied from on 12 December 2026.
# (main link, shown number, who it is for, optional second link, its label)
CALLS = [("tel:911", "911", "If you or someone else is in danger right now", None, None),
         ("tel:988", "988", "988 Suicide & Crisis Lifeline, if you’re thinking about not being here or worried about someone",
          "sms:988", "Text 988 instead"),
         ("sms:741741?body=HOME", "Text HOME to 741741", "Crisis Text Line, if texting is easier than talking", None, None),
         ("tel:+18664887386", "1-866-488-7386", "The Trevor Project, for LGBTQ+ young people",
          "sms:678678?body=START", "Text START to 678-678"),
         ("tel:+18008435678", "1-800-843-5678",
          "NCMEC CyberTipline: report a child being exploited online, or a threat to share an image of someone under 18", None, None),
         ("tel:+18448782274", "844-878-2274",
          "The Cyber Civil Rights Initiative’s Image Abuse Helpline, open 24 hours a day, for people in the US", None, None),
         ("tel:+18006973738", "1-800-MY-RESET",
          "The National Problem Gambling Helpline (1-800-697-3738), about your own betting or someone else’s",
          "sms:+18006973738", "Text 1-800-MY-RESET")]


def callnow(slug):
    if slug != SAFETY:
        return ""
    li = []
    for h, n, w, h2, l2 in CALLS:
        alt = f'<a class="alt" href="{h2}">{html.escape(l2)}</a>' if h2 else ""
        li.append(f'<li><a href="{h}"><b>{html.escape(n)}</b><span>{html.escape(w)}</span></a>{alt}</li>')
    return '<ul class="callnow" aria-label="Call or text now">' + "".join(li) + "</ul>"



def index_html():
    body_parts = [p["id"] for p in PLAN["parts"] if p["id"] not in ("start", "back", "tools")]
    words = {9: "nine", 10: "ten", 11: "eleven", 12: "twelve", 13: "thirteen"}
    nparts = words.get(len(body_parts), str(len(body_parts)))
    graph = [dict(S.book_node(BOOK, [CH[s] for s in ORDER]), **{"mainEntityOfPage": URL}),
             {"@type": "WebPage", "@id": URL, "url": URL, "name": "The Loop: A Free Book on How Apps and Algorithms Hold Your Attention",
              "description": BOOK["description"], "inLanguage": "en", "about": {"@id": URL + "#book"},
              "dateModified": S.TODAY, "isAccessibleForFree": True, "license": S.LICENSE_URL}, S.PERSON, S.ORG]
    start_list = "".join(f'<li><a href="{BASE}/{s}">{html.escape(CH[s]["title"])}</a></li>' for s in PARTS["start"]["chapters"])
    safe = ('<p>If you or someone else is in danger right now, call <a class="tel" href="tel:911">911</a>. '
            'If you’re thinking about not being here, call or text <a class="tel" href="tel:988">988</a>. '
            'If someone is threatening to share an image of you, or money is leaving your account right now, go to '
            f'<a href="{BASE}/{SAFETY}">If it’s happening right now</a>.</p>'
            '<p>The <b>Leave now</b> button at the top clears this page, and so does pressing Escape.</p>')
    rows = [("screen", "Window"), ("pointer", "Pointer"), ("scheme", "Colour scheme"), ("motion", "Motion"),
            ("lang", "Language"), ("tz", "Time zone"), ("ref", "Came from"), ("kept", "Kept by this book")]
    ledger = "".join(f'<div class="row"><dt>{k}</dt><dd data-k="{i}">Needs scripts to read</dd></div>' for i, k in rows)
    body = (f'<div class="sky"><div class="cover home-bg"><div><p class="vol">Volume I of <a href="https://noblefathercreations.com/">The Catalogue</a></p>'
            '<h1>The Loop</h1><p class="sub">The machine that learns you</p>'
            '<p class="q">How feeds, apps and ad systems are built to hold your attention, what that does to you, '
            'and what you can change. Explained by how the machine works, not by how scary it is.</p>'
            '<p class="stance">This book uses none of the tools it describes: no streaks, no progress bar, no badges, '
            'no saved place, nothing stored on your device.</p></div>'
            f'<figure>{_dial()}<div class="reticle" aria-hidden="true"><svg viewBox="0 0 36 36" fill="none" stroke="currentColor" stroke-width="1.5">'
            '<circle cx="18" cy="18" r="9"/><path d="M18 2v8M18 26v8M2 18h8M26 18h8"/></svg><output></output></div></figure></div></div>\n<main id="text">'
            f'<div class="safe" role="note" aria-label="If it’s urgent">{safe}</div>'
            f'<section class="sec" aria-labelledby="st-h"><h2 id="st-h">Start here</h2>'
            '<p class="lede">No account and nothing to sign up for. The site counts visits anonymously; the book keeps no '
            'record of what you read.</p>'
            f'<ul class="where">{start_list}</ul></section>'
            '<section class="sec ledger-sec" aria-labelledby="lg-h"><h2 id="lg-h">What this page can see</h2>'
            '<p class="lede">Any page you open can read these without asking. This one reads them once, in your browser, to show you. '
            'The book keeps none of it and sends none of it. The site’s visit counter is separate, and counts pages, not people.</p>'
            f'<div class="ledger"><div class="ledger-h"><span>Read on this page</span><span>Not saved</span></div><dl>{ledger}</dl></div></section>'
            f'<section class="sec" aria-labelledby="s-h"><h2 id="s-h">Search</h2><p class="lede">Type it the way you’d say it. Nothing you type leaves this page.</p>'
            f'<form class="find" action="{BASE}/search" method="get" role="search"><label class="skip" for="q">Search the book</label>'
            '<input id="q" type="search" placeholder="why can’t I stop scrolling…" autocomplete="off" spellcheck="false"><button type="submit">Search</button></form></section>'
            f'<section class="sec" id="contents" aria-labelledby="c-h"><h2 id="c-h">Contents</h2>'
            f'<p class="lede">{nparts.capitalize()} parts, then the back of the book. Every chapter stands alone, with its sources.</p>'
            f'{contents_list()}</section>'
            '<section class="sec updates" id="updates" aria-labelledby="u-h"><h2 id="u-h">Updates</h2>'
            '<p class="lede"><b>v6 · December 2026.</b> A new look: a dark instrument page and a warm paper page, both easy on the eyes, '
            'with a Display menu for surface, reading size and calm. A chapter index that filters as you type, a preview before a link '
            'takes you to another chapter, and a plain list of what this page can see about you. The words are unchanged.</p>'
            f'<p class="lede"><b>v5.1 · 14 December 2026.</b> Every web address in the sources is now a link, and a new <a href="{BASE}/sources">Sources</a> page lists every source in the book with the chapters that use it. A new share picture for links.</p>'
            f'<p class="lede"><b>v5 · December 2026.</b> The remake. The book is rewritten for readers in the US, with EU '
            f'and UK rules named where they are the ones platforms follow, and reorganized into {nparts} parts, growing from '
            f'47 chapters to {len(ORDER)} pages, with every old address kept. New parts cover AI chatbots and feeds, kids and '
            'teens, and getting your data back. Rebuilt chapters open with a two-minute version and end with one small step; '
            'fast-moving facts are dated. The questions at the end of a chapter show their answers with a tap and keep no '
            'score. Still nothing that counts, tracks or keeps score.</p>'
            '<p class="lede">v4 · 21 November 2026. Every chapter got its own page, with links to the matching patterns in '
            'the Pattern Decoder, and the book got its signed cover.</p>'
            f'<figure class="cv"><img src="{BASE}/cover.webp" width="720" height="1073" loading="lazy" decoding="async" '
            'alt="The Loop by Shae Stovell, book cover"><figcaption>The signed cover, from v4.</figcaption></figure>'
            '<p class="lede">v2 and v3 · August and September 2026. Fixes to the menu of other books.</p></section></main>')
    return frame(title="The Loop: A Free Book on How Apps and Algorithms Hold Your Attention", desc=BOOK["description"], url=URL,
                 ld={"@context": "https://schema.org", "@graph": graph}, body=body, part="start", og_type="book")

SEARCH_PRIVATE = True     # 12 Dec design audit: the search box sends no words to a server (engine reads them after "#", then wipes them)
COUNT_ALL = True          # 12 Dec design audit: one counting rule everywhere (contents, index, share card): every chapter page in the plan
SEARCH_SEALED = True      # skills sweep, 12 Dec: the search page's box has no name (Enter with scripts off sends no words) and no spellcheck
HOUSE_VEIL = False        # skills sweep, 12 Dec: the house's page-change veil is hidden here, so its 190ms wait on every link goes too
