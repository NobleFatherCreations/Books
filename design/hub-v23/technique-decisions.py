"""Decision for every named technique in docs/design-catalogue/06-master-names-bible.md (56 categories).
Read by scripts/design-coverage.py, which parses 06, proves every name has a decision, and writes design/hub-v23/TECHNIQUE-MATRIX.md.

Decision words:  USE  = in the scheme as named.   ADAPT = in the scheme in a changed form (the note says how).
                 NOT  = refused, with a reason code.   APPLY = a principle or standard checked by the audit.
                 STUDIED / TO STUDY = reference material (honest about which was actually looked at).
Each USE/ADAPT/APPLY carries a section ref (S5 = Hero, etc.) that must exist as a heading id in SCHEME.md.
A key matches a name if the name starts with the key (lowercase); a key starting with ~ matches if it is contained in the name.
"""
REASONS = {
 "SAFE": "Unsafe or distressing for a reader who may be in danger (autoplay, flashing, sudden motion, a hidden exit)",
 "GPU": "Needs heavy 3D/GPU work or a large library: breaks the 850 KB load budget and cannot be proven on a phone from here",
 "DESK": "Desktop-only: this audience is phone-first and nothing may depend on hover or a cursor",
 "CONCEPT": "Contradicts the concept (a lit shelf, plain words) or the register (grave, quiet, trusted)",
 "DARK": "A dark pattern: banned by the owner and by the safety rules",
 "GENRE": "Belongs to a different kind of page (shop, SaaS, news, app, game)",
 "SLOP": "A known template or AI tell (failure F4/F10 in 07) with no reason in this concept",
 "BUDGET": "Would break the budget of at most three feature effects per screen (failure F1)",
 "STORE": "Needs browser storage, tracking or personal data: banned on the homepage",
 "OWNER": "Banned by the owner's directive (ACTIVE.md)",
 "NA": "Not applicable: nothing on this site for it to act on",
 "LIB": "Needs a library; the native platform does it without the weight",
 "PROC": "Cannot be done from this environment (no test users, no real phones); stated as a gap, never faked",
 "FUTURE": "Not for the homepage: another page or later work",
}

C = {}  # n -> dict(default=(decision, reason or None), rules=[(key, decision, ref, note)])
def cat(n, default, *rules): C[n] = dict(default=default, rules=list(rules))
U = lambda k, ref, note="": (k, "USE", ref, note)
A = lambda k, ref, note="": (k, "ADAPT", ref, note)
P = lambda k, ref, note="": (k, "APPLY", ref, note)
N = lambda k, why, note="": (k, "NOT", why, note)

cat(1, ("NOT", "NA"),
    U("brand site", "S0", "the page is the brand's front door"), U("library/catalogue", "S6", "fourteen books by shelf"),
    U("resource hub", "S8", "tools and lookups"), A("about/manifesto page", "S12", "the founder story, verbatim"),
    A("donation page", "S13", "quiet support block, once, after the books"), A("crisis/help-service site", "S15", "the help block and Leave now"),
    A("marketing/landing page", "S5", "one value line and one action"), A("book companion site", "S7", "each book opens its own panel"),
    A("field guide", "S8", "the Pattern Decoder is a field guide"), A("404/error page", "FUTURE", "not part of the homepage"))
cat(2, ("NOT", "GENRE"),
    U("header/nav", "S4", "fixed header, labelled Menu"), U("hero", "S5", "the lit shelf"), U("faq accordion", "S14", "four real questions"),
    U("founder letter", "S12", "the story, verbatim"), U("contact form", "S13", "the existing feedback form"), U("sitemap footer", "S16", "five columns"),
    U("legal row", "S16", "licence line"), A("progress/chapter rail", "S4", "scroll-spy nav and progress hairline"),
    A("cta band", "S5", "Start here is the one action"), A("mission band", "S10", "Listening Room band"),
    A("how-it-works steps", "S8", "The Root is 18 steps"), N("marquee band", "OWNER"), N("announcement bar", "CONCEPT", "an alert strip on a safety site is noise"),
    N("exit-intent modal", "DARK"), N("cookie/consent bar", "NA", "no cookies are set"), N("testimonial", "NA", "none exist and none may be invented"),
    N("logo wall", "NA"), N("awards row", "NA"), N("pricing", "NA", "everything is free"), N("chat widget", "CONCEPT"), N("sticky cta bar", "SAFE", "must not sit near Leave now or the crisis lines"),
    N("scroll for more", "CONCEPT"), N("easter-egg section", "BUDGET"), N("back-to-top", "CONCEPT", "a short anchor nav replaces it"))
cat(3, ("NOT", "GPU"),
    U("oversized headline hero", "S5", "the pattern name at up to 176 px"), U("story-opening", "S5", "the title card: a name and its plain definition"),
    A("lens/spotlight hero", "S5", "the lamp: moves by itself, by hover, by focus; a touch alternative is the auto-walk and tap"),
    A("particle-field hero", "S5", "dust in the lamp beam only, about 300 motes, one draw call"), A("quiet-text hero", "S5", "name swaps by cross-fade, not by movement"),
    A("typographic hero", "S5", "type leads; the shelf is the second layer"), A("preloader-into-hero reveal", "S5", "no preloader; the room fades up from black once"),
    N("full-bleed video", "SAFE"), N("looping-background-video", "SAFE"), N("webgl scene", "GPU"), N("shader-gradient", "SLOP"), N("countdown", "DARK"),
    N("time-of-day aware", "STORE", "needs the clock and location; the reader may be anywhere"), N("audio-reactive", "SAFE"), N("cursor", "DESK"), N("image-trail", "DESK"),
    N("marquee", "OWNER"), N("curtain-open", "BUDGET"), N("split-door", "BUDGET"), N("search-box hero", "CONCEPT", "search sits with the library, where its results are"))
cat(4, ("NOT", "CONCEPT"),
    U("fixed header", "S4", "always on screen so Leave now is always on screen"), U("\"menu\" word button", "S4", "labelled, not a bare icon"),
    U("side-drawer menu", "S4", "native dialog drawer"), U("sticky section anchors", "S4", "scroll-spy with a visible current item"),
    U("progress bar nav", "S4", "a 2 px reading hairline from scroll-driven CSS"), U("skip link", "S4", "first tab stop"), U("quick-exit button", "S4", "Leave now"),
    A("transparent-to-solid header", "S4", "a gradient scrim under the header instead of a solid bar"), A("language/theme switchers", "S4", "no theme switcher (it follows the phone); Calm is the switch"),
    N("hide-on-scroll", "SAFE", "Leave now must never disappear"), N("command palette", "CONCEPT"), N("dock nav", "DESK"), N("radial", "CONCEPT"), N("mini-map", "CONCEPT"),
    N("bottom tab bar", "CONCEPT", "a one-page site; a tab bar would sit on the crisis lines"), N("floating action button", "SAFE"), N("full-screen overlay menu", "CONCEPT", "a drawer keeps the page visible"))
cat(5, ("NOT", "CONCEPT"),
    U("footer sitemap grid", "S16", "five short columns, 44 px links"), A("minimal footer", "S16", "plain, after the help block"),
    A("giant wordmark footer", "S16", "becomes the closing signature: Shae's real signature, large"),
    A("footer with legal line", "S16", "licence line only; no on-page version note (homepage rule)"), N("footer reveal", "BUDGET", "motion without meaning"),
    N("footer with live local time", "STORE"), N("footer marquee", "OWNER"), N("footer easter egg", "BUDGET"), N("footer newsletter", "STORE"))
cat(6, ("NOT", "CONCEPT"),
    U("single column", "S12", "the story at a reading measure"), U("12-column", "S3", "the grid"), U("asymmetric grid", "S5", "name across the top, shelf bottom right"),
    U("full-bleed sections", "S2", "night and dawn run edge to edge"), U("contained text on full-bleed", "S2", "wrap inside bleed"), U("card grid", "S6", "books as a grid"),
    U("left-aligned editorial", "S12", "the story"), U("overlapping layers", "S5", "cone, pool, shelf, covers"), U("sticky split", "S7", "the book cover pins while the text scrolls"),
    U("accordion stack", "S14", "FAQ"), U("modular grid", "S3", "8 px modular scale"), U("baseline grid", "S3", "8 px"), A("viewport-height sections", "S5", "the hero only"),
    A("poster layout", "S5", "the hero reads as a poster"), A("modal", "S7", "native dialog"),
    N("bento grid", "SLOP"), N("masonry", "CONCEPT"), N("scroll-snapping", "SAFE"), N("horizontal scroll track", "SAFE"), N("carousel", "SAFE", "hides content and hides the crisis lines"),
    N("infinite canvas", "GPU"), N("parallax columns", "SAFE"), N("stacked sticky cards", "BUDGET"), N("diagonal sections", "SLOP"))
cat(7, ("NOT", "SAFE"),
    U("native scroll with scroll-driven css", "S2", "the dawn colour and the progress hairline, 0 KB of script"), U("scroll-progress bars", "S4", "2 px hairline"),
    U("scroll-spy", "S4", "current section marked"), U("anchor-jump smooth scroll", "S4", "off under reduced motion"), U("scroll-padding for sticky headers", "S4", "header height"),
    U("scroll restoration", "S4", "native"), U("scroll-driven color/theme changes", "S2", "night to dawn"), A("scroll-triggered reveals", "S17", "opacity and 12 px, once, never hiding content"),
    A("staggered reveals", "S7", "65 ms between lines when a book opens"), A("scroll-driven text highlight", "S8", "names in the index brighten as the lamp reaches them"),
    N("smooth scrolling / inertia", "SAFE", "fights the reader's own scroll"), N("scroll hijacking", "SAFE"), N("scroll-jacked", "SAFE"), N("pinning", "CONCEPT", "except the book cover in the dialog"),
    N("parallax", "SAFE"), N("scroll-linked video", "GPU"), N("scroll-linked 3d", "GPU"), N("scroll-velocity", "SAFE"), N("infinite", "DARK"), N("scroll hints", "CONCEPT"))
cat(8, ("NOT", "CONCEPT"),
    U("image-expand shared-element transition", "S7", "the book opening: cover lifts, turns, lands (owner-kept)"), U("flip technique", "S7", "First-Last-Invert-Play via the Web Animations API"),
    U("route preloading", "S20", "speculation rules, moderate eagerness"), U("fade/crossfade", "S17", "dialog and name swap"),
    N("view transitions api", "FUTURE", "cross-document needs the book pages to opt in; only the homepage may change"),
    N("persistent-scene", "GPU"), N("shader-mix", "GPU"), N("displacement-map", "GPU"), N("curtain wipe", "BUDGET"), N("page-peel", "SLOP"), N("door/split", "BUDGET"))
cat(9, ("NOT", "SAFE", "a loader delays a frightened reader"),
    U("no-preloader", "S5", "the page is fast enough not to need one"), A("blur-up/lqip", "S20", "the room's colour is the placeholder; covers reserve their box"))
cat(10, ("NOT", "CONCEPT"),
    U("text-wrap", "S3", "balance on headings, pretty on paragraphs"), U("fluid type with", "S3", "clamp() everywhere"), U("type scale jump", "S5", "hero word 15 vw"),
    U("tabular numerals", "S3", "counts and numbers"), U("optical sizing", "S3", "Newsreader opsz axis"), U("leading-compress", "S5", "0.92 line height on the hero word"),
    U("type as ui", "S8", "tactic names are the buttons"), U("underline draw-on", "S5", "the line under the pattern name draws in 500 ms on swap"),
    U("drop caps", "S12", "CSS first-letter on the story: typography only, no change to the words"), A("hanging punctuation", "S12", "where the browser supports it"),
    A("variable-font weight/width animation", "S8", "names in the index move from weight 340 to 520 as the lamp passes"), A("tracking-in/out", "S3", "tracking tightens as size grows"),
    A("small caps", "S3", "eyebrows are spaced capitals, kept short"), A("pull quotes", "FUTURE", "none in the verbatim story"),
    N("split text", "SAFE", "screen readers read fragments"), N("text scramble", "SAFE"), N("glitch", "SAFE"), N("typewriter", "CONCEPT"), N("marquee", "OWNER"),
    N("gradient text", "SLOP"), N("outlined", "SLOP"), N("liquid", "GPU"), N("magnetic", "DESK"), N("3d extruded", "SLOP"), N("chrome", "SLOP"), N("led/dot-matrix", "CONCEPT"))
cat(11, ("NOT", "CONCEPT"),
    U("transitional serif", "S3", "Newsreader"), U("grotesque", "S3", "Hanken Grotesk for interface text"), U("variable", "S3", "both families are variable, axes trimmed"),
    U("optical-size family", "S3", "Newsreader opsz 8 to 72"), U("text vs display cuts", "S3", "opsz does it in one file"), U("\"grotesk + serif\" pairing", "S3", "the pairing"),
    U("tracking scale", "S3", "per size"), U("vertical rhythm", "S3", "8 px"), U("measure", "S3", "60 to 66 characters in reading text"), U("leading", "S3", "1.6 body, 0.92 display"),
    U("kerning", "S3", "font kerning on"), U("ligatures", "S3", "on for text, off for the display italic"), U("figures", "S3", "lining and tabular for data, old-style off"),
    U("case", "S3", "sentence case"), U("rag", "S3", "text-wrap pretty"), U("widows/orphans", "S3", "text-wrap pretty"), U("baseline grid", "S3", "8 px"),
    A("small caps", "S3", "spaced capitals for eyebrows"), A("hanging indent", "S12", "none needed"), A("rule lines", "S3", "1 px hairlines"),
    N("blackletter", "CONCEPT"), N("script", "CONCEPT"), N("brush", "CONCEPT"), N("stencil", "CONCEPT"), N("pixel", "CONCEPT"), N("didone", "SLOP", "fashion-magazine tell"))
cat(12, ("NOT", "DESK"), U("touch alternative", "S19", "every hover state has a tap or focus equivalent"),
    A("spotlight/flashlight reveal", "S5", "the lamp lights the book under a pointer or focus; on a phone it walks by itself and moves on tap"),
    A("hover-to-preview", "S8", "tap-to-preview for patterns"))
cat(13, ("NOT", "DESK"),
    U("`:hover` only on", "S19", "every hover rule sits inside (hover: hover) and (pointer: fine)"), U("grayscale-to-colour", "S5", "the signature: dark-adapted covers come into colour"),
    U("shadow lift", "S6", "covers lift 6 px on hover"), U("press-down", "S17", "scale 0.97 in 120 ms on every press"), A("underline slide", "S3", "links underline on hover and focus"),
    A("blur-others (dim siblings)", "S5", "siblings stay grey; no blur"), A("image zoom inside frame", "S6", "not used; the cover lifts instead"), N("magnetic", "DESK"), N("3d tilt", "SAFE"),
    N("rgb split", "SAFE"), N("ripple", "CONCEPT"), N("glow follow", "DESK"), N("elastic", "CONCEPT"), N("shine", "SLOP"), N("duotone swap", "CONCEPT"))
cat(14, ("NOT", "CONCEPT"),
    U("primary solid", "S3", "bone on night, ink on paper"), U("secondary outline", "S3", "1.5 px line"), U("ghost/text", "S5", "A quiet minute"), U("pill", "S3", "all buttons are pills"),
    U("icon button", "S4", "Calm, Meditate, Leave now, Menu"), U("toggle button", "S4", "Calm and Meditate use aria-pressed"), U("inline text cta", "S8", "links in running text"),
    A("cta band", "S5", "single Start here"), N("hold-to-confirm", "CONCEPT"), N("sticky mobile cta bar", "SAFE"), N("gradient button", "SLOP"), N("glow button", "SLOP"),
    N("glass button", "SLOP"), N("neo-brutalist", "CONCEPT"), N("liquid button", "GPU"), N("swipe-to-confirm", "SAFE"))
cat(15, ("NOT", "CONCEPT"),
    U("stock-avoiding", "S6", "all images are the owner's own work"), U("consistent crop/aspect language", "S6", "covers are 2:3 everywhere"), U("grain-treated", "S5", "film grain in the room"),
    A("high-contrast black-and-white", "S5", "dark-adapted covers are greyscale at 42% brightness"), A("colour-graded", "S5", "the pool tint is taken from the lit cover"),
    A("still life", "S9", "the wax seal photograph"), A("moodboard-driven art direction", "S0", "REFERENCES.md"), A("ai-generated imagery", "S11", "the Sources cover is the owner's, used once"))
cat(16, ("NOT", "CONCEPT"),
    U("image-to-page expand", "S7", "the flight"), A("gallery grids", "S6", "uniform grid, not masonry"), A("blur-up", "S20", "reserved boxes instead"),
    N("distortion", "GPU"), N("ripple", "GPU"), N("ken-burns", "SAFE"), N("3d carousel", "SAFE"), N("infinite gallery", "GPU"), N("image roll", "GPU"))
cat(17, ("NOT", "SAFE"), A("animated svg", "S4", "icons are static; none animate on their own"), A("lottie", "LIB", "refused for weight"))
cat(18, ("NOT", "GPU"),
    A("particles (gpu particles", "S5", "about 300 dust motes in the beam, one draw call, raw WebGL, about 3 KB of script, CSS fallback"),
    A("simplex/perlin/value noise", "S5", "the drift of the motes"), A("volumetric light / god rays", "S5", "the cone is a CSS conic gradient; the shader only adds depth"),
    A("fog and haze", "S5", "the cone fades out toward the shelf"), A("bloom", "S5", "a CSS radial glow, not a post pass"), A("glow", "S5", "pool under the lit book"),
    A("film grain", "S5", "a tiled texture, not a shader"), A("vignette", "S5", "CSS radial"), A("fresnel rim light", "S5", "a spine highlight on covers in CSS"),
    A("adaptive quality", "S20", "device pixel ratio capped at 1.5, drops to CSS if frames take over 24 ms"),
    A("webgl", "S5", "one small canvas, optional"), N("three.js", "GPU"), N("react three fiber", "GPU"), N("babylon", "GPU"), N("ogl", "LIB", "raw WebGL is smaller"),
    N("webgpu", "GPU"), N("tsl", "GPU"), N("gltf", "GPU"), N("hdri", "GPU"), N("pbr", "GPU"), N("glass", "SLOP"), N("iridescence", "SLOP"), N("chrome", "SLOP"),
    N("depth of field", "BUDGET"), N("motion blur", "BUDGET"), N("chromatic aberration", "SAFE"), N("crt", "CONCEPT"), N("fluid simulation", "GPU"), N("raymarching", "GPU"),
    N("kaleidoscope", "SAFE"), N("physics", "GPU"), N("gooey", "BUDGET"), N("svg turbulence", "BUDGET"))
cat(19, ("NOT", "CONCEPT"),
    U("radial glows", "S5", "pool under the lit book"), U("spotlight", "S5", "the lamp"), U("light rays", "S5", "the cone"), U("film grain overlay", "S5", "tile, 20% overlay"),
    A("fireflies/rain/snow/dust", "S5", "dust in the beam only"), A("paper fibre", "S2", "the same grain, multiplied, on the dawn sections"),
    A("ambient colour derived from current content", "S5", "the pool takes a low-strength tint from the lit cover, fixed at build time"),
    A("photographic blur backdrop", "FUTURE"), N("mesh gradient", "SLOP"), N("aurora", "SLOP"), N("starfield", "SLOP"), N("nebula", "SLOP"), N("grid lines", "SLOP"),
    N("dot grid", "SLOP"), N("bokeh", "BUDGET"), N("lens flares", "SAFE"), N("glitch", "SAFE"), N("code-rain", "CONCEPT"), N("constellation", "SLOP"))
cat(20, ("NOT", "SLOP"),
    U("radial", "S5", "pool"), U("conic", "S5", "the cone"), U("noise-grain", "S5", "grain"), U("glow", "S5", "pool"), U("low-key", "S2", "the night half"),
    U("paper + ink", "S2", "the dawn half"), U("dark mode", "S2", "the default for the hero"), U("high-contrast mode", "S19", "prefers-contrast adds borders"),
    U("forced-colors", "S19", "real borders and Highlight colours"), U("black + one accent", "S3", "night, bone, and coral reserved for safety"),
    A("`light-dark()`", "S3", "colour tokens flip with the system scheme"), A("oklch ramps", "S3", "tokens are hex with measured ratios"),
    A("contextual theming", "S5", "content-derived pool tint"), A("gradient mask", "S5", "the cone fades out by mask"),
    N("mesh", "SLOP"), N("iridescent", "SLOP"), N("metallic gradient", "SLOP", "gold-on-black is failure F10"), N("neon", "SLOP"), N("sunset/aurora", "SLOP"),
    N("dopamine", "CONCEPT"), N("candy", "CONCEPT"), N("pastel", "CONCEPT"), N("jewel", "CONCEPT"), N("terminal green", "CONCEPT"), N("acid/neon", "SLOP"),
    N("time of day", "STORE"), N("text gradient", "SLOP"), N("border gradient", "SLOP"), N("animated", "SAFE"))
cat(21, ("NOT", "CONCEPT"),
    U("layered shadow", "S6", "two-layer shadow under covers"), U("scrims", "S4", "header scrim and dialog backdrop"), U("vignettes", "S5", "CSS radial"),
    U("elevation scales", "S3", "three levels"), A("soft shadow", "S6", "covers"), A("inner shadow", "S6", "spine highlight"), A("specular highlights", "S6", "spine edge"),
    A("paper", "S2", "dawn sections"), A("wax seal", "S9", "the workshop photograph"), N("glassmorphism", "SLOP"), N("liquid glass", "SLOP", "weakens contrast"), N("frosted", "SLOP"),
    N("neumorphism", "SAFE", "poor contrast"), N("hard offset shadow", "CONCEPT"), N("tactile brutalism", "CONCEPT"), N("clay", "CONCEPT"), N("spatial", "GPU"), N("backdrop blur", "SAFE"))
cat(22, ("NOT", "CONCEPT"), U("rounded rectangle", "S3", "cards and covers"), U("pill", "S3", "buttons"), U("circle", "S3", "status dots"),
    A("brackets/crop marks", "FUTURE"), N("blob", "SLOP"), N("organic", "SLOP"), N("sacred geometry", "SLOP", "failure F10"), N("scalloped", "CONCEPT"))
cat(23, ("NOT", "CONCEPT"),
    U("monoline", "S4", "four inline icons"), U("icon sets", "S4", "Lucide paths, inline, vendored under tools/"), A("outline", "S4", "2 px outline icons"),
    A("scientific plate", "FUTURE"), A("engraving/etching", "S6", "the covers carry it; no new illustration is added"))
cat(24, ("NOT", "GENRE"), A("dot matrix", "S8", "The Root's 18 steps as 18 dots"), A("unit charts", "S6", "14 spines, one per book, in the library header"))
cat(25, ("NOT", "NA"), A("\"you are here\"", "S4", "scroll-spy"))
cat(26, ("NOT", "CONCEPT"),
    U("button press", "S17", "scale 0.97"), U("progress fill", "S4", "reading hairline"), U("toggle slide", "S4", "Calm and Meditate states"),
    A("breathing pulse (idle)", "S5", "the lamp pool breathes while the meditation plays"), A("pop-in", "S7", "dialog opens with @starting-style"),
    A("peek affordances", "S5", "the side covers show their edges"), A("tooltip pop", "S4", "native title text only"), A("success check", "S13", "the form shows a plain sent message"),
    A("toast", "S13", "none; an inline status line instead"), N("confetti", "CONCEPT"), N("spring overshoot", "CONCEPT"), N("rubber-band", "CONCEPT"), N("scroll cue bounce", "CONCEPT"), N("like/heart", "CONCEPT"))
cat(27, ("NOT", "CONCEPT"),
    U("tap", "S19", "targets 48 px"), U("safe-area handling", "S4", "env(safe-area-inset-*) on header and footer"), U("thumb-zone layout", "S5", "Start here sits in the lower half"),
    U("one-handed layouts", "S5", "actions in the lower half"), U("momentum scroll", "S6", "native"), U("modal sheet", "S7", "the book panel is a full-height sheet on phones"),
    U("keyboard avoidance", "S13", "native"), A("swipe", "S5", "swipe across the hero shelf moves the lamp"), A("bottom sheet with detents", "S7", "single detent: open"),
    N("bottom nav", "CONCEPT"), N("pull-to-refresh", "CONCEPT"), N("page-curl", "SLOP"), N("shake", "SAFE"), N("tilt/gyro", "SAFE", "permission prompt on a safety site"),
    N("haptics", "CONCEPT"), N("stories format", "CONCEPT"), N("reels", "CONCEPT"), N("card stack swipe", "CONCEPT"))
cat(28, ("NOT", "GENRE"),
    U("stacked labels", "S13", "visible labels"), U("inline validation", "S13", "browser validation messages, plain"), U("smart defaults", "S13", "email optional"),
    A("choose where you are", "S6", "the situation chips"), A("chips/tag inputs", "S6", "chips filter, they do not collect"), A("selectable cards", "S6", "chips"))
cat(29, ("NOT", "GENRE"),
    U("instant search", "S6", "120 ms debounce"), U("synonyms", "S6", "tactic names and also-called names match"), U("tag filters", "S6", "situation chips"),
    U("zero-result states", "S6", "plain message and a recovery button"), U("\"describe what happened\"", "S6", "situation chips are scenario search"),
    A("topic index", "S8", "link to /topics"), A("a–z index", "S8", "link to /topics"), A("related items", "S7", "tool link in each situation"), A("\"what next\" modules", "S7", "Next book"),
    N("recently viewed", "STORE"), N("recommendations", "STORE"), N("typo-tolerant", "LIB"), N("semantic", "GPU"), N("chatbot", "CONCEPT"), N("random/serendipity", "CONCEPT"))
cat(30, ("NOT", "GENRE"),
    U("media card", "S6", "book card"), U("link card", "S8", "tool card"), U("notice/callout card", "S8", "pattern definition box"), A("poster card", "S6", "the cover is the poster"),
    A("index card", "S8", "the names index"), A("expanding card", "S7", "card to dialog"))
cat(31, ("NOT", "GENRE"), U("definition lists", "S8", "pattern and meaning"), U("numbered steps", "S8", "The Root"), A("table of contents", "S4", "the Menu"), A("expanding rows", "S14", "FAQ"))
cat(32, ("NOT", "CONCEPT"),
    U("modal dialog", "S7", "native dialog"), U("side drawer", "S4", "native dialog"), U("esc to close", "S18", "first closes the dialog; with nothing open it leaves"),
    U("focus-trap behaviour", "S19", "native modal dialog"), U("scrim styles", "S4", "dark scrim 78%"), N("cookie/consent", "NA"), N("toast", "CONCEPT"), N("banner", "SAFE"), N("blur-behind", "SAFE"),
    N("onboarding coach marks", "CONCEPT"), N("spotlight tour", "CONCEPT"), N("command palette", "CONCEPT"))
cat(33, ("NOT", "GENRE"),
    U("first-run chooser", "S6", "What's happening?"), U("guided paths", "S5", "Start here goes to the chooser"), U("skip options", "S4", "skip link; the quiet minute is optional"),
    U("progress memory without cookies", "S7", "#book-slug in the address, replaceState only"), A("empty-state illustration + action", "S6", "zero results"),
    A("recommended order", "S7", "Next book"), A("\"what is this?\" explainer", "S14", "FAQ"))
cat(34, ("NOT", "CONCEPT"),
    U("cold open", "S5", "the room before any words"), U("title card", "S5", "the pattern name"), U("safety box", "S15", "help lines"), U("sources/bibliography", "S11", "the master list"),
    U("letter to the reader", "S12", "the story"), U("closing image", "S16", "the signature"), U("direct address", "S12", "second person where the story already uses it"),
    A("thesis statement", "S5", "the one value line"), A("colophon", "S16", "licence line"), A("limits (\"what this is not\")", "S14", "the Pattern Decoder question"),
    A("silence (blank screen)", "S2", "the dawn band is a deliberate quiet beat"), A("\"how to use this\"", "S6", "chips and search"), A("credits", "S16"))
cat(35, ("NOT", "CONCEPT"),
    U("problem → pattern → exit", "S0", "the order of the page"), A("open loop → payoff", "S5", "name, then definition"), A("reveal (hide then show)", "S5", "dark to lit"),
    A("linear chapters", "S0", "sections in order"), A("journey/map", "S4", "the nav"))
cat(36, ("NOT", "CONCEPT"),
    U("establishing shot", "S5", "the whole room first"), U("colour script", "S2", "night act, dawn act"), U("leitmotif", "S0", "light means attention, everywhere"),
    U("long take", "S2", "one continuous page"), U("match cut", "S7", "shelf cover to panel cover"), A("close-up", "S5", "the lit cover grows 4%"),
    A("slow motion / time ramp", "S17", "1.6 s fade-out against 0.25 s fade-in"), A("fade to black/white", "S5", "the room rises from black once"),
    A("dissolve through white", "S2", "the dawn band"), N("letterbox", "CONCEPT"), N("whip pan", "SAFE"), N("smash cut", "SAFE"), N("lens flare", "SAFE"),
    N("rack focus", "BUDGET"), N("depth of field", "BUDGET"), N("jump cut", "SAFE"), N("glitch", "SAFE"), N("title sequence", "BUDGET"), N("credits roll", "CONCEPT"))
cat(37, ("NOT", "SAFE"),
    U("sound off by default", "S18", "audio only on tap"), U("mute toggle", "S4", "Meditate is play and pause"), U("gesture-unlocked audio", "S4", "created on press"),
    A("voice-over", "S4", "the existing guided meditation"), A("transcripts", "S19", "the meditation's text must be provided; flagged as open"), A("narration player", "S4", "one button, no widget"))
cat(38, ("NOT", "CONCEPT"),
    U("easing", "S17", "one strong ease-out and one ease-in-out"), U("duration scales", "S17", "see the table"), U("stagger", "S7", "65 ms"), U("choreography", "S5", "lamp, name, pool move together"),
    U("object permanence", "S7", "the cover that lifts is the cover that lands"), U("continuity", "S2", "light changes gradually"), U("focus shift", "S5", "the lamp"), U("hierarchy of motion", "S17", "one thing moves at a time"),
    U("idle/ambient motion", "S5", "lamp walk, dust; stops under Calm"), U("interruptibility", "S7", "flight is cancelled by Esc"), U("reduced-motion variants", "S19", "cross-fades only"),
    U("frame budget", "S20", "16 ms; dust drops to CSS above 24 ms"), U("flip", "S7", "WAAPI"), U("gpu compositing", "S17", "transform and opacity only"), U("motion tokens", "S17", "named in CSS"),
    U("interruptible", "S7"), A("anticipation", "S7", "the cover rises 40 px before landing"), A("will-change", "S20", "only on the hero canvas"),
    A("delay", "S17", "only for stagger"), A("sequencing", "S5", "name, then definition, then shelf"), A("arcs", "S7", "the flight is an arc"), A("direction/spatial model", "S7", "in and out along the same path"),
    A("follow-through", "S7", "small settle at landing"), N("squash and stretch", "CONCEPT"), N("exaggeration", "CONCEPT"), N("spring", "CONCEPT", "nothing is gesture-driven that needs it"),
    N("elastic", "CONCEPT"), N("bounce", "CONCEPT"), N("gravity", "CONCEPT"), N("magnetism", "DESK"), N("inertia", "CONCEPT"), N("friction", "CONCEPT"), N("momentum", "CONCEPT"), N("snap", "CONCEPT"))
cat(39, ("APPLY", "S3"))
cat(40, ("NOT", "PROC"),
    P("gestalt", "S23", "proximity, similarity, figure and ground checked on screenshots"), P("fitts", "S19", "targets 48 px, actions in the thumb zone"), P("hick", "S5", "three choices at the first screen"),
    P("miller", "S6", "chips limited to five, shelves to five"), P("jakob", "S4", "standard header, labelled menu"), P("doherty", "S20", "response under 400 ms"), P("postel", "S6", "search accepts partial words"),
    P("zeigarnik", "S23", "not used; nothing is left deliberately unfinished"), P("serial position", "S4", "Leave now at one end, Menu at the other"), P("von restorff", "S5", "one lit book among grey ones"),
    P("peak–end rule", "S15", "the page ends on help, then the signature"), P("aesthetic–usability", "S23"), P("occam", "S23"), P("law of prägnanz", "S23"), P("goal-gradient", "S4", "reading hairline"),
    P("paradox of choice", "S6", "chips before the grid"), P("cognitive load", "S23", "audited by the three-question check"), P("progressive disclosure", "S7", "the book panel"), P("recognition over recall", "S4", "visible labels"),
    P("affordance", "S3"), P("signifier", "S3"), P("feedback", "S17"), P("mapping", "S3"), P("constraints", "S3"), P("discoverability", "S4"), P("mental model", "S6", "situations in the reader's words"),
    P("nielsen", "S23", "scored by the critic"), P("shneiderman", "S23"), P("krug", "S5"), P("tufte", "S23", "data-ink for the names index"), P("wcag pour", "S19"), P("inclusive design", "S19"), P("universal design", "S19"),
    P("trauma-informed", "S18", "safety, choice, trust, no surprise"), P("design tokens", "S3"), P("dieter rams", "S23"), P("swiss", "S3"), P("dual-process", "S23"), P("priming", "S23"), P("framing", "S22"),
    P("default effect", "S13"), P("pareto", "S5"), P("dual", "S23"), N("\"hooked\"", "DARK"), N("nudging", "DARK", "no nudging at all"), N("anchoring", "DARK"), N("tesler", "CONCEPT"), N("parkinson", "CONCEPT"),
    N("kano", "PROC", "needs users"), N("jobs-to-be-done", "PROC"), N("persona", "PROC"), N("empathy map", "PROC"), N("journey map", "PROC"), N("service blueprint", "PROC"), N("atomic design", "CONCEPT"), N("bem", "CONCEPT"), N("itcss", "CONCEPT"), N("jacobs", "CONCEPT"))
cat(41, ("NOT", "NA"),
    U("wordmark", "S4", "Noble Father"), U("favicon set", "S21", "existing set"), U("colour system", "S3"), U("type system", "S3"), U("imagery system", "S6"), U("motion identity", "S17"),
    U("voice and tone", "S22"), U("design tokens", "S3"), U("sub-brand systems", "S6", "one identity per book: its cover"), A("share-card system", "S21", "existing OG image"),
    A("sticker/stamp marks", "S9", "the wax seal"), A("logo (wordmark", "S4"))
cat(42, ("NOT", "FUTURE"),
    A("nhs service manual", "S5", "captured and studied today: plain headline, large targets"), A("gov.uk design system", "S19", "to study before build: focus, spacing"), A("utopia", "S3", "fluid type and space method"),
    A("every layout", "S3", "the stack and sidebar ideas"), A("modern css reset", "S3"), A("uswds", "S19", "to study before build"))
cat(43, ("NOT", "FUTURE"),
    U("mobile-first", "S3"), U("progressive enhancement", "S20", "the page reads with scripts off"), U("fluid type/space", "S3"), U("media queries", "S19", "width, hover, pointer, prefers-*"),
    U("`dvh/svh/lvh`", "S5"), U("safe-area insets", "S4"), U("viewport-fit cover", "S4"), U("responsive images", "S20", "srcset where it helps"), U("print styles", "S19"), U("text-size scaling", "S19", "rem everywhere"),
    U("zoom to 400%", "S19"), A("container queries", "S6", "card grid"), A("`prefers-reduced-data`", "S20", "drops dust and grain"), A("right-to-left", "S19", "logical properties only; no translation"),
    A("adaptive layouts", "S5", "the hero has two compositions"), N("orientation locks", "SAFE"), N("vertical writing", "NA"), N("foldable", "FUTURE"), N("large-screen/tv", "FUTURE"), N("localisation", "FUTURE"))
cat(44, ("NOT", "FUTURE"),
    U("semantic html", "S19"), U("landmarks", "S19"), U("heading hierarchy", "S19"), U("skip links", "S19"), U("focus-visible", "S19"), U("focus management", "S19", "focus moves to a book's title on open and back on close"),
    U("aria (only as needed)", "S19"), U("live regions", "S19", "status lines for search and Calm"), U("accessible names", "S19"), U("alt text", "S19"), U("reduced motion", "S19"), U("high contrast", "S19"),
    U("forced colours", "S19"), U("dark mode", "S2"), U("text-resize", "S19"), U("plain language", "S22"), U("target size", "S19", "48 px"), U("colour-blind safe", "S3", "coral is never the only signal"),
    U("touch alternatives", "S19"), U("cognitive accessibility", "S5", "three choices, consistent positions"), U("neurodiversity-aware", "S17", "nothing autoplays and everything can stop"),
    U("safe-reader options", "S18", "Quick Exit and Calm"), U("line-spacing override support", "S3", "no fixed heights on text"), U("error summaries", "S13"), U("reduced transparency", "S19", "no translucent surfaces carry text"),
    A("dyslexia-friendly options", "S19", "open fonts, 1.6 leading, Calm adds spacing"), A("keyboard shortcuts", "S18", "Esc only"), A("captions", "S19", "the meditation needs a transcript, flagged"),
    A("transcripts", "S19", "flagged"), A("content notes", "S15"), A("reading level indicators", "S22", "plain language target"), N("sign-language option", "FUTURE"), N("audio description", "NA"))
cat(45, ("NOT", "FUTURE"),
    U("critical css", "S20", "all CSS inline in the page"), U("inlining", "S20"), U("preload", "S20", "two fonts, hero image"), U("`fetchpriority`", "S20", "hero cover"), U("lazy loading", "S20"),
    U("`content-visibility`", "S20", "every section below the fold"), U("font subsetting", "S20"), U("`font-display`", "S20", "swap"), U("fallback metrics matching", "S20", "size-adjust and overrides"),
    U("http caching", "S20", "hashed script name"), U("pausing offscreen animation", "S20", "dust and lamp"), U("adaptive quality", "S20"), U("performance budgets", "S20"), U("core web vitals", "S20"),
    U("responsive images", "S20"), U("passive listeners", "S20"), U("avoiding layout thrash", "S20"), U("compositing layers", "S20"), U("`prefers-reduced-motion`", "S20"), U("speculation", "S20"),
    U("image formats", "S20", "WebP"), A("prefetch", "S20", "moderate"), A("minification", "S20", "to do in the build"), A("lighthouse", "S20", "if a runner is available; otherwise the numbers are not claimed"),
    A("webpagetest", "PROC", "cannot be reached from here"), A("real-device testing", "PROC", "stated gap: no phone is available to me"), A("lod", "S20"), A("requestidlecallback", "S20", "dust starts at idle"),
    N("service workers", "STORE", "Cache Storage was withdrawn by the owner"), N("offline-first", "STORE"), N("island", "LIB"), N("hydration", "LIB"), N("edge rendering", "FUTURE"), N("web workers", "BUDGET"), N("offscreencanvas", "BUDGET"))
cat(46, ("NOT", "STORE"),
    U("preference-aware", "S19", "prefers-color-scheme, reduced-motion, contrast, reduced-data"), U("device-aware", "S19", "touch against pointer"), U("session-less state via url", "S7"),
    A("content-derived colour", "S5"), A("private modes", "S18", "Calm and Quick Exit"), A("user-chosen depth", "S7", "the panel opens only on request"), A("local-only notes", "FUTURE"))
cat(47, ("NOT", "GENRE"))
cat(48, ("NOT", "GPU"), A("nfc/qr touchpoints", "S9", "link to the NFC guide only"))
cat(49, ("NOT", "GENRE"), A("collection storytelling", "S9", "the workshop section"))
cat(50, ("NOT", "CONCEPT"),
    U("deep links", "S7", "#book-slug"), A("copy-link per section", "S4", "every section has an id"), A("share cards", "S21", "OG image exists"), A("print/pdf export", "S19"), N("badges", "CONCEPT"),
    N("community walls", "SAFE"), N("ugc galleries", "SAFE"), N("\"wrapped\"", "STORE"), N("watermarking", "CONCEPT"))
cat(51, ("NOT", "OWNER", "Loop and the Faith book refuse tracking and gamification; the owner banned streaks and rewards"),
    A("easter eggs", "S7", "one small detail: the tab title becomes the open book's title"), A("progress bars", "S4", "wayfinding, not reward"), A("quizzes", "FUTURE"))
cat(52, ("NOT", "DARK", "avoided, and checked absent in the audit"))
cat(53, ("NOT", "PROC"),
    U("brief", "S0"), U("audience", "S0"), U("reader state", "S0"), U("moodboard", "S0", "REFERENCES.md"), U("reference audit", "S0", "REFERENCES.md"), U("wireframe", "S5", "ASCII wireframes in SCHEME.md"),
    U("hi-fi comps", "S5", "hero comps rendered"), U("prototype", "S23", "built after the scheme is approved"), U("design critique", "S23", "blind critic"), U("heuristic evaluation", "S23", "Nielsen scored by the critic"),
    U("accessibility audit", "S19", "axe and manual"), U("performance audit", "S20"), U("design qa", "S23"), U("design tokens", "S3"), U("component spec", "S3"), U("design principles statement", "S0"),
    U("design direction document", "S0", "this scheme"), U("art direction", "S0"), U("creative direction", "S0"), U("hero-first prototyping", "S5"), U("vertical slice", "S23", "hero plus library first"),
    U("style tiles", "S3"), U("element collage", "S3"), U("storyboard", "S5"), U("versioning/changelog", "S21", "sites.json, not on the page"), U("documentation", "S0"),
    N("visual regression", "FUTURE"), N("five-second test", "PROC"), N("first-click test", "PROC"), N("card sort", "PROC"), N("tree test", "PROC"), N("a/b test", "PROC"), N("usability test", "PROC"),
    N("diary study", "PROC"), N("cognitive walkthrough", "PROC"), N("jobs-to-be-done", "PROC"), N("handoff", "NA"), N("design system governance", "FUTURE"), N("retrospectives", "FUTURE"), N("motion prototype", "FUTURE"),
    N("interactive prototype", "FUTURE"), N("low-fi", "NA"), N("figma", "NA"))
cat(54, ("NOT", "LIB"),
    U("playwright", "S20", "screenshots and assertions"), U("axe-core", "S19", "accessibility scan"), U("chrome devtools", "S20"), U("fonttools", "S3", "subset and instance the fonts"), U("vanilla html/css/js", "S0"),
    U("lucide", "S4", "inline icon paths"), U("sharp", "S20"), A("lighthouse", "S20", "if it can run here"), A("wakamai fondue", "S3", "to inspect axes"), A("glyphhanger", "S3", "not needed: fonttools subset does it"), A("fontshare", "S3", "not used: all fonts already vendored"))
cat(55, ("NOT", "FUTURE", "not yet studied; named so the gap is visible"),
    U("stripe", "S0", "STUDIED live today (Stripe Press)"), U("awwwards", "S0", "unreachable from this container; the verified list in 09 is used"), U("the pudding", "S0", "STUDIED (capture)"),
    U("gov.uk", "S19", "TO STUDY before build"), U("nhs", "S0", "STUDIED live today"), U("igloo", "S0", "capture blank (no GPU); data in 09 used"), U("oryzo", "S0", "STUDIED live today"),
    U("lando", "S0", "STUDIED (capture)"), U("noomo", "S0", "STUDIED (capture)"), U("mana", "S0", "STUDIED (capture)"), U("calm", "S0", "TO STUDY before build"), U("headspace", "S0", "TO STUDY before build"),
    U("crisis-service", "S18", "STUDIED: The Hotline, Women's Aid captures"), U("aeon", "S12", "TO STUDY before build (reading measure)"), U("the marginalian", "S12", "TO STUDY before build"))
cat(56, ("NOT", "GPU"),
    U("scroll-driven animations in css", "S2"), U("`@starting-style`", "S7", "dialog open"), U("`text-wrap: balance`", "S3"), U("variable fonts", "S3"), U("dark-mode-first", "S2"),
    U("`light-dark()`", "S3"), A("`linear()` easing", "S17", "a gentle settle for the flight if the plain ease looks flat"), A("container queries", "S6"), A("oklch/p3", "S3", "tokens stay hex"),
    A("kinetic typography as structure", "S5", "the headline is the structure: a name, its meaning"), N("popover api", "CONCEPT", "dialog is the better fit"), N("anchor positioning", "FUTURE"),
    N("view transitions", "FUTURE"), N("liquid glass", "SLOP"), N("material 3 expressive", "GENRE"), N("tactile brutalism", "CONCEPT"), N("bento", "SLOP"), N("3d hero objects", "GPU"),
    N("shader gradients", "SLOP"), N("ai orbs", "GENRE"), N("gaussian splats", "GPU"), N("webxr", "GPU"), N("local-first", "STORE"), N("invisible architecture", "NA"), N("agent-driven", "GENRE"))
