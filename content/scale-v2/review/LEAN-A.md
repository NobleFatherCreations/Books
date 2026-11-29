# LEAN-A: lean pass on Part A (00-start, 01-i-a, 01-i-b, 02-ii-a, 02-ii-b)

Editor: Part A agent. Backups of the pre-pass files were kept outside the repo; nothing built, committed or pushed; library/ untouched.

## Words (whole file, metadata included, `wc -w`)
| File | Before | After | Change |
|---|---:|---:|---:|
| 00-start.md | 2,619 | 2,546 | -3% (gained the honest-tools paragraph, dial and three tests, the {safe} paragraph) |
| 01-i-a.md | 7,166 | 6,053 | -16% (this-book-in-the-wrong-hands untouched, 1,694 words) |
| 01-i-b.md | 7,649 | 6,259 | -18% |
| 02-ii-a.md | 10,148 | 8,498 | -16% |
| 02-ii-b.md | 7,578 | 6,407 | -15% |
| Part A | 35,160 | 29,763 | -15.4% |

Per chapter (rewrite-check, body words) now run 1,200 to 1,700; none above 1,800 except the exempt wrong-hands chapter.

## Gate lines and the {safe} token
- Full gate sentence ("Not if you're afraid of this person...") before: 11 (01-i-a 1, 01-i-b 2, 02-ii-a 6, 02-ii-b 2). After: 0 anywhere in Part A.
- Per the coordinator's later instruction: `{safe}` tokens added: 01-i-b `a-boundary-or-a-rule` Try (step ends with deciding to say the boundary to someone); 02-ii-a `the-gut-sensor-or-smoke-alarm` (first line of chapter body, chapter tool asks about a partner); 02-ii-a `gut-feeling-or-anxiety` Try (step says get the answer if safely possible). Count 3. The {safe} explanatory paragraph was added to 00-start after the four lines (it mentions the token in prose, so a grep shows one more `{safe}` in 00-start.md; that one is the explanation, not a marker).
- Gate lines removed from write-only or mental blocks, with the step fixed where needed to match the front entry ("in your head or where only you can reach it", "a note only you can open"): you-learned Try tonight; most-people Name it out loud (mental, gate removed; "if you're afraid, skip this" kept in the step); detector Try; gut Try; overreacting Try; biases Try; conflict-or-control Try (also a "talk it through" referral shortened); boundary Try (replaced by {safe}); grief none; rewrite Try; state Try.
- The gut opener gate line was deleted and replaced by `{safe}`.

## Warn boxes (Part A, excluding the three Rule boxes in wrong-hands, kept as is)
- Before 20 across the five files (00-start 2, wrong-hands 3 Rules, ordinary chapters 15); after 13 (00-start 2 unchanged, 3 Rules unchanged, 8 in ordinary chapters).
- Kept and cut to 1 to 3 sentences: conflict-or-control (Johnson model cannot downgrade violence), the-gut ("This overrides everything below", unchanged), grief (records you need), rewrite (they tell you you're rewriting history), state ("you're tired" used on you), most-people (when the wide rate doesn't apply), boundary (before you use this script), overreacting (if this chapter is used on you).
- Deleted or turned into one plain body sentence: two-errors ("second receipt"), gradient (dial is yours), red-flag ("a flaw is not a pass"), detector ("just your past"), anxiety ("doesn't cancel your evidence", fear point folded into the body), biases ("You're just biased"), reference-sample ("hands you the myth list").
- Three of the kept boxes are "someone hands you this chapter" boxes (see next line). The other kept boxes carry a hazard of their own.

## 'Hands you' boxes kept (Part A)
3 kept: most-people-most-days (the "most people aren't manipulators" quote), a-boundary-or-a-rule (merged with the script hazard), when-people-say-youre-overreacting. Converted to a sentence that keeps the wrong-hands link: two-errors, gradient, red-flag, detector, biases, reference-sample. Dropped with the link: anxiety, rewrite. Dropped in-box and rephrased in the body: state. That leaves Parts B and C up to three more of the book-wide six.

## Links removed
- `ch:when-weighing-stops`: 37 to 14 in Part A (00-start 3 to 4 because of the {safe} paragraph; 01-i-a 7 to 3; 01-i-b 7 to 2; 02-ii-a 13 to 4; 02-ii-b 7 to 1). Kept: the 00-start entry points, wrong-hands, two-errors tree, conflict-or-control violence box, detector "one place it stays in charge", gut tree, overreacting tree, biases negativity limit, state "urgent at 2am", most-people none (skip clause in Try), grief none, plus the sort items in gradient.
- `ch:this-book-in-the-wrong-hands`: 17 to 13 (box deletions in anxiety and rewrite; two merged).
- No other links lost (checked by diffing every `](...)` target per file; one lost `/playbook/isolation` link was restored).
- Domestic-abuse-service referral endings removed from scenes: conflict-or-control (Andre) shortened to "talking it through with someone who has no stake". The Rosa scene in wrong-hands is protected and untouched. The two referrals in Try blocks stay (you-learned none; conflict Try keeps one with Find help).

## Scenes shortened (before to after words)
two-errors Priya 247 to 197; conflict Andre 232 to 199 (and a 3-sentence opposite case added after it); gut Nadia 225 to 195; grief Grace 222 to 193; rewrite Martha 227 to 184; state Marcus 218 to 195; reference-sample Becca 216 to 190; red-flag Ama 213 to 181; most-people Jordan 204 to 159; you-learned Maya 137 to 113; overreacting Imani 200 to 189 and Dan 153 to 126; gradient Tomas 148 to 132; boundary Kofi 176 to 159; detector Bethany 199 to 192. Every scene is now 200 words or fewer except Rosa (206, protected).

## Felt and healing lines cut
About 14: the stacked "it makes sense" lines in two-errors, gradient, detector, red-flag and boundary were each cut to one per section; felt beats cut in scenes (Nadia "old pull to say sorry", Priya "hands shake", Martha "sits with that longest", Grace "mouth opens", Jordan "unsteady hand", Marcus "voice going quieter").

## T and W4 items done in Part A
- how-to-use-this-book: the honest-tools paragraph added verbatim after "It shows its working", in plain prose; dial and three tests (freedom, repetition, response) named there and in the router; Movement IV chapters named as the tests in action (router).
- the-gradient: one plain line that the seven notches are our scale, not a measured one.
- the-reference-sample: four marks stated to be ours, built on the base-rate idea; Gottman source untouched.
- W4 opposite outcome: conflict-or-control gained a 3-sentence benign case (Dana and Priyesh), paid for by cuts in that chapter. The-naming-test and the-boring-explanations are in Part B.

## Protected text checks
Diffed against the pre-pass files: every `::: tool` and `::: ask` line (and tool body), every ☐ line, every Sources section and the whole of this-book-in-the-wrong-hands are byte-identical. The "Four safety lines" list is unchanged; one {safe} paragraph was added after it.

## Check results
- voice-check.py: 0 problems on all five files (it accepted the {safe} token).
- rewrite-check.py: 0 problems on all five files.
- readability: no paragraph over 90 words in Part A (one found in red-flag and split); fences balanced (equal `::: ` and `:::` counts) in every file.

## The five biggest cuts
1. Gate sentence from 11 try blocks and the opener in the gut chapter (about 11 x 28 words), replaced by 3 `{safe}` markers.
2. gut chapter: sections "Should you trust your gut about someone?" and "Why the gut can't be the whole case" and the cheating paragraph that restated the box ("A gut that names nothing, and gets louder at 2am...") plus the once-per-worry paragraph (about 330 words).
3. Seven "hands you" and warn boxes turned into single sentences (about 450 words across gradient, red-flag, detector, biases, anxiety, reference-sample, two-errors).
4. Restating Q&A sections: "Why do I overreact to small things?", "Am I overreacting?", "Were the good times real?", "Why does everything feel worse at night?", "How do I decide when I can't be sure?", "How do I know if this is normal?" (about 450 words).
5. Scene trimming across 17 scenes (about 520 words), e.g. Martha: "...she sits with that longest because it hurts the most. *Can't know.*" became "*Can't know.*"; Nadia: "He goes cold, and she feels the old pull to say sorry and fix it." became "He goes cold."

## For the owner
- The 17% target was nearly met (15.4%); the rest of the weight is in the protected wrong-hands chapter (1,694 words) and the chapter metadata. Another 700 words would have meant dropping content or quiz items the owner chose to keep.
- Quiz ("Say it back") blocks were thinned where they restated each other, never emptied; the repeating "Made up, but you've met these people." label and ask lines are untouched.
- The router now links "the dial" to `ch:the-gradient`; check that is the intended landing page.
- `{safe}` is used in only three places in Part A; if the owner wants it on the conflict-or-control and boundary scripts too, say so (the conflict Try is a private list, so I left it without).
