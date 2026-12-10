=== the-consent-that-isnt
title: The consent that isn't
short: Agreement obtained by exhaustion is a coercion pattern everywhere else in this library. Legality does not change what it is.
---
Every mechanism in this book is legal, and the reason it is legal is that you agreed.

It is worth looking at what that agreement consisted of.

## The terms

Nobody reads them. This is not laziness; it is arithmetic. The terms attached to the services an ordinary person uses run to a length that would take days to read annually, are written to be legally robust rather than comprehensible, and change without meaningful notice.

Everyone involved knows this. The agreements are not written to be read — they are written to be *agreed to*, which is a different design goal, and one they achieve with near-perfect success.

::: pull
A contract that both parties know will not be read is not an agreement about its contents. It is a ritual that produces the legal effect of agreement.
:::

## The cookie wall

The clearest case, because you can watch the mechanism operate in real time.

“Accept all” is one prominent tap. Refusing requires opening a second panel, and often toggling many switches individually, sometimes across multiple categories, sometimes with a further list of hundreds of partners each requiring their own action. Both options are technically available. Only one is affordable.

This is the roach motel from [Chapter nine](ch:dark-patterns-the-interface-as-adversary), applied to consent itself. And note what it demonstrates: the asymmetry between accepting and refusing is a *measured* asymmetry, calibrated so that most people take the easy option, exactly as designed.

## Consent by exhaustion

Here is the observation this library is positioned to make and most technology writing is not.

Everywhere else in these books, agreement obtained by making refusal exhausting is recognised for what it is. Wearing someone down until they say yes is a catalogued coercion pattern. The Codex names it in institutions. *Sovereign* names it in relationships. Nobody would accept “they eventually stopped objecting” as consent in either context.

The same structure, deployed at scale through an interface, is called a compliance framework.

Legality does not change what a mechanism is. It only changes who will help you about it.

## The defaults

The most powerful instrument here, and the least visible.

Most people never change a default setting. This is well established, entirely ordinary, and not a failing — defaults exist precisely so that most decisions do not have to be made. Which means that whoever sets the default effectively makes the choice for nearly everyone, and the choice is made in the interest of whoever set it.

Sharing on. Personalisation on. Notifications on. Data retention indefinite. Each presented as a preference you hold, each in fact a decision made before you arrived.

## What regulation actually changed

Some things genuinely improved: the right to see what is held about you and to demand deletion is real, and it works, though it takes persistence. Requirements that cancellation be as easy as subscription have visibly changed interfaces.

And some things got worse in ways worth admitting, because a book that only reports favourable results is doing what [Chapter twelve](ch:outrage-as-fuel) describes. Consent requirements produced the banner-on-every-site experience, which trained an entire population to dismiss privacy prompts reflexively — arguably leaving people less attentive to consent than before. That is a real result, and it points at the lesson in [Chapter forty-seven](ch:what-actually-works-and-what-is-coming): rules that target the *interface* get designed around, while rules that target the *incentive* do not.

=== the-desperation-premium
title: The desperation premium
short: Different prices for different people, set by inferred urgency. The person who can least afford it reliably pays most.
---
Two people open the same page for the same item at the same moment and see different prices.

This is not a hypothetical. It is an established practice with an unglamorous name — personalised or dynamic pricing — and it is the most direct financial extraction in this book.

## What varies the number

- **Device.** The premium phone gets the premium price, on the reasonable inference that the person holding it is less price-sensitive.
- **Location.** Postcode-level pricing, sometimes reflecting competition, sometimes reflecting inferred income.
- **Repeat visits.** Looking three times signals intent, and intent reduces the need to discount.
- **Timing.** Booking at the last minute, or at three in the morning, signals urgency.
- **Inferred segment.** Whatever category the model has placed you in, which you cannot see.
- **Depletion.** The end of the month, for someone whose behaviour pattern suggests a tight budget cycle.

::: pull
Classical price discrimination charges what a market will bear. This charges **what you personally will bear**, estimated from your behaviour — and the estimate is most accurate for the people it costs the most.
:::

## Why it lands hardest on those with least

The mechanism finds urgency and prices it. Urgency correlates with constraint.

Someone with money can wait, compare, cancel, and walk away, and every one of those behaviours reads to the system as low intent. Someone who cannot wait — who needs the flight today, the part this week, the loan now — emits exactly the signals that raise the price. The person with the fewest options generates the strongest evidence of desperation, and is charged accordingly.

The same logic runs through insurance premiums, credit offers, delivery charges, and the entire architecture of instalment lending presented at the moment of impulse.

## Personalised offers are the same mechanism, inverted

A discount is a price rise for everyone who did not get it. When a system decides you require twenty percent off to convert, it has also decided who does not — and the people who do not receive the offer never learn it existed.

This is why loyalty is so frequently penalised. The long-standing customer is modelled as unlikely to leave, so the retention offer goes to the person threatening to go. The behaviour that feels like being a good customer is read as reduced price sensitivity.

## What actually helps

::: try Practical, and unusually effective
- **Check from a different device or a fresh session** before any significant purchase. It takes a minute and frequently moves the number.
- **Do not shop from a position the system can read as urgent** if you can avoid it — late at night, at the last minute, on the fourth visit.
- **Threaten to leave, or actually leave, before renewing anything.** The retention offer exists and is routinely better than the loyalty offer.
- **Take the wait.** Abandoning a basket is itself a signal, and it frequently produces a discount within days.
:::

These are small, and they matter mainly because they invert the signal. Every one of them makes you read as less certain, and certainty is what is being priced.

=== where-the-money-actually-goes
title: Where the money actually goes
short: The sibling of The Fracture. Who captures the value, and how little reaches whoever made the thing.
---
Attention is converted into money. This chapter follows the conversion, because the design decisions everywhere else in this book stop being mysterious once the flow is visible.

This is the chapter that makes *The Fracture* a sibling of this book rather than a neighbour.

## The chain

An advertiser sets aside money to reach people. Between that money and the person who made the thing you were looking at, there is a chain:

- **The agency** that plans and buys.
- **The demand-side platform** that bids on their behalf.
- **The exchange** where the auction runs.
- **The supply-side platform** representing the publisher.
- **Verification and measurement** firms confirming the advertisement was seen by a human.
- **The data suppliers** whose segments made the targeting possible.
- **The platform or publisher** where it appeared.
- **The person who made the content**, if there is one.

Each takes a share. Multiple independent studies over the past decade have found that a substantial portion of the original spend — on some estimates approaching half — is consumed before reaching the publisher, and that a meaningful fraction cannot be traced at all. The industry disputes the exact figures. Nobody seriously disputes that the chain is long and opaque.

**1**Agency

→

**2**Demand-side platform

→

**3**Exchange

→

**4**Supply-side platform

→

**5**Verification & measurement

→

**6**Data suppliers

→

**7**Platform / publisher

→

**8**The creator

::: pull
The person who made the thing is at the end of the chain, receives the smallest share, and carries all of the risk.
:::

## The creator's position

Worth stating precisely, because “get big and monetise” is presented to millions of people as a career.

The creator supplies the labour, the equipment, the ideas, and the reputational exposure. They receive a fraction of the advertising revenue their work generates, on terms set unilaterally, subject to change without negotiation. Their distribution can collapse overnight through a ranking adjustment nobody will explain — the discard stage from [Chapter five](ch:the-eight-stages-ported), arriving as a routine update.

They have no contract, no notice period, no appeal, and no portable audience: the relationship with the people who follow them is held by the platform, not by them. It is a form of employment with none of employment's protections and none of self-employment's independence.

## Where the value actually accumulates

In the layer that owns the auction and the audience. That layer takes a percentage of an enormous volume, carries no content-production cost, bears no creative risk, and holds the relationship with both sides of every transaction.

This is the same structural finding as every other money chapter in this library, arriving in a new sector: **the position that captures value is the position that owns the intermediation.** Not the maker, not the buyer — whoever stands between them and cannot be routed around.

::: pull
The same structural finding as every other money chapter in this library, arriving in a new sector: **the position that captures value is the position that owns the intermediation.**
:::

## Why this explains the design

Every mechanic in movement two now has an economic reason rather than a psychological one.

Infinite scroll produces more auction opportunities per session. Notifications produce more sessions. Outrage produces more engagement per item. Manufactured obligation produces more retained users to sell against. Personalisation raises the bid price for each impression.

None of it required anyone to want you to feel bad. All of it follows from a chain that pays out per opportunity to reach you, and a search process pointed at maximising those opportunities.
