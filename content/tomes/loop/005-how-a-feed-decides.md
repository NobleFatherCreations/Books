---
tome: "loop"
roman_numeral: "XI"
chapter: 5
title: "How does the algorithm work? TikTok, Instagram, YouTube"
slug: "how-a-feed-decides"
source_html: "library/loop/how-a-feed-decides.html"
word_count: 2221
key_concepts: ["The two-minute version","What is a recommendation system?","What is a ranking function?","What happens in the second before a post appears?","What do TikTok, YouTube and X say they measure?","Why does TikTok seem to figure me out so fast?","Is ranking only used to keep me scrolling?","What can’t outsiders see?"]
media_cue: null
---

The short answer

How does the algorithm work? A feed gathers posts you might see, predicts what you’ll do with each one (watch, like, share, skip), turns those predictions into a score, applies rules for safety and variety, and shows the highest scores first. TikTok, Instagram, YouTube and X have each published their own version.

This is general information, not legal advice. It isn't therapy or medical advice either, and it doesn't replace a qualified professional. Laws differ by state and by country. If you or someone else is in danger right now, call 911. Full notice.

## The two-minute version

- A feed is a ranking. It gathers candidates, predicts how you’ll react to each, scores them, applies rules, and sorts.

- As of December 2026, Meta says Instagram’s main feed narrows its candidates to about 700 posts, then scores about 500, each time it builds your feed.

- The same machinery is used to push down spam, clickbait and some harmful content. What it aims at is a company’s choice.

- Every major app has controls that change what goes in. The step at the end takes two minutes.

## What is a recommendation system?

A recommendation system is software that picks, from everything available, the few items to show one person, by predicting which ones that person is most likely to engage with. Feeds, “Up next” lists, suggested accounts and “you might also like” rows are all recommendation systems. A big app runs dozens of them at once.

## What is a ranking function?

A ranking function is the formula inside a recommendation system that gives each candidate item a score and puts the items in order. The score is built from predictions (how likely you are to watch, like, share or skip) weighted by what the company values. Change the weights, and the same posts come out in a different order.

“The algorithm” in everyday speech usually means these two things together. In this book, “algorithm” means any step-by-step procedure, and the two terms above mean what they say here.

## What happens in the second before a post appears?

As of December 2026, Meta’s own description of Instagram’s main feed, updated in June 2026, sets out four steps.

- Gather. Collect possible posts, starting with accounts you follow, and remove any that break the rules.

- Narrow. A quick, light model picks about 700 of the most relevant.

- Predict. Heavier models estimate what you’ll do with each. Meta lists how likely you are to enjoy it, how long you’ll spend on it, whether you’ll share it in a message or skip it, open the author’s profile, swipe through a whole carousel, or turn the sound on.

- Score and sort. About 500 posts get a relevance score and are put in order, with some mixing so the feed isn’t all one kind of post.

Other feeds follow the same outline, with different predictions and different weights.

## What do TikTok, YouTube and X say they measure?

These are the companies’ own descriptions as of December 2026, not outside audits.

- TikTok (2020): your interactions (likes, shares, follows, comments, videos you make), details of the video (captions, sounds, hashtags) and, with lower weight, device and account settings such as language and country. Finishing a longer video is a strong signal. TikTok says follower count and an account’s past hits are not “direct factors”.

- YouTube: watch and search history, subscriptions, likes, dislikes, “Not interested” and “Don’t recommend channel”. It also asks some viewers to rate videos in surveys, to understand “satisfaction, not just watch time”.

- Instagram: the predictions listed above, plus your own choices, such as Favorites, muting, hiding and reporting.

- X: in January 2026 it posted a write-up and code for its For You feed on GitHub. It says the feed filters out blocked accounts, muted words and spam-like posts, then ranks the rest by how likely you are to like, reply or repost. Critics said an earlier partial release, in 2023, left out too much to explain why the code behaves as it does.

Meta sums up the goal as predicting “how valuable a piece of content might be to you”. In practice, “valuable” is measured by the predictions above.

## Why does TikTok seem to figure me out so fast?

Feeds differ most in where their candidates come from. Instagram’s main feed starts with accounts you follow and mixes in recommendations. TikTok’s For You feed draws from everything, and follower count isn’t a direct factor. With watching to the end counted as a strong signal, what you finish matters more there than whom you follow.

TikTok also says it breaks up runs of videos on themes such as “sadness or extreme diets”, and that it generally won’t show two videos in a row from the same creator or with the same sound.

If your feed has narrowed onto something you don’t want, the fastest signals you control are a quick skip, “Not interested”, and the reset tools below. When a feed seems to steer rather than serve, the Decoder’s Algorithmic Manipulation entry describes what to look for.

Invented person. Real mechanics.

Gloria is 67, retired after thirty years carrying mail in Dayton. Her grandson put a short-video app on her phone so she could watch his band. Within a week her feed is half band clips and half men shouting about the end of the dollar.

She watches one shouting video all the way through, to see how bad it gets. The next morning there are four more.

So she goes through them like junk mail. Long press, “Not interested”. Long press, “Not interested”. She searches for bread baking and watches two videos to the end. By Saturday the shouting men turn up about once a day, between a sourdough video and her grandson’s drummer.

## Is ranking only used to keep me scrolling?

No. The same machinery is aimed at spam, scams and junk.

- Meta says it reduces the reach of clickbait and engagement bait, links to websites “covered with ads, slow to load or broken”, copied-and-pasted comments, reposted content with little originality, and posts from creators who keep breaking its rules (page updated November 2024).

- YouTube says that after it began demoting “borderline” videos in 2019, US watch time on such videos recommended from channels people didn’t subscribe to fell 70 percent.

- Meta says that when you report or hide a post on Instagram, its feed tries to show you less that is similar.

A ranking function has no preference about its target. Point it at time spent and it finds what holds you. Point it at spam and it finds spam. Who chooses the target, and why, is the subject of What it optimizes for.

## What can’t outsiders see?

Published descriptions leave out the parts that decide the most: the weight on each prediction, the experiments running this week, and how often it all changes. A list of signals without their weights gives you the ingredients and leaves out the recipe.

You can see part of the reasoning for single items. Meta added “Why am I seeing this?” to Instagram Reels, Explore and Facebook Reels in 2023, and TikTok says it shows why some videos were recommended. Use them to find out which of your actions fed a recommendation.

Guessing at your future from your past is the pattern the Decoder calls Predictive Tracking.

## How do I change what my feed shows?

As of December 2026, these controls exist. Menus move, so if yours looks different, search the app’s help pages for the control’s name.

- Instagram: the Following view shows posts from accounts you follow, newest first, and Favorites moves chosen accounts up. To start over, go to your profile, tap the three-line menu, then Content preferences, then Reset suggested content. On Reels, a “Your Algorithm” screen, introduced in the US in December 2025, shows the topics Instagram thinks you like and lets you add or remove them. It sits behind the icon of two lines with hearts at the top right.

- Facebook: the Feeds tab shows posts in time order. “Show more” and “Show less” are in a post’s three-dot menu.

- TikTok: “Not interested” on any video. Manage topics, under Content preferences in settings, changes how often topics appear. Keyword filters hide videos with words you choose. A Refresh option, added in 2023, shows your For You feed as if you had just joined.

- YouTube: “Not interested” and “Don’t recommend channel” on any video. You can turn off and delete your watch history, which YouTube says shapes its recommendations.

Each has a cost. A time-ordered feed shows more posts you’d skip. A reset throws out the good recommendations along with the bad.

## What does the law say about feeds?

In the EU, the Digital Services Act requires online platforms that use recommender systems to explain their main parameters in plain language in their terms, along with any options to change them (Article 27).

Very large platforms, those with 45 million or more average monthly users in the EU (Article 33), must offer at least one option for each recommender system that isn’t based on profiling (Article 38). If you’re in the EU, look in an app’s feed settings for that option.

In the US, no federal law requires either. The live question is Section 230 of the Communications Decency Act, which generally protects platforms from being treated as the publisher of what users post.

In August 2024, the federal appeals court for the Third Circuit held in Anderson v. TikTok that TikTok’s For You recommendations were TikTok’s own speech, so Section 230 didn’t block a lawsuit over a 10-year-old’s death after a dangerous video appeared in her feed. The court refused to rehear the case in October 2024.

Other federal appeals courts have disagreed. The Fourth Circuit ruled the other way in a case against Meta in February 2025, and the Supreme Court declined to hear that case. As of December 2026, the Supreme Court hasn’t settled whether Section 230 covers recommendations.

In the US, the Following and time-order views above are the nearest thing to a feed that isn’t built from your profile.

## Cover the page and answer first

- What does the Digital Services Act’s Article 38 require of very large platforms in the EU?

- At least one option for each recommender system that isn’t based on profiling.

- What are the four steps in Meta’s description of Instagram’s main feed?

- Gather, narrow to about 700, predict, then score and sort about 500.

- What did the Third Circuit hold in Anderson v. TikTok?

- That TikTok’s recommendations were its own speech, so Section 230 didn’t block the lawsuit.

- Name two things Meta says it demotes.

- Clickbait and engagement bait, ad-covered or broken links, copied comments, unoriginal reposts, and repeat rule-breakers.

Pick the feed you use most. Use one control from the list above once (Following, “Not interested”, Manage topics or Your Algorithm) on something you don’t want more of. Then scroll for one minute and see what changed.

A feed has your taps. To see what else the system has that you don’t, read The asymmetry.

Sources for this page

- Meta Transparency Center, Instagram Feed AI system (updated June 29, 2026). https://transparency.meta.com/features/explaining-ranking/ig-feed

- Meta Transparency Center, Our approach to explaining ranking (updated 2023; checked December 2026). https://transparency.meta.com/features/explaining-ranking

- Nick Clegg, Meta, How AI Influences What You See on Facebook and Instagram (2023). https://about.fb.com/news/2023/06/how-ai-ranks-content-on-facebook-and-instagram/

- TikTok, How TikTok recommends videos #ForYou (2020). TikTok Newsroom. https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you

- TikTok, Introducing a way to refresh your For You feed on TikTok (2023). TikTok Newsroom. https://newsroom.tiktok.com/introducing-a-way-to-refresh-your-for-you-feed-on-tiktok?lang=en-150

- TikTok, More ways to discover new content and creators you love (2025). TikTok Newsroom. https://newsroom.tiktok.com/more-ways-to-discover-new-content-and-creators-you-love?lang=en

- TechCrunch, TikTok’s new ‘Manage Topics’ tool gives you more control over your For You feed (2024). https://techcrunch.com/2024/08/30/tiktoks-new-manage-topics-tool-gives-you-more-control-over-your-for-you-feed-heres-how-to-use-it

- YouTube Help, How YouTube recommendations work (checked December 2026). https://support.google.com/youtube/answer/16089387?hl=en

- Cristos Goodrow, YouTube, On YouTube’s recommendation system (September 15, 2021). https://blog.youtube/inside-youtube/on-youtubes-recommendation-system/

- Nick Clegg, Meta, How AI Influences What You See on Facebook and Instagram (June 29, 2023). https://about.fb.com/news/2023/06/how-ai-ranks-content-on-facebook-and-instagram/

- Ron Kohavi, Diane Tang and Ya Xu, Trustworthy Online Controlled Experiments, chapter 1, on Bing’s overall evaluation criterion (2020). Cambridge University Press. https://assets.cambridge.org/97811087/24265/excerpt/9781108724265_excerpt.pdf

- TechCrunch, X open sources its algorithm while facing a transparency fine and Grok controversies (2026). https://techcrunch.com/2026/01/20/x-open-sources-its-algorithm-while-facing-a-transparency-fine-and-grok-controversies/

- Meta Transparency Center, Lowering the distribution of problematic content (updated November 12, 2024). https://transparency.meta.com/enforcement/taking-action/lowering-distribution-of-problematic-content/

- Meta, Reshape Your Instagram With a Recommendations Reset (2024). https://about.fb.com/news/2024/11/introducing-recommendations-reset-instagram/

- TechCrunch, Instagram’s new ‘Your Algorithm’ tool gives you more control over the Reels you see (2025). https://techcrunch.com/2025/12/10/instagrams-new-your-algorithm-tool-gives-you-more-control-over-the-reels-you-see

- European Union, Regulation (EU) 2022/2065 (Digital Services Act), Articles 27, 33 and 38 (2022). EUR-Lex. https://eur-lex.europa.eu/eli/reg/2022/2065/oj/eng

- European Data Protection Board, Guidelines 3/2025 on the interplay between the DSA and the GDPR, version 2, section 2.5 (2026). https://www.edpb.europa.eu/system/files/2026-09/edpb_guidelines_202503_interplay-dsa-gdpr_v2_en.pdf

- European Commission, Supervision of the designated very large online platforms and search engines under DSA (read December 12, 2026). https://digital-strategy.ec.europa.eu/en/policies/dsa-vlops

- European Commission, Supervision of the designated very large online platforms and search engines under DSA (checked December 2026). https://digital-strategy.ec.europa.eu/en/policies/dsa-vlops

- US Court of Appeals for the Third Circuit, Anderson v. TikTok, Inc., No. 22-3061 (2024). https://law.justia.com/cases/federal/appellate-courts/ca3/22-3061/22-3061-2024-08-27.html

- Tech Policy Press, Anderson v. TikTok case tracker (rehearing denied October 23, 2024). https://techpolicy.press/tracker/anderson-v-tiktok

- US Court of Appeals for the Fourth Circuit, M.P. v. Meta Platforms, Inc., No. 23-1880 (2025). https://www.govinfo.gov/content/pkg/USCOURTS-ca4-23-01880/pdf/USCOURTS-ca4-23-01880-0.pdf

- Benesch, Can an Algorithm Commit a Tort? The Circuit Split over Section 230 (2026). https://www.beneschlaw.com/insight/can-an-algorithm-commit-a-tort-the-circuit-split-over-section-230/

Made by Shae Stovell, a father who needed this map and couldn't find one. Who made this →

Know someone this would help?
