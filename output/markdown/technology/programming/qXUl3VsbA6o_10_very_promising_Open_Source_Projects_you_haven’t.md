---
title: "10 very promising Open Source Projects you haven’t heard of"
channel: "Fireship"
video_id: "qXUl3VsbA6o"
url: "https://www.youtube.com/watch?v=qXUl3VsbA6o"
duration: "5:39"
published: "2022-03-21"
liked_at: "2022-03-22"
category: "technology"
subcategory: "programming"
tags: ["open-source", "programming", "web-development", "software-libraries", "development-tools", "productivity", "cost-savings", "technology-trends"]
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-01-29T19:59:45"
---

# 10 very promising Open Source Projects you haven’t heard of

**Channel**: Fireship
**Duration**: 5:39
**Published**: 2022-03-21

[Watch on YouTube](https://www.youtube.com/watch?v=qXUl3VsbA6o)


## Summary

The video showcases 10 promising open-source software projects that the host believes can help developers build faster, better-looking, and less expensive applications.


## Key Takeaways


- Open-source software can provide powerful and free tools for developers to leverage in their projects

- The video highlights lesser-known open-source libraries and tools that can simplify common development challenges like authentication, search, and UI building

- The host emphasizes that using open-source software can help reduce development costs and speed up the process of building applications




## Topics


- Open-source software and libraries

- Tools and frameworks for web development

- Streamlining application development




## Tags


`open-source` 

`programming` 

`web-development` 

`software-libraries` 

`development-tools` 

`productivity` 

`cost-savings` 

`technology-trends`




## Transcripts



### Elevenlabs Api


*Speakers detected: 2*




**Speaker 0** (0.7s): I   just   discovered   a   way   to   build   a   billion-dollar   startup   entirely   from   free   open   source   software   from   the   most   talented   programmers   in   the   world   (record scratching)   Actually,   everybody   knows   that   already.   Like,   why   pay   an   engineer   when   you   can   just   use   their   stuff   for   free   on   GitHub?   In   today's   video,   we're   going   to   cheat   off   the   smart   kids'   homework   and   look   at   some   of   the   coolest   open   source   libraries   that   you've   never   heard   of,   tools   that   will   make   your   apps   faster,   better   looking,   and   less   expensive   to   run.   You'll   ask   yourself,   "What   the   f-   (beep) ?   How   have   I   not   been   using   that   already?"   And   that   brings   us   to   library   number   one,   the   fu-   (beep)   Normally,   when   you   type   a   command   into   the   terminal   and   make   a   typo,   you   just   say,   "F-   (beep) "   in   your   head   and   then   retype   the   command   from   scratch.   The   f-   (beep)   makes   this   process   much   more   intuitive,   allowing   you   to   simply   type   f-   (beep)   into   the   terminal,   then   it   will   attempt   to   reformat   your   command   automatically.   To   be   honest,   it's   pretty   f-   (beep)   useful.   Here's   a   problem   that   anybody   who's   ever   built   a   website   has   faced,   it's   too   slow.   Even   if   you   work   really   hard   to   create   a   tiny   JavaScript   bundle,   the   product   manager   will   eventually   tell   you   to   add   a   bunch   of   other   junk   like   Mixpanel,   Intercom,   and   Google   Analytics.   These   third-party   scripts   clog   up   the   main   thread   and   will   make   your   app   slow   no   matter   what.   Luckily,   there's   an   open   source   library   called   Partytown   that   can   run   third-party   scripts   from   a   web   worker.   JavaScript   is   single   threaded,   but   modern   browsers   allow   you   to   run   background   jobs   via   web   workers.   Partytown   will   offload   any   scripts   that   don't   deal   directly   with   the   UI   into   a   web   worker.   And   that   means   the   only   thing   on   the   main   thread   is   your   UI,   which   leads   to   a   faster,   more   responsive   website.   Another   problem   that   every   app   developer   will   need   to   solve   is   user   authentication.   Firebase   is   great,   but   it's   somewhat   feature   limited.   Auth0   is   great,   but   it's   expensive.   And   that   brings   us   to   Supertokens,   which   is   an   open   source   authentication   solution.   It   provides   SDKs   for   runtimes   like   Node   and   Python,   allowing   you   to   quickly   self-host   a   fully-featured   authentication   system,   with   support   for   Oauth   providers,   passwordless   login,   but   most   importantly,   it   deals   with   session   management   and   security.   Pretty   cool,   but   it's   got   nothin'   on   this   next   one.   HiMom   is   a   blazingly   fast   JavaScript   library   that   can   say   hi   to   your   mom   in   record   time.   Here's   a   pro   tip   if   you're   building   an   open   source   library.   Make   sure   that   the   readme   includes   phrases   like   blazingly   fast,   bleeding   edge,   holistic   approach,   and   game-changing,   because   they   make   your   library   better,   the   same   way   putting   flame   stickers   on   a   car   makes   it   go   faster.   Next   up,   we   have   a   two-for-one.   Many   businesses   out   there   need   to   build   their   own   full-tech   search   engine,   either   for   internal   data   or   to   build   a   search   engine   for   their   customers.   You   could   go   with   Elasticsearch,   but   it's   expensive   and   complicated   if   you   self-host.   There   are   two   very   promising   open   source   alternatives.   One   is   MeleeSearch,   implemented   in   Rust,   and   the   other   is   Zinc,   implemented   in   Go.   Both   provide   a   fast,   simplified   way   to   build   your   own   search   engine.   Now,   our   next   library,   TRCP,   TPRC,   tRPC,   is   exceptionally   cool,   but   a   little   harder   to   explain.   If   you're   building   an   API   today,   there   are   two   main   approaches,   REST   and   GraphQL.   I   won't   go   into   the   differences   right   now,   although   I   do   have   videos   for   that,   but   there's   another   less   talked   about   approach   called   RPC,   or   remote   procedure   call.   And   basically,   it's   just   a   URL   on   a   server,   but   unlike   REST   that   corresponds   to   an   entity,   it   corresponds   to   a   function   that   you   want   to   run   on   a   server.   This   approach   actually   makes   a   ton   of   sense   for   many   modern   applications.   tRPC   allows   you   to   build   entirely   type-safe   APIs   without   the   need   for   schemas   or   code   generation   like   you   would   with   GraphQL.   Overall,   I   think   it   has   the   potential   to   fundamentally   simplify   the   way   we   build   full   stack   web   applications.   Speaking   of   simplification,   one   company   that   has   simplified   the   modern   database   is   Airtable.   The   only   problem   is   that   you   have   to   pay   a   company   to   use   it.   If   only   there   was   an   open   source   alternative.   NocoDB   does   exactly   that.   It's   an   open   source   Airtable   that   can   be   built   on   top   of   your   own   MySQL   or   PostgreSQL   database.   In   other   words,   it's   an   open   source,   no   code   database   or   smart   spreadsheet.   As   a   developer,   another   piece   of   software   you   may   want   to   replace   is   Postman,   your   HTTP   client.   An   awesome   open   source   alternative   is   Hopscotch,   which   is   built   with   Vue.js   and   TypeScript   entirely   as   a   progressive   web   app.   Not   only   is   it   open   source,   but   you   can   go   use   it   in   the   browser   right   now   at   hopscotch.io   and   then   install   it   as   a   PWA   on   your   desktop.   And   now   it   runs   in   a   native   window   and   allows   you   to   interact   with   your   file   system.   Now,   if   you've   ever   coded   in   Python,   then   tried   JavaScript   later,   you   might   be   shocked   at   how   difficult   it   is   to   work   with   multi-dimensional   arrays.


**Speaker 1** (242.1s): What   is   this?


**Speaker 0** (243.4s): In   Python,   we   have   libraries   like   pandas   that   can   do   all   kinds   of   useful   stuff   to   an   array   or   dataframe.   Not   many   people   realize   that   there's   a   library   called   Danfo.js   that   is   inspired   by   pandas   and   can   do   many   of   the   things   you   know   and   love,   like   read   a   CSV   file   and   process   the   data   within   it   before   it   gets   sent   to   a   machine   learning   library   like   TensorFlow.   That's   pretty   useful,   but   the   hardest   thing   in   front   end   web   development   is   making   your   website   look   good.   There's   a   million   different   tools   out   there   that   can   help   you   do   that,   but   one   I've   been   really   loving   recently   for   React   is   Mantine.   Not   only   does   it   have   a   bunch   of   well-crafted   UI   components,   like   this   nice-looking   timeline,   but   it   also   has   a   bunch   of   built-in   hooks   that   handle   many   of   the   annoying   things   that   you'll   come   across   when   building   a   web   app,   like   debouncing   an   input   or   paginating   a   collection   of   items.   On   top   of   that,   it   has   optional   packages   for   a   notification   system,   rich   text   editor,   and   a   drop   zone   for   file   uploads.   It's   so   awesome   that   we   use   it   in   one   of   the   demo   apps   in   the   full   React   course   on   Fireship.io.   Check   it   out   if   you   want   to   build   a   serious   app   with   React.   Now,   the   problem   with   all   the   libraries   that   we've   looked   at   so   far   is   that   they   require   you   to   know   how   to   write   some   code.   If   you   have   an   idea   for   a   full   stack   application,   but   want   to   skip   the   whole   learn-to-code   part,   an   open   source   tool   to   check   out   is   Amplication.   It's   a   tool   that   can   automatically   generate   both   your   front   end   and   back   end   code   based   on   relationships   to   data   models   in   a   database   that   you   can   manage   visually.   The   back   end   is   built   with   other   open   source   tools   like   Node,   NestJS,   and   Prisma,   while   the   front   end   is   based   on   React.   Even   if   you   do   know   how   to   code,   this   is   a   tool   that   can   speed   up   your   workflow.   And   that   gives   you   10   new   open   source   libraries   to   try   out   in   your   next   project.   Hit   the   like   button   and   subscribe.   Thanks   for   watching,   and   I   will   see   you   in   the   next   one.




---


### Whisper Local



I just discovered a way to build a billion-dollar startup entirely from free open-source software from the most talented programmers in the world. Actually, everybody knows that already. Like YPAN Engineer, when you can just use their stuff for free on GitHub. In today's video, we're going to cheat off the smart kid's homework and look at some of the coolest open-source libraries that you've never heard of, tools that will make your apps faster, better looking, and less expensive to run. You'll ask yourself, what the fuck, how have I not been using that already? And that brings us to library number one, the fuck, normally when you type a command into the terminal and make a typo, you just say fuck in your head and then retype the command from scratch. The fuck makes this process much more intuitive, allowing you to simply type fuck into the terminal, then it will attempt to reformat your command automatically. To be honest, it's pretty fucking useful. Here's a problem that anybody who's ever built a website is faced. It's too slow. Even if you work really hard to create a tiny JavaScript bundle, the product manager will eventually tell you to add a bunch of other junk like mixed panel, intercom, and Google Analytics. These third-party scripts clog up the main thread and will make your apps slow no matter what. Luckily, there's an open-source library called Party Town that can run third-party scripts from a web worker. Jawless script is single-threaded, but modern browsers allow you to run background jobs via web workers. Party Town will offload any scripts that don't deal directly with the UI into a web worker, and that means the only thing on the main thread is your UI, which leads to a faster and more responsive website. Another problem that every app developer will need to solve is user authentication. Firebase is great, but it's somewhat feature-limited. Auth0 is great, but it's expensive, and that brings us to Super Tokens, which is an open-source authentication solution. It provides SDKs for runtimes like Node and Python, allowing you to quickly self-host a fully-featured authentication system. With support for OAuth providers, passwordless login, but most importantly, it deals with session management and security. Pretty cool, but it's got nothing on this next one. Highmom is a blazingly fast JavaScript library that can say hi to your mom in record time. Here's a pro tip if you're building an open-source library. Make sure that the readme includes phrases like blazingly fast, bleeding edge, holistic approach, and game-changing, because they make your library better, the same way putting flame stickers on a car makes it go faster. Next up, we have a two-for-one. Many businesses out there need to build their own full-tech search engine, either for internal data or to build a search engine for their customers. You could go with a elastic search, but it's expensive, and complicated if you self-host. There are two very promising open-source alternatives. One is melee search, implemented in rust, and the other is zinc, implemented in go. Both provide a fast, simplified way to build your own search engine. Now our next library, TRCP, TPRC, TRPC, is exceptionally cool, but a little harder to explain. If you're building an API today, there are two main approaches. Rest and GraphQL. I won't go into the differences right now, although I do have videos for that, but there's another less talked-about approach called RPC or Remote Procedure Call. And basically, it's just a URL on a server, but unlike rest that corresponds to an entity, it corresponds to a function that you want to run on the server. This approach actually makes a ton of sense for many modern applications. TRPC allows you to build entirely type-safe APIs without the need for schemas or code generation like you would with GraphQL. Overall, I think it has the potential to fundamentally simplify the way we build full-stack web applications. Speaking of simplification. One company that has simplified the modern database is AirTable. The only problem is that you have to pay a company to use it. If only there was an open-source alternative. NocoDB does exactly that. It's an open-source AirTable that can be built on top of your own MySQL or Postgres database. In other words, it's an open-source Noco database or smart spreadsheet. As a developer, another piece of software you may want to replace is Postman, your HTTP client. An awesome open-source alternative is Hopscotch, which is built with VJS and TypeScript entirely as a progressive web app. Not only is it open-source, but you can go use it in the browser right now at Hopscotch.io and then install it as a PWA on your desktop. And now it runs in a native window and allows you to interact with your file system. Now if you've ever coded in Python, then try JavaScript later. You might be shocked at how difficult it is to work with multidimensional arrays. What is this? In Python, we have libraries like pandas that can do all kinds of useful stuff to an array or data frame. Not many people realize that there's a library called DanFoJS that is inspired by pandas and can do many of the things you know and love, like read a CSV file and process the data within it before it gets sent to a machine learning library like TensorFlow. That's pretty useful, but the hardest thing in front of web development is making your website look good. There's a million different tools out there that can help you do that, but one I've been really loving recently for React is Manteen. Not only does it have a bunch of well-crafted UI components like this nice-looking timeline, but it also has a bunch of built-in hooks that handle many of the annoying things that you'll come across when building a web app, like debouncing an input or paginating a collection of items. On top of that, it has optional packages for a notification system, rich text editor, and a drop zone for file uploads. It's so awesome that we use it in one of the demo apps in the full React course on FireShipIO. Check it out if you want to build a serious app with React. Now the problem with all the libraries that we've looked at so far is that they require you to know how to write some code. If you have an idea for a full stack application, but want to skip the whole learned-to-code part, an open-source tool to check out is Application. It's a tool that can automatically generate both your front-end and back-end code based on relationships to data models in a database that you can manage visually. The back-end is built with other open-source tools like Node, Nest, JS, and Prisma, while the front-end is based on React. Even if you do know how to code, this is a tool that can speed up your workflow, and that gives you 10 new open-source libraries to try out in your next project. Hit the like button and subscribe. Thanks for watching, and I will see you in the next one.


---


