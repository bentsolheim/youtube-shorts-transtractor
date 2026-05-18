---
title: "Why You Should Bet Your Career on Local AI"
channel: "Zen van Riel"
video_id: "5Z2HBJTUNik"
url: "https://www.youtube.com/watch?v=5Z2HBJTUNik"
duration: "5:57"
published: "2026-03-30"
liked_at: "2026-03-31"
category: "technology"
subcategory: "artificial intelligence"
tags: ["local ai", "edge ai", "ai career", "ai deployment", "ai infrastructure", "cloud ai", "ai skills", "ai job market", "ai use cases", "ai engineering"]
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-04-12T12:36:27"
---

# Why You Should Bet Your Career on Local AI

**Channel**: Zen van Riel
**Duration**: 5:57
**Published**: 2026-03-30

[Watch on YouTube](https://www.youtube.com/watch?v=5Z2HBJTUNik)


## Summary

The video discusses the unique career opportunity in local AI, where the job market needs engineers who can run AI models on company infrastructure, as opposed to relying solely on cloud-based AI. It provides insights into the growing edge AI market and the skills required to succeed in this field.


## Key Takeaways


- Local AI is a growing market, projected to reach $143 billion by 2034, creating a significant career opportunity.

- Companies need engineers who can deploy and run AI models on their own infrastructure, especially for privacy-sensitive use cases, but there is a shortage of such skills.

- Certain well-defined use cases like speech-to-text, document processing, and image generation can work effectively with local AI models, outperforming cloud-based alternatives in some cases.




## Topics


- Local AI and its advantages over cloud-based AI

- The growing edge AI market and job opportunities

- Skills and knowledge required for local AI deployment




## Tags


`local ai` 

`edge ai` 

`ai career` 

`ai deployment` 

`ai infrastructure` 

`cloud ai` 

`ai skills` 

`ai job market` 

`ai use cases` 

`ai engineering`




## Transcripts



### Elevenlabs Api


*Speakers detected: 1*




**Speaker 0** (0.3s): Cloud   AI   and   local   AI   sound   like   competing   technologies,   but   one   of   them   is   creating   a   unique   career   opportunity   that   barely   anyone   is   understanding   right   now.   So   by   the   end   of   this   video,   you'll   know   exactly   about   this   secret   and   which   local   AI   skills   are   worth   investing   in,   based   on   my   own   career   growing   to   a   senior   engineer   and   hundreds   of   hours   of   testing   all   kinds   of   AI   models   on   my   RTX   1590.   Recently,   I   ranked   14   local   AI   use   cases   in   my   latest   video,   and   only   three   matched   or   beat   cloud   alternatives.   Agentic   coding   locally   is   nowhere   near   the   same   as   cloud   code,   five   codon   of   local   models   just   flat   out   doesn't   work,   AI   agents   get   confused   the   moment   you   give   them   more   than   a   couple   of   tools.   So   if   local   AI   loses   to   cloud   most   of   the   time,   why   should   you   care   about   local   AI?   Because   the   job   market   doesn't   need   local   to   be   better   at   everything,   it   needs   someone   who   can   run   local   AI   on   company   hardware   when   the   data   cannot   leave   the   building.   And   almost   nobody   knows   how   to   do   that   properly.   Let   me   walk   you   through   the   numbers.   Edge   AI   is   a   25   billion   dollar   market   in   2025,   projected   to   hit   143   billion   dollars   by   2034   at   a   21%   growth   rate,   that's   a   100   billion   dollar   trajectory,   and   multiple   research   firms   independently   came   to   the   same   conclusion.   So,   when   you're   at   a   hospital   running   AI   on   patient   records,   or   a   bank   processing   financial   data,   or   a   defense   contractor   working   air   gapped,   you   need   someone   who   can   run   models   on   your   own   infrastructure.   And   this   kind   of   need   is   really   not   hypothetical.   Google   deployed   an   air-gapped   AI   appliance   for   the   military   in   2025,   Siemens   health   engineers   run   AI   for   radiation   treatment   planning   entirely   at   the   edge,   and   these   use   cases   are   deployed   in   production   right   now,   and   they   all   need   engineers   who   understand   local   AI   inference.   So   who's   building   out   that   local   inference?   Well,   84%   of   developers   use   AI   tools,   but   only   18%   are   actually   involved   in   building   AI   integrations,   and,   you   know,   three   quarters   said   that   they   don't   even   plan   to   use   AI   for   deployment   and   monitoring.   Almost   everyone   just   consumes   AI   through   cloud   APIs   and   codes   with   it,   but   barely   anyone   knows   how   to   deploy   a   model,   tune   it   for   specific   hardware,   or   run   inference   fully   locally.   And   I   personally   was   in   that   position   too   two   years   ago,   I   was   using   ChatGPT,   GitHub   Copilot,   other   coding   agents   like   everyone   else,   and   I   had   no   idea   how   any   of   it   worked   under   the   hood.   And   now   I've   spent   hundreds   of   hours   testing   local   models   on   my   RTX   5090,   and   I   just   realized   that   a   lot   of   them   fell   short.   I   built   a   full   stack   app   with   cloud   code   pointed   at   local   models   for   LM   Studio,   local   models   work,   but   they   choke   on   larger   projects.   The   context   window   fills   up,   inference   gets   slow,   and   the   model   starts   making   mistakes.   I   was   spending   more   time   debugging   the   model's   output   than   actually   building   the   app.   If   you   continue   watching   this   video,   I'll   walk   you   through   how   you   can   avoid   these   mistakes   and   actually   learn   to   work   with   local   AI   effectively   very   quickly.   After   spending   so   much   time,   I   found   use   cases   that   seem   to   work   perfectly   locally.   Speech   to   text   is   generally   a   solved   problem,   using   models   like   Faster-Whisper   with   Large   v3   Turbo,   I   process   every   single   video   on   this   channel.   The   raw   transcript   comes   out   of   Whisper,   and   then   I   run   it   through   a   local   LLM   to   clean   up   filler   words   and   extract   the   key   insights   so   I   can   more   easily   create   my   next   video.   And   that   two-stage   pipeline   runs   entirely   on   my   hardware   and   gives   me   results   that   match   any   cloud   service   I've   tried   while   I   still   own   my   local   data.   Other   use   cases,   like   image   generation   and   recognition,   allows   for   real   use   cases   to   work   from   your   own   home   automation   to   enterprise   camera   systems.   Now,   the   pattern   across   all   of   these   use   cases   that   truly   work   is   clear,   a   lot   of   them   are   boring,   well-defined   use   cases,   but   they   consistently   outperform   all   the   flashy   use   cases   with   local   models   that   don't   really   work.   And   these   boring   use   cases,   they   happen   to   be   exactly   what   enterprises   need,   transcription   pipelines,   document   processing,   image   generation,   code   assistant   that   keeps   proprietary   code   off   their   party   servers.   And   almost   half   of   all   enterprises   already   use   a   hybrid   cloud/edge   architecture.   Now,   this   hybrid   model   is   where   it's   going,   you   can   use   cloud   models   for   the   complex   agentic   work,   where   you   need   frontier   intelligence,   and   you   can   use   local   models   for   the   high   volume   privacy-sensitive   tasks,   where   they   match   or   beat   cloud   anyway.   So   how   do   you   get   started   with   this   to   capitalize   on   a   career   opportunity?   Well,   let's   say   you're   a   backend   engineer   and   you   already   know   Docker,   then   you're   closer   to   this   than   you   think.   You   can   just   add   a   rack   system   on   top   of   your   current   knowledge,   and   you   can   create   a   portfolio   piece   that   shows   that   you   can   deploy   AI   on   private   infrastructure.   If   you're   a   student   or   self-taught   developer   just   getting   started   into   AI,   you   could   start   with   code   autocompletes.   Install   Continue   Dev   connected   to   a   local   Qwen   model   through   LM   Studio,   I've   got   plenty   of   resources   that   I'll   share   with   you   in   just   a   little   bit,   and   you   can   use   this   while   you   code.   This   way,   you're   not   gonna   match   cloud   models,   but   you   will,   at   the   very   least,   learn   how   local   models   behave,   what   their   limitations   are,   and   you'll   have   a   self-hosted   initial   copilot   setup   that   won't   cost   you   anything.   If   you're   already   working   in   DevOps,   MLOps,   cloud   infrastructure,   well,   this   is   your   fastest   path   into   an   AI   role.   You   already   understand   deployment,   monitoring   and   scaling,   and   the   companies   that   need   edge   AI   deployments   are   looking   for   basically   your   background   already.   Now,   the   great   part   is   that   universities   haven't   caught   up   with   this   opportunity   yet,   developer   surveys   barely   even   track   local   AI   deployment   as   a   new   skill   category.   Now,   the   market   is   growing   quickly   with   those   with   real   local   AI   skills   being   able   to   earn   much   more.   So,   if   this   career   path   seems   interesting   to   you,   I   can   help   you   get   started.   I   have   over   15   local   AI   projects   you   can   get   access   to   for   free   in   the   description   down   below,   and   I'll   even   give   you   two   simple   steps   to   accelerate   your   AI   career.   First,   you   want   to   subscribe   to   this   channel   to   keep   yourself   informed   about   the   truth   about   AI   careers,   and   of   course,   you   wanna   get   those   free   projects   from   the   description   right   now.




---


### Whisper Local



Cloud AI and local AI sound like competing technologies, but one of them is creating a unique career opportunity that barely anyone is understanding by now. So by the end of this video, you'll know exactly about this secret and which local AS skills are worth investing in based on my own career going to a senior engineer and hundreds of hours of testing all kinds of AI models on my RTX 1590. Recently I ranked 14 local AI use cases in my latest video and only 3 matched or beat cloud alternatives. Identity coding locally is nowhere near the same as cloud code, five code with local models just flat out doesn't work. AI agents get confused the moment you give them more than a couple of tools. So if local AI loses the client wants for the time, why should you care about local AI? Because the job market doesn't need local to be better at everything, it needs someone who can run local AI on company hardware when the data cannot leave the building and almost nobody knows how to do that properly. Let me walk you through the numbers. Edge AI is a $25 billion market in 2025 projected to hit $143 billion by 2034 at a 21% growth rate that's a $100 billion to debt tree and multiple research firms independently came to the same conclusion. So when you're at a hospital running AI on patient records or a bank processing financial data or a defense contractor working air gap to need someone who can run models on your own infrastructure. And this kind of need is really not hypothetical, Google deployed an air gaped AI appliance for the military in 2025 Siemens health engineers run AI for radiation treatment planning entirely at the edge. And these use cases are deployed in production right now, the only engineers who understand local AI inference. So is building out that local inference? Well 84% of developers use AI tools, but only 18% are actually involved in building AI integrations. And three quarter said that they don't even plan to use AI for deployment and monitoring. Almost everyone just consumes AI through cloud APIs encodes with it, but barely anyone knows how to deploy a model, tune it for specific hardware or run inferencefully locally. And I personally was in that position two or two years ago. I was using jet dbz, get up co-pilot, other coding agents like everyone else, and I had no idea how any of it worked under hood. And now I've spent hundreds of hours testing local models on my RTX 1590, and I just realized that a lot of them fell short. I built a full stack app with cloud code pointed at local models for LM Studio, local models work, but they choke on larger projects. The context window fills up, inference gets slow, and the model starts making mistakes. I was spending more time debugging the models output than actually building the app. If you continue watching this video, I'll walk you through how you can avoid these mistakes, and actually learn to work with local AI effectively very quickly. After spending so much time, I found use case that seemed to work perfectly locally. Speed detects is generally a solved problem. Using models like faster whisper with large v3 turbo, I process every single video on this channel. The raw transcript comes out of whisper and then I run it through a local LM to clean up filler words and extract the key insights, so I can more easily create my next video. And that two-stage pipeline runs entirely on my hardware and gazing results that match any cloud service I've tried while I still own my local data. Other use cases like image generation and recognition, allows for really use cases to work from your own home automation to enterprise camera systems. Now, the pattern across all of these use cases that truly work is clear. I love them a boring, well-defined use cases, but they consistently outperform all the flashy use cases with local models that don't really work. And these boring use cases, they happen to be exactly what enterprises need. Transcription pipelines, document processing, image generation, code assistant that keeps proprietary code off their party servers. And almost half of all enterprises already use a hybrid cloud edge architecture. Now this hybrid model is where it's going. You can use cloud models for the complex agent work where you need frontier intelligence and you can use local models for the high volume privacy sensitive tasks where they match or beat cloud anyway. So how do you get started with this to capitalize on a career opportunity? Well, let's say you're a back-and-engineer and you're already no docker, then you're closest to what you think. You can just add a rack system on top of your current knowledge and you can create a portfolio piece that shows that you can deploy AI on private infrastructure. If you're a student or a self-taught developer just getting started into AI, you can start with code autocomplete. And so I'll continue death connected to a local quen model through Elm Studio. I've got plenty of resources that I'll share with you in just a little bit. And you can use this while you code. This way, you're not going to match cloud models, but you will at the very least learn how local models behave, what the limitations are, and you'll have a self-hosted initial code pilot setup that won't cost you anything. If you are already working in DevOps, envelops, cloud infrastructure, well, this is your past's path into an AI role. You already understand deployment, monitoring, and scaling, and the companies that need edge AI deployment are looking for basically you are back on already. Now the great part is that universities haven't caught up with this opportunity yet. Developer surveys barely even track local AI deployment as a new skill category. Now the market is growing quickly with those with real local AI skills being able to earn much more. So if this career path seems interesting to you, I can help you get started. I have over 15 local AI projects so you can get access to for free in the description down below. And I'll even give you two simple steps to accelerate your AI career. First, you want to subscribe to this channel to keep yourself informed about the truth about AI careers, and of course, you want to get those free projects from the description right now.


---


