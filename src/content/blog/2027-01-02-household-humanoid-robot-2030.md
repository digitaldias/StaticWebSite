---
title: "Dear robot makers: here's what I expect before 2030"
date: 2027-01-02
draft: false
description: "Household humanoid robot wish list for 2030: stairs, laundry, a fridge inventory I own, and one test. Can any robot change a duvet cover?"
excerpt: "Four humanoid robots, one stairwell, and a test I haven't seen anyone pass: changing a king-size duvet cover with no help. What I expect from a household robot before 2030."
tldr: "No household humanoid is a finished appliance yet, and the demos skip the hard parts: stairs with a load, a full laundry loop, and changing bedding from start to finish. I expect stairs, laundry, a fridge inventory I run myself, an open developer API, local data and published failure rates before 2030. The bedsheet test is my benchmark for all of it."
categories: ["AI"]
tags: ["Humanoid robots", "Figure 03", "1X NEO", "Sunday Memo", "Unitree G1", "Home automation"]
author: "Pedro Dias"
featuredImage: "/images/blog/2027-01-02-household-humanoid-robot-2030/featured.jpg"
featuredAlt: "A white humanoid robot with a round head stands beside a bed in a pale blue bedroom, holding the corners of a crumpled duvet that is not yet in its cover, with a staircase visible through the open door"
imageCredit: "© Pedro Dias"
---

Two Figure robots reset a bedroom in under two minutes. They opened doors, hung clothes, closed a book, took out the trash, and together made the bed. Figure [published the video](https://www.figure.ai/news/helix-02-bedroom-tidy) and says that, to its knowledge, it is the first time one learned network has coordinated two humanoids.

I watched it twice. Then I counted what they didn't do. Nobody took off a duvet cover. Nobody touched a fitted sheet. The bed was already a bed, and the robots tidied it.

I'm a software architect in Norway, I live in a house with stairs, and I have a budget for an expensive household robot if it delivers. I'm excited about humanoids and increasingly skeptical of demos. So this is my list, addressed to the people building them. Everything about products is as of 2 January 2027.

## Household humanoid robots in January 2027: four I'm watching

None of the four is a finished household appliance. Each has its own catch.

### Figure 03

Figure 03 is my favorite, and you can't order one for your home. Figure built it for the household, with [washable soft goods, wireless charging and fingertip sensors that register three grams of pressure](https://www.figure.ai/news/introducing-figure-03). Its Helix 2.5 model tidied rooms, folded towels and made beds in [30 Bay Area homes with no data collected in them beforehand](https://www.figure.ai/news/helix-2-5-zero-shot-30-home-generalization). Figure reports 56% success on those zero-shot trials, counting a trial only when the whole task was done.

That is Figure's own blind evaluation, and it also means 44% of trials failed. I found no price, order page or home delivery date on figure.ai, and no public SDK. Production goes to [research, data collection, housework efforts and commercial use-case development](https://www.figure.ai/news/ramping-figure-03-production). My concerns: availability, reliability, developer access, privacy, and no consumer test in real homes that I found.

### 1X NEO

NEO is the only one of the four where I found a published price for a home robot, and 1X has [roots in Norway](https://www.1x.tech/about). It launched at [$20,000, or $499 a month with a six-month minimum](https://daringfireball.net/linked/2025/10/31/stern-1x-neo). According to 1X's [FAQ](https://www.1x.tech/neo), US deliveries began in 2026 with friends and family, developers follow in 2027, then everyone, and international customers come later. For Norway that is no date.

1X says NEO works autonomously by default. For harder tasks, [Road to VR reported in October 2025](https://roadtovr.com/helper-robot-neo-vr-telepresence/) that 1X staff in VR headsets would take over during user-scheduled "Expert Mode" sessions. 1X's [December 2026 release notes](https://www.1x.tech/neo) list a VR teleoperation client for users only, not remote operators. In Joanna Stern's launch test, as quoted by Daring Fireball, a human-operated NEO nearly toppled closing a dishwasher and took two minutes to fold a shirt. My questions are how much runs on its own, who sees my home, and what I can extend. NEO has an answer to the last one: an early-access SDK.

### Sunday Memo

Memo is the most modest of the four, and Sunday publishes numbers. In its [beta report](https://www.sunday.ai/blog/beta), Memo handled 1,860 garments across 121 folding missions in real homes. It ran without teleoperator control for 99.8% of task time, and the interventions averaged under three minutes.

Those are vendor numbers. Memo also rolls on wheels, and for my house that ends the conversation. In a single-story home I'd take that trade too: wheels are stable and cheap to keep upright.

### Unitree G1

The G1 is the one I could order today, and it is a robot platform, not a housekeeper. [It starts at $13.5K](https://www.unitree.com/g1). In Unitree's spec table, secondary development is not part of that base model, and the EDU version is "contact sales". The hands matter for delicate work: the Dex3-1 has three fingers with optional tactile arrays, and the [Dex5-1](https://www.unitree.com/Dex5-1) has 94 tactile sensors per hand in its P version.

{{< img src="/images/blog/2027-01-02-household-humanoid-robot-2030/unitree-g1.jpg" alt="A silver humanoid robot with a black head walks across a bright stage beside a small robot dog, in front of a large screen showing green cliffs" caption="A Unitree G1 on stage at Japan Mobility Show 2025, Tokyo." credit="Photo: RuinDig/Yuki Uchida, CC BY 4.0, via Wikimedia Commons" >}}

The [SDK is on GitHub](https://github.com/unitreerobotics/unitree_sdk2) under a BSD-3 license, and the hardware is excellent. Neither makes a robot know how to run a household. I don't want to spend years teaching it to load a washing machine.

## Stairs: my non-negotiable

A robot that can't use my stairs works on one floor of my house. Figure says stairs, ramps and uneven terrain used to need [hand-tuned mode switches and operator intervention](https://www.figure.ai/news/ramping-figure-03-production), and its new camera-based controller has stair traversal as the first use case. 1X says an [important reason for legs in the home is stairs](https://www.1x.tech/discover/redwood-mobility) and describes a stair mode in its walking controller. Memo is on wheels.

Stairs with empty hands are a locomotion problem. Stairs with a full laundry basket and no free hand for the rail are a planning problem. I expect the robot to carry things between floors, open the doors on the way, and step around what a household leaves on the floor. I won't redesign the house around it, so no ramps and no markers on the walls.

## Laundry: folding is the easy part

Folding is the step with published numbers, and the steps around it are where the work is. Figure says [towels are deformable, shift shape and tangle](https://www.figure.ai/news/helix-learns-to-fold-laundry), and that Helix folded them autonomously. Memo sorts more than 20 garment types into piles.

I want the whole loop. Collect the dirty clothes from every room, load the washing machine, unload it, fold, and put each item in the right drawer on the right floor. Every hand-off between those steps is a place where a robot can stall and call me.

## The bedsheet test: changing my bedding

Changing my bedding is my benchmark for a household robot, and I haven't seen anyone show it. A backflip is impressive, and it lasts a second in a padded room. A king-size duvet cover is a twenty-minute argument between an adult and a piece of fabric. Anyone who has ended up inside one knows who usually wins.

Cloth has no fixed shape. It folds over itself and hides its own corners. A fitted sheet needs four elastic corners stretched over a mattress. A duvet has to go into a fabric tube you can't see into, with both inside corners found and lined up, and the whole thing is wider than a robot's reach. Here is the full job, the one I'd use to judge any demo:

```text
Walk upstairs to the bedroom.
Remove the old duvet cover.
Remove the fitted sheet.
Remove the pillowcases.
Carry the dirty bedding to the laundry.
Retrieve clean bedding from storage.
Put a fresh fitted sheet on the mattress.
Insert the duvet into a clean duvet cover.
Put on the clean pillowcases.
Make the bed properly.
Do all of it without human help.
```

Figure's bed-making test counts a pass when [both pillows and the comforter corners are at the top of the bed and the comforter is pulled smooth](https://www.figure.ai/news/helix-2-5-zero-shot-30-home-generalization). That is tidying. It is a real skill, and it is step ten of eleven.

I don't mind if the job takes two hours. I'm at work. I mind if the robot calls me.

## Groceries and the fridge: my software keeps the inventory

I want to put the bags on the counter, say "Put these away," and have the robot recognize every product and shelve it in the right cupboard, drawer or fridge shelf. It should read the dates and tell best-before, which is about quality, from use-by, which is about safety. It should flag what is about to expire and ask before it throws out anything questionable.

The inventory should be continuous. Milk and butter get tracked, the shopping list updates, and the robot remembers where things belong. It shouldn't rebuild the picture from scratch each time I ask. I can keep that database myself. So the robot handles the physical work and sends events like "milk placed on shelf two, expires 14 January." My software decides what that means.

## Cleaning and cooking: a lower bar

I don't want a separate robot for every chore. One robot should vacuum, wipe surfaces, tidy rooms and deal with ordinary clutter, using the tools the house already has where that is practical.

Cooking gets a lower bar. Breakfast, sandwiches, a simple meal and cleaning up afterward are reasonable. Heat and knives are a safety problem, and 1X [restricts NEO's cooking at first](https://www.1x.tech/neo). That's the right call, and I'd take cold food first.

## A developer platform: the robot does hands

I expect a documented API, not a mobile app and a promise. That means HTTP endpoints, MCP or an equivalent tool-calling mechanism, local network integration, event notifications, custom workflows, persistent household preferences, and hooks into Home Assistant and my own databases.

Today the closest is NEO. Its [early-access SDK](https://www.1x.tech/neo) (v0.0.64, Linux x86_64) has 49 C++ endpoints covering telemetry, tactile feedback, raw video frames and programmatic task assignment. That isn't HTTP and MCP, and I like that it exists. Unitree's SDK is open, but developing on the robot takes the EDU version. I found no developer platform from Figure or Sunday.

## Privacy: local inference isn't local data

A robot with cameras and microphones is walking through my home, so privacy is a design requirement. I expect local processing where practical, household data on my own servers, cloud dependencies listed in plain words, control over retention, and a software-update policy I can read.

Running the model on the robot, like [running a local LLM on your own PC](/blog/2026-04-06-local-llms-are-not-there-yet/), answers where the thinking happens. It doesn't answer where the pictures go. Telemetry, fleet-learning uploads, remote support and update channels all move data out. NEO has 5G, so my router isn't the only gate. Its FAQ says [limited sensor data may be sent to 1X's servers in autonomous mode and isn't stored](https://www.1x.tech/neo), and that I can opt out of sharing data for improvement.

Remote human access needs a rule of its own. In October 2025, Road to VR described NEO's Expert Mode as sessions the owner schedules, with no-go zones and, potentially, blurring of people. I accept that as a rescue I approve and can see. I don't accept it as a default I discover later.

## Reliability: publish the failures

Reliability is the center of this post, and it is where I want independent evidence. A research prototype shows what might work. A beta shows what works for people who volunteered. An appliance works for someone who never read the manual. By that scale, none of the four is an appliance.

Figure and Sunday deserve credit for publishing numbers. Both are vendor-run. 56% is a good research result and a poor dishwasher. Sunday's 99.8% measures time without a teleoperator, not folds done right.

I want unedited demonstrations, real homes instead of staged labs, independent reviews, long-term ownership reports, published success rates with the failures listed, and a robot that runs without supervision. For NEO, Memo and Figure, the independent eyewitness reports I found are Stern's NEO test at launch and [TIME's Billy Perrigo at Figure's headquarters](https://time.com/7325486/figure-ai-humanoid-robot/), where a robot dropped laundry. I found none for Memo.

## Before 2030: what's realistic

Most of this list is achievable before 2030, and the bedding is the part I doubt. I can't know the future, so I sorted it into four buckets. The last three are my bets, not evidence. I wrote before that [a model choice is a bet](/blog/2026-11-05-model-choice-is-a-bet/), and a robot choice is one too.

- **Demonstrated:** folding towels and garments, tidying rooms, making the top layer of a bed, and zero-shot work in 30 homes at 56%.
- **Achievable by 2030:** stairs with a load, the full laundry loop in a house built for humans, a fridge inventory through my own software (perception is the hard part, not manipulation), and a real developer API. The API is a choice, not a research problem.
- **Major research:** fitted sheets and duvet covers, and taking 56% to something I'd stop watching.
- **Unlikely soon:** cooking with heat and knives, unsupervised, and a Norwegian delivery with local service.

## The bigger point: a robot that owns the chore

An impressive humanoid moves like a human. A useful household assistant takes responsibility for a whole chore, from dirty sheets to a made bed, and tells me when it's done. The second one gives me back time.

A robot that needs me to watch it, rescue it and reconfigure it has moved the work. I don't want to be its full-time supervisor or its technician. I'm happy to build the inventory system. I don't want to teach it to fold.

## Call me when it changes my duvet cover

Dear robot makers: keep working on the backflips if you must. But call me when your robot can change my duvet cover. Upstairs. King size. No help.

I'll put the kettle on.

## FAQ

### Can I buy a household humanoid robot in Norway today?

No. Figure has no home price or order page that I could find. 1X plans international deliveries after US developers, Sunday picks beta families from a waitlist, and Unitree's G1 ships without household skills.

### Why are stairs non-negotiable?

The bedsheet job starts with walking upstairs. A robot that stops at the bottom step can't do the job I care about.

### Is teleoperation a deal breaker?

No, as a rescue that I approve and can see. Yes, as a hidden default.
