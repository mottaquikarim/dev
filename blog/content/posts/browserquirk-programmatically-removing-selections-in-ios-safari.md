---
title: "BrowserQuirk: Programmatically removing selections in iOS Safari."
date: 2016-04-26
draft: false
url: "/posts/browserquirk-programmatically-removing-selections-in-ios-safari/"
tags: ["javascript", "debugging", "browserquirk"]
source_url: "https://medium.com/browserquirks/browserquirk-programmatically-removing-selections-in-ios-safari-a7c9dc9b26ba"
source_platform: "Medium"
---

*Originally published on [Medium](https://medium.com/browserquirks/browserquirk-programmatically-removing-selections-in-ios-safari-a7c9dc9b26ba) on 2016-04-26.*

Alright friends, here we go again. Rolling with the same basic structure as [*this post*](https://medium.com/@the_taqquikarim/browserquirk-css-font-size-changes-inexplicably-why-e991af55a36e#.yd91zv2v8).

### The Setup

Peep the screenshotz, peepz.

We begin on a post-detail page.

![](/dev/img/archive/browserquirk-programmatically-removing-selections-in-ios-safari/figure-01.png)

*An innocent enough action: highlight some text. So far, so good.*

Now, without killing this selection, let’s hit the back button…

![](/dev/img/archive/browserquirk-programmatically-removing-selections-in-ios-safari/figure-02.png)

*That blue box in the ‘CSSX…’ row: that’s our culprit.*

Aaaaand there it is. Selection remains! Even though page has changed.

It should be noted that our post detail pages load on a modal, meaning the ‘back’ button action does not trigger a page reload. And since we just hit the ‘back’ button without actually interacting with any page elements, it kind of makes sense that the selection would remain. After all, we technically did not remove focus from it!

So far, so good. We have a clear, identifiable (and reproducible!) bug. This bug *should* have a clean fix.

But stay tuned! The crazy approacheth…

### The Journey

Theoretically, all we need to do to fix this issue is remove the selection during page navigation (for example, let’s say on the ‘[onhashchange](https://developer.mozilla.org/en-US/docs/Web/API/WindowEventHandlers/onhashchange)’ event).

Now, as it turns out, there *is* a way to [work with selections](https://developer.mozilla.org/en-US/docs/Web/API/Selection) in the javascript spec. With the Selection API spec,

> Not only can we programmatically create selections, we can programmatically remove them as well.

There are a few ways to remove the selection and also a few feature specific checks needed to handle all browser cases (this is *front-end* web development, after all).

A quick google search on removing selections yielded this [handy SO solution](http://stackoverflow.com/a/3169849).

![](/dev/img/archive/browserquirk-programmatically-removing-selections-in-ios-safari/figure-03.png)

*A quick recipe for removing all selections programmatically.*

Neat! This is perfect. All we have to do now is wrap this into a utility function and call on the hash change event.

Five quick minutes later though, we were back at square one. On desktop, this solution worked wonders. However, when testing on mobile — both the simulator and on an actual device, the issue persisted.

Several permutations on this approach also failed.

**Consider calling the utility method *after* the hash change event has run it’s course.**

Tried that…it failed.

**Ok, maybe it’s a timing issue. For now, wrap it in a *setTimeout* and then run the utility method.**

Still fails.

**Fine, maybe *.empty()*/*.removeAll()* isn’t the right method call, how about trying *.collapse()* or other comparable methods of the Selection API?**

Nope, still no cigar.

**Getting desperate now — maybe it’s a repaint/reflow issue? How’s about a few hacks that force trigger a repaint?**

Been there, done that. Nothing.

**Maybe strategically adding and removing a CSS class that sets -*webkit-touch-callout: none;* and *-webkit-user-selection: none;* can help?**

…that what a long shot anyways.

Ok. Google time.

Surprisingly, google did not return too many useful (or relevant results) on this topic. In a way this makes sense: programmatically resetting text selection values on an AJAX based hash change event trigger isn’t exactly a super wide use case.

But! This *is* the internet we’re speaking of here. Eventually, we ended up on this [thread](http://stackoverflow.com/questions/23685614/how-to-clear-text-selection-in-mobile-safari-with-javascript). The problem described is *exactly* what we were looking to solve.

![](/dev/img/archive/browserquirk-programmatically-removing-selections-in-ios-safari/figure-04.png)

*Word! This is it!*

The responses on that thread did not really yield anything of value, but one of the comments referenced [**this bug report**](http://www.openradar.me/8707236). In summary:

> JavaScript functions that can set and clear the selection programmatically on web pages do not work in a UIWebView.

Although the report itself is over 6 years old, it probably still holds merit. Based on our testing and fix attempts, it appears that this is *still* an issue on iOS Safari.

### The Recovery

Since this issue is essentially unfixable *conventionally*, it’s time to get crafty. The fix (ahem*: hack*) we came up with works as follows:

1. Create an empty input field, store the ref, and append to body
2. Programmatically trigger a **focus** event on the field
3. Immediately after, trigger a **blur** event on the field
4. Remove the field

Wrapping this in a utility function and running during the hash change event successfully cleared the selection for us on both the simulator and real device on mobile.

It’s a gross fix, but it’s the best we can do given the current situation. Here’s a pure javascript implementation of the above (**warning:** untested!).

(Our solution used jQuery since our app loads jQuery by default anyways).

```
function clearSelections() {
    // create temp input field to store focus
    var $selectionSmasher = document.createElement('input');
    $selectionSmasher.setAttribute('type', 'text');
```

```
    // append to body for focus to actually shift
    document.querySelector('body').appendChild( $selectionSmasher );

    // run the focus and then remove element
    $selectionSmasher.focus();
    $selectionSmasher.blur();

    $selectionSmasher.parentNode.removeChild( $selectionSmasher );
} // clearSelections
```

That’s it! Hacks on hacks on hacks, yo.

Cheers.

---

[BrowserQuirk: Programmatically removing selections in iOS Safari.](https://medium.com/browserquirks/browserquirk-programmatically-removing-selections-in-ios-safari-a7c9dc9b26ba) was originally published in [BrowserQuirks](https://medium.com/browserquirks) on Medium, where people are continuing the conversation by highlighting and responding to this story.
