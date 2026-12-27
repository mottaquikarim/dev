---
title: "Shortcut for cubing numbers ending in — 5"
date: 2017-10-15T21:48:39+00:00
draft: false
url: "/posts/shortcut-for-cubing-numbers-ending-in-5/"
tags: ["education", "mathematics"]
source_url: "https://medium.com/math-musings/shortcut-for-cubing-numbers-ending-in-5-1fab23a02ff3"
source_platform: "Medium"
---

*Originally published on [Medium](https://medium.com/math-musings/shortcut-for-cubing-numbers-ending-in-5-1fab23a02ff3) on 2017-10-15.*

In a previous article, we reasoned about a method for *somewhat* quickly computing the squares of numbers.

[Shortcut for squaring numbers](https://medium.com/math-musings/shortcut-for-squaring-numbers-2c3da282a233)

In this article, we will try to come up with a method for *cubing* numbers ending in — 5.

**TL;DR —**for any whole number n:

```
(10n + 5)^3 = concatenate(0.5*n(n+1)(2n+1), 250n + 125)
```

To begin, let us examine a few results:

<pre>15^3 = 3<strong>375</strong>
25^3 = 15<strong>625</strong>
35^3 = 42<strong>875</strong>
45^3 = 91<strong>125</strong>
55^3 = 166<strong>375</strong>
65^3 = 274<strong>625</strong>
75^3 = 421<strong>875</strong>
85^3 = 614<strong>125
...</strong></pre>

Notice how there’s already a pattern: the endings **375**, **625**, **875**, and **125** repeat for all our results. 👍 neat!

By itself, this is not particularly useful. However, recall that:

```
(a + b)(a + b)(a + b) =
a^3 + 3a*a*b + 3*a*b*b + b^3
```

This is relevant since we can rewrite all of our numbers above as:

```
15 = (10*1 + 5); a = 1, b = 5
25 = (10*2 + 5); a = 2, b = 5
...
85 = (10*8 + 5); a = 8, b = 5
```

Notice how ***b = 5*** in all cases and that **b³ = 125**. This, combined with a small hunch leads us to the following:

<pre>15^3 = 3<strong>375 </strong>- 125 = <strong>3</strong>250
25^3 = 15<strong>625 </strong>- 125 = <strong>15</strong>500
35^3 = 42<strong>875 </strong>- 125 = <strong>42</strong>750
45^3 = 91<strong>125 </strong>- 125 = <strong>91</strong>000
55^3 = 166<strong>375 </strong>- 125 = <strong>166</strong>250
65^3 = 274<strong>625 </strong>- 125 = <strong>274</strong>500
75^3 = 421<strong>875 </strong>- 125 = <strong>421</strong>750
85^3 = 614<strong>125 </strong>- 125 = <strong>614</strong>000<strong>
...</strong></pre>

This only really buys us a repeating pattern that’s a little more pleasing to the eye — it’s nicer to reason about or do arithmetic operations on multiples of 250. This also reveals the following insight:

<pre><strong>1</strong>5^3 = concatenate(3, 250*<strong>1</strong> + 125)
<strong>2</strong>5^3 = concatenate(15, 250*<strong>2</strong> + 125)
<strong>3</strong>5^3 = concatenate(42, 250*<strong>3</strong> + 125)
<strong>4</strong>5^3 = concatenate(90, 250*<strong>4</strong> + 125)
<strong>5</strong>5^3 = concatenate(165, 250*<strong>5</strong> + 125)
<strong>6</strong>5^3 = concatenate(273, 250*<strong>6</strong> + 125)
<strong>7</strong>5^3 = concatenate(420, 250*<strong>7</strong> + 125)
<strong>8</strong>5^3 = concatenate(612, 250*<strong>8</strong> + 125)</pre>

Specifically, take note of the bolded characters, essentially we can establish a relationship between the **trailing numerals in the cubes** and the digits in the **tens place**.

Let’s take a moment to evaluate a few of those examples to convince ourselves that we are on the right track:

<pre><strong>1</strong>5^3 = concatenate(3, 250*<strong>1</strong> + 125)
     = concatenate(3, 375)
     = 3375 👍</pre>

```
---------
```

<pre><strong>4</strong>5^3 = concatenate(90, 250*<strong>4</strong> + 125)
     = concatenate(90, 1000 + 125)
     = concatenate(90, 1125)
     = concatenate(9<strong>1</strong>, 125) // have to move the thousands place
     = 91125 👍</pre>

```
---------
```

<pre><strong>8</strong>5^3 = concatenate(612, 250*<strong>8</strong> + 125)
     = concatenate(612, 2000 + 125)
     = concatenate(612, 2125)
     = concatenate(614, 125) // have to move the thousands place
     = 614125 👍</pre>

The main caveat to watch out for here is that we need to move over any **thousands** digit number to the first argument of our concatenation in order for this to work. However, this is super intriguing! It appears that cubes ending in — 5 **do** follow some sort of repeatable pattern in at least the trailing digits. If we could establish a way to compute the heading digits (ie: **3, 90, 612** in the example above), then we are done. Let us examine these initial digits:

<pre><strong>1</strong>5^3 = 3...
<strong>2</strong>5^3 = 15...
<strong>3</strong>5^3 = 42...
<strong>4</strong>5^3 = 90...
<strong>5</strong>5^3 = 165...
<strong>6</strong>5^3 = 273...
<strong>7</strong>5^3 = 420...
<strong>8</strong>5^3 = 612...</pre>

The first thing to notice is that all of these numbers are divisible by 3:

<pre><strong>1</strong>5^3 = 3(1)...
<strong>2</strong>5^3 = 3(5)...
<strong>3</strong>5^3 = 3(14)...
<strong>4</strong>5^3 = 3(30)...
<strong>5</strong>5^3 = 3(55)...
<strong>6</strong>5^3 = 3(91)...
<strong>7</strong>5^3 = 3(140)...
<strong>8</strong>5^3 = 3(204)...</pre>

The next thing to notice is that the multiples are actually *really* interesting in that:

<pre><strong>1</strong>5^3 = 3(1 = 1^2)...
<strong>2</strong>5^3 = 3(5 = 1^2 + 2^2)...
<strong>3</strong>5^3 = 3(14 = 1^2 + 2^2 + 3^2)...
<strong>4</strong>5^3 = 3(30 = 1^2 + 2^2 + 3^2 + 4^2)...
<strong>5</strong>5^3 = 3(55 = 1^2 + 2^2 + 3^2 + 4^2 + 5^2)...
<strong>6</strong>5^3 = 3(91 = 1^2 + 2^2 + 3^2 + 4^2 + 5^2 + 6^2)...
<strong>7</strong>5^3 = 3(140 = 1^2 + 2^2 + 3^2 + 4^2 + 5^2 + 6^2 + 7^2)...
<strong>8</strong>5^3 = 3(204 = 1^2 + 2^2 + 3^2 + 4^2 + 5^2 + 6^2 + 7^2 + 8^2)...</pre>

Each of the multiples are the sum of the squares of all the numbers that come before it! As it turns out, these numbers are a special sequence called [***square pyramidal numbers***](https://en.wikipedia.org/wiki/Square_pyramidal_number). And perhaps most serendipitously, these numbers can be expressed with the following formula:

```
S(n) = n(n+1)(2n+1)/6
```

So for **15³** we expect the heading digits to be **3(1).** If we plug in **n=1** to the *S(n)* formula above, we expect to get **1:**

<pre><strong>1</strong>5^3 = 3(n*(n+1)*(2n+1)/6)...
<em>let </em><strong>n = 1
1</strong>5^3 = 3(1*(1+1)*(2+1)/6)...
<strong>1</strong>5^3 = 3(1*(2)*(3)/6)...
<strong>1</strong>5^3 = 3(1)... 👍</pre>

Or, for **45³** we expect the heading digits to be **3(30).** If we plug in **n=4** to the *S(n)* formula above, we expect to get **30:**

<pre><strong>4</strong>5^3 = 3(n*(n+1)*(2n+1)/6)...
<em>let </em><strong>n = 4
4</strong>5^3 = 3(4*(4+1)*(2(4)+1)/6)...
<strong>4</strong>5^3 = 3(4*(5)*(9)/6)...
<strong>4</strong>5^3 = 3(30)... 👍</pre>

Or, for **85³** we expect the heading digits to be **3(204).** If we plug in **n=8** to the *S(n)* formula above, we expect to get **204:**

<pre><strong>8</strong>5^3 = 3(n*(n+1)*(2n+1)/6)...
<em>let </em><strong>n = 8
8</strong>5^3 = 3(8*(8+1)*(2(8)+1)/6)...
<strong>8</strong>5^3 = 3(8*(9)*(17)/6)...
<strong>8</strong>5^3 = 3(204)... 👍</pre>

Donezo! We now have a working approach to *more easily* computing the cubes of any number that ends in — 5:

```
(10n + 5)(10n + 5)(10n + 5) =
concatenate(3*(1/6)*n(n+1)(2n+1), 250n + 125) =
// simplifying...
```

```
(10n + 5)^3 = concatenate(0.5*n(n+1)(2n+1), 250n + 125)
```

Let’s apply our technique to a few numbers to verify.

### 45³ = 91125

- First, plug in **4** as **n** into the *first* part of the concatenate formula:

<pre>0.5*n(n+1)(2n+1) =
<em>let </em><strong>n = 4
</strong>0.5*4(4+1)(2(4)+1) =
2(5)(9) = 90</pre>

- Then, plug in **4** as **n** into the *second* part of the concatenate formula:

<pre>250n + 125 =
<em>let </em><strong>n = 4
</strong>1000 + 125 =
1125</pre>

- Finally, concatenate

<pre>concatenate(0.5*n(n+1)(2n+1), 250n + 125) =
concatenate(90, 1125) =
concatenate(91, 125) =
<strong>91125 </strong>👍</pre>

### 85³ = **614125**

- First, plug in **8** as **n** into the *first* part of the concatenate formula:

<pre>0.5*n(n+1)(2n+1) =
<em>let </em><strong>n = 8
</strong>0.5*8(8+1)(2(8)+1) =
4(9)(17) = 612 // FYI: this can be done as 4(17)(9) =
               // 68(10) - 68 = 680 - 68 = 612</pre>

- Then, plug in **8** as **n** into the *second* part of the concatenate formula:

<pre>250n + 125 =
<em>let </em><strong>n = 8
</strong>2000 + 125 =
2125</pre>

- Finally, concatenate

<pre>concatenate(0.5*n(n+1)(2n+1), 250n + 125) =
concatenate(612, 2125) =
concatenate(614, 125) =
<strong>614125 </strong>👍</pre>

### 105³ = 1157625

- First, plug in **10** as **n** into the *first* part of the concatenate formula:

<pre>0.5*n(n+1)(2n+1) =
<em>let </em><strong>n = 10
</strong>0.5*10(10+1)(2(10)+1) =
5(11)(21) = 1155 // FYI: this can be done as 5(21)(11) =
               // 105(10) + 105 = 1050 + 105 = 1155</pre>

- Then, plug in **10** as **n** into the *second* part of the concatenate formula:

<pre>250n + 125 =
<em>let </em><strong>n = 10
</strong>2500 + 125 =
2625</pre>

- Finally, concatenate

<pre>concatenate(0.5*n(n+1)(2n+1), 250n + 125) =
concatenate(1155, 2625) =
concatenate(1157, 625) =
<strong>1157625 </strong>👍</pre>

And there we have it — a technique for *more* quickly computing cubes that end in — 5. To be fair, this method still isn’t simple enough to be done mentally but pretty cool that this type of pattern exists! 💯 💯 💯

---

[Shortcut for cubing numbers ending in — 5](https://medium.com/math-musings/shortcut-for-cubing-numbers-ending-in-5-1fab23a02ff3) was originally published in [Math Musings](https://medium.com/math-musings) on Medium, where people are continuing the conversation by highlighting and responding to this story.
