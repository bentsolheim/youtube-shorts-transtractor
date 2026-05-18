---
title: "Realtime API with Tool Chaining. ADA is BACK. o1 assistant FILE AI Agents"
channel: "IndyDevDan"
video_id: "vN0t-kcPOXo"
url: "https://www.youtube.com/watch?v=vN0t-kcPOXo"
duration: "17:04"
published: "2024-10-07"
liked_at: "2025-03-13"
category: "technology"
subcategory: "programming, AI/ML"
tags: ["OpenAI", "Real-Time API", "AI assistant", "speech recognition", "text-to-speech", "multi-agent systems", "prompt engineering", "reasoning models", "personal AI", "voice user interface"]
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-01-29T19:59:27"
---

# Realtime API with Tool Chaining. ADA is BACK. o1 assistant FILE AI Agents

**Channel**: IndyDevDan
**Duration**: 17:04
**Published**: 2024-10-07

[Watch on YouTube](https://www.youtube.com/watch?v=vN0t-kcPOXo)


## Summary

The video showcases the capabilities of OpenAI's new Real-Time API, demonstrating how it can be used to build seamless, speech-to-speech AI assistant experiences that can orchestrate multiple AI agents and tools to accomplish complex tasks.


## Key Takeaways


- OpenAI's Real-Time API enables sub-second speech-to-speech interactions, integrating speech-to-text, language models, and text-to-speech in a single workflow

- AI agents can be chained together to accomplish multi-step tasks, with each agent running its own prompts and leveraging advanced reasoning models

- Building a personal AI assistant with custom functionality and personalization is now more achievable, but comes with trade-offs like high costs and vendor lock-in

- Voice is a key piece of the next generation of user experiences, and personal AI assistants can be used to get more work done in parallel faster than ever

- There is no limit to what can be built with these new AI tools and APIs, but it's important to stay focused on imagination and avoid rushing to build commercial products




## Topics


- Real-Time API and speech-to-speech AI assistants

- Orchestrating multi-agent systems and chaining AI tools

- Leveraging advanced reasoning models and prompt engineering

- Building personalized AI assistants and the trade-offs involved

- The future of voice-based user experiences and productivity




## Tags


`OpenAI` 

`Real-Time API` 

`AI assistant` 

`speech recognition` 

`text-to-speech` 

`multi-agent systems` 

`prompt engineering` 

`reasoning models` 

`personal AI` 

`voice user interface`




## Transcripts



### Elevenlabs Api


*Speakers detected: 2*




**Speaker 0** (0.1s): (keyboard clicking)   Ada,   go   ahead   and   open   up   OpenAI's   Real-Time   API   blog   announcement.


**Speaker 1** (13.1s): I've   opened   the   browser   to   OpenAI's   Real-Time   API   blog   announcement   for   you.


**Speaker 0** (17.9s): Thanks,   Ada.


**Speaker 1** (18.6s): If   you   need   any   more   help,   just   let   me   know.


**Speaker 0** (20.9s): It's   time   to   start   rethinking   how   we   interact   with   our   computers.   Now   that   OpenAI   has   released   the   Real-Time   API,   you   and   I   can   build   seamless   next-generation   AI   experiences.   As   always,   the   greatest   technology   and   opportunities   come   to   you   and   I   first,   the   engineer.   Are   you   ready   for   speech-to-speech   AI   assistants   powered   by   advanced   reasoning   models   like   o1?   This   is   what   we've   been   waiting   for.   Let's   play   with   it.   (dramatic music)   So   no   one   is   really   using   these   tools   to   their   full   capabilities   yet,   myself   included.   Let's   show   off   early   versions   of   how   we   can   truly   utilize   personal   AI   assistants.   (keyboard clicking)   Hey,   Ada.


**Speaker 1** (70.7s): Hey,   Dan.   How   can   I   assist   you   today?


**Speaker 0** (73.6s): Yeah,   can   you   go   ahead   and   open   up   ChatGPT,   open   up   Claude,   open   up   Gemini?   Then   can   you   give   me   the   current   time?   Then   can   you   generate   a   random   number   for   me?   And   then   after   that,   go   ahead   and   open   up   Simon   W's   blog,   and   then   let's   go   ahead   and   open   up   Hacker   News   as   well.


**Speaker 1** (92.7s): (keyboard clicking)   I've   opened   ChatGPT,   Claude,   and   Gemini   for   you.   The   current   time   today   is   12:10   AM   on   October   5th,   2024.   I   also   generated   a   random   number   for   you,   23.   Simon   W's   blog   and   Hacker   News   have   been   opened   as   well.


**Speaker 0** (120.8s): Uh,   okay,   so   this   is   getting   crazy,   right?   OpenAI   employees   are   going   to   salivate   when   they   watch   this   video.   (laughs)   It's   a   beautiful   orchestration   of   all   of   their   great   work.   So   we   have   the   Real-Time   API   calling   a   chain   of   tools   with   100%   accuracy,   which   contain   individualized   AI   agents.   And   let's   simplify   AI   agents,   that's   any   combination   of   code   and   additional   prompts   with   a   single   purpose   built   to   solve   a   single   problem.   These   AI   agents   can   then   run   their   own   structured   output   calls   that   feed   back   into   our   top-level   digital   assistant.   I'm   not   gonna   lie,   I   am   high   as   a   kite   envisioning   the   capabilities   and   the   future   we   can   unlock   with   this   tooling.   The   distance   between   your   thoughts   and   your   actions   on   your   device   are   fading   fast   with   this   combination   of   technology.   Let's   push   this   further   with   some   more   interesting   agentic   functionality   with   prompt   chains   and   o1   reasoning   models   powering   a   file   manipulation   agent.   (dramatic music)   (keyboard clicking)   So   this   is   all   running   locally   via   a   async   Python   application.   Hey,   Ada,   can   you   go   ahead   and   generate   a   CSV   file   for   us?   Go   ahead   and   call   it,   uh,   user_analytics,   and   just   add   10   mock   rows.


**Speaker 1** (206.8s): (keyboard clicking)   I've   created   the   CSV   file   user_analytics.csv   with   10   rows   of   mock   data.


**Speaker 0** (216.3s): Great   job.   This   looks   awesome.   So   can   you   go   ahead   and   delete   row   five,   six,   and   seven?   And   then   can   you   add   a   new   column?   Let's   call   it,   uh,   membership,   and   set   it   all   to   premium.


**Speaker 1** (227.2s): (keyboard clicking)   I've   updated   the   file   user_analytics.csv.   Rows   five,   six,   and   seven   have   been   deleted,   and   a   new   column   called   membership   has   been   added   with   all   values   set   to   premium.   Is   there   anything   else   I   can   assist   you   with?


**Speaker 0** (247.7s): Let's   make   another   change   here.   Can   you   go   ahead   and   add   70   additional   rows   to   the   user_analytics   file?   Go   ahead   and   use   a   reasoning   model   for   this.


**Speaker 1** (258.2s): (keyboard clicking)   The   file   user_analytics.csv   has   been   updated   with   70   additional   rows   of   mock   data   using   the   reasoning   model.


**Speaker 0** (274.3s): Okay,   so   pretty   incredible   stuff   there,   right?   Just   by   talking   to   my   computer,   I   am   generating   and   modifying   this   user_analytics.csv   file.   This   is   getting   kind   of   out   of   hand,   right?   This   is   incredible.   This   is   the   dream   of   multi-agent   applications   we've   been   building   toward   on   the   channel   for   over   a   year   now,   since   the   very   first   One   Prompt   is   Not   Enough   video.   I   want   to   share   a   couple   interesting   insights   and   useful   engineering   patterns   around   building   personal   AI   assistants.   But   first,   we   have   to   highlight   what's   happening   here.   So   in   a   very   sloppy   1,000   lines   of   code,   we   have   a   real-time   speech-to-speech   assistant   that   can   connect   to   and   accurately   call   other   agents.   That's   huge.   These   other   agents   are   called   through   tools,   and   these   agents   can   then   themselves   run   their   own   prompts.   They   can   use   advanced   reasoning   models   like   o1.   And   ultimately,   there's   really   no   limit   on   what   you   can   do   inside   of   a   function   call,   right?   The   sky's   the   limit.   Now,   the   real   trick   is,   do   you   know   what   you   want   to   build,   and   do   you   know   what   you   need   to   do   to   wire   together   your   architecture   with   your   personal   AI   assistant   at   the   top,   at   the   center,   which   then   commands   your   army   of   AI   agents?   That's   what's   next   for   us   here   on   the   channel.   We're   taking   Ada   to   the   limits,   and   then   we're   going   to   break   those   limits.   That's   been   a   big   milestone   and   a   big   keystone   for   us,   living   software   that   works   for   us   while   we   sleep.   Let's   go.   If   you're   starting   to   build   out   your   own   personal   AI   assistant,   I'm   super   curious,   what   are   some   patterns   you're   setting   up,   and   what   are   the   first   use   cases   you   want   your   personal   AI   assistant   to   solve   on   your   behalf?   So   we   have   a   couple   tools   that   really   lead   a   lot   of   our   functionality   here,   right?   You   saw   the   get_time   method.   You   saw   the   random_number.   You   saw   openbrowser.   And   then   we   have   some   kind   of   essential   file   manipulation   calls,   right?   There's   create_file,   update_file,   and   delete_file.   Let's   go   ahead   and   showcase   these   a   little   bit   more   and   really   show   off   what   these   three   simple   but   essential   methods   can   do   with   a   personal   AI   assistant.   (keyboard clicking) Hey,   Ada,   can   you   go   ahead   and   delete   the   learning_rust   file?


**Speaker 1** (400.7s): Are   you   sure   you   want   to   delete   the   learning_rust.md   file?   If   so,   please   confirm   with   force   delete.


**Speaker 0** (407.0s): Yeah,   go   ahead   and   force   delete   that   file.   We   won't   be   needing   that.   Fantastic.   Can   you   go   ahead   and   create   a   new   file   and   just   explain   the   basics   of   list   comprehension   and   list   manipulation?   And   you   know   what,   actually,   go   ahead   and   just   talk   about   all   the   different   types   of   loops   that   you   can   use   in   Python.   Instead   of   a   Markdown   file,   just   go   ahead   and   create   a   full   on   Python   file   with   examples,   and   make   sure   you   comment   and   document   it   all   really   well.


**Speaker 1** (437.7s): I've   created   the   file   python_loops_and_comprehensions.py   with   explanations   and   examples   on   list   comprehensions   and   various   types   of   loops   in   Python.   If   you   need   further   assistance   or   more   information,   just   let   me   know.


**Speaker 0** (450.4s): Fantastic.   Thank   you,   Ada.   Can   you   go   ahead   and   update   our   python_loops_and_comprehensions   file?   And,   uh,   just   go   ahead   and   move   everything   into   a   function,   and   then,   uh,   place   a   main   block   at   the   bottom   where   we   can   comment   in   and   out   each   example   and   kind   of   work   through   them   at   our   leisure.


**Speaker 1** (472.7s): The   python_loops_and_comprehensions.py   file   has   been   updated.   Everything   is   now   organized   into   functions,   with   a   main   block   at   the   bottom   for   easy   testing   and   exploration.   You   can   now   comment   in   and   out   each   example   as   needed.


**Speaker 0** (486.7s): Wonderful.   Thanks   so   much,   Ada.   Um,   there's   a   triple   quote   at   the   bottom   of   the   file.   Go   ahead   and   remove   that.


**Speaker 1** (491.7s): The   triple   quote   at   the   bottom   of   the   python_loops_and_comprehensions.py   file   has   been   removed.   If   there's   anything   else   you   need,   feel   free   to   let   me   know.


**Speaker 0** (499.9s): Nice   job,   Ada.   Can   you   go   ahead   and   create   two   more   versions   of   our   python_loops_and_comprehensions   file?   Basically,   we   want   another   version   in   TypeScript,   and   let's   go   ahead   and   create   another   version   of   the   same   thing   in   C   Sharp.   So,   create   both   those   files   with   the,   you   know,   appropriate   filenames   and   file   extensions,   and   just   explain   all   the   variants   of   loops   in   both   TypeScript   and   C   Sharp.


**Speaker 1** (531.1s): The   files   loops_and_comprehensions.ts   for   TypeScript,   and   loops_and_comprehensions.cs   for   Sharp   have   been   created.   They   both   include   explanations   and   code   examples   of   various   loops,   and   comprehension   methods   in   their   respective   languages.


**Speaker 0** (546.9s): Great   job,   Ada,   thank   you.   Can   you   go   ahead   and   delete   all   of   our   loop   files?   Go   ahead   and   force   delete   them.


**Speaker 1** (556.8s): Both   loops_and_comprehensions.ts   and   loops_and_comprehensions.cs   files   have   been   successfully   deleted.


**Speaker 0** (564.6s): Nice   job,   Ada.   Go   ahead   and   get   rid   of   the   Python   loops   and   comprehensions   as   well.


**Speaker 1** (568.9s): The   Python   loops   and   comprehensions   file   has   been   deleted.   If   there's   anything   else   you   need   help   with,   f-


**Speaker 0** (574.5s): So   these   are   really   interesting   tools   I   wanted   to   share   with   you   just   to   give   you   an   idea   of   what's   coming   next   in   the   age   of   generative   AI.   Now   that   we   have   these   real-time   speech-to-speech   capabilities,   it's   all   about   utilizing   their   capabilities.   These   are   some   really   important   functions   to   keep   your   eyes   on   and   to   build   out   into   your   personal   AI   assistant,   because   a   lot   of   engineering   is   all   about   file   manipulation,   file   updates,   file   creates,   file   deletes,   and   manipulation.   So,   just   wanted   to   give   this   idea   to   you.   Couple   additional   things   I   wanna   show   you   here.   In   the   beginning,   I   asked   Ada   to   open   up   a   bunch   of   browser   URLs.   Every   assistant   is   going   to   need   some   personalization,   some   specific   information   that's   specific   to   you,   and   the   things   that   you're   interested   in.   So   you   can   see   here,   we   have   the   browser   URLs.   That's   what   got   loaded   into   the   open   browser   AI   agent.   And   then,   of   course,   we   have   some   auxiliary   information   down   here,   browser,   AI   assistant   name,   and   human   name.   You   can   see   this   personalization   getting   expanded   very   quickly.   And   an   interesting   agentic   pattern   we're   going   to   be   digging   into   on   the   channel   is   having   an   agent   automatically   update   our   personalization   file.   Personalization   settings   is   gonna   be   really   important.   And   I   also   wanted   to   share   this   runtime   table.   So,   I   think   it's   super   important   to   have   proof   of   the   speed   of   these   agents,   and   I   gotta   say,   I'm   really,   really   impressed   here.   The   real-time   speech-to-speech   API   from   when   I   finish   speaking   to   getting   a   response   is,   on   average,   about   a   second.   When   we're   running   tools,   obviously   this   time   gets   blown   up   quite   a   bit,   but   I   think   that's   to   be   expected.   There   are   other   ideas   like   moving   tool   calls   to   an   async   thread   to   let   those   run   in   the   background.   Definitely   an   improvement   that   can   be   made   here.   But   you   can   see   here,   real-time   API   responses   are   really,   really,   really   great.   Um,   sub-one   second   for   the   entire   flow.   This   is   really   incredible.   It   seems   like   under   the   hood,   what   their   model   is   doing   is   starting   to   generate   the   response   as   we're   speaking.   Since   tokens   run   in   sequence,   they   can   automatically   start   generating   the   response,   and   then   stream   that   back   to   us   in   real   time,   right?   So   this   is   really,   really   cool,   really   incredible   stuff.   This   technology   is   truly   groundbreaking.   And   then   you   can   see   some   of   my   other   calls   here,   right?   So   Delete   File   took   under   a   second.   Create   took   about   a   second.   Update   File   took   three   seconds,   right?   So   update's   more   involved   because   we're   not   just   setting   up   the   initial,   right?   We're   having   the   LLM   update   it.   And   of   course,   you   can   see   here   when   I   ran   the   reasoning   model,   that   took   about   18   seconds,   right?   So,   just   wanted   to   give   you   some   data   here,   give   you   some   insights   into   the   actual   runtime   of   the   real-time   API.   I   am   in   love   with   these   numbers.   You   know,   in   our   previous   personal   AI   assistant   videos,   it   was   taking   about,   in   the   best   case,   five   seconds   to   run   the   speech-to-text   LLM   and   text-to-speech   workflow   that   you   need   to   complete   an   AI   assistant.   OpenAI   is   doing   all   those   steps   in   less   than   a   second   here   for   simple   conversational   workflows,   right?   So,   this   is   truly   incredible   technology.   Of   course,   it   comes   with   several   trade-offs.   Anyone   telling   you   different   is   wrong   or   they're   trying   to   sell   you   something.   The   real-time   API   alone   is   incredibly   expensive.   You   know,   talk   about   huge   costs,   I'm   not   surprised,   but   the   cost   must   come   down   for   this   to   be   viable   at   scale.   If   we   check   out   the   pricing   here,   you   can   see.   So   this   is   six   minutes   of   audio   in   and   24   cents   out.   Um,   this   is   heavy   pricing.   When   I   was   testing   this   out,   uh,   the   cost   for   me   were   around,   I   think   it   was   10   to   $15   for,   I   don't   know,   it   was   like   an   hour   testing   back   and   forth,   right?   So,   the   costs   are   there.   That's   a   trade-off.   And   of   course,   I   think   the   second   largest   trade-off   here   is   vendor   lock-in.   If   you   work   through   this   code   base,   you'll   see   that   everything   I've   built   here   is   on   the   OpenAI   stack.   All   the   LLMs,   the   reasoning   model,   the   speech-to-speech,   the   real-time   API.   OpenAI   wants   to   be   the   king   of   agentics.   They   wanna   be   the   king   of   AI   agents,   LLMs,   and   the   entire   ecosystem,   right?   Even   the   B2C   side   of   it.   These   are   risks   that   we   kind   of   just   have   to   take   in   order   to   get   and   utilize   the   top   generation,   the   state-of-the-art   application   models   and   APIs,   right?   The   real-time   API,   there's   nothing   as   close   to   this.   They've   embedded   the   speech-to-text,   the   LLM,   and   the   text-to-speech   all   in   one   workflow.   We're   getting   sub-second   responses,   and   we   can   call   tools.   That's   all   we've   needed   to   push   through   to   the   next   generation   of   agentic   technology.   Right   now,   these   are   risks   we   have   to   take   to   stay   on   the   edge   of   what's   possible   so   we   can   learn   and   master   the   next   generation   of   software   before   it   hits   the   masses.   So,   I   hope   it's   super   clear   what's   happening   here.   The   distance   between   you   and   your   device   is   slowly   fading   away.   Can   you   feel   it?   I   can   feel   it.   We   can   think   then   just   speak   and   it   knows   what   we're   looking   for.   It's   scary,   it's   exciting,   it's   real,   it's   here.This   beautiful,   um,   hacked   together   prototype   code   base,   uh,   contains   about   a   thousand   lines.   It's--   it's   here.   It's   ready   for   you   if   you're   interested.   Um,   I   hadn't   seen   a   ton   of   Python-based   on-device   implementation,   so   I   wanted   to   throw   one   together   to   test   and   validate   this   agent   and   to   set   up   a   new   version   of   ADA   that   I   can   grow   and   expand   on.   It's   a   simple   proof   of   concept   of   what's   coming.   I   think   for   us   engineers,   this   is   a   next   level   tool   that   is   really   important   to   spend   time   on,   and   pay   attention   to,   and   build   into   your   development   workflow.   There's   really   no   limit   to   what   we   can   do   here.   It's   all   about   what   we   can   imagine,   and   it's   about   staying   out   of   OpenAI's   way   (laughs) .   Don't   go   out   and   build   a   product,   don't   go   out   and   try   to   sell   something   that   is   going   to   get   bulldozed   by   the   next   OpenAI   release.   Steer   clear.   Just   imagine   the   tech   is   going   to   improve,   the   models   will   improve,   and   then   think   about   what   you   can   build   alongside   these   next   generation   generative   AI   tools   and   API   tooling.   I   think   a   huge   theme   we're   seeing   here   very   clearly   is   that   voice   is   a   key   piece   of   the   next   generation   of   user   experiences.   A   question   we're   gonna   be   looking   to   answer   on   the   channel   is,   how   can   we   utilize   personal   AI   assistants   in   combination   with   incredible   prompts   and   reasoning   models   to   get   more   work   done   in   parallel   faster   than   ever?   If   that   interests   you,   drop   a   like,   drop   a   sub,   and   join   the   journey.   Really   excitingly,   we   are   about   to   hit   and   cross   the   20K   subs   mark.   It's   been   an   incredible   journey   so   far.   We've   transformed   so   many   times   and   we've   learned   so   much   over   the   course   of   the   channel,   all   the   way   from   one   prompt   is   not   enough,   to   learning   AIDER,   to   exploring   Cursor,   to   understanding   prompt   chains,   agent   orchestration,   building   out   multi-agent   systems.   It's   all   coming   together   with   the   release   of   the   realtime   API   and   it's   building   up   to   something   incredible.   We're   getting   closer   to   building   living   software   that   works   for   us   while   we   sleep   with   every   single   video.   I   wanna   say   a   huge   thanks   to   every   builder   and   engineer   that's   a   part   of   this   journey.   I   appreciate   all   the   positive   comments   and   all   the   feedback.   And   I   just   wanna   remind   you,   you   are   in   control   of   this   technology.   You   can   take   this,   and   together   we   can   imagine   a   future   with   these   tools.   I   want   this   channel   to   be   a   place   where   you   can   come   to   understand   the   capabilities   of   this   technology   so   that   you   can   build   a   better   future   for   yourself,   for   your   family,   for   your   work,   and   for   your   passions.   We're   not   gonna   stop   until   we   have   living   software   working   for   us   while   we   sleep.   Keep   building,   stay   focused.   I'll   see   you   in   the   next   one.




---


### Whisper Local



Ada, go ahead and open up OpenAI's real-time API blog announcement. I've opened the browser to OpenAI's real-time API blog announcement for you. Thanks Ada. If you need any more help, just let me know. It's time to start rethinking how we interact with our computers. Now that OpenAI has released the real-time API, you and I can build seamless, next-generation AI experiences. As always, the greatest technology and opportunities come to you and I first, the engineer. Are you ready for speech-to-speech AI assistance powered by advanced reasoning models like O1? This is what we've been waiting for. Let's play with it. So no one is really using these tools to their full capabilities yet, myself included. Let's show off a really version of how we can truly utilize personal AI assistance. Hey Ada. Hey Dan, how can I assist you today? Yeah, can you go ahead and open up chat GPT, open up cloud, open up Gemini, then can you give me the current time, then can you generate a random number for me, and then after that, go ahead and open up Simon W's blog, and then let's go ahead and open up Hacker News as well. I've opened chat GPT, cloud, and Gemini for you. The current time today is 12.10 a.m. on October 5th, 2024. I also generated a random number for you, 23. Simon W's blog and Hacker News have been opened as well. Okay, so this is getting crazy, right? Open AI employees are going to salivate when they watch this video. It's a beautiful orchestration of all of their great work. So we have the real-time API calling a chain of tools with 100% accuracy, which contain an individualized AI agents. And let's simplify AI agents that's any combination of code and additional prompts with a single purpose built to solve a single problem. These AI agents can then run their own structured output calls that feed back into our top-level digital assistant. I'm not going to lie, I'm high as a kite in visioning the capabilities and the future we can unlock with this tooling. The distance between your thoughts and your actions on your device are fading fast with this combination of technology. Let's push this further with some more interesting agentic functionality with prompt chains and O1 reasoning models powering a file manipulation agent. So this is all running locally via a sync Python application. Hey Ada, can you go ahead and generate a CSV file for us, go ahead and call it user analytics and just add 10 mock rows. I've created the CSV file useranalytics.csv with 10 rows of mock data. Great job. This looks awesome. I'm going to delete row 5, 6, and 7 and then can you add a new column? Let's call it membership and set it all to premium. I've updated the file useranalytics.csv. Rows 5, 6, and 7 have been deleted and a new column called membership has been added with all values set to premium. Is there anything else I can assist you with? Let's make another change here. Can you go ahead and add 70 additional rows to the user analytics file? Go ahead and use a reasoning model for this. The file useranalytics.csv has been updated with 70 additional rows of mock data using the reasoning model. So pretty incredible stuff there, right? Just by talking to my computer, I am generating and modifying this useranalytics.csv file. This is getting out of hand, right? This is incredible. This is the dream of multi-agent applications we've been building toward on the channel for over a year now, since the very first one prompt is not enough video. I want to share a couple interesting insights and useful engineering patterns around building personal AI systems, but first we have to highlight what's happening here. So in a very sloppy 1,000 lines of code, we have a real-time speech to speech assistant that can connect to and accurately call other agents. That's huge. These other agents are called through tools and these agents can then themselves, when they're own prompts, they can use advanced reasoning models like O1 and ultimately there's really no limit on what you can do inside of a function call, right? The sky's the limit. Now, the real trick is, do you know what you want to build and do you know what you need to do to wire together your architecture with your personal AI assistant at the top, at the center, which then commands your army of AI agents? That's what's next for us here on the channel. We're taking data to the limits and then we're going to break those limits. That's been a big milestone and a big keystone for us, living software that works for us while we sleep. Let's go. If you're starting to build out your own personal AI assistant, I'm super curious. What are some patterns you're setting up and what are the first use cases you want your personal AI assistant to solve on your behalf? So we have a couple tools that really lead a lot of our functionality here, right? You saw the get time method, you saw the random number, you saw open browser, and then we have some kind of essential file manipulation calls, right? There's create file, update file, and delete file. Let's go ahead and showcase these a little bit more and really show off what these three simple but essential methods can do with a personal AI assistant. Hey Ada, can you go ahead and delete the learning rest file? Are you sure you want to delete the learning underscore rest MD file? If so, please confirm with forced delete. Yeah, go ahead and force delete that file. We won't be needing that. Fantastic. Can you go ahead and create a new file and just explain the basics of list comprehension and list manipulation? And you know what, actually go ahead and just talk about all the different types of loops that you can use in Python. Instead of a markdown file, just go ahead and create a full-on Python file with examples and make sure you comment and document it all really well. I've created the file Python loops and comprehensions.py with explanations and examples on list comprehensions and various types of loops in Python. If you need further assistance or more information, just let me know. Fantastic. Thank you Ada. Can you go ahead and update our Python loops and comprehension file and just go ahead and move everything into a function and then place a main block at the bottom where we can comment in. And out each example and kind of work through them at our leisure. The Python loops and comprehensions.py file has been updated. Everything is now organized into functions with a main block at the bottom for easy testing and exploration. You can now comment in and out each example as needed. Wonderful. Thanks so much Ada. There's a triple quote at the bottom of the file. Go ahead and remove that. The triple quote at the bottom of the Python loops and comprehensions.py file has been removed. If there's anything else you need, feel free to let me know. Nice job Ada. Can you go ahead and create two more versions of our Python loops and comprehension file. Basically, we want another version in TypeScript and let's go ahead and create another version of the same thing in C sharp. So create both those files with the appropriate file names and file extensions and just explain all the variants of loops in both TypeScript and C sharp. The files loops and comprehensions.ts for TypeScript and loops and comprehensions.cs for sharp have been created. They both include explanations and code examples of various loops and comprehension methods in their respective languages. Great job Ada. Thank you. Can you go ahead and delete all of our loop files? Go ahead and force delete them. Both loops and comprehensions.ts and loops and comprehensions.cs files have been successfully deleted. Nice job Ada. Go ahead and get rid of the Python loops and comprehensions as well. The Python loops and comprehensions file has been deleted. If there's anything else you need help with. So these are really interesting tools I wanted to share with you just to give you an idea of what's coming next in the age of gender of AI. Now that we have these real-time speech-to-speech capabilities, it's all about utilizing their capabilities. These are some really important functions to keep your eyes on and to build out into your personal AI assistant because a lot of engineering is all about file manipulation, file updates, file creates, file deletes, and manipulation. So just wanted to give this idea to you. A couple of additional things I want to show you here. In the beginning I asked Ada to open up a bunch of browser URLs. Every assistant is going to need some personalization, some specific information that's specific to you and the things that you're interested in. So you can see here we have the browser URLs. That's what got loaded into the open browser AI agent. And then of course we also have auxiliary information down here, browser, AI assistant name, and human name. You can see this personalization getting expanded very quickly and an interesting agentic pattern we're going to be digging into on the channel is having an agent automatically update our personalization file. Personalization settings is going to be really important. And I also wanted to share this runtime table. So I think it's super important to have proof of the speed of these agents. And I got to say, I'm really, really impressed here. The real time speech to speech API from when I finished speaking to getting a response is on average about a second. When we're running tools, obviously this time gets blown up quite a bit. But I think that's to be expected. There are other ideas like moving tool calls to an async thread to let those run in the background. Definitely an improvement that can be made here, but you can see here real time API responses are really, really, really great. Sub one second for the entire flow. This is really incredible. It seems like under the hood what their model is doing is starting to generate the response as we're speaking since tokens run in sequence. They can automatically start generating the response and then stream that back to us in real time. So this is really, really cool, really incredible stuff. The technology is truly groundbreaking. And then you can see some of my other calls here, right? So delete file took under second, create took about a second, update file took three seconds, right? So updates more involved because we're not just setting up the initial right. We're having the LAM updated. And of course, you can see here when I ran the reasing model, that took about 18 seconds. So just wanted to give you some data here, give you some insights into the actual runtime of the real time API. I am in love with these numbers, you know, in our previous personal AI assistant videos. It was taking about in the best case five seconds to run the speech to text LLM and text to speech workflow that you need to complete in AI assistant. Open AI is doing all those steps in less than a second here for simple conversational workflows. So this is truly incredible technology. Of course, it comes with several trade-offs. Anyone telling you different is wrong or they're trying to sell you something. The real time API alone is incredibly expensive. You know, talk about huge costs. I'm not surprised, but the cost must come down for this to be viable at scale. If we check out the pricing here, you can see, so this is six minutes of audio in and 20% out. This is heavy pricing. When I was testing this out, the costs for me were around, I think it was 10 to $15 for, I don't know, it was like an hour testing back and forth. So the cost are there. That's a trade-off. And of course, I think the second largest trade-off here is vendor lock-in. If you work through this code base, you'll see that everything I've built here is on the open AI stack. All the LLMs, the reasoning model, the speech-to-speech, the real-time API, opening I wants to be the king of agentics. They want to be the king of AI agents, LLMs, and the entire ecosystem, even the B to C side of it. These are risks that we kind of just have to take in order to get and utilize the top generation, the state-of-the-art application models and APIs. The real-time API, there's nothing as close to this. They've embedded the speech-to-text, the LLM, and the text-to-speech. All the more workflow, we're getting sub-second responses. And we can call tools. That's all we've needed to push through to the next generation of agentic technology. Right now, these are risks we have to take to stay on the edge of what's possible so we can learn and master the next generation of software before it hits the masses. So I hope it's super clear what's happening here. The distance between you and your device is slowly fading away. Can you feel it? I can feel it. We can think, then just speak, and it knows what we're looking for. It's scary. It's exciting. It's real. It's here. This beautiful hacked together prototype codebase contains about a thousand lines. It's here. It's ready for you if you're interested. I hadn't seen a ton of Python-based on-device implementation, so I want to throw one together to test and validate this agent and to set up a new version of ADA that I can grow and expand on. It's a simple proof-of-concept of what's coming. I think for us engineers, this is a next-level tool that is really important to spend time on and pay attention to and build into your development workflow. There's really no limit to what we can do here. It's all about what we can imagine and it's about staying out of OpenAI's way. Don't go out and build a product. Don't go out and try to sell something that is going to get bulldozed by the next OpenAI release. Steer clear. Just imagine the tech is going to improve, the miles when improve, and then think about what you can build alongside these next-generation generative AI tools and API tooling. I think a huge theme we're seeing here very clearly is that voice is a key piece of the next generation of user experiences. A question we're going to be looking to answer on the channel is how can we utilize personal AI systems in combination with incredible prompts and raising models to get more work done in parallel faster than ever. If that interests you, drop a like, drop a sub and join the journey. Really excitingly, we are about to hit and cross the 20k subs mark. It's been an incredible journey so far. We've transformed so many times and we've learned so much over the course of the channel all the way from one prompt is not enough to learning Ader, to exploring cursor, to understanding prompt chains, agent orchestration, building out multi-agent systems. It's all coming together with the release of the real time API and it's building up to something incredible. We're getting closer to building living software that works for us while we sleep with every single video. I want to say a huge thanks to every builder and engineer that's a part of this journey. I appreciate all the positive comments and all the feedback and I just want to remind you you are in control of this technology. You can take this and together we can imagine a future with these tools on this channel to be a place where you can come to understand the capabilities of this technology so that you can build a better future for yourself, for your family, for your work, and for your passions. We're not going to stop until we have living software working for us while we sleep. Keep building, stay focused. I'll see you in the next one.


---


