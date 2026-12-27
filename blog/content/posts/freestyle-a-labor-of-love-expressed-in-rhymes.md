---
title: "Freestyle: A Labor of Love, Expressed in Rhymes"
date: 2024-09-27T22:47:07+00:00
draft: false
url: "/posts/freestyle-a-labor-of-love-expressed-in-rhymes/"
tags: ["wordle", "words", "life", "connections-nyt", "word-game"]
source_url: "https://taqkarim.medium.com/freestyle-a-labor-of-love-expressed-in-rhymes-eb4ab27858c7"
source_platform: "Medium"
---

*Originally published on [Medium](https://taqkarim.medium.com/freestyle-a-labor-of-love-expressed-in-rhymes-eb4ab27858c7) on 2024-09-27.*

![](/dev/img/archive/freestyle-a-labor-of-love-expressed-in-rhymes/figure-01.png)

Julianna and I have this fun little tradition: whenever we’re not rushing off to work, whether it’s a weekend or a random day off, I brew the coffee while she absolutely destroys me at word games. This has been our thing for years.

Last Christmas, while we were deep in our morning routine of Wordle, Connections, and crosswords, Julianna threw out an idea: “What if there was a game all about rhyming?” With Julianna’s birthday on the horizon, I knew I had found (ok, technically, *she had found*) the perfect gift idea. It wouldn’t be just any gift, but a tailor-made word game born from our shared love of linguistic challenges. And just like that, our word game, called “Freestyle”, was born.

## So, What’s Freestyle?

Every day, you’re presented with a new word. Your challenge: come up with 13 unique words that rhyme with the daily word. Winning is easy: just get a really high score! (Your score is the total number of syllables in your rhymes. So the longer your rhymes, the higher your score.)

![](/dev/img/archive/freestyle-a-labor-of-love-expressed-in-rhymes/figure-02.png)

Once you submit your rhymes, you can dive into the stats, check out a word cloud of what others have submitted, and see how you measure up on the leaderboard. It’s a glimpse into how other players’ creativity matches yours.

![](/dev/img/archive/freestyle-a-labor-of-love-expressed-in-rhymes/figure-03.png)

## Rhyming is Hard.

Sure, rhyming sounds fun — until you realize how tricky it gets. For example, try telling a computer that “cough” and “bough” don’t rhyme, but “tough” and “stuff” do. (The English language: a beautiful, chaotic mess!)

![](/dev/img/archive/freestyle-a-labor-of-love-expressed-in-rhymes/figure-04.png)

To make Freestyle work, we built a massive dataset of over 500,000 words eligible for rhyming (for context, the average adult’s vocabulary is around 30,000–40,000 words and the average collegiate dictionary is about 150,000 words). But even with a huge dataset, things get weird — edge cases abound! The prepackaged wordlists we rely on sometimes miss obvious rhymes, so we had to get creative.

We now have two-step process to word rhyme validation. First, we check your word against our pre-approved list of rhymes. If it’s a hit, great! If not, we go deeper, checking our larger database to find a match. Still no luck? We’ll explain why your rhyme didn’t work, so you learn something new every day.

Since rolling out this approach, we’ve drastically reduced the number of rejected rhymes. But we’re still fighting off dragons like quirky English exceptions (yes, “sometimes Y,” I’m looking at you). With help from the community on Reddit, we’re constantly fine-tuning the dataset and gameplay.

## More Than Just a Game

What started as a birthday gift has now grown into a small but dedicated community of word nerds. People keep coming back — not just for the challenge, but for the joy of linguistic discovery. The leaderboard sparks a little friendly competition, and the word clouds showcase the sheer variety of words people come up with.

## Why You Should Give Freestyle a Try

- **Daily Brain Boost:** Flex those vocabulary muscles and discover new words.
- **No Pressure, All Fun:** No timers. No stress. Just pure wordplay.
- **Learn While You Play:** Expand your vocabulary in a fun, low-stakes way.
- **Join a Word-Loving Community:** Connect with a growing group of wordsmiths and rhyme lovers.

## The Future of Freestyle

We’re not done yet! As Freestyle grows, so does our commitment to making it even better. We’re squashing bugs, adding new features, and listening closely to feedback. The goal? To make Freestyle a word game you want to play on a daily basis.

## Ready to Rhyme?

If you love words — or just want to test your creativity — head over to [playfreestyle.co](https://playfreestyle.co) and give it a shot. Who knows — you might surprise yourself with your rhyming skills.

Let’s make every day a little more lyrical, one rhyme at a time.
