---
title: "Introducing Bonfire."
date: 2016-05-11T17:30:46+00:00
draft: false
url: "/posts/introducing-bonfire/"
tags: ["freecodecamp", "web-development", "programming"]
source_url: "https://taqkarim.medium.com/introducing-bonfire-2c0e437895e2"
source_platform: "Medium"
---

*Originally published on [Medium](https://taqkarim.medium.com/introducing-bonfire-2c0e437895e2) on 2016-05-11.*

*This is the second(!) in a series of posts introducing tools that I have built for helping teach coding better. I’ve been reading some* ***great*** [*product*](https://medium.com/@vadimdemedes/how-i-build-mvps-within-3-days-5d0b9ea86d9c#.6if3i0m1p)[*stories*](https://medium.com/@stuartkhall/how-i-got-2-3m-app-downloads-without-spending-a-cent-on-marketing-f4823b6bc779#.65ftprkoj) *here on Medium and I’ve come to believe that every awesome “thing” you make (not necessarily a product) starts with a good backstory. Here goes nothing…*

![](/dev/img/archive/introducing-bonfire/figure-01.png)

*Introducing Bonfire.*

*TL;DR:* Here’s the [link](http://fewd.us/bonfire/#app/home). This tool helps lets your write code with visual blocks so you don’t have to worry about syntax and instead can focus more on problem solving approach.

## The Problem.

So here’s the thing: syntax can be a significant roadblock to learning programming.

For some, the specifics of when to add a curly bracket and when not to, how semicolons *should* be used (not to mention all the strong opinions on whether they are even needed…), and how it all comes together *syntactically* can be a significant discouraging factor when learning to program for the first time.

I have a hunch that teaching programmatic thinking and teaching the syntax-specific properties of a programming language *can* be done mutually exclusively.

The problem though, is that attempting to do this leads to a bit of a catch-22. You can’t really teach programmatic thinking without showing students some syntax. But syntax itself is useless if it isn’t being used to apply concepts common in programming logic.

So what can we do?

## The options.

Well, let’s take a look at what’s out there first.

### **Scratch**

Visual programming abstracts away the syntax of a programming language into blocks that can be assembled in different ways.

It’s like building with lego blocks — except that the end result is a functional program.

[Scratch](https://scratch.mit.edu/) is probably the most well known visual programming framework. But it was mainly intended to be used by kids. (And it works great!)

### Blockly

[Blockly](https://developers.google.com/blockly/), an open source project by Google, is by far my favorite visual programming “language”. It’s a Javascript library that allows the programmer to plug and play a visual programming interface with just a few lines of code. Best of all, it’s highly customizable and exposes a pretty comprehensive API that allows you to do pretty much anything you want with the blocks interface.

And most importantly, from the horse’s mouth itself: [“Blockly is not a toy”](https://developers.google.com/blockly/about/alternatives). It is a fully featured piece of software that you can theoretically use to build complex applications (…not that you should, but you can!)

### Free Code Camp

There’s tons of great resources online that walk you through the basics of code. Codecademy is of course, awesome. Lately I’ve become a huge fan of [Free Code Camp](https://medium.com/u/8b318225c16a).

Free Code Camp exposes a pretty exhaustive — and impressive — problem focused curriculum that will guide a complete beginner to mastery of the subject material. Their approach involves a problem prompt and a list of tests that need to be passed. The user can implement code to solve the problem and if all the tests pass on the code written, the problem is considered solved.

## The Awesome.

[Bonfire](http://fewd.us/bonfire) is essentially a combination of Blockly and Free Code Camp.

What Bonfire does is export the **Basic Algorithm Scripting** section of Free Code Camp into a coding interface I built on top of Blockly.

The result?

> A pretty slick way to solve some challenging problems in an interface that won’t hold you back for making syntactical errors.

The main reason I built Bonfire is **to prevent discouragement that is quite natural (and frankly unavoidable) when you attempt to solve a string of problems for the first time** due to syntax and grammar related issues.

Plus (and this is just another hunch), I feel that *seeing* a completed program as block structures will help cement your understanding of programming in general (kind of similar to how it’s easier to read and understand a graph than just looking at thousands of rows of data in a spreadsheet).

I deliberately chose the first non-trivial PSET on Free Code Camp because I want to emphasize that this tool is meant to simply facilitate a way for you to exercise your programmatic thinking skills in a distraction free environment.

> It is still absolutely critical to learn syntax and actually *write* programs yourself.

My hope is that bonfire helps you convince yourself that coding itself isn’t really so bad after all — and that you, and everyone really, is quite capable of learning and building code. Hopefully you will be able to see that most issues beginners have with programming stem from having to juggle syntax rules *and* complex programmatic logic *simultaneously*.

## The Nitty-Gritty.

Let’s talk features. First, let’s discuss the data source.

### The Problem Set.

I started off my discovery process by opening up Free Code Camp and inspecting the element.

As it turns out, all the data needed for each problem in their problem set lives in one place in the DOM. This means it would be possible to scrape the content and build an internal JSON object or something similar for bonfire.

[Samantha Vinci](https://medium.com/u/50182e79881e), current Grace Hopper student and budding badass software engineer whipped up a script for me that scraped [all the problems](https://www.freecodecamp.com/map) from Free Code Camp’s map page and returned the data in structured JSON objects.

With that information in hand, I was able to wire up a simple React interface that looks like this:

![](/dev/img/archive/introducing-bonfire/figure-02.png)

*Home page for the app.*

And BAM. That’s the homepage.

### The Interface.

You can actually play with the interface free of any problems associated with it. [Find it here](http://fewd.us/bonfire/#/app/codespace), it looks a bit like this:

![](/dev/img/archive/introducing-bonfire/figure-03.png)

*The Bonfire visual programming interface.*

A few things to note.

**Left Sidebar.**

This hosts all the different blocks you have at your disposal. For the most part, this is pretty intuitive. You have your conditional blocks, your loop blocks, your list blocks, your function blocks, and your output blocks (including a custom `console.log` block I built).

**The Console Module.**

This module displays whatever console.log statements you make in your visual code and pipes it into the window itself. This way you don’t have to waste screen real estate by opening up the development tools for debugging.

(*PS: if there’s any interest in learning more about how I built bonfire (and subcomponents like that console.log module), please let me know in the comments below! I’ll put together a post outlining my technical design decisions, etc*).

**The Code Preview.**

And finally, every action done to the blocks interface will generate javascript code that reflects the state of your program at that moment. You can copy and paste this code into Free Code Camp’s actual problem/test interface and submit if you want to (…and it *should* pass if the tests on bonfire itself pass).

But more importantly, you can *see* how your visual program would translate into actual syntax.

### Usage.

So, how does all this work? Well, when you click into a problem, you arrive at something that looks like this:

![](/dev/img/archive/introducing-bonfire/figure-04.png)

*Started configuration for problem #2*

Notice how the interface now has two additional tabs. The “Prompt” tab contains a description of the problem at hand. This is exactly the same as Free Code Camp’s problem description.

The next tab, the “Test Runner” stores and runs all the tests from the problem page in Free Code Camp. As you make changes to your program on the left, the tests will re-run and if a test passes, it will turn green.

![](/dev/img/archive/introducing-bonfire/figure-05.png)

*Tests are extracted and run exactly against FreeCodeCamp specs.*

You can expect the tests to run exactly the same as they would in the Free Code Camp interface. After a good amount of tinkering and [Free Code Camp source code](https://github.com/FreeCodeCamp/FreeCodeCamp) perusing, I was able to set up bonfire to use the same testing suite and environment Free Code Camp does, so everything should be 1:1.

Ok, time to start coding.

Your first step is to recreate their starter code on the bottom right. This is a good way to get warmed up to the Blockly interface (it’s super intuitive, but still, doesn’t hurt to have a warm up!).

![](/dev/img/archive/introducing-bonfire/figure-06.png)

*Replicating the starter code in Blocks*

Now let’s check back on the Test Runner tab.

![](/dev/img/archive/introducing-bonfire/figure-07.png)

*Yes! One test is passing!*

Boom! The specs output the newest test results, which show one test passing! To pass them all, you’ll of course have to implement the entire function. We’ll leave that as an exercise for the reader :)

One nifty feature of this interface is that it saves the state of your code in local storage. So you can leave that problem, work on another one, and then return to that problem and pick up where you left off.

…just don’t close your browser, which will clear the storage.

And of course, you can view the code and runtime results of your program at any time by clicking on the Console tab.

![](/dev/img/archive/introducing-bonfire/figure-08.png)

*Added a few more blocks that call our function with an input of 10*

## The closer.

Here is the link to [bonfire](http://fewd.us/bonfire) again.

Have a go at it! If you are a Free Code Camper going through the motions right now, I’d love to hear your feedback! You can reach me on [twitter](https://twitter.com/the_taqquikarim) or just leave a comment below.

That’s it folks! Thanks for reading and happy coding.

*Interested in reading more stuff by me?* Check out my publication, [BrowserQuirks](https://medium.com/browserquirks), or some of my [more](https://medium.com/@the_taqquikarim/introducing-gitbot-3cea95a242f7#.xmgm3mq13) [popular](https://medium.com/@the_taqquikarim/10-lessons-learned-from-100-weeks-of-teaching-fewd-12c43db14f6b#.g55s0yk7p) [articles](https://blog.honey.is/using-honey-as-a-learning-management-system-lms-at-general-assembly-f0338d767038#.sa68fh247).
