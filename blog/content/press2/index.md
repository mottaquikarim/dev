---
title: "Press"
description: "Selected public coverage, interviews, technical contributions, and research associated with Taq Karim's work."
date: 2026-12-27T00:00:00Z
katex: true
unlisted: true
build:
  list: never
  render: always
---

I started my career as an engineer, and I became an engineering executive without ever quite giving up the former job. Much of my work has been building the platforms behind products used at scale, but some of the work I'm proudest of started with building the products themselves. This is a record of that work: independent interviews and reporting, bylined case studies, public recognition, invited talks, research and the occasional unexpectedly well-received side project.

**Selected sources:** [AWS](https://aws.amazon.com/blogs/industries/how-peloton-engineers-the-worlds-largest-live-fitness-events-on-aws/) · [TechTarget](https://www.techtarget.com/it-infrastructure/feature/Pelotons-engineering-team-makes-the-case-for-test-in-production) · [Techstrong TV](https://techstrong.tv/videos/interviews/ai-enablement-platform-peloton-taq-karim) · [Datadog DASH](https://dash.datadoghq.com/2019/talks/) · [BuzzFeed](https://www.buzzfeed.com/tori_honore/actually-fun-wordle-clones) · [OEIS](https://oeis.org/A398403)

## In the press

### Engineering at scale: making a case for testing in production

**TechTarget · July 2026 | Feature interview**

> We questioned why [the performance environment] is actually even needed, and that's what led us to this approach of being able to test in production.

[Peloton’s engineering team makes the case for test in production](https://www.techtarget.com/it-infrastructure/feature/Pelotons-engineering-team-makes-the-case-for-test-in-production), by Kathleen Casey. She interviewed [Alex Niderberg](https://www.linkedin.com/in/alex-niderberg/) and me about our decision to eliminate our dedicated performance environment and test against the live platform instead. She reported an estimated 30–40% reduction in infrastructure costs without major incidents during subsequent peak events.

**AWS Industries · July 2026 | Coauthored case study**

[How Peloton Engineers the World's Largest Live Fitness Events on AWS](https://aws.amazon.com/blogs/industries/how-peloton-engineers-the-worlds-largest-live-fitness-events-on-aws/). Our team documented how the platform supported the 2024 and 2025 Turkey Burns without major incidents: 34,600 concurrent riders in a single 2025 class, 452,000 peak service-mesh requests per second, and roughly 40% lower execution cost. I helped conceive and implement core elements of the approach, which the article documents in detail: testing directly in production at up to 2.5 times expected peak traffic, designing for failure, and making cost an engineering metric.

I devised the Tier-0 architecture that isolates and protects critical member-facing services, and conceived and architected AutoLift, the rapid scaling system described in the case study. I also architected the grassroots fault-injection, production load-testing and circuit-breaking tooling, including GateKeeper, which the article describes protecting critical traffic during Turkey Burn 2024.

> This surfaces bottlenecks that would never appear in a simulated environment.

From the AWS case study, which I coauthored with Alex and our team.

> I’m so proud of Taq Karim, Alex Niderberg and our whole team for the progress we've made the past 5 years.

[Francis Shanahan, Peloton CTO, public acknowledgment](https://www.linkedin.com/posts/francisshanahan_engineeringleadership-sitereliabilityengineering-activity-7483156603794399232-aduB), 2026.

Original [TechTarget search-cloud-computing link](https://www.techtarget.com/searchcloudcomputing/feature/Pelotons-engineering-team-makes-the-case-for-test-in-production).

**The Clip Out · July 2026 | Independent coverage.** [Peloton Behind the Scenes Engineering](https://theclipout.com/peloton-behind-the-scenes-engineering/) names me, explains our rationale for eliminating the testing environment, and discusses the cost reduction and engineering philosophy in the context of Peloton's wider product strategy.

**Pelo Buddy · July 2026 | Independent coverage.** Chris Lewis's [How Peloton's Engineers Keep Turkey Burn From Crashing](https://www.pelobuddy.com/peloton-testing-production/) names Alex and me, explores what we built and quotes my view of platform engineering:

> The platform’s job is to be invisible.

### Quarry and Bureau: AI enablement and developer experience

**AWS Industries · July 2026 | Coauthored case study**

[How Peloton Rebuilt the SDLC for the Agentic Era with Amazon Bedrock](https://aws.amazon.com/blogs/industries/blazing-a-trail-how-peloton-rebuilt-the-sdlc-for-the-agentic-era-with-amazon-bedrock/). [Tom Mysliwiec](https://www.linkedin.com/in/tmysl/) and I co-created and wrote Quarry, our model-access platform, building off one another's ideas. I conceived the developer CLI with automatic token refresh, and Tom conceived user-scoped credentials tied to our identity provider. We also co-created Bureau, an autonomous engineering platform built on this foundation. At the time of publication, Quarry had more than 600 users; Bureau had facilitated over 400 merged pull requests early in its rollout.

**Techstrong TV · September 2026 | Video interview**

[Inside Peloton's AI Enablement Platform](https://techstrong.tv/videos/interviews/ai-enablement-platform-peloton-taq-karim). A conversation with Alan Shimel on safely making AI available across engineering and other business functions, ranging from architecture and governance to our internal “Prompts and Coffee” sessions, spearheaded by [Jason Katz](https://www.linkedin.com/in/jason-katz/).

## Publicly covered Peloton products

Selected initiatives and related product launches at Peloton. Press coverage establishes the products and public outcomes; my own role is identified separately where relevant.

### Club Peloton: loyalty and recognition

**Club Peloton · 2025–2026.** At the request of my manager and mentor, CTO Francis Shanahan, I personally coded a proof of concept in about an hour and helped scale it into Peloton's loyalty and recognition program. The first month saw more than 500,000 members join, and Peloton subsequently reported 24% of active members engaged versus a 20% target. In June 2026 Club rewards were used on 70% of apparel sales on Peloton's website.

Coverage: [Athletech News](https://athletechnews.com/peloton-strong-quarter-marred-by-another-equipment-recall/) · [T3](https://www.t3.com/active/club-peloton-explained) · [Pelo Buddy](https://www.pelobuddy.com/club-peloton-info/) · [The Clip Out](https://theclipout.com/community-features-teams-club-peloton-and-more/) · [The Clip Out: follow-up on member loyalty](https://theclipout.com/peloton-software-features-iq-teams-club-peloton/) · [Q2 FY26 earnings call](https://www.marketbeat.com/earnings/reports/2026-2-5-peloton-interactive-inc-stock/) · [Q4 FY26 earnings call](https://stockanalysis.com/stocks/pton/transcripts/654842-q4-2026/).

### Victory Lap: year in review

**Victory Lap · 2025.** At the request of Peloton's CMO, and encouraged by my wife Julianna's enthusiasm for a year-in-review experience, I set out to deliver it on a very compressed schedule. I partnered with product manager Pat Courtney and together we rallied the organization to launch in roughly three weeks. Members could look back on their annual workout stats and generate a shareable recap; the recognition and member response were gratifying. [2025 launch coverage, Pelo Buddy](https://www.pelobuddy.com/year-review-victory-lap-2025/); [2026 continuation](https://www.pelobuddy.com/2026-victory-lap-year-review/).

### LaneDeer: a holiday game for Peloton

**LaneDeer · December 2026.** I originated the gameplay concept and specification for this holiday-themed experience, building on existing Lanebreak mechanics. My colleague Varun did most of the implementation. The game brought daily routes and a customizable reindeer to the platform, and was covered independently by the community press. [Pelo Buddy](https://www.pelobuddy.com/peloton-lanedeer-holiday-lanebreak/) · [The Clip Out](https://theclipout.com/peloton-lanedeer/) · [Member discussion](https://www.reddit.com/r/pelotoncycle/comments/1yo2lux/new_christmas_themed_lanebreak_called_lanedeer/).

### Connected fitness, personalization and wearable integrations

**Garmin / Fitbit / Apple Health / WHOOP · 2025–2026.** Francis and I built Peloton's first external wearable integration as a Garmin R&D experiment. My team expanded that work into a core platform capability across fitness ecosystems, including Garmin, Fitbit, Strava, Apple Health and WHOOP. The expansion to two-way syncing subsequently earned international technology press coverage.

[TechRadar](https://www.techradar.com/health-fitness/garmin-and-peloton-devices-now-properly-sync-in-both-directions-giving-you-a-more-accurate-idea-of-your-daily-fitness) · [Notebookcheck](https://www.notebookcheck.net/?id=1249694) · [Athletech News](https://athletechnews.com/peloton-new-era-ai-fitness-coaching-equipment-overhaul/) · [Pelo Buddy](https://www.pelobuddy.com/garmin-integration-first-look/) · [The Clip Out](https://theclipout.com/garmin-peloton-integration/).

### ReRuns: bringing outdoor routes indoors

**ReRuns · September 2026.** Francis, Varun and I co-conceived the product that recreates outdoor route elevation on a Peloton Tread. It brought together two platform capabilities I had helped establish: ingestion of Garmin/FIT activity data and the WebView capability I advocated for during our Club Peloton and integration work. ReRuns lets members replay an outdoor run's gradients on their treadmill, and the rollout included featured routes and a New York Road Runners partnership for marathon segments.

Coverage: [Official Peloton launch](https://investor.onepeloton.com/news-releases/news-release-details/peloton-launches-foldable-peloton-tread-flex-its-most-affordable) · [Pelo Buddy feature deep dive](https://www.pelobuddy.com/peloton-reruns-feature/) · [Engadget](https://www.engadget.com/2264548/peloton-tread-flex-vision-launch/) · [Stuff](https://www.stuff.tv/features/peloton-has-three-new-treadmills-but-its-the-fold-away-one-that-has-me-hooked/) · [The Clip Out](https://theclipout.com/peloton-tread-lineup-flex-vision-launch/). Stuff's reviewer singled out ReRuns as the software feature that most excited them.

### Peloton IQ running: Pace Targets, Heart Rate Zone Workouts and WHOOP

**Peloton IQ running launch · September 2026.** I sponsored my team's work on four features in the running launch: ReRuns above, personalized interval pace targets, heart-rate zone workouts and two-way WHOOP integration. The personalized pace targets compute suggested speed ranges for intervals based on recent running performance; heart-rate zone workouts guide members through training such as Zone 2 using live heart-rate data instead of a fixed speed target; WHOOP integration lets Peloton workouts feed WHOOP's recovery and strain metrics and syncs activity data back to Peloton. The launch was covered by [CNN](https://www.cnn.com/2026/09/22/business/peloton-new-tread), [Engadget](https://www.engadget.com/2264548/peloton-tread-flex-vision-launch/), [Stuff](https://www.stuff.tv/features/peloton-has-three-new-treadmills-but-its-the-fold-away-one-that-has-me-hooked/), [The Sun](https://www.thesun.co.uk/tech/40454331/peloton-invents-shrinking-treadmill-folds-small-homes/) and [The Clip Out](https://theclipout.com/peloton-tread-lineup-flex-vision-launch/).

[Official Peloton announcement](https://investor.onepeloton.com/news-releases/news-release-details/peloton-launches-foldable-peloton-tread-flex-its-most-affordable) · Pelo Buddy deep dives on [Pace Targets](https://www.pelobuddy.com/peloton-iq-pace-targets/), [Heart Rate Zone Workouts](https://www.pelobuddy.com/peloton-heart-rate-zone-workouts/), [ReRuns](https://www.pelobuddy.com/peloton-reruns-feature/), [WHOOP](https://www.pelobuddy.com/peloton-whoop-integration/) · [Pelo Buddy TV, episode 285](https://www.pelobuddy.com/pelo-buddy-tv-episode-285/).

### Peloton Personal Trainer / Trainwell

**Peloton Personal Trainer · 2026.** Alex Niderberg, my direct report, led the Peloton effort. I was its executive sponsor and contributed ideas and architectural guidance. Alex's [public launch acknowledgment](https://www.linkedin.com/posts/alex-niderberg_excited-to-see-the-peloton-personal-trainer-activity-7430237267497062400-Bf3q) names me alongside the team. [Trainwell's launch announcement](https://help.trainwell.net/en/articles/4658560) · [Pittsburgh Business Times](https://www.bizjournals.com/pittsburgh/news/2026/02/17/peloton-trainwell-partnership.html).

### Performance Estimates and Training Load: sports science

**Performance Estimates · 2025–2026.** The feature grew from sports-science work I developed; the team reused that code for personalized estimates of cardiovascular performance. [Pelo Buddy's Performance Estimates coverage](https://www.pelobuddy.com/cardio-performance-estimates/) and its [Training Load coverage](https://www.pelobuddy.com/peloton-app-profile-training-load/) document the related product capabilities.

### Public Teams: community at scale

**Public Teams · 2025–2026.** My engineering organization shipped the public expansion of Teams, making it easier for members to find and join communities. This is an example of the product work delivered by the ten teams in my organization, rather than a feature I built single-handedly. [Official Peloton announcement](https://www.onepeloton.com/press/articles/peloton-expands-teams-feature-giving-members-even-more-ways-to-build). The [2026 Form 10-K](https://www.sec.gov/Archives/edgar/data/1639825/000163982526000038/pton-20260630.htm) documents many of these product initiatives.

### Peloton inside AI assistants

**OpenAI, Google and Meta · 2025–2026.** Peloton expanded its presence in AI assistants. For the ChatGPT integration, Robin W. specifically [acknowledged Francis and me](https://www.linkedin.com/posts/robinojw_devday-openai-chatgpt-activity-7381043114095845376-n10y) for entrusting him with implementation alongside OpenAI.

The built-in ChatGPT app arrived in November 2025, followed by ChatGPT Health in January 2026. Meta Muse and Google Gemini followed in September 2026, bringing class discovery, scheduling and training-plan workflows into the assistants.

Official launch sources: [OpenAI DevDay](https://openai.com/index/introducing-apps-in-chatgpt/) · [ChatGPT Health](https://openai.com/index/introducing-chatgpt-health/) · [Google Gemini](https://blog.google/innovation-and-ai/products/gemini-app/new-connected-apps-gemini/) · [Peloton](https://www.onepeloton.com/blog/new-gemini-meta-ai-integrations-2026).

Independent reporting: [Digital Trends](https://www.digitaltrends.com/cool-tech/chatgpt-now-lets-you-plan-workouts-and-trips-with-peloton-and-tripadvisor/) · [Tom's Guide](https://www.tomsguide.com/ai/tripadvisor-and-peloton-are-chatgpts-first-built-in-apps-apple-and-google-should-be-worried) · [Athletech News](https://athletechnews.com/chatgpt-health-debuts-with-peloton-weight-watchers-as-early-partners/) · [Pelo Buddy, ChatGPT Health](https://www.pelobuddy.com/peloton-chatgpt-health/) · [Muse](https://www.pelobuddy.com/muse-peloton-first-look/) · [Gemini](https://www.pelobuddy.com/peloton-google-gemini-integration/) · [The Clip Out, Muse](https://theclipout.com/peloton-muse-partnership/) · [Gemini](https://theclipout.com/peloton-gemini-integration-launches/).

## Independent games and products

My side projects often start with a highly specific problem or a conversation with my wife, Julianna. On a few occasions, something I built for the two of us found its way to a much wider audience.

### Wordle With Friends & Wordle Time Machine

**BuzzFeed · February 2022 | Independent consumer coverage**

> I definitely recommend you give this one a go!

[Seven play-tested alternatives to Wordle](https://www.buzzfeed.com/tori_honore/actually-fun-wordle-clones), by Tori Honoré, features my Wordle With Friends first. It allowed players to create a custom puzzle and send it to friends. It was a separate project from the Time Machine.

**Wordle Time Machine · 2022.** After accidentally playing a day's Wordle without Julianna, I reverse-engineered the game's JavaScript date-selection logic and extracted its 2,315-word solution array to let players revisit previous puzzles (including Day 0) or play by calendar date. A project that started as an olive branch found a much wider audience. [Technical write-up](https://mottaquikarim.github.io/dev/posts/reverse-engineering-wordle/) · [Play the original Time Machine](https://mottaquikarim.github.io/wordle_timemachine/).

**Gamer Journalist · May 2022.** [The unofficial archive by Taq Karim](https://gamerjournalist.com/how-to-play-old-wordle/) appears as the publication's first recommended method for playing previous puzzles.

**The Journal of Wordplay · May 2024.** Editor T Campbell cites my 2022 instructions as the basis for experimenting with his own Wordle: [issue 5, page 14](https://www.journalofwordplay.com/TJoW5.pdf#page=15).

More coverage: [Nerdschalk, Wordle Unlimited](https://nerdschalk.com/wordle-unlimited-games-play-wordle-more-than-once-a-day-and-more-with-these-tips/) · [Nerdschalk, Old Wordle Puzzles](https://nerdschalk.com/5-ways-to-play-old-wordle-puzzles-on-your-pc-and-phone/) · [TwoAverageGamers](https://www.twoaveragegamers.com/how-to-play-old-wordle-puzzles/) · [Alphr](https://www.alphr.com/play-old-wordle-games/).

### Freestyle

[Freestyle](https://playfreestyle.co/) is a daily rhyming puzzle Julianna and I created. I built the phonetic matching and game engine.

**TrendHunter · January 2024:** [Editorial on Freestyle](https://www.trendhunter.com/trends/daily-word-games). **Web Game Dev newsletter · March 2026:** [Issue #030](https://buttondown.com/webgamedev/archive/issue-030/). Also: [Product Hunt launch](https://www.producthunt.com/products/freestyle-2) (107 points at the time of my earlier review), and organic listings on [The Dles](https://dles.aukspot.com/) and other game directories.

### tabNotes

**Datormagazin · January 2019.** The Swedish computer magazine's [web resources column](https://www.datormagazin.se/2019/resurser-pa-webben-anteckna-i-webblasaren-nu-med-lagring/) featured tabNotes, my persistent browser scratchpad, as a useful alternative to a data-URI note-taking trick. The online piece was an extract from the magazine's print edition.

## Research, patents and open-source recognition

**DECODE · Scientific software attribution.** The [project’s actual `RecursiveNamespace` source code](https://github.com/TuragaLab/DECODE/blob/4c0f38c33681d1c3005bc18bd99a11f46d30f1c1/decode/utils/types.py#L7-L11) explicitly credits my article about extending Python's SimpleNamespace as its inspiration. [DECODE's official repository](https://github.com/TuragaLab/DECODE) identifies the tool as the implementation of *Deep learning enables fast and dense single-molecule localization with high accuracy*, published in Nature Methods in 2021 ([full paper on NIH PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC7611669/)). The citation is in the software's source documentation, not the paper itself.

**Patent application · 2023–2025.** Co-inventor on [WO2023164261A1](https://patents.google.com/patent/WO2023164261A1/en) (international application, published August 2023) and [US20250185088A1](https://patents.google.com/patent/US20250185088A1/en) (US application, published June 2025), two publications in the same patent family concerning fallback connectivity and peripheral integration for connected fitness equipment. I conceived and implemented the gRPC mechanism for aligning a peripheral device with a fitness device. The service we wrote for this mechanism now supports [Peloton High Fives](https://www.pelobuddy.com/out-of-class-high-fives/).

**OEIS · 2026.** Three accepted sequences in the [Online Encyclopedia of Integer Sequences](https://oeis.org/), from my ongoing number theory research into semiprime sandwiches: [A401114](https://oeis.org/A401114) (twin square-sandwich primes), [A398403](https://oeis.org/A398403) (chains of square sandwiches, including exactly four known starting primes below 10^10 for three sandwiches), and [A399557](https://oeis.org/A399557) (gap-sandwich starting primes). See [the twin sandwich write-up](https://mottaquikarim.github.io/dev/posts/twin-semiprime-square-sandwiches/) and [the original Semiprime Sandwich](https://mottaquikarim.github.io/dev/posts/the-semiprime-sandwich/), which started with a conversation with my friend [Chai Medicherla](https://www.linkedin.com/in/cmedicherla/). Related mathematical questions concern the [Twin Prime Conjecture](https://en.wikipedia.org/wiki/Twin_prime), [Schinzel’s Hypothesis H](https://en.wikipedia.org/wiki/Schinzel%27s_hypothesis_H), and the [generalization to larger gaps](https://mottaquikarim.github.io/dev/posts/twin-semiprime-square-sandwiches/#is-there-any-gap-number-g-greater-than-2-that-satisfies-our-condition).

**Perl · 2013.** Listed in the [Perl 5 AUTHORS file](https://github.com/Perl/perl5/blob/blead/AUTHORS) for test-suite and documentation contributions during the New York Perl Hackathon. See the [original patch ticket](https://github.com/Perl/perl5/issues/12828).

**esquerydsl · 2020.** [Open-source Go library](https://github.com/mottaquikarim/esquerydsl) for writing type-safe Elasticsearch queries, built during my time at Oracle.

## Invited talks, teaching and panels

- **Ro Tech Talks · August 4, 2026:** [Hot Server Summer](https://ro.co/tech/hot-server-summer/), invited speaker on designing systems for 10–15× traffic spikes alongside Reddit and Ro engineering leaders. Ro's September 2 recap names me as a speaker and summarizes the architectural and resilience lessons from the panel.

- **AWS re:Invent · December 2019:** [Powering Digital Billboards with Serverless, SVS209-S](https://www.youtube.com/watch?v=2PzqC_N8rCg) · [official presentation deck](https://d1.awsstatic.com/events/reinvent/2019/Powering_digital_billboards_with_serverless_SVS209-S.pdf).

- **Datadog DASH · July 2019:** [Building Place Exchange: Scaling Our Platform to Handle Over Ten Thousand Digital Street-Side Screens](https://dash.datadoghq.com/2019/talks/) · [recording](https://youtu.be/YVFRi3ODxi4).

- **DevOpsDays Boise · 2019:** [Take it to the Limit: Lessons Learned After a Year of Serverless in Production](https://devopsdays.org/events/2019-boise/program).

- **DevOpsDays Hartford · October 2019:** [Building PlaceExchange: Scaling Our Platform to Handle Over 10,000 Digital Street-Side Screens](https://devopsdays.org/events/2019-hartford/program/mottaqui-karim) · [speaker profile](https://devopsdays.org/events/2019-hartford/speakers/mottaqui-karim/) · [recording](https://www.youtube.com/watch?v=v0jaf0C657w).

- **DevOpsDays Des Moines · May 2020:** [speaker profile](https://devopsdays.org/events/2020-des-moines/speakers/mottaqui-karim/).

- **PyTennessee · 2020:** [Managing Serverless Architecture at Scale](https://mottaquikarim.github.io/WEBSITE2/pytn/) · [Take it to the LIMIT! Lessons Learned After 2 Years of Serverless in Production](https://speakerdeck.com/mottaquikarim/take-it-to-the-limit-lessons-learned-after-2-years-of-serverless-in-production).

- **General Assembly Instructor Summit · 2019:** [Hype Driven Learning, presentation slides](https://docs.google.com/presentation/d/1Mtv1yR3zBIFK_NVz4x0UG4agvc8Nawo2NmvqkMiAHrQ/edit).

- [Speaker Deck archive](https://speakerdeck.com/mottaquikarim).

**Baruch College, CUNY.** Former adjunct lecturer, Paul H. Chook Department of Information Systems and Statistics, where I taught graduate-level information systems and big data. [Faculty profile](https://www.baruch.cuny.edu/profiles/faculty/Mottaqui-Karim) · [Independent student reviews](https://www.ratemyprofessors.com/professor/2637751).

**General Assembly.** Former front-end and JavaScript instructor. [Official New York catalog, page 37](https://ga-core.s3.amazonaws.com/cms/files/files/000/005/310/original/2022_NY_Catalog_-v7v1.pdf#page=37) · [open curriculum and starter code](https://github.com/FEWDMaterials).

## Selected technical writing

These are original articles rather than press mentions; they provide deeper context on the projects, systems and mathematical ideas above.

- [You might not be using json.Decoder correctly in Golang](https://mottaquikarim.github.io/dev/posts/you-might-not-be-using-json-decoder-correctly-in-golang/)

- [Extending SimpleNamespace for nested dictionaries](https://dev.to/taqkarim/extending-simplenamespace-for-nested-dictionaries-58e8)

- [Hacking Python with spells from Harry Potter](https://mottaquikarim.github.io/dev/posts/hacking-python-with-spells-from-harry-potter/)

- [Extending Python's built-in C modules](https://mottaquikarim.github.io/dev/posts/extending-pythons-builtin-c-modules/)

- [A hack for transferring cross-domain localStorage data](https://mottaquikarim.github.io/dev/posts/a-hack-for-transferring-cross-domain-localstorage-data/)

- [Hacking the COVID appointment queue](https://mottaquikarim.github.io/dev/posts/hacking-the-covid-appointment-queue/)

- [Generating Pythagorean triples](https://mottaquikarim.github.io/dev/posts/novel-algorithm-for-generating-pythagorean-triples/)

- [Proving the squaring numbers ending in 5 trick](https://mottaquikarim.github.io/dev/posts/proving-the-squaring-numbers-ending-in-5-trick/)
