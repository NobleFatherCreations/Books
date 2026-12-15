// Print edition of one volume. Reads staging/print/<slug>.json (scripts/build-print-data.mjs). Prose is set as given, never edited.
// typst compile --root . --input data=/staging/print/loop.json templates/tome-print.typ out/loop.pdf
#let d = json(sys.inputs.at("data", default: "/staging/print/loop.json"))
#set document(title: d.title, author: "Noble Father Creations")
#set page(paper: "a5", margin: (x: 18mm, top: 20mm, bottom: 22mm),
  header: context { if counter(page).get().first() > 2 [#set text(8pt, fill: luma(110)); #upper(d.title) #h(1fr) #counter(page).display()] },
  numbering: "1")
#set text(font: "Libertinus Serif", size: 10.5pt, lang: "en")
#set par(justify: true, leading: 0.7em, spacing: 0.9em)
#show heading.where(level: 1): it => { pagebreak(weak: true); v(24mm); set text(20pt, weight: "regular"); it; v(10mm) }
#show heading.where(level: 2): set text(13pt)
#show heading.where(level: 3): set text(11pt, style: "italic")

#page(numbering: none, header: none)[
  #v(1fr) #align(center)[#text(9pt, tracking: 0.3em)[#upper[Noble Father Creations]] #v(6mm) #text(26pt)[#d.title] #v(4mm) #text(10pt, fill: luma(110))[Volume #d.roman · Free to read and to share]] #v(2fr)
]
#page(numbering: none, header: none)[#outline(title: [Contents], depth: 1, indent: 0pt)]

#for c in d.chapters [
  #heading(level: 1, c.title)
  #for b in c.blocks {
    if b.k == "h1" { heading(level: 2, b.t) }
    else if b.k == "h2" or b.k == "h3" or b.k == "h4" or b.k == "h5" { heading(level: 3, b.t) }
    else if b.k == "q" { pad(left: 8mm, text(style: "italic", b.t)) }
    else if b.k == "li" { list(b.t) }
    else { par(b.t) }
  }
]
