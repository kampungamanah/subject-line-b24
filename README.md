# The Cold-Email Subject Line Formula — subject-line-b24

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/kampungamanah/subject-line-b24/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/leaderboard)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/kampungamanah/subject-line-b24/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)

Bounty: [The Cold-Email Subject Line Formula on make.fun](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68) — one reusable fill-in subject-line formula plus one filled example, under 40 words in total, judged on practicality, specificity, and reusability.

## The entry

> Formula: [Name], saw [specific observation] at [Company] — [number outcome] in [timeframe]?
> Example: Lee, saw 6 empty chairs Tuesdays at Bright Dental — 11 bookings in 14 days?

## Why a stranger opens it

Cold subject lines fail in two directions: vague praise that could be sent to anyone, and hype that reads as spam. This formula avoids both by making the sender prove they looked before asking for anything.

- **[Name] + [Company]** are the personalization tokens. They cost nothing, survive every inbox preview, and tell the reader in the first three words that this is not a blast.
- **[specific observation]** is the curiosity engine. "Saw 6 empty chairs Tuesdays" is a fact only someone who checked would know, so the reader opens to find out what else the sender noticed. A compliment could be faked; a counted observation on a named weekday cannot.
- **[number outcome] in [timeframe]** turns curiosity into a testable promise. Numbers beat adjectives ("11 bookings" over "more bookings"), and a short window ("14 days") makes the claim feel like an experiment the reader could actually run, not a slogan.
- **The closing question** leaves the loop open. The subject line asks; only the email body can answer.

## Refill it anywhere

The five slots are the whole system — refill them and the line works for a different recipient, offer, and sender without touching the fixed words:

- SaaS: "Ana, saw 3 pricing pages with no trial button at Loopwise — 40 signups in 21 days?"
- E-commerce: "Marco, saw 23% cart abandonment at Fern & Co — 9% recovered in 30 days?"
- Local services: "Priya, saw 2 unanswered quote forms at Apex Roofing — 5 jobs in 10 days?"

## Rules that keep it out of spam

Keep the filled line short enough to read at a glance, keep one number in the observation and one in the outcome, and never let the observation be something a scraper could guess. If a line stops working, the fix is almost always a sharper observation, not a louder promise: replace a generic slot-fill with a counted, dated detail and the same formula opens again.

## Run

```sh
python3 main.py
```

`main.py` builds the example by substituting into the same template it prints as the formula, checks the result against the bounty gate (1–280 characters, under 40 words, no unfilled slots, no spam marks), and writes it to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set). The entry is 176 characters and 28 words, and every run produces byte-identical output.
