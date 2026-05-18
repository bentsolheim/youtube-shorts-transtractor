---
title: "Cloudflare just slop forked Next.js…"
channel: "Fireship"
video_id: "abbeIUOCzmw"
url: "https://www.youtube.com/watch?v=abbeIUOCzmw"
duration: "5:17"
published: "2026-03-02"
liked_at: "2026-03-03"
category: "technology"
subcategory: "programming, web development"
tags: ["next.js", "vite", "cloudflare", "vercel", "web-development", "performance", "open-source", "react", "deployment", "framework"]
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-03-03T22:23:04"
---

# Cloudflare just slop forked Next.js…

**Channel**: Fireship
**Duration**: 5:17
**Published**: 2026-03-02

[Watch on YouTube](https://www.youtube.com/watch?v=abbeIUOCzmw)


## Summary

The video discusses a new open-source project called VNext, created by Cloudflare, which is a reimplementation of the Next.js framework built on Vite. This allows Next.js apps to be deployed on platforms outside of Vercel, the original creator of Next.js.


## Key Takeaways


- Cloudflare has created VNext, a Vite-based reimplementation of the Next.js framework

- VNext allows Next.js apps to be deployed on platforms other than Vercel

- VNext offers performance improvements over traditional Next.js, with faster build times and smaller bundle sizes

- The relationship between Vercel and Cloudflare has become somewhat adversarial over this project




## Topics


- Next.js framework

- Vite build tool

- Open-source project development

- Deployment and hosting platforms

- Performance optimization




## Tags


`next.js` 

`vite` 

`cloudflare` 

`vercel` 

`web-development` 

`performance` 

`open-source` 

`react` 

`deployment` 

`framework`




## Transcripts



### Elevenlabs Api


*Speakers detected: 1*




**Speaker 0** (0.1s): Throughout   history,   there   have   been   some   rivalries   that   have   shaped   our   lives   as   developers.   Rails   versus   Django,   SQL   versus   NoSQL,   web   components   versus   feeling   the   love   and   embrace   of   a   woman.   And   just   a   few   days   ago,   we   got   another   update   in   one   of   my   favorite   niche   tech   rivalries,   Vercel   versus   Cloudflare.   If   billionaires   passive-aggressively   having   a   downtime   measuring   contest   on   your   timeline   isn't   your   thing,   you   may   have   missed   that   Guillermo   from   Vercel   and   Matthew   from   Cloudflare   really   don't   like   each   other,   and   that   rivalry   got   amped   even   more   last   week   when   Cloudflare   released   VNext,   a   reimplementation   of   the   Next.js   API   built   on   Vite,   essentially   freeing   up   your   Next.js   app   to   be   deployed   anywhere.   In   this   video,   we'll   break   down   how   they   did   it,   what   it   may   mean   for   other   open   source   projects   in   the   future,   and   find   out   if   it   actually   works.   (bell ringing)   It   is   March   2,   2026   and   you're   watching   The   Code   Report.   Love   it   or   hate   it,   and   Next   is   still   the   most   popular   way   to   create   a   React   app.   But   despite   that,   historically,   its   biggest   weakness   has   had   nothing   to   do   with   its   API,   but   rather   its   lack   of   deployment   targets.   If   you   have   a   Next   app   and   you   want   to   deploy   it   on   Vercel,   cool.   Everything   will   work   nice,   since   Vercel   essentially   provides   a   bespoke   runtime   for   things   like   routing,   middleware,   ISR,   and   image   optimization.   But   if   you   have   a   Next   app   and   you   want   to   deploy   it   somewhere   not   on   Vercel,   like   Cloudflare   or   Netlify,   it   gets   a   little   trickier.   If   you've   had   this   constraint,   odds   are   you've   used   the   OpenNext   project   to   get   around   it.   The   way   OpenNext   works   is   it   takes   the   traditional   output   you   get   from   running   next   build   and   then   repackages   it   to   run   on   whichever   platform   you'd   like.   And   as   you   might   imagine,   this   process   of   needing   to   reverse   engineer   and   build   on   top   of   Next   output   is   fragile   and   prone   to   errors   as   the   build   output   changes   over   time.   And   so   the   crazy   folks   at   Cloudflare   got   together   and   thought,   "What   if   instead   of   building   on   top   of   the   output,   we   just   entirely   rebuilt   the   Next   framework   from   scratch   on   Vite?"   Now,   this   isn't   a   novel   idea,   and   it's   not   the   first   time   it's   been   tried.   Cloudflare   themselves   had   even   tried   it   in   the   past   and   failed.   And   so   what   makes   this   time   different?   Well,   obviously,   AI.   It   took   them   just   one   day   to   get   basic   SSR,   middleware,   server   actions,   and   streaming   to   work.   By   day   three,   they   were   able   to   deploy   two   Cloudflare   workers   with   full   client   hydration,   and   then   they   spent   the   rest   of   the   week   fixing   edge   cases,   expanding   the   test   suite,   and   bringing   API   coverage   up   to   94%   of   the   Next   API,   all   for   about   a   grand   total   of   $1,100   in   AI   tokens.   And   because   it's   built   on   Vite,   it   can   take   advantage   of   Vite's   architecture,   which   includes   Rolldown,   the   Rust-based   bundler,   for   improved   performance.   So   what   does   Vercel   think   about   all   this?   As   you   can   imagine,   they're   not   the   biggest   fans.   The   Vercel   CTO   tweeted   about   it   being   a,   quote,   "slop   fork,"   and   Guillermo   himself   tweeted   a   Cloudflare   to   Vercel   migration   guide   and   some   critical   vulnerabilities   that   they   found   in   the   project.   Those   vulnerabilities   make   it   feel   like   a   true   Next.js   clone,   but   since   I   know   you   don't   have   any   actual   users,   that   doesn't   matter.   So   let's   find   out   if   it   actually   works.   Here's   the   app   for   our   newsletter,   bytes.dev.   It's   a   pretty   generic   Next   app   that   allows   people   to   sign   up   for   the   newsletter   and   displays   an   archive   of   our   past   issues,   which   it   gets   from   disk.   We   also   have   an   endpoint   that   spits   back   HTML   that   we   can   paste   into   our   email   platform   for   sending.   And   for   basic   apps,   you   could   probably   just   install   VNext   and   swap   out   the   next   command   for   it   in   your   package.json   and   it   may   work.   But   for   this   one,   though,   we'll   need   some   refactoring   to   get   it   working   with   Vite.   But   thankfully,   Cloudflare   also   built   an   agent   skill   to   make   it   pretty   simple.   Since   I'm   using   Cursor,   I   can   install   it   with   this   command,   and   then   once   it's   installed,   the   agent   can   use   it   when   it   helps   migrate   the   project   to   VNext.   The   biggest   thing   to   look   out   for   is   compatibility   with   Vite.   So   for   example,   it'll   add   type   module   in   our   package.json   so   that   all   the   JS   files   in   the   project   will   be   treated   as   ES   modules,   and   it'll   refactor   any   JS   files   that   have   JSX   in   them   to   use   the   .jsx   extension,   since   it's   required   by   Vite.   And   my   favorite   part   is   when   it   says   it's   done,   even   though   half   the   app   is   still   broken.   But   after   some   follow-up   begging,   it   did   eventually   figure   it   out,   and   we   now   have   our   Next   app   running   entirely   on   Vite.   But   the   big   question   is,   was   it   worth   it   to   switch?   To   be   honest,   probably   not   yet.   Always   remember,   when   it   comes   to   bleeding-edge   software,   you're   the   one   who   bleeds.   Beyond   the   slop   narrative,   though,   I   think   the   more   interesting   part   is   how   great   Vite   is.   In   Cloudflare's   own   trust   me,   bro   benchmarks,   they   found   that   production   build   times   with   VNext   were   up   to   4.4   times   faster   than   Next,   and   the   client   bundle   size   was   57%   smaller,   both   almost   entirely   because   of   Vite   and   Rolldown.   And   in   my   own   I   probably   screwed   something   up,   so   don't   trust   me,   bro   benchmarks,   I   was   able   to   achieve   5x   faster   builds   on   the   Bytes   website   with   VNext.   Build   times   are   never   something   I   really   care   to   optimize,   so   I'm   not   going   to   ship   it   to   production,   but   it's   interesting   enough   that   I'll   check   back   on   the   project   in   a   few   months.   And   no   matter   how   much   code   agents   write   for   you,   you   still   need   to   understand   how   that   code   works   under   the   hood,   and   the   best   way   to   do   that   is   by   mastering   computer   science   fundamentals   with   Brilliant,   the   sponsor   of   today's   video.   I'd   highly   recommend   their   algorithmic   thinking   course,   where   you'll   learn   how   to   design   algorithms   from   first   principles   to   solve   classic   computer   science   problems.   The   best   part   was   learning   how   to   implement   greedy   optimizations,   which   are   built   to   make   the   locally   optimal   choice   at   each   step   in   order   to   reach   the   overall   global   optimum.   And   you'll   learn   all   these   techniques   by   solving   actual   problems   created   by   MIT   professors,   not   just   watching   videos.   Then   scan   the   QR   code   or   use   the   link   in   the   description   for   a   free   30-day   trial   and   20%   off   their   premium   subscription.   This   has   been   The   Code   Report.   (dramatic music)   Thanks   for   watching,   and   I   will   see   you   in   the   next   one.




---


### Whisper Local



Throughout history, there have been some rivalries that have shaped our lives as developers, rails versus Django, sequel versus no sequel, web components versus feeling the love and embrace of a woman. And just a few days ago, we got another update in one of my favorite niche tech rivalries, Versel versus Cloudflare. If billionaires pass aggressively having a downtime measuring contest on your timeline isn't your thing, you may have missed that Guillermo from Versel and Matthew from Cloudflare really don't like each other. And that rivalry got amped up even more last week when Cloudflare released VNext, a re-implementation of the next JS API built on V, essentially freeing up your next JS app to be deployed anywhere. In this video, we'll break down how they did it, what it may mean for other open source projects in the future, and find out if it actually works. It is March 2nd, 2026, and you're watching the code report. Love it or hate it, and next is still the most popular way to create a React app. But despite that, historically, its biggest weakness has had nothing to do with its API. But rather its lack of deployment targets. If you have a next app and you want to deploy it on Versel, cool. Everything will work nice since Versel essentially provides a bespoke runtime for things like routing, middleware, ISR, and image optimization. But if you have a next app and you want to deploy it somewhere not on Versel, like Cloudflare Netlify, it gets a little trickier. If you've had this constraint, odds are you've used the OpenNext project to get around it. The way OpenNext works is it takes the traditional output you get from running Next Build, and then repackages it to run on whichever platform you'd like. And as you might imagine, this process of needing to reverse engineer and build on top of next output is fragile and prone to errors as the build output changes over time. So the crazy folks at Cloudflare got together and thought, what if instead of building on top of the output, we just entirely rebuilt the next framework from scratch on V. Now this isn't a novel idea and it's not the first time it's been tried. Cloudflare themselves had even tried it in the past and failed. So what makes this time different? Well obviously AI. It took them just one day to get basic SSR, middleware, server actions, and streaming to work. By day three, they were able to deploy to Cloudflare workers with full client hydration, and then they spent the rest of the week fixing edge cases, expanding the test suite, and bringing API coverage up to 94% of the next API. All for about a grand total of $1,100 in AI tokens. And because it's built on V. It can take advantage of V. It's architecture, which includes roll down the Rust-based bundler for improved performance. So what does Versel think about all this? As you can imagine, they're not the biggest fans. The Versel CTO tweeted about it being a quote, slop fork, and Guillermo himself tweeted a Cloudflare to Versel migration guide and some critical vulnerabilities that they found in the project. Those vulnerabilities make it feel like a true next JS clone, but since I know you don't have any actual users, that doesn't matter. So let's find out if it actually works. Here's the app for our newsletter, bytes.deb. It's a pretty generic next app that allows people to sign up for the newsletter and displays an archive of our past issues, which it gets from disk. We also have an endpoint that spits back HTML that we can paste into our email platform for sending. Before basic apps, you could probably just install Vnext and swap out the next command for it in your package JSON, and it may work. But for this one though, we'll need some refactoring to get it working with V. Thankfully, Cloudflare also built an agent skill to make it pretty simple. Since I'm using cursor, I can install it with this command, and then once it's installed, the agent can use it when it helps migrate the project to Vnext. The biggest thing to look out for is compatibility with V. For example, it'll add type module in our package JSON so that all the JS files in the project will be treated as yes modules, and it'll refactor any JS files that have JSX in them to use the .jsx extension since it's required by V. And my favorite part is when it says it's done, even though half the app is still broken. But after some follow up begging, it did eventually figure it out, and we now have our next app running entirely on V. The big question is, was it worth it to switch? To be honest, probably not yet. Always remember, when it comes to bleeding edge software, you're the one who bleeds. It'd be on the slot narrative though, I think the more interesting part is how great V it is. In Cloudflare's own trust me bro benchmarks, they found that production build times with Vnext were up to 4.4 times faster than next, and the client bundle size was 57% smaller. But both almost entirely because of V. And in my own, I probably screwed something up so don't trust me bro benchmarks, I was able to achieve 5x faster builds on the bytes website with Vnext. Build times are never something I really care to optimize, so I'm not going to ship it to production, but it's interesting enough that I'll check back on the project in a few months. And no matter how much code agents write for you, you still need to understand how that code works under the hood, and the best way to do that is by mastering computer science fundamentals with Brilliant. The sponsor of today's video, I'd highly recommend their algorithmic thinking course where you'll learn how to design algorithms from first principles to solve classic computer science problems. The best part was learning how to implement greedy optimizations, which are built to make the locally optimal choice at each step in order to reach the overall global optimum. And you'll learn all these techniques by solving actual problems created by MIT professors. Not just watching videos, a scan the QR code or use the link in the description for a free 30-day trial and 20% off their premium subscription. If this has been the code report, thanks for watching and I will see you in the next one.


---


