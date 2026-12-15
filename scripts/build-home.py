#!/usr/bin/env python3
"""Writes hub/index.html from hub/home-data.json plus the SEO block (title, canonical, Open Graph, favicon, JSON-LD) kept verbatim from the live homepage."""
import json, re, os, html
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
old = open(f'{R}/hub/catalogue-redesign.html', encoding='utf-8').read()
D = json.load(open(f'{R}/hub/home-data.json', encoding='utf-8'))
head = old[:old.index('</head>')]
seo = [l for l in re.findall(r'<(?:meta|link)[^>]*data-seo[^>]*>', head)]
desc = re.search(r'<meta name="description"[^>]*>', head).group(0)
icon = re.search(r'<link rel="icon"[^>]*>', head).group(0)
ld = re.search(r'<script type="application/ld\+json" data-seo>[\s\S]*?</script>', old).group(0).replace(' data-seo', '')
title = re.search(r'<title>.*?</title>', head).group(0)
roman = lambda n: ['I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII','XIII','XIV','XV','XVI','XVII'][n - 1]
e = html.escape
S = D['stats']; words = f"{S['words'] / 1e6:.2f}M"
books = ''.join(f'<li class="book reveal"><img src="{b["img"]}" width="{b["w"]}" height="{b["h"]}" alt="" loading="lazy" decoding="async"><span class="num eyebrow">{roman(i + 1)}</span><h3>{e(b["title"])}</h3><p class="meta">{e(b["line"])}</p><a class="book-link" href="/{b["slug"]}" aria-label="Read {e(b["title"])}"></a></li>' for i, b in enumerate(D['books']))
tools = ''.join(f'<li class="tool reveal"><img src="{t["img"]}" alt="" width="200" height="200" loading="lazy" decoding="async"><div><h3>{e(t["title"])}</h3><p class="meta">{e(t["line"])}</p></div><a class="book-link" href="/{t["slug"]}" aria-label="Open {e(t["title"])}"></a></li>' for t in D['tools'])
sits = ''.join(f'<button type="button" class="sit btn" data-id="{s["id"]}" aria-pressed="false">{e(s["label"])}</button>' for s in D['situations'])
page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{title}
{desc}
{chr(10).join(seo)}
<meta name="theme-color" content="#12100d">
{icon}
<link rel="preload" href="/f/instrument-serif-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/f/hanken-grotesk-100-900-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/home-master.css">
{ld}
<script defer src="/home-master.js"></script>
</head>
<body>
<a class="skip" href="#main">Skip to the books</a>
<i class="lamp" aria-hidden="true"></i>
<header class="bar">
  <a class="mark" href="/" aria-label="Noble Father Creations, home">Noble Father</a>
  <div class="ctl" role="group" aria-label="Reading comfort">
    <button type="button" class="btn sw" data-theme-set="obsidian" aria-pressed="false" title="Obsidian">Night</button>
    <button type="button" class="btn sw" data-theme-set="dusk" aria-pressed="false" title="Dusk">Dusk</button>
    <button type="button" class="btn sw" data-theme-set="parchment" aria-pressed="false" title="Parchment">Paper</button>
    <button type="button" class="btn" id="calm" aria-pressed="false" title="Calm Mode: no motion, nothing decorative">Calm</button>
  </div>
</header>
<button type="button" class="btn" id="exit" aria-label="Leave now. Closes this page and opens a neutral site. Shortcut: Escape key">Leave now</button>
<main id="main">
<section class="hero">
  <div class="fan" aria-hidden="true"><img src="/media/v18/silence-480.webp" width="480" height="715" alt="" decoding="async"><img src="/media/v18/feminine-480.webp" width="480" height="694" alt="" decoding="async"><img src="/media/v18/longafter-480.webp" width="480" height="715" alt="" decoding="async"></div>
  <p class="eyebrow">Shae Stovell<span class="hide-s"> &middot; Noble Father Creations</span></p>
  <h1>Free books for the moment you start to <em>wonder.</em></h1>
  <p class="lede">Field guides on manipulation and control, written plainly. Free to read, nothing to sign up for.</p>
  <ul class="tele num" aria-label="The library in numbers"><li><b>{S["volumes"]}</b> volumes</li><li><b>{S["entries"]:,}</b> entries</li><li><b>{words}</b> words</li><li><b>100%</b> free</li></ul>
  <p class="fine help">In danger now? Call <a href="tel:911">911</a>. Crisis: call or text <a href="tel:988">988</a>. Domestic violence: <a href="tel:18007997233">1-800-799-7233</a> or text START to 88788.</p>
</section>

<section class="sec" id="start" aria-labelledby="t-start">
  <p class="eyebrow"><span class="num">I</span> &middot; Your starting point</p>
  <h2 id="t-start">What&rsquo;s happening?</h2>
  <div class="sits" role="group" aria-label="Choose what is closest">{sits}</div>
  <div id="answer" class="answer" aria-live="polite"></div>
</section>

<section class="sec" id="decode" aria-labelledby="t-decode">
  <p class="eyebrow"><span class="num">II</span> &middot; The Pattern Decoder</p>
  <h2 id="t-decode">One pattern, one card.</h2>
  <article class="card" id="card"><p class="eyebrow cat">Pattern</p><h3 class="ct">Open the Pattern Decoder</h3><details class="step"><summary>The step that helps</summary><p class="ground">Every pattern in the Decoder has a plain description and a safe next step.</p></details><p class="meta"><a class="more" href="/playbook">Read the full entry</a></p></article>
  <div class="row"><button type="button" class="btn" id="draw">Draw another card</button><a class="btn" href="/playbook">All {S["cards"]} patterns</a></div>
</section>

<section class="sec" id="library" aria-labelledby="t-lib">
  <p class="eyebrow"><span class="num">III</span> &middot; The library</p>
  <h2 id="t-lib">Fourteen books. All free.</h2>
  <ol class="shelf">{books}</ol>
</section>

<section class="sec" id="tools" aria-labelledby="t-tools">
  <p class="eyebrow"><span class="num">IV</span> &middot; Free tools</p>
  <h2 id="t-tools">For when you need a name for something, or a few quiet minutes.</h2>
  <ul class="tools">{tools}<li class="tool reveal"><div><h3>The Listening Room</h3><p class="meta">Music sorted by what each song is for.</p></div><a class="book-link" href="/music" aria-label="Open The Listening Room"></a></li></ul>
  <p class="row"><a class="btn" href="/topics">Every topic, A to Z</a></p>
</section>

<section class="sec" id="sky" aria-labelledby="t-sky">
  <p class="eyebrow"><span class="num">V</span> &middot; How it connects</p>
  <h2 id="t-sky">{S["nodes"]} ideas, {S["bridges"]} bridges between the books.</h2>
  <p class="meta">Tap a star. Volumes link to their books.</p>
  <div class="skywrap"><svg id="map" role="group" aria-label="Constellation of volumes and the ideas that connect them"></svg></div>
  <div class="skycard" id="skycard" hidden><strong></strong><p class="meta"></p><a class="btn" href="/">Open</a></div>
</section>

<section class="sec" id="about" aria-labelledby="t-about">
  <p class="eyebrow"><span class="num">VI</span> &middot; Who made this</p>
  <blockquote><p id="t-about">Someone studied the way I love, and used it to try to take everything I had. They almost did.</p></blockquote>
  <p class="row"><a class="btn" href="/about">Read the whole story</a></p>
</section>

<section class="sec" id="more" aria-labelledby="t-more">
  <p class="eyebrow"><span class="num">VII</span> &middot; Everything here</p>
  <h2 id="t-more">All {S["sites"]} projects.</h2>
  <details class="all"><summary>Open the full list</summary><ul id="sites" class="sites"></ul></details>
  <p class="row"><a class="btn" href="/portals">The Workshop</a><a class="btn" href="/nfc/">NFC guide</a></p>
</section>

<section class="sec" id="support" aria-labelledby="t-sup">
  <p class="eyebrow"><span class="num">VIII</span> &middot; If it helped</p>
  <p id="t-sup" class="lede">Every book is free, and always will be. If one found you at the right moment, you can leave something in the hat. Pay what you like, or nothing at all; it keeps the next one free for the next person.</p>
  <p class="row"><a class="btn" href="https://venmo.com/u/NobleFather" target="_blank" rel="noopener">Venmo @NobleFather</a><a class="btn" href="https://cash.app/$ShaeStovell" target="_blank" rel="noopener">Cash App $ShaeStovell</a></p>
</section>

<section class="sec" id="feedback" aria-labelledby="t-fb">
  <p class="eyebrow"><span class="num">IX</span> &middot; Say something</p>
  <h2 id="t-fb">Send me a note</h2>
  <p class="meta">For feedback, corrections, or to tell me something helped. What you type here is sent to me by email and kept by the site host.</p>
  <form class="fb" name="feedback" method="POST" data-netlify="true" netlify-honeypot="bot-field">
    <input type="hidden" name="form-name" value="feedback"><p class="sr" aria-hidden="true"><label>Leave this empty <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
    <label for="fb-m">Your message</label><textarea id="fb-m" name="message" rows="5" required></textarea>
    <label for="fb-e">Your email (only if you want a reply)</label><input id="fb-e" type="email" name="email" autocomplete="email" inputmode="email">
    <button class="btn" type="submit">Send</button>
  </form>
  <p class="meta">Or email <a href="mailto:dapperdadnfc@gmail.com">dapperdadnfc@gmail.com</a>.</p>
</section>
</main>
<footer class="foot">
  <p class="fine">Every book is free to share under <a href="https://creativecommons.org/licenses/by-nc-nd/4.0/">CC BY-NC-ND 4.0</a>: credit the author, no selling, no changes.</p>
  <p class="fine help">In danger now? Call <a href="tel:911">911</a>. Crisis: call or text <a href="tel:988">988</a>. Domestic violence: <a href="tel:18007997233">1-800-799-7233</a> or text START to 88788. Outside the US, use your local emergency number.</p>
  <p id="nf-visits" class="fine" hidden></p>
</foot>
<script defer type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "c8d1aea530814aea8c7a92baa2accef3"}}'></script>
</body>
</html>
'''
page = page.replace('</foot>', '</footer>')
open(f'{R}/hub/index.html', 'w', encoding='utf-8').write(page)
print(len(page.encode()))
