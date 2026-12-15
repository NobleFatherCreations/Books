---
tome: "loop"
roman_numeral: "XI"
chapter: 19
title: "How real-time bidding works, from tap to ad"
slug: "the-auction-in-two-hundred-milliseconds"
source_html: "library/loop/the-auction-in-two-hundred-milliseconds.html"
word_count: 1562
key_concepts: ["The two-minute version","What is real-time bidding?","What happens in those milliseconds?","Why does it matter who loses the auction?","Why do bad ads show up on good sites?","How much of the ad money is fake?","What have courts and regulators said?","Can I keep my data out of ad auctions?"]
media_cue: null
---

The short answer

How does real-time bidding work? When a page or app has ad space, it sends out a request describing the space and the device, often with location and interest data. Ad buyers bid within a deadline set in milliseconds, the highest bid wins, and its ad loads. Losing bidders still saw the request.

This is general information, not legal advice. It isn't therapy or medical advice either, and it doesn't replace a qualified professional. Laws differ by state and by country. If you or someone else is in danger right now, call 911. Full notice.

## The two-minute version

- Real-time bidding is an auction for one ad space, run while the page loads. Google’s exchange waits 80 to 1,000 milliseconds for bids.

- The bid request can carry your device’s advertising ID, its location and interest segments. Every bidder sees it, not only the winner.

- The FTC has alleged that one data broker kept bid-request data even when it lost the auction.

- The one thing to do: turn off app tracking on your phone, and block third-party cookies in your browser.

Invented person. Real mechanics.

Danielle is 27, a dental hygienist in Fresno. On her lunch break she taps a link to a recipe for chicken tortilla soup. The recipe appears with a banner ad for a meal-kit company above it and a video ad below it.

She scrolls past both to the ingredients. She has seven minutes left on her break. She makes a grocery list in her notes app and goes back to work.

Between Danielle’s tap and the recipe, there were at least two auctions, one for each ad space. She saw neither.

## What is real-time bidding?

Real-time bidding (RTB) is an automated auction that sells a single ad space on a page or in an app, at the moment it loads, to whichever advertiser bids the most. The page sends out a description of the space and the visitor’s device, buyers’ software decides what that view is worth, and the winning ad fills the space.

## What happens in those milliseconds?

The industry’s shared technical standard is called OpenRTB, published by the IAB Tech Lab. In plain steps:

- The page asks for an ad. Danielle’s phone starts loading the recipe page, and the page reports that it has ad spaces.

- An ad exchange sends a bid request. It describes the ad space and the device. Under OpenRTB, a request can include the device’s advertising ID “in the clear”, its IP address, and a location the standard calls “assumed to be the user’s current location.”

- It can carry more. The user section of a request can list “keywords, interests, or intent” and data segments from several data companies.

- Bidders decide. Each buyer’s software works to a deadline, which the standard calls tmax: the most time allowed for bids to arrive, including internet travel time.

- The highest bid wins. Google’s exchange says it waits 80 to 1,000 milliseconds, depending on the ad format and auction type, and drops late bids.

- The ad loads. The winner’s ad appears, and the page finishes.

The two hundred milliseconds in this chapter’s title is a round number for that window. The real deadline depends on the exchange and the ad.

## Why does it matter who loses the auction?

Because the losers saw the request too. To run the auction, a description of the visit goes out to many buyers at once.

In a 2018 study, Muhammad Ahmad Bashir and Christo Wilson at Northeastern University modeled how tracking data spreads through these auctions. They estimated that 52 ad and analytics companies could see at least 91 percent of an average user’s browsing history, under their assumptions about how auctions share data.

The FTC made the same point about one company. In December 2024 it alleged that Mobilewalla, a Georgia data broker, collected data from real-time bidding exchanges and kept the information in bid requests even when it didn’t win. The FTC said it was the first time it had alleged that practice was unfair.

In January 2025 the FTC finalized an order that bans Mobilewalla from collecting consumer data from ad auctions for any purpose other than taking part in them.

The Decoder calls this pattern Data Onward Sharing: data collected for one purpose, passed to others.

## Why do bad ads show up on good sites?

Because the chain is long. Between the site and the advertiser sit exchanges, buyers’ tools and data sellers. The site often doesn’t pick each ad it shows, and may not know who supplied it.

That’s how scam ads and predatory offers end up next to news stories. Targeting can also reach people when they’re most exposed, such as a payday lender’s ad shown to someone searching about overdue rent. The Decoder calls that Algorithmic Targeting of Vulnerable Populations. The desperation premium follows what happens to prices.

## How much of the ad money is fake?

Nobody knows for sure, and published estimates disagree widely. That is the honest position.

How fraud works is clearer. Software can fake visits, stack ads where no one can see them, or build sites that exist only to carry ads. Advertisers pay for measurements of attention, and a measurement is cheaper to fake than a real person’s attention.

## What have courts and regulators said?

In the US, a federal judge in the Eastern District of Virginia ruled on April 17, 2025, in a case brought by the Justice Department and several states, that Google unlawfully monopolized open-web digital advertising markets. A separate trial on what Google must change began in September 2025.

On September 2, 2026, the judge ordered changes to how the business works instead of a breakup; What actually works and what is coming follows the antitrust cases. The Justice Department’s case page lists the filings.

In the EU, many auctions carry a consent code under IAB Europe’s Transparency and Consent Framework. On March 7, 2024, the EU’s Court of Justice ruled under the GDPR that this code, called the TC String, can be personal data when it can be linked to something like an IP address.

The court also said IAB Europe can be a joint controller of that data.

## Can I keep my data out of ad auctions?

You can’t opt out of auctions one at a time. You can cut what the requests carry about you.

- On an iPhone: go to Settings, then Privacy & Security, then Tracking, and turn off tracking for any app listed. Apple says apps have had to ask before tracking you since iOS 14.5.

- On Android: in Settings, look under Privacy for Ads, then delete your advertising ID. Google says apps then get a string of zeros instead.

- In your browser: block third-party cookies in its privacy settings. A few sites may break, such as some sign-ins and embedded videos.

- On websites: a browser that sends a Global Privacy Control signal asks sites not to sell or share your data. Privacy rights requests explains where state law makes sites honor it.

Ads don’t go away. They get less personal, and fewer companies get your device’s ID with each one.

It says:

“Ads help keep this site free.”

What it’s doing: Telling you a true half. Each ad space is sold in an auction that sends a description of your visit to many buyers. See Data Onward Sharing.

What you can do:

Keep reading if you like the site. Block third-party cookies, and ask the money question about its ads.

## Cover the page and answer first

- Who sees a bid request?

- Every bidder it’s sent to, including the ones who lose.

- How long does Google’s exchange wait for bids?

- 80 to 1,000 milliseconds, depending on the ad format and auction type.

- What did the FTC allege Mobilewalla did with bid requests?

- Kept the data even when it didn’t win the auction.

- What does the iPhone’s Tracking screen let you do?

- Turn off tracking for each app that asked.

On an iPhone, open Settings, then Privacy & Security, then Tracking, and turn off every app listed. On Android, open Settings, then Privacy, find Ads, and delete your advertising ID.

The request describes your device. The interest segments in it come from somewhere. What it knows, and what it infers shows where.

Sources for this page

- IAB Tech Lab, OpenRTB API Specification Version 2.6 (checked December 2026). https://raw.githubusercontent.com/InteractiveAdvertisingBureau/openrtb2.x/main/2.6.md

- Google, Authorized Buyers: Get started with real-time bidding (checked December 2026). https://developers.google.com/authorized-buyers/rtb/start

- Muhammad Ahmad Bashir and Christo Wilson, Diffusion of User Tracking Data in the Online Advertising Ecosystem (2018). Proceedings on Privacy Enhancing Technologies 2018(4). https://petsymposium.org/popets/2018/popets-2018-0033.php

- Federal Trade Commission, FTC Takes Action Against Mobilewalla for Collecting and Selling Sensitive Location Data (December 3, 2024). https://www.ftc.gov/news-events/news/press-releases/2024/12/ftc-takes-action-against-mobilewalla-collecting-selling-sensitive-location-data

- Federal Trade Commission, FTC Finalizes Order Banning Mobilewalla from Selling Sensitive Location Data (January 14, 2025). https://www.ftc.gov/news-events/news/press-releases/2025/01/ftc-finalizes-order-banning-mobilewalla-selling-sensitive-location-data

- US Department of Justice, Department of Justice Prevails in Landmark Antitrust Case Against Google (April 17, 2025). https://www.justice.gov/opa/pr/department-justice-prevails-landmark-antitrust-case-against-google

- US Department of Justice, U.S. and Plaintiff States v. Google LLC [2023] (case page, checked December 2026). https://www.justice.gov/atr/case/us-and-plaintiff-states-v-google-llc-2023

- Court of Justice of the European Union, IAB Europe v Gegevensbeschermingsautoriteit, Case C-604/22 (March 7, 2024). EUR-Lex. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:62022CJ0604

- Apple Support, If an app asks to track your activity (checked December 2026). https://support.apple.com/en-us/102420

- Google Play Console Help, Advertising ID (checked December 2026). https://support.google.com/googleplay/android-developer/answer/6048248?hl=en

Made by Shae Stovell, a father who needed this map and couldn't find one. Who made this →

Know someone this would help?
