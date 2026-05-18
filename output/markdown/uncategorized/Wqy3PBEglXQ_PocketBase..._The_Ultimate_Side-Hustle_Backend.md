---
title: "PocketBase... The Ultimate Side-Hustle Backend?"
channel: "Fireship"
video_id: "Wqy3PBEglXQ"
url: "https://www.youtube.com/watch?v=Wqy3PBEglXQ"
duration: "3:31"
published: "2022-09-13"
liked_at: "2022-09-13"
category: "uncategorized"
subcategory: ""
tags: []
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-01-29T19:59:43"
---

# PocketBase... The Ultimate Side-Hustle Backend?

**Channel**: Fireship
**Duration**: 3:31
**Published**: 2022-09-13

[Watch on YouTube](https://www.youtube.com/watch?v=Wqy3PBEglXQ)



## Transcripts



### Elevenlabs Api


*Speakers detected: 1*




**Speaker 0** (0.1s): (Camera shutter sound effect)   (upbeat music plays)   It   is   September   13th,   2022   and   you're   watching   the   Code   Report.   Last   Friday,   I   made   a   video   about   Firebase   alternatives,   and   you   guys   were   quick   to   let   me   know   that   I   left   out   a   very   important   project   called   PocketBase.   Well,   I   tried   it   out   and   it   kind   of   blew   my   mind.   (electricity buzz sound effect)   (explosion sound effect)   (sirens sound effect)   As   soon   as   I   landed   on   the   homepage   and   saw   this   cool   proximity   hover   effect,   where   the   eyes   follow   your   cursor,   I   was   sold   on   it.   At   first   glance,   it   looks   very   similar   to   SupaBase,   something   with   a   real   time   relational   database,   authentication,   file   storage   and   so   on,   that's   built   entirely   with   open   source   software,   unlike   the   godfather,   Firebase,   which   requires   proprietary   Google   software.   It   looks   like   other   bases   at   first   glance,   but   it's   actually   very   different   under   the   hood.   And   I   think   it   has   the   potential   to   be   the   ultimate   side   project   backend.   Let's   go   ahead   and   compare   it   to   something   like   SupaBase.   The   first   thing   you'll   notice   is   that   it's   written   in   the   Go   programming   language   as   opposed   to   TypeScript   for   SupaBase.   That's   mostly   superficial,   but   things   in   Go   do   tend   to   be   faster.   It   also   uses   Svelte   for   its   admin   UI,   while   SupaBase   uses   React   and   Firebase   uses   Angular.   That's   totally   meaningless,   but   just   kind   of   interesting.   For   client   side   SDKs,   it   supports   JavaScript   and   Dart,   which   means   it's   usable   on   web,   desktop,   and   mobile.   What's   really   interesting   about   PocketBase   though   is   the   database.   Instead   of   something   like   Postgres   or   My   SQL,   it   directly   embeds   SQL   Lite   into   the   executable   and   runs   it   in   WAL   mode,   which   stands   for   Write   Ahead   Logging.   My   initial   thought   was,   you   can't   use   SQL   Lite   in   production,   but   actually   that's   a   misconception.   SQLite   is   an   underappreciated   option   for   small   to   medium-sized   projects.   Surprisingly,   in   WAL   mode,   it   actually   outperforms   other   relational   databases,   especially   in   a   read   heavy   app,   and   I'm   sure   it'll   work   perfectly   fine   for   your   side   project   that's   destined   to   fail.   But   in   the   off   chance   it   doesn't   fail,   you   might   be   wondering,   does   PocketBase   scale?   Because   the   database   is   embedded   into   the   runtime   itself,   it   can   only   scale   vertically.   This   differs   from   no   SQL   databases   like   Firestorm   that   you   sharding   to   scale   horizontally   to   an   infinite   number   of   machines.   When   scaling   vertically,   the   only   way   to   handle   more   traffic   is   to   use   a   bigger   computer.   As   the   app   grows,   you'll   need   to   add   more   CPU   and   more   RAM,   but   you   can   only   do   that   for   so   long.   Like,   the   biggest   computer   you   can   rent   on   AWS   has   128   CPU   cores   and   about   two   terabytes   of   RAM,   and   the   rent   is   about   the   same   as   a   Bay   Area   studio   apartment.   In   any   case,   scaling   vertically   will   work   for   99%   of   apps   out   there.   PocketBase   can   easily   handle   tens   of   thousands   of   concurrent   realtime   connections   on   a   single   $5   VM   on   DigitalOcean   or   something   like   that.   Which   brings   me   to   the   next   point,   PocketBase   is   entirely   self-hostable.   In   fact,   you   have   to   self-host   it,   whereas   most   people   using   SupaBase   are   using   its   fully   managed   25   bucks   a   month   service.   And   it's   also   been   criticized   for   being   extremely   difficult   to   self-host,   like   you've   got   eight   different   services   to   think   about   here   in   the   Docker   Compose.   If   anybody   here   is   self-hosting   SupaBase   in   production,   please   leave   a   comment   and   let   me   know   how   it   went   for   you.   What's   really   unique   about   PocketBase   is   that   it   results   in   a   single   executable,   which   makes   it   very   simple   to   deploy.   Another   important   difference   is   that   when   it   comes   to   backend   code,   you   can   just   extend   the   framework   directly   with   Go,   then   that   code   will   be   right   there   in   the   executable   right   next   to   your   database.   In   other   words,   you   build   a   monolith   as   opposed   to   a   bunch   of   different   microservices   that   run   on   fancy   edge   functions.   In   fact,   an   architecture   like   this   tends   to   be   faster   than   the   edge   when   data   fetching   is   involved,   as   I   proved   in   this   video   with   Flat   Earth   Science.   I   think   the   bottom   line   here   is   that   PocketBase   is   like   a   lightweight   SupaBase   alternative,   which   itself   is   the   open   source   Firebase   alternative,   which   itself   is   the   alternative   to   building   your   own   backend   from   scratch.   This   has   been   the   Code   Report.   Thanks   for   watching,   and   I   will   see   you   in   the   next   one.




---


### Whisper Local



It is September 13th, 2022, and you're watching the code report. Last Friday, I made a video about firebase alternatives, and you guys were quick to let me know that I left out a very important project called pocket base. Well, I tried it out, and it kind of blew my mind. As soon as I landed on the phone page and saw this cool proximity hover effect, where the eyes follow your cursor, I was sold on it. At first glance, it looks very similar to Superbase, something with a real-time relational database, authentication, file storage, and so on, that's built entirely with open-source software, unlike the Godfather Firebase, which requires proprietary Google software. It looks like other bases at first glance, but it's actually very different under the hood, and I think it has the potential to be the ultimate side project back end. Let's go ahead and compare it to something like Superbase. The first thing you'll notice is that it's written in the Go programming language, as opposed to TypeScript for Superbase. That's mostly superficial, but things in Go do tend to be faster. It also uses Svelte for its Admin UI, while Superbase uses React and Firebase uses Angular. That's totally meaningless, but just kind of interesting. For client-side SDKs, it supports JavaScript and Dart, which means it's usable on web, desktop, and mobile. What's really interesting about pocket base, though, is the database. Instead of something like Postgres or MySQL, it directly embeds SQL Lite into the executable and runs it in wall mode, which stands for right ahead logging. My initial thought was you can't use SQL Lite in production, but actually that's a misconception. SQL Lite is an underappreciated option for small to medium-sized projects. Surprisingly, in wall mode, it actually outperforms other relational databases, especially in a read-heavy app. And I'm sure it'll work perfectly fine for your side project that's destined to fail. But in the off-chance it doesn't fail, you might be wondering, does pocket base scale? Because the database is embedded into the runtime itself, it can only scale vertically. This differs from no SQL databases like Firestore that you're sharding to scale horizontally to an infinite number of machines. When scaling vertically, the only way to handle more traffic is to use a bigger computer. As the app grows, you'll need to add more CPU and more RAM, but you can only do that for so long. Like the biggest computer you can rent on AWS, as a 128 CPU cores, and about two terabytes of RAM. And the rent is about the same as a Bay Area studio apartment. In any case, scaling vertically will work for 99% of apps out there. Multi-base can easily handle tens of thousands of concurrent real-time connections on a single $5 VM on digital ocean or something like that, which brings me to the next point, pocket base is entirely self-hostable. In fact, you have to self-host it, whereas most people using super-base are using its fully-managed 25 bucks a month service. And it's also been criticized for being extremely difficult to self-host. Like you've got eight different services to think about here in the Docker Compose. If anybody here is self-hosting super-base in production, please leave a comment and let me know how it went for you. What's really unique about pocket base is that it results in a single executable, which makes it very simple to deploy. Another important difference is that when it comes to back end code, you can just extend the framework directly with Go. Then that code will be right there in the executable right next to your database. In other words, you build a monolith, as opposed to a bunch of different microservices that run on fancy edge functions. In fact, an architecture like this tends to be faster than the edge when data fetching is involved, as I proved in this video with Flat Earth Science. I think the bottom line here is that pocket base is like a lightweight super-base alternative, which itself is the open source firebase alternative, which itself is the alternative to building your own back end from scratch. This has been the code report, thanks for watching, and I will see you in the next one.


---


