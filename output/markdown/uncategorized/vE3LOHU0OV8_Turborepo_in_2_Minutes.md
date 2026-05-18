---
title: "Turborepo in 2 Minutes"
channel: "Vercel"
video_id: "vE3LOHU0OV8"
url: "https://www.youtube.com/watch?v=vE3LOHU0OV8"
duration: "1:56"
published: "2022-09-15"
liked_at: "2022-09-15"
category: "uncategorized"
subcategory: ""
tags: []
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-01-29T19:59:43"
---

# Turborepo in 2 Minutes

**Channel**: Vercel
**Duration**: 1:56
**Published**: 2022-09-15

[Watch on YouTube](https://www.youtube.com/watch?v=vE3LOHU0OV8)



## Transcripts



### Elevenlabs Api


*Speakers detected: 1*




**Speaker 0** (0.1s): Turbo   Repo   in   two   minutes   20.   Let's   go.   Turbo   Repo   understands   your   monorepo.   It   understands   that   packages   shared   needs   to   be   built   before   apps   web   and   apps   docs   can   be   built.   And   if   you   were   to   run   this   kind   of   using   a   normal   task   runner,   it   would   look   like   this.   You   would   run   all   the   lint   tasks   first,   then   all   of   the   build   tasks   first,   then   all   of   the   tests   afterwards.   Kind   of,   there's   no   way   to   schedule   this   better   here.   But   with   Turbo   Repo,   it   automatically   schedules   it   for   maximum   parallelization,   maximum   concurrency.   So   you   end   up   with,   like,   all   the   lints   and   tests   running   together   with   the   first   build,   and   then   the   second   build   runs   immediately   afterwards.   Turbo   Repo   also   never   does   the   same   work   twice.   So   if   you   run   a   build   and   it   looks   at   all   of   the,   like,   inputs   to   that   build,   you   know,   the   source   files,   the   environment   variables,   and   it   makes   a   hash   out   of   them.   If   it   doesn't   find   that   in   its   cache,   then   what   it   can   do   is   it   just   runs   the   build   and   then   stores   it   in   its   cache   for   later.   That   means   the   next   time   that   you   run   that   build   on   the   same   source   files,   the   same   environment   variables,   it   just   doesn't   do   the   build.   It   restores   what   it   had   from   the   cache,   meaning   you   get   these   crazy,   like,   80   millisecond   build   times   on   stuff   you've   already   built   before.   This   cache   is   pretty   cool   when   it's   local,   you   know,   when   it's   just   local   to   your   machine,   'cause   it   means   your   tests,   your   linting   will   run   faster,   but   it's   really   good   in   multiplayer   mode.   So   imagine   this   one   is   you,   this   one   is   your   colleague,   and   this   one   is   your   s-   your   CI,   for   instance,   on   Vercel.   Here,   they're   all   running   kind   of,   they've   all   got   to   run   the   same   build.   But   what   if   they   shared   the   same   remote   cache?   Well,   what   this   does   is   Turbo   Repo   allows   you   to   build   a   remote   cache,   and   it   ships   by   default   on   Vercel,   and   so   you   can   run   the   build   for   your   first   time   on   your   machine,   then   it   will   get   picked   up   by   the   colleague,   they'll   get   the   80   millisecond   build   time,   and   then   your   CI   will   too.   So   this   is   what   Turbo   Repo   does.   It   speeds   up   your   tasks   with   concurrency   and   makes   sure   you   never   need   to   do   the   same   work   twice




---


### Whisper Local



Turbo repo in two minutes 20. Let's go. Turbo repo understands your mono repo. It understands that packages shared needs to be built before apps, web and apps docs can be built. And if you were to run this kind of using a normal task run it would look like this. You would run all the lint tasks first, then all of the build tasks first, then all of the tests afterwards. There's no way to schedule this better here. But with Turbo repo, it automatically schedules it for maximum parallelization, maximum concurrency. So you end up with all the lint tests running together with the first build and the second build runs immediately afterwards. Turbo repo also never does the same work twice. So if you run a build and it looks at all of the inputs to that build, you know, the source files, the environment variables, and it makes a hash out of them. If it doesn't find that in its cache, then what it can do is it just runs the build and then stores it in its cache for later. That means the next time that you run that build on the same source files, the same environment variables, it just doesn't do the build. It restores what it had from the cache, meaning you get these crazy like 80 millisecond build times on stuff you've already built before. This cache is pretty cool when it's local, you know, when it's just local to your machine because it means your tests, your linting will run faster. But it's really good in multiplayer mode. So imagine this one is you, this one is your colleague, and this one is your, your CI, for instance, on Versel. Here, they're all running kind of, they've all got to run the same build. But what if they shared the same remote cache? Well, what this does is Turbo repo allows you to build a remote cache, and it ships by default on Versel. And so you can run the build for your first time on your machine, then it will get picked up by the colleague. They'll get the 80 millisecond build time, and then your CI will, too. So this is what Turbo repo does. It speeds up your tasks with concurrency, and make sure you never need to do the same work twice.


---


