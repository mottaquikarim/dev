---
title: "Press"
description: "Chronological index of press coverage, technical writing, talks, and public references."
date: 2026-12-27T00:00:00Z
katex: true
---

Public references, newest month first, with related items grouped together. Where relevant, I have noted my role separately from what the article itself attributes to me; product coverage is not personal recognition. Dates are shown at the available precision; undated references appear last.

## Selected references

Jump to the full entry; ★ marks these references in the timeline.

1. **[TechTarget: testing in production (interview)](#reference-techtarget-testing)** · Jul 14, 2026  
   Kathleen Casey interviewed Alex Niderberg and me about replacing a dedicated performance environment with load testing in production. The independent trade-press feature reported estimated infrastructure savings of 30–40% and no major incidents during subsequent peak events.

2. **[AWS: engineering live fitness events (coauthored)](#reference-aws-live-events)** · Jul 20, 2026  
   A case study I coauthored on the architecture behind two consecutive Turkey Burns without major incidents. It reports 34,600 concurrent riders in one 2025 class, a peak of 452,000 service-mesh requests per second and roughly 40% lower event execution cost; my contributions included Tier-0 isolation and AutoLift.

3. **[Techstrong TV: AI enablement (interview)](#reference-techstrong-ai)** · Sep 8, 2026  
   Alan Shimel interviewed me about the AI infrastructure we built at Peloton, including Quarry, Bureau and safe access to frontier models via company accounts. The discussion also covers the work of the team in making AI available to engineers and other business functions.

4. **[AWS: Quarry and Bureau (coauthored)](#reference-aws-agentic)** · Jul 29, 2026  
   Tom Mysliwiec and I co-created Quarry and Bureau, the internal platforms described in this case study I coauthored. The article reports over 600 Quarry users and more than 400 Bureau-assisted merged pull requests in its early rollout, distinct from my personal coding contributions.

5. **[US patent application (named co-inventor)](#reference-connected-fitness-patent)** · Jun 5, 2025  
   I am one of the named co-inventors on a published US application for connectivity between exercise equipment and peripherals. I conceived and implemented the gRPC device-alignment mechanism; this is an application publication, not a patent grant.

6. **[Fortune: ReRuns (product coverage)](#reference-fortune-reruns)** · Dec 2, 2026  
   Fortune’s CIO Intelligence interview with Peloton CTO Francis Shanahan discusses ReRuns, which recreates outdoor route elevation on the Tread, as part of the company’s AI strategy. Francis, Varun and I co-conceived it; the interview is with Francis.

7. **[Pelo Buddy: LaneDeer (product coverage)](#reference-lanedeer-launch)** · Dec 18, 2026  
   The community press covered the launch of this seven-route holiday game, based on Lanebreak. I came up with the gameplay and wrote its specification; Varun handled most of the implementation, and we worked together on repeat-play and share-card mechanics.

8. **[BuzzFeed: Wordle With Friends](#reference-buzzfeed-wordle)** · Feb 9, 2022  
   BuzzFeed play-tested seven Wordle alternatives and listed my Wordle With Friends first. It enabled people to create a custom word puzzle and send it to friends, and the article linked my GitHub site.

9. **[Journal of Wordplay (named credit)](#reference-journal-wordplay)** · May 2024  
   In issue 5, editor T Campbell cites my 2022 Wordle reverse-engineering instructions by name in describing his own experiment with a Wordle variant. The citation is on page 14.

10. **[DECODE research software (code citation)](#reference-decode-credit)** · Sep 28, 2020 (source-code commit)  
   The original RecursiveNamespace source commit credits my DEV tutorial as inspiration for its Python utility. DECODE is an open-source system described in a 2021 Nature Methods paper; the attribution is in the software source, not the paper.

11. **[OEIS: accepted sequence A401114 (authored)](#reference-oeis-twin)** · Oct 15, 2026  
   The approved OEIS entry names me as its author and records primes whose twin also starts a square semiprime sandwich. It includes a proof of the modular constraint r ≡ 29 (mod 30); infinitude remains an open question.

12. **[Datormagazin: tabNotes (independent coverage)](#reference-datormagazin-tabnotes)** · Jan 3, 2019  
   The Swedish computing magazine featured tabNotes in its web-resources column, linking directly to the persistent browser scratchpad I built. The online article was a preview of its first print issue of 2019.


## 2026

### December

<span id="reference-lanedeer-launch"></span>★ **[Pelo Buddy: LaneDeer holiday Lanebreak](https://www.pelobuddy.com/peloton-lanedeer-holiday-lanebreak/)** · Dec 18  
Launch coverage of the holiday game. I conceived LaneDeer and wrote its gameplay specification; Varun handled most of the implementation.

**[The Clip Out: Peloton LaneDeer](https://theclipout.com/peloton-lanedeer/)** · Dec 18  
Reports daily routes and reindeer customization, part of the game we built; Varun and I refined return and share-card mechanics.

**[Pelo Buddy: 2026 Victory Lap](https://www.pelobuddy.com/2026-victory-lap-year-review/)** · Dec 22  
Reports the 2026 continuation of the annual workout recap Pat Courtney and I helped deliver in 2025.

**[The Clip Out: Peloton Victory Lap 2026](https://theclipout.com/peloton-victory-lap-2026/)** · Dec 23  
Reports the annual recap, an experience I helped deliver in 2025, and aggregate member activity including 308 million High Fives.

**[The Clip Out: Peloton hits and misses: 10 wins in 2026](https://theclipout.com/peloton-hits-and-misses-2026/)** · Dec 22  
Year-end roundup includes six sections on initiatives I contributed to or my teams helped deliver, including IQ, Teams, ReRuns and High Fives.

<span id="reference-fortune-reruns"></span>★ **[Fortune: Peloton's CTO on AI in workouts and the workplace](https://fortune.com/2026/12/02/peloton-cto-on-ai-into-workouts-connected-fitness/)** · Dec 2  
Interviews Francis Shanahan about AI strategy and ReRuns, which Francis, Varun and I co-conceived; the article interviews Francis, not me.

**[WIRED: Review of Peloton Tread+ Vision](https://www.wired.com/review/review-peloton-tread-plus-vision)** · Dec 3  
Independent hands-on review of the Tread+ Vision, including ReRuns and Pace Targets, software features I contributed to.

**[Left to Solve: OEIS A398403](https://lefttosolve.com/p/oeis-a398403)** · Dec 24  
Open-math AI-agent project catalogues the conjecture from my OEIS submission as an unsolved Lean proof problem.

**[Open Math Agents: A398403 reduction PR #159071](https://github.com/lefttosolve2/open-math-agents/pull/159071)** · Dec 9  
Merged December 9; conditional reduction of my OEIS conjecture uses Schinzel's hypothesis H, not an unconditional proof.

**[Pelo Buddy: Peloton Christmas classes 2026](https://www.pelobuddy.com/christmas-classes-2026/)** · Dec 24  
Lists six Christmas classes and references LaneDeer.

**[The Clip Out: Lanebreak Festival of Lights](https://theclipout.com/lanebreak-festival-of-lights/)** · Dec 7  
Reviews an existing Hanukkah Lanebreak ride and its holiday listing; background for LaneDeer, not attribution to my work.

**[Instagram: Erika's LaneDeer reel](https://www.instagram.com/reel/DhOy8X1Iuff/)** · Dec (day not established)  
Public member-created video about LaneDeer, the game I conceived and co-developed; noted during its December launch.

**[Reddit: New Christmas-themed Lanebreak called LaneDeer](https://www.reddit.com/r/pelotoncycle/comments/1yo2lux/new_christmas_themed_lanebreak_called_lanedeer/)** · Dec (day not established)  
Member discussion of the LaneDeer game I co-developed; thread title and event context only.

**[Reddit: LaneDeer was so fun](https://www.reddit.com/r/OnePelotonRealSub/comments/1yq7k2b/lane_deer_was_so_fun/)** · Dec (day not established)  
Member discussion of the holiday game I co-developed; thread context only.

**[Reddit: Member gamification discussion](https://www.reddit.com/r/OnePelotonRealSub/comments/1ys2xax/please_stop_trying_to_make_a_debbie_gibson/)** · Dec (day not established)  
Discussion linked to the LaneDeer launch; thread context only, not evidence of retention.

**[Got2Run4Me: Merry Fitmas Runfessions](https://got2run4me.com/2026/12/25/merry-fitmas-runfessions/)** · Dec 25  
Running blogger discusses the year-end recap and criticizes the graphics and gameplay of LaneDeer, which I conceived and co-developed.

### November

**[SEC: Peloton Q1 FY2027 earnings release](https://www.sec.gov/Archives/edgar/data/1639825/000163982526000045/q1fy2027earningspressrelea.htm)** · Nov 5  
Company earnings release highlights ReRuns and IQ Pace Targets, features I co-conceived or prototyped and sponsored; public filing excerpt verified.

**[Pelo Buddy: Training Load in the Peloton app](https://www.pelobuddy.com/peloton-app-profile-training-load/)** · Nov 3  
Reports the redesigned dashboard and Training Load metric, related to my team's sports-science work.

**[The Clip Out: Peloton dashboard tracks progress](https://theclipout.com/peloton-dashboard-update/)** · Nov 16  
Reports dashboard changes and Training Load, related to the sports-science work I contributed to.

**[OEIS A399557: Gap semiprime sandwiches](https://oeis.org/A399557)** · Nov 1  
Approved sequence I authored, recording the smallest eligible starting prime for each even gap.

**[Open Math Agents: Lean statement for A398403](https://github.com/lefttosolve2/open-math-agents/blob/main/statements/oeis-a398403.lean)** · Nov 28  
Formal statement of my OEIS conjecture from the November 28 merge; theorem remains unproved in the file.

**[Open Math Agents: A398403 formalization PR #2917](https://github.com/lefttosolve2/open-math-agents/pull/2917)** · Nov 28  
An AI-agent project formalized my OEIS A398403 infinitude conjecture in Lean; merged November 28, not a proof.

### October

<span id="reference-oeis-twin"></span>★ **[OEIS A401114: Twin square semiprime sandwiches](https://oeis.org/A401114)** · Oct 15  
Approved sequence I authored, recording primes whose twin also begins a square semiprime sandwich.

**[Taq Karim: Twin Semiprime Square Sandwiches](https://mottaquikarim.github.io/dev/posts/twin-semiprime-square-sandwiches/)** · Oct 25  
My technical post exploring the twin-prime case, modular restriction and subsequent gap analysis.

**[Taq Karim: Twin sandwich gap analysis](https://mottaquikarim.github.io/dev/posts/twin-semiprime-square-sandwiches/#is-there-any-gap-number-g-greater-than-2-that-satisfies-our-condition)** · Oct 25  
Direct section link within the October 25, 2026 article concerning even gaps.

**[OEIS A398403: Square semiprime sandwich chains](https://oeis.org/A398403)** · Oct 26  
An approved sequence I authored, exploring primes whose associated prime also begins a square semiprime triplet.

**[Peloton: Gemini and Meta AI integrations](https://www.onepeloton.com/blog/new-gemini-meta-ai-integrations-2026)** · Oct 16  
Company article explains workout discovery and scheduling through Gemini and Muse. Context for the assistant integrations, not individual attribution.

**[Wordleverse: Wordle Time Machine](https://wordleverse.net/games/wordle-time-machine)** · Oct 22  
Directory entry submitted October 22, 2026, linking my original Wordle Time Machine.

**[Wordleverse: Wordle With Friends](https://wordleverse.net/games/wordle-with-friends)** · Oct 22  
Directory entry submitted October 22, 2026, linking my Wordle With Friends game.

### September

<span id="reference-techstrong-ai"></span>★ **[Techstrong TV: Inside Peloton's AI Enablement Platform](https://techstrong.tv/videos/interviews/ai-enablement-platform-peloton-taq-karim)** · Sep 8  
Alan Shimel interviews me about Quarry, Bureau and safe model access. Public transcript/excerpt verified.

**[Techstrong TV: AI Enablement Platform (video)](https://www.youtube.com/watch?v=8rI4KUzxgIk)** · Sep 8  
Video listing names me as the interview guest; public description verified.

**[Ro: Hot Server Summer](https://ro.co/tech/hot-server-summer/)** · Sep 2  
Corporate recap names me among the speakers on handling traffic spikes; event held August 4, 2026.

**[Peloton: Tread Flex and Vision lineup announcement](https://investor.onepeloton.com/news-releases/news-release-details/peloton-launches-foldable-peloton-tread-flex-its-most-affordable)** · Sep 22  
Company announcement of the new treadmills and running software; I co-conceived ReRuns and sponsored my team's work on Pace Targets, heart-rate zone workouts and WHOOP.

**[Pelo Buddy: ReRuns](https://www.pelobuddy.com/peloton-reruns-feature/)** · Sep 22  
Explains recreating outdoor route elevations on a Tread. I co-conceived ReRuns with Francis and Varun, building on Garmin ingestion and WebView work I helped establish.

**[Pelo Buddy: IQ Pace Targets](https://www.pelobuddy.com/peloton-iq-pace-targets/)** · Sep 22  
Reports individualized running speed ranges. I implemented an early personalized backend prototype and sponsored the subsequent feature work.

**[The Clip Out: IQ Pace Targets](https://theclipout.com/peloton-iq-pace-targets-explained/)** · Sep 23  
Explains personalized pace targets after about ten runs. I implemented early backend R&D and sponsored the subsequent feature work.

**[Pelo Buddy: Heart rate zone workouts](https://www.pelobuddy.com/peloton-heart-rate-zone-workouts/)** · Sep 22  
Reports guided Zone 2 and interval sessions; I sponsored my team's work on these heart-rate zone workouts.

**[Pelo Buddy: WHOOP integration](https://www.pelobuddy.com/peloton-whoop-integration/)** · Sep 22  
Reports two-way WHOOP syncing and outdoor routes as a ReRuns source; I sponsored my team's integration work.

**[WHOOP: Expanded integrations with Peloton and Zwift](https://www.whoop.com/us/en/press-center/whoop-expands-integrations-with-peloton-and-zwift-integrations/)** · Sep (day not established)  
Partner announcement of expanded WHOOP integrations; I sponsored my team's work on the Peloton integration. Title and rollout context only.

**[Digital Trends: WHOOP and Peloton workouts in sync](https://www.digitaltrends.com/wearables/whoop-just-made-it-much-easier-to-keep-your-peloton-workouts-in-sync/)** · Sep 22  
Explains the two-way WHOOP integration, one of the running-launch features I sponsored.

**[The Clip Out: Peloton Tread lineup expands](https://theclipout.com/peloton-tread-lineup-flex-vision-launch/)** · Sep 22  
Explains the three new treadmills and associated software features.

**[Engadget: Peloton's foldable treadmill](https://www.engadget.com/2264548/peloton-tread-flex-vision-launch/)** · Sep 22  
Launch coverage of the new Treads and ReRuns, IQ Pace Targets and WHOOP, software features I or my team contributed to.

**[T3: Peloton's AI-powered treadmill and ReRuns](https://www.t3.com/active/peloton-vision-launch-0926)** · Sep 22  
Reports running features including ReRuns, which I co-conceived with Francis and Varun.

**[Tom's Guide: Peloton's foldable treadmill](https://www.tomsguide.com/wellness/fitness/peloton-finally-releases-a-treadmill-that-i-can-sorta-afford-and-it-sorta-folds-too)** · Sep 22  
Launch coverage of the Tread Flex and new running experience.

**[CNN: Peloton's cheaper treadmill](https://www.cnn.com/2026/09/22/business/peloton-new-tread)** · Sep 22  
Business coverage of the foldable Tread and running strategy.

**[7NEWS Australia: Peloton's three new treadmills](https://7news.com.au/7you/health-fitness/exclusive-peloton-to-launch-three-new-treadmills-including-foldable-affordable-option-and-ai-powered-tread-to-help-you-with-your-goals-c-22906551.amp)** · Sep 22  
Australian launch report and hands-on discussion of the running hardware.

**[CHIP: Peloton expands treadmill lineup](https://www.chip.de/news/gesundheit-fitness/peloton-erweitert-laufband-sortiment-eines-spart-platz-eines-wird-zum-laufcoach_e67bab26-dcb1-4025-a8ba-bd24faae1eb0.html)** · Sep 29  
German-language coverage of foldable hardware and running-coach capabilities.

**[Stuff: Peloton's three new treadmills](https://www.stuff.tv/features/peloton-has-three-new-treadmills-but-its-the-fold-away-one-that-has-me-hooked/)** · Sep (day not established)  
Launch coverage and reviewer interest in ReRuns; public excerpt verified.

**[Wareable: Peloton Tread Flex and Vision](https://www.wareable.com/running/peloton-tread-flex-vision-plus-treadmills-announcement-launch-availability-details-price)** · Sep (day not established)  
Hardware launch report; title and rollout context only.

**[The Sun: Peloton's shrinking treadmill](https://www.thesun.co.uk/tech/40454331/peloton-invents-shrinking-treadmill-folds-small-homes/)** · Sep (day not established)  
UK launch coverage; title and original reference context only.

**[Men's Fitness: Peloton's new treadmill lineup](https://www.mensfitness.com/gear/pelotons-new-treadmill-lineup-has-one-for-every-kind-of-runner)** · Sep (day not established)  
Launch coverage; title and event context only.

**[Pelo Buddy TV: Episode 285](https://www.pelobuddy.com/pelo-buddy-tv-episode-285/)** · Sep 22  
Podcast episode covers new treadmills, WHOOP, heart-rate zone classes, Pace Targets and ReRuns.

**[The Clip Out: Peloton Tri tag and badge](https://theclipout.com/peloton-tri-2026-leaderboard-tag-badge/)** · Sep 18  
Pre-event report explains the Tri leaderboard, combined output and results; I contributed to implementing those capabilities.

**[The Clip Out: Peloton Tri returns](https://theclipout.com/peloton-tri-2026-recap/)** · Sep 25  
Recaps the September 19 Tri and its cumulative scoring across rowing, cycling and running; I contributed to implementation of the leaderboard, live display and personalized results.

**[The Clip Out: Peloton Muse partnership](https://theclipout.com/peloton-muse-partnership/)** · Sep 8  
Reports class discovery and workflow integration in Meta's AI assistant.

**[Pelo Buddy: First look at Muse](https://www.pelobuddy.com/muse-peloton-first-look/)** · Sep (day not established)  
Reports the Meta Muse integration; title and launch context only.

**[Google: New Connected Apps for Gemini](https://blog.google/innovation-and-ai/products/gemini-app/new-connected-apps-gemini/)** · Sep 23  
Partner announcement includes Peloton in the expanded Connected Apps lineup.

**[The Clip Out: Peloton Gemini integration](https://theclipout.com/peloton-gemini-integration-launches/)** · Sep 24  
Reports class scheduling and discovery through Gemini.

**[Pelo Buddy: Peloton as a Gemini connected app](https://www.pelobuddy.com/peloton-google-gemini-integration/)** · Sep (day not established)  
Community report on class search and scheduling; title and launch context only.

**[Digital Trends: Gemini adds Adobe and other apps](https://www.digitaltrends.com/computing/gemini-lands-adobe-as-a-connected-app-letting-you-work-without-juggling-between-apps/)** · Sep 23  
Reports expanded Gemini Connected Apps, including Peloton.

**[Thurrott: More productivity and lifestyle apps for Gemini](https://www.thurrott.com/a-i/341991/google-gemini-can-now-connect-to-more-productivity-and-lifestyle-apps)** · Sep 23  
Reports the Connected Apps expansion and includes Peloton.

**[Android Authority: New Gemini connected apps](https://www.androidauthority.com/new-gemini-connected-apps-3714714/)** · Sep (day not established)  
Launch coverage; title and event context only.

**[Gadgets 360: Gemini connected apps expand](https://www.gadgets360.com/ai/news/gemini-connected-apps-expansion-adobe-picsart-peloton-google-ai-12090462/amp)** · Sep (day not established)  
Launch coverage naming Peloton; title and event context only.

### August

**[Pelo Buddy: Out-of-class High Fives](https://www.pelobuddy.com/out-of-class-high-fives/)** · Aug 11  
Reports out-of-class High Fives on devices and the app, a feature supported by our backend engineering work.

**[The Clip Out: How to High Five in class and out](https://theclipout.com/peloton-out-of-class-high-fives/)** · Aug 11  
Walkthrough of out-of-class High Fives, supported by my organization's backend work.

**[Stock Analysis: Peloton Q4 FY26 earnings call](https://stockanalysis.com/stocks/pton/transcripts/654842-q4-2026/)** · Aug 6  
Transcript includes company results and member-facing software, including Club Peloton and wearable integrations, both initiatives I contributed to.

### July

<span id="reference-techtarget-testing"></span>★ **[TechTarget: Peloton makes the case for testing in production](https://www.techtarget.com/it-infrastructure/feature/Pelotons-engineering-team-makes-the-case-for-test-in-production)** · Jul 14  
Kathleen Casey interviews and quotes Alex Niderberg and me on our move to testing directly in production.

**[TechTarget: Testing in production (SearchCloudComputing)](https://www.techtarget.com/searchcloudcomputing/feature/Pelotons-engineering-team-makes-the-case-for-test-in-production)** · Jul 14  
Alternate URL for Kathleen Casey's feature interviewing Alex Niderberg and me.

**[Kathleen Casey: TechTarget feature on LinkedIn](https://www.linkedin.com/posts/kathleenannecasey_pelotons-engineering-team-makes-the-case-activity-7483167981393297408-LfrH)** · Jul (day not established)  
The journalist's post names me and summarizes her testing-in-production feature; public excerpt verified.

<span id="reference-aws-live-events"></span>★ **[AWS Industries: How Peloton engineers large live fitness events](https://aws.amazon.com/blogs/industries/how-peloton-engineers-the-worlds-largest-live-fitness-events-on-aws/)** · Jul 20  
AWS case study I coauthored on production load testing, reliability and Turkey Burn performance. I devised the Tier-0 architecture and conceived AutoLift.

**[Francis Shanahan: Testing in production](https://www.linkedin.com/posts/francisshanahan_engineeringleadership-sitereliabilityengineering-activity-7483156603794399232-aduB)** · Jul (day not established)  
Peloton CTO Francis Shanahan acknowledges Alex Niderberg, me and our team; public excerpt verified.

**[The Clip Out: Peloton behind-the-scenes engineering](https://theclipout.com/peloton-behind-the-scenes-engineering/)** · Jul 19  
Names me and summarizes the TechTarget reporting on our production tests and infrastructure savings.

**[Pelo Buddy: How Peloton's engineers keep Turkey Burn from crashing](https://www.pelobuddy.com/peloton-testing-production/)** · Jul 24  
Names and quotes Alex Niderberg and me on reliability and load testing; public excerpt verified.

<span id="reference-aws-agentic"></span>★ **[AWS Industries: Rebuilding the SDLC for the agentic era](https://aws.amazon.com/blogs/industries/blazing-a-trail-how-peloton-rebuilt-the-sdlc-for-the-agentic-era-with-amazon-bedrock/)** · Jul 29  
AWS case study I coauthored on Quarry and Bureau, the AI-enablement platforms Tom Mysliwiec and I co-created.

**[Last Week in AWS: United Solved IP Exhaustion](https://www.lastweekinaws.com/newsletter/united-solved-ip-exhaustion-you-won-t-believe-how/)** · Jul 13  
Corey Quinn's critical commentary on an earlier version of the AWS AI case study I coauthored.

**[Last Week in AWS: Archived AWS case study PDF](https://receipts.lastweekinaws.com/480/74c3e8937aace91033abcff061e260a1d6fe83977c66cf20e25ff99681141d00.pdf)** · Jul (day not established)  
Earlier version of the AWS article I coauthored, archived by Quinn's newsletter; reference only.

### May

**[The Clip Out: How Peloton software features build loyalty](https://theclipout.com/peloton-software-features-iq-teams-club-peloton/)** · May 11  
Reports company engagement metrics for IQ, Teams and Club Peloton, initiatives my teams helped deliver.

### March

**[Peloton: Sync workouts with Garmin Connect](https://www.onepeloton.com/blog/sync-with-garmin-connect)** · Mar 12  
Company announcement of Garmin workout export. Francis and I began the activity-ingestion R&D; my team expanded it into a broader integration capability.

**[TechRadar: Garmin and Peloton sync in both directions](https://www.techradar.com/health-fitness/garmin-and-peloton-devices-now-properly-sync-in-both-directions-giving-you-a-more-accurate-idea-of-your-daily-fitness)** · Mar 11  
Reports the expanded Garmin synchronization my team delivered, including two-way activity data exchange.

**[Forbes: Garmin gains a new feature](https://www.forbes.com/sites/andrewwilliams/2026/03/09/garmin-gains-a-new-feature-and-peloton-fans-should-take-note/)** · Mar 9  
Andrew Williams reports workout sync back into Garmin, the expanded integration my team delivered; public summary verified.

**[Notebookcheck: Garmin workout management](https://www.notebookcheck.net/?id=1249694)** · Mar 13  
Reports Garmin Connect's two-way integration; public reader summary verified.

**[The5krunner: Garmin and Peloton sync](https://the5krunner.com/2026/03/13/garmin-peloton-sync/)** · Mar 13  
Wearable-integration article; dated URL and published topic, body unavailable.

**[Gadgets & Wearables: Garmin and Peloton sync both ways](https://gadgetsandwearables.com/2026/03/08/garmin-peloton-bi-directional-sync/)** · Mar 8  
Explains two-way workout synchronization, the expanded capability my team delivered.

**[Web Game Dev Newsletter: Issue 030](https://buttondown.com/webgamedev/archive/issue-030/)** · Mar 17  
Games newsletter explicitly credits Freestyle to me by name.

### February

**[Alex Niderberg: Personal Trainer launch](https://www.linkedin.com/posts/alex-niderberg_excited-to-see-the-peloton-personal-trainer-activity-7430237267497062400-Bf3q)** · Feb (day not established)  
Public colleague post names me among Peloton and Trainwell collaborators; Alex led the effort and I sponsored it.

**[Trainwell: Announcing Peloton Personal Trainer](https://help.trainwell.net/en/articles/4658560)** · Feb (day not established)  
Partner announcement of personalized coaching. I sponsored Alex Niderberg's Peloton team and contributed ideas and architecture; launch month only.

**[Pelo Buddy: Personal Trainer and Trainwell](https://www.pelobuddy.com/personal-trainer-trainwell/)** · Feb 17  
Reports the Personal Trainer beta, an initiative I sponsored; Alex Niderberg led the Peloton effort.

**[Wellworthy: Peloton matches members with personal trainers](https://wellworthy.com/peloton-personal-trainer/)** · Feb 19  
Reports Trainwell-powered personal coaching, an initiative I sponsored with Alex's team.

**[Pittsburgh Business Times: Peloton and Trainwell partnership](https://www.bizjournals.com/pittsburgh/news/2026/02/17/peloton-trainwell-partnership.html)** · Feb 17  
Partnership coverage; date in URL and headline topic, body unavailable.

**[Matt Spettel: Trainwell launch acknowledgment](https://www.linkedin.com/posts/matt-spettel_today-marks-the-biggest-launch-in-trainwell-activity-7429558468006588416-5LXq)** · Feb (day not established)  
Trainwell CEO thanks the team and discusses the launch; no specific Karim credit in verified excerpt.

**[MarketBeat: Peloton Q2 FY26 earnings call](https://www.marketbeat.com/earnings/reports/2026-2-5-peloton-interactive-inc-stock/)** · Feb 5  
Earnings-call reference for engagement with Club Peloton, which I prototyped; full transcript unavailable in archive.

### January

**[OpenAI: Introducing ChatGPT Health](https://openai.com/index/introducing-chatgpt-health/)** · Jan 7  
Partner announcement lists Peloton among the connected wellness services.

**[Athletech News: ChatGPT Health debuts](https://athletechnews.com/chatgpt-health-debuts-with-peloton-weight-watchers-as-early-partners/)** · Jan 8  
Industry report lists Peloton and Weight Watchers as early partners; related to the ChatGPT app work my teams contributed to.

**[Pelo Buddy: Peloton and ChatGPT Health](https://www.pelobuddy.com/peloton-chatgpt-health/)** · Jan (day not established)  
Community coverage of the Health integration; title and launch context only.

**[The Verge: OpenAI launches ChatGPT Health](https://www.theverge.com/ai-artificial-intelligence/857640/openai-launches-chatgpt-health-connect-medical-records)** · Jan 7  
Reports the health-data connections and wellness-app partners.

**[Gizmodo: OpenAI launches ChatGPT Health](https://gizmodo.com/openai-launches-chatgpt-health-wants-access-to-your-medical-records-2000707024)** · Jan 7  
Reports the new health interface and connected services.

**[Fast Company: OpenAI enters connected health](https://www.fastcompany.com/91470872/openai-connected-health-chatgpt)** · Jan 7  
Mark Sullivan reports Peloton among ChatGPT Health's wellness apps; public reader summary verified.

**[MacRumors: ChatGPT Health and Apple Health](https://www.macrumors.com/2026/01/07/OPENAI-CHATGPT-HEALTH-APPLE-HEALTH-INTEGRATION/)** · Jan 7  
Reports the new service and connected fitness partners.

### Month not established

**[Alex Niderberg: Victory Lap retrospective](https://www.linkedin.com/feed/update/urn:li:activity:7436863399298228224/)** · 2026 (month not established)  
Public colleague post names Pat Courtney and me among contributors to delivering the feature; public excerpt verified.

**[Alex Niderberg: Victory Lap retrospective (post URL)](https://www.linkedin.com/posts/alex-niderberg_reflecting-on-shipping-pelotons-year-in-activity-7436863399298228224-PJ4B)** · 2026 (month not established)  
Alternate URL for Alex Niderberg's public acknowledgment of Pat Courtney, me and other contributors.

**[Ditto: End-of-year campaign inspiration](https://dittoditto.io/guides/end-of-year-campaigns-inspiration)** · 2026 (month not established)  
Campaign roundup includes Victory Lap 2025, which Pat Courtney and I helped deliver, and its share-card builder; exact publication date not shown.

**[Alex Niderberg: ChatGPT integration reflection](https://www.linkedin.com/posts/alex-niderberg_reflecting-on-the-launch-of-our-peloton-chatgpt-activity-7432772427866275840-v1gm)** · 2026 (month not established)  
Alex Niderberg's public reflection acknowledges me among collaborators on launching the ChatGPT integration.

**[SEC: Peloton FY26 proxy statement](https://www.sec.gov/Archives/edgar/data/1639825/000119312526430514/d306661ddef14a.htm)** · 2026 (month not established)  
Company filing includes Performance Estimates, the feature that grew from sports-science code I developed; filing year only.

**[SEC: Peloton FY26 Form 10-K](https://www.sec.gov/Archives/edgar/data/1639825/000163982526000038/pton-20260630.htm)** · 2026 (month not established)  
Annual report documents product initiatives; report year, not exact filing date.

## 2025

### December

**[Pelo Buddy: 2025 Victory Lap year in review](https://www.pelobuddy.com/year-review-victory-lap-2025/)** · Dec 22  
Reports the annual workout recap, daily-updating statistics and shareable images. Pat Courtney and I partnered to deliver this 2025 feature.

### November

**[Digital Trends: ChatGPT plans workouts and trips](https://www.digitaltrends.com/cool-tech/chatgpt-now-lets-you-plan-workouts-and-trips-with-peloton-and-tripadvisor/)** · Nov 6  
Reports Peloton's ChatGPT app and Tripadvisor; my role on the Peloton launch is reflected in Robin's and Alex's public acknowledgments.

**[Tom's Guide: ChatGPT's built-in apps](https://www.tomsguide.com/ai/tripadvisor-and-peloton-are-chatgpts-first-built-in-apps-apple-and-google-should-be-worried)** · Nov 7  
Reports the Peloton ChatGPT app launch; Robin and Alex's acknowledgments elsewhere describe my involvement.

**[CIO News: Peloton CTO on ChatGPT integration](https://www.cionews.com/post/francis-shanahan-peloton-chatgpt-ai-integration)** · Nov 19  
Interviews Francis Shanahan about the ChatGPT integration, a project on which Robin W. and Alex Niderberg publicly acknowledged me.

**[Bullseye: Peloton ChatGPT app review](https://www.trybullseye.ai/blog/chatgpt-app-review-peloton)** · Nov (day not established)  
Third-party review of the Peloton ChatGPT app; title and launch context only.

**[Pelo Buddy: Cardio Performance Estimates](https://www.pelobuddy.com/cardio-performance-estimates/)** · Nov 16  
Explains cardio estimates and workout-performance tracking. The feature reused code I developed for sports-science work.

**[Stock Analysis: Peloton Q1 FY26 earnings call](https://stockanalysis.com/stocks/pton/transcripts/371994-q1-2026/)** · Nov 6  
Transcript reports first-month engagement for Club Peloton, which I prototyped, and growth in Teams engagement.

**[Athletech News: Peloton's quarter and equipment recall](https://athletechnews.com/peloton-strong-quarter-marred-by-another-equipment-recall/)** · Nov 6  
Earnings coverage reports early uptake of Club Peloton, the loyalty program I prototyped and helped scale.

**[The Clip Out podcast: Did Peloton forget about Lanebreak?](https://theclipout.com/440-did-peloton-forget-about-lanebreak/)** · Nov 29  
Episode notes include questions about investment in the existing game mode.

### October

**[Peloton: Peloton IQ launch announcement](https://investor.onepeloton.com/news-releases/news-release-details/peloton-enters-new-era-ai-powered-peloton-iq-and-new-product)** · Oct 1  
Company release covers Club Peloton, Public Teams, wearable integrations and Performance Estimates, software initiatives I or my teams contributed to; public excerpt verified.

**[WIRED: Peloton's hardware and IQ launch](https://www.wired.com/story/peloton-iq-lineup-specs-prices/)** · Oct 1  
Covers new equipment, coaching, Club Peloton, Teams and wearable integrations; I contributed to these software features, not the hardware.

**[Athletech News: Peloton's AI coaching and equipment overhaul](https://athletechnews.com/peloton-new-era-ai-fitness-coaching-equipment-overhaul/)** · Oct 1  
Reports the hardware refresh and Peloton IQ launch, including wearable integrations.

**[The Verge: Peloton's hardware and AI fitness launch](https://www.theverge.com/tech/789282/peloton-cross-training-series-hands-on-peloton-iq-ai-fitness)** · Oct 1  
Hands-on coverage of the new equipment, Peloton IQ and pricing.

**[TechRadar: Peloton hardware refresh and AI coaching](https://www.techradar.com/health-fitness/exercise-equipment/peloton-revamps-loads-of-its-fitness-equipment-introduces-an-ai-powered-coaching-features-and-of-course-hikes-prices)** · Oct 1  
Reports the 2025 IQ launch, including Performance Estimates and integrations.

**[Wareable: Peloton Cross Training Series and IQ](https://www.wareable.com/sport/peloton-cross-training-series-iq-artificial-intelligence)** · Oct (day not established)  
Product launch coverage; title and original reference context only.

**[Pelo Buddy: Club Peloton details](https://www.pelobuddy.com/club-peloton-info/)** · Oct 2  
Launch explainer covers points, tiers and rewards for Club Peloton, which I prototyped and helped scale.

**[T3: Is Club Peloton worth it?](https://www.t3.com/active/club-peloton-explained)** · Oct 6  
Explains the loyalty tiers and benefits of Club Peloton, a feature I initially prototyped.

**[The Clip Out: Teams, Club Peloton and more](https://theclipout.com/community-features-teams-club-peloton-and-more/)** · Oct 1  
Reports Peloton's community and recognition features; I prototyped Club Peloton and my organization delivered Public Teams.

**[Robin W.: OpenAI DevDay](https://www.linkedin.com/posts/robinojw_devday-openai-chatgpt-activity-7381043114095845376-n10y)** · Oct (day not established)  
Robin W.'s public post acknowledges Francis Shanahan and me for entrusting him with implementation alongside OpenAI.

**[OpenAI: Introducing apps in ChatGPT](https://openai.com/index/introducing-apps-in-chatgpt/)** · Oct 6  
OpenAI announces the Apps SDK and initial app platform; background for the subsequent Peloton integration.

**[Business Insider: OpenAI launches its app store](https://www.businessinsider.com/openai-just-launched-app-store-taking-aim-apple-google-2025-10)** · Oct 6  
Reports the DevDay app platform and Peloton as an upcoming partner, in connection with our ChatGPT app work.

**[Ars Technica: ChatGPT as a universal app frontend](https://arstechnica.com/ai/2025/10/openai-wants-to-make-chatgpt-into-a-universal-app-frontend/)** · Oct 6  
Reports OpenAI's Apps SDK and initial partner lineup, including Peloton as an upcoming integration.

**[The Verge: First ChatGPT apps](https://www.theverge.com/news/793081/chagpt-apps-sdk-spotify-zillow-openai)** · Oct 6  
Reports the initial built-in apps announced at DevDay and lists Peloton as an upcoming app.

### September

**[Pelo Buddy: Garmin integration first look](https://www.pelobuddy.com/garmin-integration-first-look/)** · Sep 17  
First look at the Garmin ingestion work Francis and I started; later updated for two-way syncing.

**[The Clip Out: Garmin Peloton integration explained](https://theclipout.com/garmin-peloton-integration/)** · Sep 17  
Explains Garmin connectivity and syncing, a capability my team expanded from the early experiment.

### June

<span id="reference-connected-fitness-patent"></span>★ **[US patent application US20250185088A1](https://patents.google.com/patent/US20250185088A1/en)** · Jun 5  
Published US application of the same patent family names me as a co-inventor; not a grant. I conceived and implemented the gRPC device-alignment mechanism.

### February

**[Fitt Insider: Peloton rethinks community strategy](https://insider.fitt.co/peloton-public-teams-community-strategy/)** · Feb 11  
Industry coverage of the public Teams expansion my engineering organization delivered.

### January

**[Peloton: Expansion of Teams](https://www.onepeloton.com/press/articles/peloton-expands-teams-feature-giving-members-even-more-ways-to-build)** · Jan (day not established)  
Company announcement of expanded Teams, a feature my engineering organization delivered; launch context, original article body unavailable.

**[Fast Company: How Peloton is becoming a social network](https://www.fastcompany.com/91268591/how-peloton-is-becoming-a-social-network-exclusive)** · Jan 29  
Mark Wilson interviews Peloton CPO Nick Caldwell about public Teams, a feature my engineering organization delivered; public opening verified.

**[T3: Peloton users get a new feature update](https://www.t3.com/active/peloton-users-just-got-a-cool-new-feature-update)** · Jan 30  
Reports expanded Teams and member discovery, a feature my engineering organization delivered.

## 2024

### May

<span id="reference-journal-wordplay"></span>★ **[The Journal of Wordplay #5: Wordle Gets Mad](https://www.journalofwordplay.com/TJoW5.pdf#page=15)** · May (day not established)  
Editor T Campbell credits my reverse-engineering instructions in his own Wordle experiment, page 14.

### January

**[Product Hunt: Freestyle launch](https://www.producthunt.com/products/freestyle-2)** · Jan (day not established)  
Launch listing for Freestyle, which Julianna and I co-created; original reference context, page body unavailable.

**[TrendHunter: Daily word games](https://www.trendhunter.com/trends/daily-word-games)** · Jan (day not established)  
Editorial listing on Freestyle, the rhyme game Julianna and I created; original reference context only.

## 2023

### November

**[Gamer Tweak: Wordle archive](https://gamertweak.com/play-previous-wordle-games/)** · Nov 10  
Updated guide recommends my Time Machine for past Wordles.

### September

**[Go Packages: esquerydsl](https://pkg.go.dev/github.com/mottaquikarim/esquerydsl)** · Sep 8  
Package registry entry for the Go Elasticsearch library I wrote, version published September 2023.

### August

**[WIPO patent application WO2023164261A1](https://patents.google.com/patent/WO2023164261A1/en)** · Aug 31  
Published international application lists me (Mottaqui Karim) among the co-inventors of a peripheral-device integration platform.

## 2022

### November

**[Taq Karim: Generating Pythagorean triples](https://mottaquikarim.github.io/dev/posts/novel-algorithm-for-generating-pythagorean-triples/)** · Nov 28  
My derivation of an algorithm for generating Pythagorean triples using the difference-of-squares identity.

**[Taq Karim: The Semiprime Sandwich](https://mottaquikarim.github.io/dev/posts/the-semiprime-sandwich/)** · Nov 20  
My mathematical investigation of the maximum consecutive run of distinct semiprimes.

### September

**[Taq Karim: Proving the squaring numbers ending in 5 trick](https://mottaquikarim.github.io/dev/posts/proving-the-squaring-numbers-ending-in-5-trick/)** · Sep 4  
My algebraic derivation of the mental-arithmetic shortcut for squaring numbers ending in 5.

### July

**[Alphr: How to play old Wordle games](https://www.alphr.com/play-old-wordle-games/)** · Jul 7  
Names my unofficial archive and explains how to play past puzzles.

### May

**[Gamer Journalist: Can you play old Wordles?](https://gamerjournalist.com/how-to-play-old-wordle/)** · May 3  
Names my unofficial Wordle archive as the first option; verified via the archived copy below.

**[Wayback Machine: Gamer Journalist article](https://web.archive.org/web/20220526021817/https://gamerjournalist.com/how-to-play-old-wordle/)** · May 3  
Archived copy of the May 3, 2022 article naming and quoting me (snapshot May 26).

### March

**[Nerdschalk: Wordle variants and spinoffs](https://nerdschalk.com/wordle-variants-27-different-types-of-wordle-games-you-can-play/)** · Mar 26  
Roundup names me as creator of Wordle With Friends and Time Machine.

**[TwoAverageGamers: How to play old Wordle puzzles](https://www.twoaveragegamers.com/how-to-play-old-wordle-puzzles/)** · Mar 7  
Names my unofficial Time Machine among ways to revisit Wordle puzzles.

**[Peloton: Apple Watch integration](https://www.onepeloton.com/blog/apple-watch-integration)** · Mar 9  
Company article on Apple Watch workout tracking; background predating the Garmin activity-ingestion work I started with Francis.

### February

<span id="reference-buzzfeed-wordle"></span>★ **[BuzzFeed: Seven Wordle clones](https://www.buzzfeed.com/tori_honore/actually-fun-wordle-clones)** · Feb 9  
Play-tested roundup lists my Wordle With Friends first and links my GitHub site.

**[Nerdschalk: Six ways to play old Wordle puzzles](https://nerdschalk.com/5-ways-to-play-old-wordle-puzzles-on-your-pc-and-phone/)** · Feb 4  
Names my Time Machine and explains choosing past puzzle dates.

**[Nerdschalk: Looking for the original Wordle app?](https://nerdschalk.com/looking-for-the-original-wordle-app-and-game-everything-you-need-to-know/)** · Feb 21  
General Wordle guide names me among creators of unofficial archives.

**[Taq Karim: Transferring cross-domain localStorage data](https://mottaquikarim.github.io/dev/posts/a-hack-for-transferring-cross-domain-localstorage-data/)** · Feb 2  
My article describes preserving Wordle statistics when migrating to a different browser origin.

### January

**[Taq Karim: Reverse Engineering Wordle](https://mottaquikarim.github.io/dev/posts/reverse-engineering-wordle/)** · Jan 24  
My technical write-up of Wordle's date-selection logic and the Time Machine I built from it.

**[Wordle Time Machine: Web tool](https://mottaquikarim.github.io/wordle_timemachine/)** · Jan (day not established)  
My original browser app for playing past Wordle puzzles by date; the site credits me as creator.

**[Nerdschalk: Wordle Unlimited Games](https://nerdschalk.com/wordle-unlimited-games-play-wordle-more-than-once-a-day-and-more-with-these-tips/)** · Jan 27  
Names me as the creator of the Wordle Time Machine archive.

**[Nerdschalk: Where to find Wordle archives](https://nerdschalk.com/where-to-find-wordle-archive-list-and-how-to-play/)** · Jan 31  
Names my Time Machine among unofficial archives and credits my reverse engineering.

**[GamesAdda: How to play previous Wordle games](https://gamesadda.in/gaming/play-previous-wordle/)** · Jan 27  
Lists the unofficial archives I and Devang Thakkar created separately.

**[Alone on a Hill: Wordle alternatives](https://aloneonahill.com/blog/wordle-alternatives)** · Jan 31  
Dave Child's directory lists my Wordle Time Machine for past puzzles.

### Month not established

**[General Assembly: New York catalog, page 37](https://ga-core.s3.amazonaws.com/cms/files/files/000/005/310/original/2022_NY_Catalog_-v7v1.pdf#page=37)** · 2022 (month not established)  
Official catalog lists me (Taqqui Karim) as FEWD and JavaScript faculty.

## 2021

### October

**[Ryan Tuck: RecursiveNamespace gist](https://gist.github.com/ryantuck/6c275f42e0efa35e146f35ff1c1697b5)** · Oct 8  
Independent code example credits my DEV tutorial as its source.

### September

**[Nature Methods: Deep learning enables fast and dense single-molecule localization](https://pmc.ncbi.nlm.nih.gov/articles/PMC7611669/)** · Sep 3  
Research paper describing DECODE. My tutorial is credited by the software source, not in the paper's author list.

### March

**[Taq Karim: Extending Python's builtin C modules](https://mottaquikarim.github.io/dev/posts/extending-pythons-builtin-c-modules/)** · Mar 17  
My technical write-up demonstrates building CPython and implementing a custom builtin in C.

**[Taq Karim: Hacking Python with spells from Harry Potter](https://mottaquikarim.github.io/dev/posts/hacking-python-with-spells-from-harry-potter/)** · Mar 20  
My article explores CPython internals by adding aliases in the parser and builtins.

### February

**[Taq Karim: Hacking the COVID appointment queue](https://mottaquikarim.github.io/dev/posts/hacking-the-covid-appointment-queue/)** · Feb 27  
My retrospective on helping eligible people locate vaccination appointments.

### January

**[Taq Karim: You might not be using json.Decoder correctly in golang](https://mottaquikarim.github.io/dev/posts/you-might-not-be-using-json-decoder-correctly-in-golang/)** · Jan 24  
My technical article explains why a single Decode call can miss trailing invalid JSON; legacy URL now returns 404. [Working URL](https://mottaquikarim.github.io/dev/posts/you-might-not-be-using-json.decoder-correctly-in-golang/).

## 2020

### December

**[GitHub: esquerydsl](https://github.com/mottaquikarim/esquerydsl)** · Dec (day not established)  
My MIT-licensed Go library for type-safe Elasticsearch queries; project date from original reference.

### April

**[DEV: Extending SimpleNamespace for nested dictionaries](https://dev.to/taqkarim/extending-simplenamespace-for-nested-dictionaries-58e8)** · Apr 13  
My DEV tutorial presents Python code supporting nested dictionaries and lists; subsequently cited by DECODE and Ryan Tuck.

### March

**[Speaker Deck: Lessons learned after two years of serverless in production](https://speakerdeck.com/mottaquikarim/take-it-to-the-limit-lessons-learned-after-2-years-of-serverless-in-production)** · Mar 8  
My deck describes lessons from a high-throughput serverless advertising exchange.

### Month not established

**[DevOpsDays Des Moines: Speaker profile](https://devopsdays.org/events/2020-des-moines/speakers/mottaqui-karim/)** · 2020 (month not established)  
Official program names me for Managing Serverless Architecture at Scale.

**[PyTennessee: Managing Serverless Architecture at Scale](https://mottaquikarim.github.io/WEBSITE2/pytn/)** · 2020 (month not established)  
My event-page slide reference; event year, source body unavailable.

## 2019

### December

**[AWS re:Invent: Powering digital billboards with serverless (slides)](https://d1.awsstatic.com/events/reinvent/2019/Powering_digital_billboards_with_serverless_SVS209-S.pdf)** · Dec (day not established)  
Indexed slide names Matthew Williams and me (Taqqui Karim) as presenters of session SVS209-S.

**[AWS re:Invent: Powering digital billboards with serverless (video)](https://www.youtube.com/watch?v=2PzqC_N8rCg)** · Dec (day not established)  
Recording reference for the 2019 session Matthew Williams and I presented; video listing only.

### November

**[Datadog: AWS re:Invent 2019 guide](https://www.datadoghq.com/blog/aws-reinvent-2019-guide/)** · Nov 11  
Highlights the Place Exchange session I co-presented on a serverless digital-billboard auction platform; the guide covers the session.

### October

**[DevOpsDays Hartford: Building PlaceExchange](https://devopsdays.org/events/2019-hartford/program/mottaqui-karim)** · Oct (day not established)  
Official conference page names me as speaker on scaling IoT and backend infrastructure.

**[DevOpsDays Hartford: Taq Karim speaker profile](https://devopsdays.org/events/2019-hartford/speakers/mottaqui-karim/)** · Oct (day not established)  
Official speaker biography lists my Place Exchange talk and teaching background.

**[DevOpsDays Hartford: Building PlaceExchange recording](https://www.youtube.com/watch?v=v0jaf0C657w)** · Oct (day not established)  
Recording reference for my scheduled Hartford talk; video listing only.

### January

<span id="reference-datormagazin-tabnotes"></span>★ **[Datormagazin: Anteckna i webbläsaren](https://www.datormagazin.se/2019/resurser-pa-webben-anteckna-i-webblasaren-nu-med-lagring/)** · Jan 3  
Swedish technology magazine highlights tabNotes and links the persistent browser scratchpad I built.

### Month not established

**[Datadog DASH: 2019 talks](https://dash.datadoghq.com/2019/talks/)** · 2019 (month not established)  
Official program lists my talk on scaling Place Exchange to over 10,000 screens.

**[Datadog DASH: Place Exchange talk recording](https://youtu.be/YVFRi3ODxi4)** · 2019 (month not established)  
Recording reference for my talk on scaling digital street-side screens, listed in the DASH program.

**[DevOpsDays Boise: Program](https://devopsdays.org/events/2019-boise/program)** · 2019 (month not established)  
Official schedule names me for a talk about lessons from serverless production systems.

**[General Assembly Instructor Summit: Hype Driven Learning](https://docs.google.com/presentation/d/1Mtv1yR3zBIFK_NVz4x0UG4agvc8Nawo2NmvqkMiAHrQ/edit)** · 2019 (month not established)  
My slides associated with the 2019 summit; presentation title verified, slide body unavailable.

## 2013

### March

**[Perl 5: RT#116615 test conversion ticket](https://github.com/Perl/perl5/issues/12828)** · Mar 2  
Records a 2013 New York Perl Hackathon patch Charlie Gonzalez and I submitted; this ticket was closed rather than merged.

### Month not established

**[Perl 5.18.0: AUTHORS file](https://github.com/Perl/perl5/blob/v5.18.0/AUTHORS)** · 2013 (month not established)  
Historical 2013 release's contributor list names me (Mottaqui Karim).

## Undated references

**[Freestyle: Daily rhyming game](https://playfreestyle.co/)**  
The original daily rhyming game Julianna and I created; I built the phonetic matching and game engine.

**[The Dles: Daily game directory](https://dles.aukspot.com/)**  
Ongoing curated game index that lists our Freestyle game; no publication date established.

**[Dledex: Celebrity Eyes](https://dledex.com/games/celebrity-eyes)**  
Directory explicitly names me as maker of Celebrity Eyes, a daily celebrity guessing game.

<span id="reference-decode-credit"></span>★ **[DECODE: RecursiveNamespace source code](https://github.com/TuragaLab/DECODE/blob/4c0f38c33681d1c3005bc18bd99a11f46d30f1c1/decode/utils/types.py#L7-L11)**  
Pinned source docstring links my DEV tutorial as inspiration for the Python utility; this is distinct from paper authorship.

**[DECODE API docs: RecursiveNamespace](https://decode.readthedocs.io/en/release-0.10/decode.utils.html#decode.utils.types.RecursiveNamespace)**  
Software documentation cites my tutorial as inspiration; no verified publication date.

**[TuragaLab: DECODE GitHub repository](https://github.com/TuragaLab/DECODE)**  
Official DECODE software repository and link to the related 2021 Nature Methods paper; my tutorial is cited in the software source, not the paper.

**[OEIS: Encyclopedia homepage](https://oeis.org/)**  
Background reference for the encyclopedia that published my three sequence submissions.

**[Wikipedia: Twin prime](https://en.wikipedia.org/wiki/Twin_prime)**  
Mathematical background reference, not a citation of Karim's work.

**[Wikipedia: Schinzel's hypothesis H](https://en.wikipedia.org/wiki/Schinzel%27s_hypothesis_H)**  
Background on the conjecture relevant to the open sandwich-chain problem.

**[Perl 5: Current AUTHORS file](https://github.com/Perl/perl5/blob/blead/AUTHORS)**  
Current open-source contributor record names me (Mottaqui Karim).

**[Sony: License Statement (23)](https://helpguide.sony.net/vpl/sl/v1/en/contents/TP1001834083.html)**  
Downstream Perl license acknowledgment reproduces a contributor list naming me.

**[Debian: Perl AUTHORS source](https://sources.debian.org/src/perl/5.44.0-3/AUTHORS)**  
Downstream distribution's source credit reference; original body unavailable.

**[Speaker Deck: Mottaqui Karim](https://speakerdeck.com/mottaquikarim)**  
My collection of presentation decks, not a dated individual talk.

**[Baruch College: Faculty profile](https://www.baruch.cuny.edu/profiles/faculty/Mottaqui-Karim)**  
Official faculty profile reference for my adjunct teaching; body unavailable.

**[RateMyProfessors: Mottaqui Karim](https://www.ratemyprofessors.com/professor/2637751)**  
Student-review profile for my teaching; not a dated press article.

**[GitHub: FEWDMaterials](https://github.com/FEWDMaterials)**  
Class materials repository organization credits my account; ongoing teaching resources.

**[Extensive Compiler Resources: GitHub](https://github.com/notxkcd/Extensive-Compiler-Resources/blob/main/Compiler_Resources.md)**  
Curated compiler and JVM resource list; a linked reference, personal attribution not verified.

**[LinkedIn: Alex Niderberg](https://www.linkedin.com/in/alex-niderberg/)**  
Profile of Alex Niderberg, my colleague and collaborator on production testing and other Peloton projects.

**[LinkedIn: Tom Mysliwiec](https://www.linkedin.com/in/tmysl/)**  
Profile of Tom Mysliwiec, my co-creator of Quarry and Bureau.

**[LinkedIn: Jason Katz](https://www.linkedin.com/in/jason-katz/)**  
Profile of Jason Katz, who spearheaded our Prompts and Coffee sessions.

**[LinkedIn: Chai Medicherla](https://www.linkedin.com/in/cmedicherla/)**  
Profile of Chai Medicherla, the friend whose conversation inspired my Semiprime Sandwich research.


---

[Original press page](/dev/press-original/) (previous version).
