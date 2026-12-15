// Cut-ready pocket cards from content/index/smart-cards.json: 63x88 mm, 3x3 per A4 sheet, crop marks in the margin.
// typst compile --root . [--input cat="Dodging blame"] templates/pocket-card.typ out/pocket-cards.pdf
#let all = json("/content/index/smart-cards.json").cards.filter(c => c.cat != none and c.ind != none and c.ground != none)
#let want = sys.inputs.at("cat", default: none)
#let cards = if want == none { all } else { all.filter(c => c.cat == want) }
#let cw = 63mm
#let ch = 88mm
#set page(paper: "a4", margin: (x: 10.5mm, y: 16mm))
#set text(font: "Libertinus Serif", size: 7.6pt)
#set par(leading: 0.5em, spacing: 0.6em)
#let card(c) = box(width: cw, height: ch, inset: 4.5mm, clip: true)[
  #text(5.6pt, tracking: 0.25em, fill: rgb("#7a6234"))[#upper(c.cat)] #v(1.6mm)
  #text(11pt, weight: "bold")[#c.t] #v(1.8mm)
  #text(5.6pt, tracking: 0.25em, fill: luma(110))[#upper[Signs it might be this]]
  #for s in c.ind { par[• #s] }
  #v(1fr)
  #line(length: 100%, stroke: 0.4pt + luma(170))
  #text(5.6pt, tracking: 0.25em, fill: luma(110))[#upper[Step back]] #v(0.8mm) #c.ground
]
#let marks() = place(top + left, dx: -10.5mm, dy: -16mm, {
  for i in range(4) { let x = 10.5mm + i * cw; place(top + left, dx: x, dy: 8mm, line(angle: 90deg, length: 5mm, stroke: 0.3pt)); place(top + left, dx: x, dy: 16mm + 3 * ch + 3mm, line(angle: 90deg, length: 5mm, stroke: 0.3pt)) }
  for j in range(4) { let y = 16mm + j * ch; place(top + left, dx: 2.5mm, dy: y, line(length: 5mm, stroke: 0.3pt)); place(top + left, dx: 10.5mm + 3 * cw + 3mm, dy: y, line(length: 5mm, stroke: 0.3pt)) }
})
#for chunk in cards.chunks(9) [
  #marks()
  #grid(columns: (cw,) * 3, rows: (ch,) * 3, stroke: none, ..chunk.map(card))
  #pagebreak(weak: true)
]
