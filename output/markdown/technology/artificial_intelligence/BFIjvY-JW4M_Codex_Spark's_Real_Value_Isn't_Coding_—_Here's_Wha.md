---
title: "Codex Spark's Real Value Isn't Coding — Here's What It Is"
channel: "Matt Maher"
video_id: "BFIjvY-JW4M"
url: "https://www.youtube.com/watch?v=BFIjvY-JW4M"
duration: "6:27"
published: "2026-02-14"
liked_at: "2026-02-14"
category: "technology"
subcategory: "artificial intelligence"
tags: ["codex", "codex spark", "openai", "language model", "artificial intelligence", "ai speed", "ai performance", "design tools", "productivity", "compound ai"]
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-02-20T13:41:08"
---

# Codex Spark's Real Value Isn't Coding — Here's What It Is

**Channel**: Matt Maher
**Duration**: 6:27
**Published**: 2026-02-14

[Watch on YouTube](https://www.youtube.com/watch?v=BFIjvY-JW4M)


## Summary

The video discusses the capabilities and potential use cases of Codex Spark, a faster but less capable variant of OpenAI's Codex language model. It is optimized for speed and known tasks rather than general intelligence.


## Key Takeaways


- Codex Spark is much faster than the regular Codex model, performing tasks up to 3 times faster.

- Codex Spark is not as capable as the full Codex model, struggling with more complex tasks and understanding.

- Codex Spark is well-suited for technical tasks on known surfaces, like design tools or spreadsheets, where its speed can provide a more responsive and interactive experience.

- Codex Spark is likely meant to be part of a compound AI setup, with a heavier model handling deeper thinking and Codex Spark handling the quick, mechanical work.




## Topics


- Codex Spark language model

- AI speed and performance

- AI-powered design and productivity tools

- Compound AI systems




## Tags


`codex` 

`codex spark` 

`openai` 

`language model` 

`artificial intelligence` 

`ai speed` 

`ai performance` 

`design tools` 

`productivity` 

`compound ai`




## Transcripts



### Elevenlabs Api


*Speakers detected: 1*




**Speaker 0** (0.1s): OpenAI   just   shipped   a   model   that   runs   at   a   thousand   tokens   per   second.   I   spent   an   hour   with   it   before   I   read   anything   about   it,   and   that   showed   me   this   is   a   preview   of   something   that   we   haven't   seen   before.   I'm   gonna   show   you   how   fast   it   is,   tell   you   what   I   found   when   I   pushed   it,   and   share   where   I   think   this   kind   of   speed   is   actually   headed.   But   first,   let's   take   a   look   at   that   speed.   Okay,   so   let's   see   a   little   bit   of   this   speed   side   by   side.   The   first   thing   we're   going   to   do   is   we're   gonna   take   a   look   at   standard   Codex   here,   the   normal   one.   Um,   this   is   us   changing   the   color   of   these   tabs.   So   we   kick   off   the   task,   and   this   goes   slow   enough   that   we're   gonna   kick   up   the   speed   by   six   times   on   the   left,   and   then   what   we're   gonna   do   is   show   you   Spark   on   the   bottom   starting   right   when   we   pulled   it   out.   They're   both   running   at   six   times   the   speed,   and   one   takes   a   minute   and   a   half,   and   the   other   takes   half   a   minute.   So,   let's   do   something   a   little   bit   different   and   allow   them   to   describe   an   architecture   so   they   have   to   kind   of   look   through   files.   On   the   left,   you'll   see   is   standard   Codex   on   extra   high.   We're   doing   that   at   three   times   speed.   It's   already   working.   Spark   on   the   right,   not   working   yet.   One   time   speed.   Not   yet.   Still   thinking   on   the   left.   Three   times   speed.   There   we   go.   Now,   this   is   a   result.   Admittedly,   your   mileage   may   vary   with   something   like   this.   So   here's   the   thing.   When   this   dropped,   all   I   knew   was   that   it   was   fast.   I   had   no   idea   about   the   context   window,   the   capabilities,   n-   none   of   that.   I   was   using   the   full   Codex   model   on   extra   high   four   minutes   before   this,   and   I   just   switched   over   and   started   using   this   Spark   model   instead   to   see   how   it   would   work.   And   it   lasted.   Unlike   a   micro   model   where   you   could   notice   immediately   that   you've   stepped   down,   Spark   kind   of   held   up.   It   wasn't   the   same   level.   Something   definitely   felt   off,   but   it   wasn't   quite   as   obvious.   I   genuinely   thought   I   might   be   looking   at   a   fully   capable   coding   model   that   just   happened   to   also   be   faster.   Then   after   about   an   hour,   things   started   getting   really   crunchy.   It   started   returning   the   kinds   of   errors   that   I'm   very   unaccustomed   to   seeing   these   days.   It   couldn't   take   in   screenshots,   and   at   one   point,   uh,   we   were   working   on   UI   and   it   kept   producing   the   same   reductive   pattern,   boxes   inside   of   boxes,   and   when   I   worked   with   it   to   try   to   break   out   of   that   pattern,   it   couldn't   work   its   way   out   of   its   own   presumptions.   So,   that's   when   I   went   and   read   about   it,   and   the   picture   got   a   lot   clearer.   So   as   we   saw   in   some   of   those   demos   that   we   were   running,   um,   it's   much,   much   faster,   not   surprisingly,   but   it's   also   not   nearly   as   capable,   and   thus   really   isn't   what   you   might   consider   a   coding   model.   In   fact,   in   many   cases   where   I   thought   it   might   be   very,   very   fast   in   these   demos,   it   was   just   as   slow   as   anything   else   because   going   through   and   understanding   the   entire   complex   system,   it   really   struggles   with.   Again,   if   it   understands   the   surface   area   and   it's   a   clear   understanding   of   how   to   make   that   change,   this   thing   can   be   lightning   fast.   But   you   start   putting   it   into   a   complex   system   and   it   really   starts   to   slow   down   and   hurt   a   little   bit,   and   that's   where   we   start   understanding   that   this   thing's   not   just   a   coding   model.   It's   got   kind   of   a   different   position.   So   Codex   Spark   is   a   smaller   variant   of   GPT-5.3   Codex   built   on   the   Cerebras   low-latency   hardware,   and   this   is   their   first   cooperation.   It's   got   128K   context,   text   only,   and   it's   free   during   the   research   preview,   so   that's   an   important   one.   There's   a   line   in   the   release   I   think   captures   it   perfectly.   They   say,   "It's   optimized   for   work   where   latency   matters   as   much   as   intelligence."   And   once   you   read   it   that   way,   everything   starts   to   click.   On   SUI   Bench,   Spark's   best   accuracy   is   about   51%,   which   is   where   regular   Codex   lands   on   its   lowest   effort,   so   it's   not   trying   to   be   the   smartest   model   in   the   room.   It's   trying   to   be   the   fastest,   and   that's   where   it   hit   me.   I   think   this   is   a   technical   model,   not   a   coding   model.   It's   brilliant   at   well-defined   operations   on   known   surfaces.   List   the   files,   find   the   biggest   one,   change   all   the   reds   to   greens,   filter   this   data,   those   kinds   of   things.   Technical   tasks   on   a   known   surface   area,   and   at   this   speed,   it   tears   through   them.   I   could   see   it   as   kind   of   the   quick   work   half   of   a   compound   setup   where   Spark   does   the   mechanical   work   and   a   heavier   model   does   the   deeper   thinking,   and   this   is   where   it   kind   of   gets   exciting.   So,   imagine   a   design   tool   like   Figma   or   something   like   that   with   this   kind   of   model   underneath   it.   You   say,   "Make   the   border   thicker,"   and   it   immediately   goes   thicker.   Try   12%   quarter   radius,   and   it   changes.   No,   actually   3%,   and   suddenly   you're   flow   editing   in   real   time   and   the   model   keeps   up   with   your   thinking   because   the   surface   area   is   so   known.   You   saw   how   fast   it   was   in   the   demo   in   some   of   these   things.   Now   imagine   that   inside   of   something   like   a   design   tool   or   a   spreadsheet   or   a   presentation.   That's   a   genuinely   different   experience,   and   Codex   Spark   shows   us   it's   coming.   It's   not   there   yet,   but   the   speed   is   here,   and   the   direction,   I   think,   is   clear.   And   in   the   announcement,   OpenAI   even   mentions   that   they   see   this   as   part   of   the   coding   model   of   the   future,   doing   the   quick   asks   for   the   fast   iteration   and   threading   out   for   longer,   harder   work   for   full   model   stuff,   and   really,   to   me,   that's   kind   of   exciting.   Oh,   yeah,   and   one   more   kind   of   nerdy   thing.   To   make   this   work,   OpenAI   moved   to   a   persistent   WebSocket   connection,   and   it   really   cut   the   overhead   very   dramatically,   and   so   because   of   that,   they   mention   that   this   will   be   the   default   for   future   models   so   everyone   benefits   from   it,   and   that   is   kind   of   interesting.   After   spending   time   with   Codex   Spark,   I   think   it's   a   technical   model,   a   very   fast   one,   and   a   preview   of   how   we're   going   to   work   with   AI   when   speed   catches   up   to   intelligence.   It's   free   during   the   research   preview,   so   go   see   what   you   can   do.   Okay,   I   just   wanted   to   share   this   as   a   quick   glance   of   what   was   announced   and   what   I   think   it's   really   out   there   for,   so   feel   free   to   go   play.   Thanks   for   coming   along   for   the   ride   on   this   one,   and   I'll   see   you   in   the   next   one.




---


### Whisper Local



Open AI just shipped a model that runs at 1,000 tokens per second. I spent an hour with it before I read anything about it, and that showed me this is a preview of something that we haven't seen before. I'm going to show you how fast it is, tell you what I found when I pushed it, and share where I think this kind of speed is actually headed. But first, let's take a look at that speed. Okay, so let's see a little bit of this speed side by side. The first thing we're going to do is we're going to take a look at standard codex here, the normal one. This is us changing the color of these tabs. So we kick off the task, and this goes slow enough that we're going to kick up the speed by six times on the left, and then what we're going to do is show you spark on the bottom starting right when we pulled it out. They're both running at six times the speed, and one takes a minute and a half, and the other takes half a minute. So let's do something a little bit different and allow them to describe an architecture so they have to kind of look through files. On the left, you'll see a standard codex on extra high. We're doing that at three times speed. It's already working. Spark on the right, not working yet, one times speed, not yet, still thinking on the left, three times speed. There we go. Now this is a result. Admittedly, your mileage may vary with something like this. So here's the thing. When this dropped, all I knew was that it was fast. I had no idea about the context window, the capabilities, none of that. I was using the full codex model on extra high for minutes before this, and I just switched over and started using this spark model instead to see how it would work. When it lasted, unlike a micro model where you could notice immediately that you've stepped down, spark kind of held up. It wasn't the same level. Something definitely felled off, but it wasn't quite as obvious. I genuinely thought I might be looking at a fully capable coding model that just happened to also be faster. Then after about an hour, things started getting really crunchy. It started returning the kinds of errors that I'm very unaccustomed to seeing these days. It couldn't take in screenshots, and at one point we were working on UI, and it kept producing the same reductive pattern, boxes inside of boxes, and when I worked with it to try to break out of that pattern, it couldn't work its way out of its own presumptions. So that's when I went and read about it, and the picture got a lot clearer. So as we saw in some of those demos that we were running, it's much, much faster, not surprisingly, but it's also not nearly as capable, and thus really isn't what you might consider a coding model. In fact, in many cases where I thought it might be very, very fast in these demos, it was just as slow as anything else, because going through and understanding the entire complex system, it really struggles with. Again, if it understands the surface area and it's a clear understanding of how to make that change, this thing can be lightning fast. But you start putting it into a complex system, and it really starts to slow down and hurt a little bit. And that's where we start understanding that this thing's not just a coding model, it's got kind of a different position. So Codex Spark is a smaller variant of GPT-5.3 Codex built on the Seribus low latency hardware, and this is their first cooperation. It's got 128K context, text only, and it's free during the research preview. So that's an important one. There's a line in the release I think captures it perfectly. They say it's optimized for work where latency matters as much as intelligence. And once you read it that way, everything starts to click. On Swaybench, Spark's best accuracy is about 51%, which is where regular Codex lands on its lowest effort, so it's not trying to be this smartest model in the room. It's trying to be the fastest. And that's where it hit me. I think this is a technical model, not a coding model. It's brilliant at well-defined operations on known surfaces, list the files, find the biggest one, change all the reds to greens, filter this data, those kinds of things. Technical tasks on a known surface area. And at this speed, it tears through them. I could see it as kind of the quick work half of a compound setup where Spark does the mechanical work and a heavier model does the deeper thinking. And this is where it kind of gets exciting. So imagine a design tool like Figma or something like that. With this kind of model underneath it, you say, make the border thicker and it immediately goes thicker. Try 12% quarter radius and it changes. No, actually 3%, and suddenly you're flow editing in real time and the model keeps up with your thinking because the surface area is so known. You saw how fast it was in the demo and some of these things. Now imagine that inside of something like a design tool or a spreadsheet or a presentation. That's a genuinely different experience and Codex Spark shows us it's coming. It's not there yet, but the speed is here and the direction I think is clear. And in the announcement, OpenAI even mentions that they see this as part of the coding model of the future, doing the quick asks for the fast iteration and threading out for longer, harder work for full model stuff. And really to me, that's kind of exciting. Oh, yeah. And one more kind of nerdy thing. To make this work, OpenAI moved to a persistent web socket connection and it really cut the overhead very dramatically. And so because of that, they mentioned that this will be the default for future models so everyone benefits from it. And that is kind of interesting. After spending time with Codex Spark, I think it's a technical model, a very fast one and a preview of how we're going to work with AI when speed catches up to intelligence. It's free during the research preview, so go see what you can do. Okay, I just wanted to share this as a quick glance of what was announced and what I think it's really out there for, so feel free to go play. Thanks for coming along for the ride on this one and I'll see you in the next one.


---


