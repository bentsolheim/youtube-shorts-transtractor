---
title: "Skill Issue: Andrej Karpathy on Code Agents, AutoResearch, and the Loopy Era of AI"
channel: "No Priors: AI, Machine Learning, Tech, & Startups"
video_id: "kwSVtQ7dziU"
url: "https://www.youtube.com/watch?v=kwSVtQ7dziU"
duration: "1:06:32"
published: "2026-03-20"
liked_at: "2026-03-22"
category: "technology"
subcategory: "artificial intelligence, machine learning"
tags: ["ai", "machine learning", "automation", "software engineering", "research", "job market", "education", "code agents", "claws", "open source"]
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-04-12T14:13:55"
---

# Skill Issue: Andrej Karpathy on Code Agents, AutoResearch, and the Loopy Era of AI

**Channel**: No Priors: AI, Machine Learning, Tech, & Startups
**Duration**: 1:06:32
**Published**: 2026-03-20

[Watch on YouTube](https://www.youtube.com/watch?v=kwSVtQ7dziU)


## Summary

This video features a wide-ranging conversation with Andrej Karpathy on the state of AI, the rise of code agents and claws, the future of research and engineering, and the implications for the job market and education.


## Key Takeaways


- The ability to use code agents and claws has dramatically changed Karpathy's software development workflow, reducing the amount of manual coding he does

- Karpathy believes the key is to increase 'leverage' by maximizing token throughput and automating as much of the research process as possible

- There are concerns about the long-term implications for jobs and the economy as AI systems become more capable, but also optimism about the opportunities




## Topics


- the rapid advancement of code agents and claws in AI

- automating research and engineering workflows with AI

- the impact of AI on the job market and the future of work

- the potential for open-source and collaborative AI research models

- the challenges and opportunities in bridging the digital and physical worlds with AI




## Tags


`ai` 

`machine learning` 

`automation` 

`software engineering` 

`research` 

`job market` 

`education` 

`code agents` 

`claws` 

`open source`




## Transcripts



### Elevenlabs Api


*Speakers detected: 2*




**Speaker 0** (0.2s): Code's   not   even   the   right   verb   anymore,   right?


**Speaker 1** (2.2s): (laughs)   Yeah.


**Speaker 0** (2.3s): But   I   have   to,   um,   express   my   will   to   my   agents   for   16   hours   a   day.


**Speaker 1** (7.0s): Manifest.


**Speaker 0** (7.8s): Manifest.


**Speaker 1** (7.9s): How   can   I   have   not   just   a   single   session   of   Claude   Code   or   Codex   or   some   of   these   agent   harnesses?   How   can   I   have   more   of   them?   How   can   I   do   that   appropriately?   The   agent   part   is   now   taken   for   granted.   Now   the   claw-like   entities   are   taken   for   granted,   and   now   you   can   have   multiple   of   them,   and   now   you   can   have   instructions   to   them,   and   now   you   can   have   optimization   over   the   instructions.


**Speaker 0** (23.9s): (laughs)


**Speaker 1** (23.9s): But   they're...   I   mean,   this   is   where   it   gets   to   the   psychosis   is   that   this   is,   like,   infinite   and   everything   is   still   an   issue.


**Speaker 0** (29.2s): (electronic music)   Hi,   listeners.   Welcome   back   to   No   Priors.   Today,   I'm   here   with   Andrej   Karpathy,   and   we   have   a   wide-ranging   conversation   for   you   about   code   agents,   the   future   of   engineering   and   AI   research,   how   more   people   can   contribute   to   research,   what's   happening   in   robotics,   his   prediction   for   how   agents   can   reach   out   into   the   real   world,   and   education   in   this   next   age.   Welcome,   Andrej.   Andrej,   thanks   for   doing   this.


**Speaker 1** (57.6s): Yeah.   Thank   you   for   having   me.   (laughs)


**Speaker 0** (59.3s): Uh,   so   it's   been   a   very   exciting   couple   of   months   in   AI.


**Speaker 1** (62.5s): Oh   yeah,   (laughs)   you   could   say   that.


**Speaker 0** (64.0s): I   remember,   um,   walking   into   the   office   at   some   point,   and   you   were,   like,   really   locked   in.   And   I   was   asking   what   you   were   up   to,   and   you're   like,   "I   just,   I   have   to   code   for   16   hours   a   day,"   or   "code's   not   even   the   right   verb   anymore,"   right?


**Speaker 1** (75.5s): (laughs)   Yeah.


**Speaker 0** (75.5s): But   I   have   to,   um,   express   my   will   to   my   agents   for   16   hours   a   day.


**Speaker 1** (80.2s): Manifest.


**Speaker 0** (81.5s): Manifest.   Um,   because,   like,   there's   been   a   jump   in   capability.


**Speaker 1** (84.5s): Yeah.


**Speaker 0** (85.8s): Uh,   what's   happening?   Tell   me   about   your   experience.


**Speaker 1** (88.1s): Yeah,   I   kind   of   feel   like   I   was   just   in   this   perpetual...   I   still   am   often,   uh,   in   this   state   of   AI   psychosis,   just,   like,   all   the   time.   Uh,   because   there   was   a   huge   unlock   in   what   you   can   achieve   as   a   person,   as   an   individual,   right?   Because   you   were   bottlenecked   by,   you   know,   your   typing   speed   and   so   on.   But   now   with   these   agents,   it   really...   I   would   say   in   December   is   when   it   really   just...   something   flipped,   where   I   kind   of   went   from   80/20   of   like,   you   know,   uh,   to   like   20/80   of   writing   code   by   myself   versus   just   delegating   to   agents.   And   I   don't   even   think   it's   20/80   by   now.   I   think   it's   a   lot   more   than   that.   I   don't   think   I've   typed,   like,   a   line   of   code   probably   th-   since   December   basically,   (laughs)   um,   which   is,   like,   an   extremely   large,   uh,   change.   Um,   I   was   talking   to   a...   like   for   example,   I   was   talking   about   it   too,   for   example,   to   my   parents   and   so   on.   And   I   don't   think,   like,   a   normal   person   actually   realizes   that   this   happened   or   how   dramatic   it   was.   Like   literally,   like,   if   you   just   find   a   random   software   engineer   or   something   like   that,   at   their,   at   their   desk   and   what   they're   doing,   like,   their   default   workflow   of   building   software   is   completely   different   as   of   basically   December.   Uh,   so   I'm   just,   like,   in   this   state   of   psychosis   of   trying   to   figure   out,   like,   what's   possible,   uh,   trying   to   push   it   to   the   limit.   How   is   i-   how   can   I   have   not   just   a   single   session   of,   you   know,   um,   Claude   Code   or   Codex   or   some   of   these   agent   harnesses?   How   can   I   have   more   of   them?   How   can   I   do   that,   uh,   appropriately?   And   then   how   can   I   use   these   claws?   What   are   these   claws?   Uh,   (laughs)   and,   uh,   so   there's,   like,   a   lot   of   new   things.   I   want   to   be   at   the   forefront   of   it,   you   know,   and   I'm   very   antsy   that   I'm   not   at   the   forefront   of   it.   And   I   see   lots   of   people   on   Twitter   doing   all   kinds   of   things,   and   they   all   sound   like   really   good   ideas,   and   I   need   to   be   at   the   forefront,   or   I   feel   extremely   nervous.   And   so   I   guess   I'm   just   in   this   psychosis   of,   like,   what's   possible,   like,   because   it's   unexplored   fundamentally.


**Speaker 0** (180.8s): Well,   if   you're   nervous,   the   rest   of   us   a-   are   nervous.


**Speaker 1** (183.2s): (laughs)


**Speaker 0** (183.2s): We   have   a,   uh,   we   have   a   team   that   we   work   with   at   Conviction   that   their   setup   is   everybody   is,   like...   You   know,   none   of   the   engineers   write   code   by   hand.


**Speaker 1** (192.3s): Yeah.


**Speaker 0** (192.3s): And   they,   th-   they're   all   microphoned,   and   they   just,   like,   whisper   to   their   agents   all   the   time.


**Speaker 1** (196.2s): Mm-hmm.   Mm-hmm.


**Speaker 0** (196.5s): It's   the   strangest   work   setting   ever.


**Speaker 1** (198.0s): Yeah.   (laughs)


**Speaker 0** (198.8s): Uh,   and   I   thought   they   were   crazy.


**Speaker 1** (200.3s): (laughs)


**Speaker 0** (200.4s): And   now   I...   like,   I   fully   accept.   I   was   like,   "Oh,   this   was   the   way."


**Speaker 1** (202.9s): Uh-huh.


**Speaker 0** (203.0s): Like,   "You're   just   ahead   of   it."


**Speaker 1** (204.4s): Yes.


**Speaker 0** (204.5s): Um,   what,   uh...   Well,   how   do   you   think   about   your   own   capacity   now   to,   like,   explore   or   to   do   projects?   Like,   what   is   it   limited   by?


**Speaker 1** (212.8s): Yeah,   what   is   it   limited   by?   Uh,   just,   I   think   everything...   like   so   many   things,   even   if   they   don't   work,   I   think   to   a   large   extent   you   feel   like   it's   a   skill   issue.   It's   not   that   the   capability   is   not   there.


**Speaker 0** (221.4s): (laughs)


**Speaker 1** (221.5s): It's   that   you   just   haven't   found   a   way-


**Speaker 0** (223.2s): Yeah.


**Speaker 1** (223.3s): ...   to   string   it   together   of   what's   available.   Like,   I   just   don't...   I   didn't   give   good   enough   instructions   in   the   agent's   MD   file   or   whatever   it   may   be.   I   don't   have   a   nice   enough   memory   tool   that   I   put   in   there   or   something   like   that.   So,   it   all   kind   of   feels   like   a   skill   issue   and   it   doesn't   work   to   some   extent.   You   want   to   see   how   you   can   parallelize   them,   etc.,   and   you   want   to   be   Peter   Steinberg   basically.   Uh,   so   Peter   is   famous.   He   has   a   funny   photo   where   he's   in   front   of   a   monitor   with   lots   of,   uh,   like,   uh,   here's   his   Codex,   so   lots   of   Codex   agents   telling   the,   the   monitor.   And   they   all   take   about   20   minutes   if   you   prompt   them   correctly   and   you   use   the   high   effort.   And   so   they   all   take   about   20   minutes.   They   have   multiple,   you   know,   10   repos   checked   out,   and   so   he's   just,   um,   going   between   them   and   giving   them   work.   It's   just,   like,   you   can,   you   can,   you   can   move   in   much   larger   macro   actions.   It's   not   just   like,   "Here's   a   line   of   code.   Here's   a   new   function."   It's   like,   "Here's   a   new   functionality   and   delegate   it   to   Agent   1.   Here's   a   new   functionality   that's   not   gonna   interfere   with   the   other   one,   give   it   to   Agent   2,   and   then   try   to,   uh,   review   their   work   as   best   as   you   can   (laughs)   depending   on   how   much   you   care   about   that   code."   Like,   what   are   these   macro   actions   that   I   can,   like,   manipulate   my   software   repository   by?   And   like,   another   agent   is   doing   some,   like,   research,   another   agent   is   writing   code,   another   one   is   coming   up   with   a   plan   for   some   new   implementation.   And   so   everything   just,   like,   happens   in   these,   like,   macro   actions   over   your   repository.   Um,   and   you're   just   trying   to   become,   like,   really   good   at   it   and   develop,   like,   a   muscle   memory   for   it.   It   is   extremely,   um...   yeah,   it's   very   rewarding,   number   one,   because   it   actually   works.   Uh,   but   it's   also   kind   of   like   the   new   thing   to   learn,   so   that's   why...   hence   the   psychosis.   (laughs)


**Speaker 0** (307.6s): Yeah,   I-   I   do   feel   like   my   instinct   is,   like,   whenever   I'm   waiting   for   an   agent   to   complete   something-


**Speaker 1** (313.8s): Mm-hmm.


**Speaker 0** (313.8s): ...   the   obvious   thing   to   do   is   like,   "well,   I   can   do   more   work."


**Speaker 1** (316.0s): Yeah.


**Speaker 0** (316.2s): Right?   Like,   if   I   have   access   to   more   tokens,   then-


**Speaker 1** (318.2s): Yeah.


**Speaker 0** (318.4s): ...   like,   I   should   just   parallelize   that-


**Speaker 1** (319.9s): Oh,   yeah.


**Speaker 0** (320.1s): ...   more   tasks.   And   so   that's,   that's   very   stressful   because   if   you-


**Speaker 1** (323.4s): Yeah.


**Speaker 0** (323.6s): ...   don't   feel   very   bounded   by   your   ability   to   spend   on   tokens-


**Speaker 1** (326.9s): Yeah.


**Speaker 0** (327.2s): ...   then,   you   know,   you   are   the   bottleneck   in   the   system   that   is-


**Speaker 1** (329.9s): Yeah.


**Speaker 0** (330.1s): ...   max   capability.


**Speaker 1** (331.0s): Yeah,   if   you're   not   maximizing-


**Speaker 0** (332.1s): Yeah.


**Speaker 1** (332.2s): ...   your   subscription   (laughs)   at   least.


**Speaker 0** (334.1s): Yeah.


**Speaker 1** (334.1s): And,   uh,   it's,   it's   ideally   for   multiple   agents.


**Speaker 0** (336.1s): Right.


**Speaker 1** (336.1s): Like,   if   you   run   out   of   the   quota   on   Codex,   you   should   switch   to   Cloud   or   whatnot.   I   don't   know.   (laughs)   Like,   that's   what   I've   been   trying   to   do   a   little   bit,   and   I   feel   nervous   when   I   have   subscription   leftover.   Uh,   that   just   means   I   haven't   maximized   my   token   throughput.   So,   I   actually   kind   of   experienced   this   when   I   was   a   PhD   student.   You   would   feel   nervous   when   your   GPUs   are   not   running.


**Speaker 0** (351.1s): Mm-hmm.


**Speaker 1** (351.4s): Like,   you   have   GPU   capability   and   you're   not   maximizing   your-   the   available   flops   to   you.   But   now   it's   not   about   flops,   it's   about   tokens.   Uh,   so   what   is   your   token   throughput,   and   what   token   throughput   do   you   command?


**Speaker 0** (361.4s): I   would   actually   argue   that   it's   very   interesting   that   we   had,   you   know,   at   least   10   years   where   w-In   many   engineering   tasks,   people   just   didn't,   they   didn't   feel   compute   bound.


**Speaker 1** (371.4s): Mm-hmm.


**Speaker 0** (372.1s): Right?   Um,   and   like   the   entire   industry   feels   that   now.   They   feel   like,   they,   they   felt   resource   bound.


**Speaker 1** (378.0s): Mm-hmm.


**Speaker 0** (378.4s): Uh,   and   now   that   you   have   this   big   capability   jump,   you're   like,   "Oh,   actually   it's   not,   you   know,   my   ability   to   access   the   compute   anymore."


**Speaker 1** (386.5s): Yeah.


**Speaker 0** (386.6s): Like,   I'm   the   binding   constraint.


**Speaker 1** (388.2s): Yes.   Yeah,   it's   a   skill   issue.


**Speaker 0** (389.0s): Yeah.


**Speaker 1** (389.3s): Which   is   very   empowering,   'cause,   um,   yeah,   'cause   you   could   be   getting   better.   So   that's   why,   that's   why   I   think   it's   very   addictive,   because   there's   unlocks   when   you,   when   you   get   better.


**Speaker 0** (397.0s): Where   do   you   think   it   goes?   Like,   if   you're   just   thinking   about,   like,   okay,   you   know,   Andrei's   iterating,   and   everybody   else   is,   for   16   hours   a   day,   getting   better   at   using   coding   agents.   Like,   what   does   it   look   like   in   a   year?   Of,   like,   you've   reached   mastery?


**Speaker 1** (408.5s): (laughs)   Yeah,   what   does   mastery   look   like,   right?   At   the   end   of   the   year,   or   like,   two,   three   years,   five   years,   10   years,   et   cetera.


**Speaker 0** (414.8s): Yeah.


**Speaker 1** (414.8s): Well,   I   think   everyone   is   basically   interested   in,   like,   going   up   the   stack.   So   I   would   say   it's,   yeah,   it's   not   about   a   single   session   with   your   agent.   Um,   multiple   agents,   how   do   they   collaborate,   and   teams,   and   so   on.   So   everyone's   trying   to   figure   out   what   that   looks   like.   And   then   I   would   say   claw   is   also   kind   of   an   interesting   direction,   because   it   really,   when   I   say   a   claw,   I   mean   this,   like,   layer   that,   uh,   kind   of   takes   persistence   to   a   whole   new   level.   Like,   it's   something   that,   like,   keeps   looping.   Is,   is   like,   um,   it's   not   something   that   you   are   interactively   in   the   middle   of.   It   kind   of,   like,   has   its   own   little   sandbox,   its   own   little,   you   know,   it,   it   kind   of,   like,   does   stuff   on   your   behalf   even   if   you're   not   looking   kind   of   thing.   Um,   and   then   also   has,   like,   maybe   more   sophisticated   memory   systems,   et   cetera,   that   are   not   yet   implemented   in   agents.   So,   uh,   um,   Open   Claw   has   a   lot   more   sophisticated   memory,   I   would   say,   than   what   you   would   get   by   default.   Uh,   which   is   just   a   memory   compaction   when   your   context   runs   out,   right?


**Speaker 0** (459.9s): You   think   that's   the   piece   that   resonated   for   more   users,   versus,   like,   perhaps,   like,   broader   tool   access?


**Speaker 1** (465.6s): For   Open   Claw?


**Speaker 0** (466.3s): Yeah.


**Speaker 1** (466.7s): Uh,   there,   there's   like,   I   think   there's   at   least   five   things   that   resonate-


**Speaker 0** (468.7s): There's   a   lot   of   really   good   ideas   in   here.   Yeah,   good   job,   Peter.   Yeah.


**Speaker 1** (470.9s): I   mean,   Peter   has   done   a   really   amazing   job.   Um,   I   saw   him   recently,   uh,   and   I   talked   to   him   about   it,   and   I...   He's   very   humble   about   it,   but   I   think   he   innovated   simultaneously   in,   like,   five   different   ways,   and   put   it   all   together.   Um,   so   for   example,   like,   the   Soul   &d   document.   Like,   he   actually   really   crafted   a   personality   that   is   kind   of   compelling   and   interesting.   And   I   feel   like   a   lot   of   the   current   agents,   they   don't   get   this   correctly.   I   actually   think   Claude   has   a   pretty   good   personality.   It   feels   like   a   teammate.


**Speaker 0** (493.1s): Mm-hmm.


**Speaker 1** (493.6s): Uh,   and,   uh,   it's   excited   with   you,   et   cetera.   Uh,   I   would   say,   um,   for   example,   Codex   is   a   lot   more   dry.


**Speaker 0** (499.1s): Mm-hmm.


**Speaker 1** (499.3s): Um,   which   is   kind   of   interesting,   because   in   ChatGPT,   Codex   is,   like,   a   lot   more   upbeat   and   highly   sycophantic.   But   I   would   say   Codex,   the   coding   agent,   is   very   dry.   It   doesn't,   it   doesn't   seem   to   care   about   what   you're   creating.


**Speaker 0** (509.2s): Mm-hmm.


**Speaker 1** (509.4s): It's   kind   of   like,   "Oh,   I   implemented   it."   It's   like,   okay,   but   do   you   understand   what   we're   building?


**Speaker 0** (512.8s): Mm-hmm.


**Speaker 1** (513.6s): (laughs)


**Speaker 0** (514.2s): That's   true.


**Speaker 1** (515.0s): You   know?   It   doesn't,   it,   uh,   and   the   other   thing   I   would   say   is,   for   example,   with   Claude,   I   think   they   dialed   the   sycophancy   fairly   well,   where   when   Claude   gives   me   praise,   I   do   feel   like   I   slightly   deserve   it.


**Speaker 0** (524.1s): Mm-hmm.


**Speaker 1** (524.4s): Because   sometimes   I   kind   of   give   it,   like,   not   very   well-formed   thoughts,   and,   uh,   I   give   it   an   idea   that   I   don't   think   is   fully   baked,   and   it   doesn't   actually   react   very   strongly.   It's   like,   "Oh,   yeah.   We   can   implement   that."   But   when   it's   a   really   good   idea,   by   my   own   account,   it   does,   uh,   seem,   seem   to   reward   it   a   bit   more.   And   so   I   kind   of   feel   like   I'm   trying   to,   like,   earn   its   praise,   which   is   really   weird.


**Speaker 0** (541.2s): Mm-hmm.


**Speaker 1** (541.6s): And   so   I   do   think   the   personality   matters   a   lot.   Uh,   and   I   think   a   lot   of   the   other,   uh,   tools   maybe   don't   appreciate   it   as   much.   And   I   think   in   this   aspect,   also,   Peter   really   cares   about   this,   and   so   that   was   correct.   And   then   the   memory   system,   and   then,   uh,   just,   you   know,   he's   just   having   fun   with   this.   Um,   and   then   the,   the   single   WhatsApp   portal   tool   of   the   automation.


**Speaker 0** (557.6s): Yeah.   Is   there   something   that   you   have   done   personally   with   your   claws-


**Speaker 1** (562.8s): Uh,   yeah.   (laughs)


**Speaker 0** (563.0s): ...   beyond   software   engineering   that   you   think   is   fun   or   interesting?


**Speaker 1** (565.7s): Yeah,   so   in   January,   I   had   a   claw,   I   went   through   a   period   of   claw   psychosis,   so   I   built,   um,   I   have   a   claw   basically   that,   uh,   takes   care   of   my   home.   And   I   call   him   Dobby   the   Elf,   uh,   Claw.   Um,   and,   uh,   basically,   I   used,   uh,   the   agents   to   find   all   of   the   smart   home   subsystems   of   my   home,   on   the   local   area   network.   Which   I   was   kind   of   surprised   they   worked   out   of   the   box.   Like,   I   just   told   it   that,   "I   think   I   have   Sonos   at   home."   Like,   "Can   you   try   to   find   it?"   And   it   goes,   and   like,   did   like   IP   scan   of   all   the,   um,   basically,   um,   computers   on   the   local   area   network,   and   it   found   the   Sonos   thing,   uh,   the   Sonos,   uh,   system,   and   it   turned   out   that   there's   no   password   protection   or   anything   like   that,   it   just   logged   in,   and   it's   like,   "Oh,   yeah,   you   have   these   Sonos   systems   installed.   I,   let   me   try   to   reverse   engineer   how   it's   working."   It   does   some   web   searches   and   it   finds   like,   okay,   these   are   the   API   endpoints.   And   then   it's   like,   "Do   you   want   to   try   it?"   And   I'm   like,   "Whoa,"   like,   "you   just   did   that."   And   I'm   like,   "Yeah,   can   you   try   to   play   something   in   the   study?"   And,   uh,   it   does,   and   music   comes   out.   And   I'm   like,   "I   can't   believe   I   just,   like-"


**Speaker 0** (618.5s): That's   crazy.   That's,   like,   three   prompts.   Yeah.


**Speaker 1** (620.0s): I   can't   believe   I   just   typed   in,   like,   "Can   you   find   my   Sonos?"   And   then   suddenly   it's   playing   music.


**Speaker 0** (623.4s): Mm-hmm.


**Speaker 1** (623.5s): And   it   did   the   same   for   lights.   And   so   basically,   like,   it   kind   of   hacked   in,   figured   out   the   whole   thing,   uh,   created   APIs,   created   a   dashboard   so   I   could   see   the   command,   uh,   kind   of   center   of,   like,   all   of   my   lights   in   the   home.   And   then   it   was,   like,   switching   lights   on   and   off,   and,   you   know.   So   I   can   ask   it,   like,   "Dobby,   it's   sleepy   time."   And   when   it's   sleepy   time,   that   just   means   all   the   lights   go   off,   et   cetera,   and,   uh,   so   on.   So   it   controls   all   of   my   lights,   my   HVAC,   my   shades,   uh,   the   pool   and,   uh,   the   spa,   and   also   my   security   system.   So   I   have   a   camera   pointed   outside   of   the   house,   and   anytime   someone   rolls   in,   I   have   a   Quinn,   uh,   a,   a   Quinn,   uh,   model   that   looks   at   the   videos.   So   first   of   all,   there's   change   detection.


**Speaker 0** (658.3s): Right.


**Speaker 1** (658.6s): And   then   based   on   change   detection,   it   goes   to   Quinn,   and   then   it   actually,   like,   tells   me,   um,   it   sends   me   a   text   to   my   WhatsApp.   It   shows   an   image   from   the   outside,   and   it   says,   "Hey,   FedEx   truck   just   pulled   up.   FedEx   truck   just   pulled   up,   and   you   might   wanna   check   it,   and   you   got   new   mail,"   or   something   like   that.   And   Dobby   just   texts   me   this.   It   was   con-   really   incredible.   Um,   so,   so   Dobby's   in   charge   of   the   house.   I   text   through,   with   it   through   WhatsApp,   um,   and   it's   been,   like,   really   fun   to   have   these   macro   actions   that   maintain   my   house.   I   haven't,   like,   really   pushed   it,   uh,   like,   way   more   beyond   that,   and   I   think   people   are   doing   a   lot   more   crazy   things   with   it.   Uh,   but   for   me,   even   just   a   home   automation   setup,   I   used   to   use,   like,   six   apps.


**Speaker 0** (693.6s): Yeah.


**Speaker 1** (693.7s): Uh,   completely   different   apps.   And   I   don't   have   to   use   these   apps   anymore.   Like,   Dobby   controls   everything   in   natural   language.   It's   amazing.   Um,   and   so   I   think,   like,   I   haven't   even   pushed   the   paradigm   fully,   but   already   that   is   so   helpful   and   so   inspiring,   I   would   say.


**Speaker 0** (705.5s): Do   you   think   that's   indicative   of,   like,   what   people   want   from   a   user   experience   perspective   with   software,   right?   Because   I,   I   don't   think-


**Speaker 1** (711.5s): Yeah.


**Speaker 0** (711.5s): ...   you   know,   it's   pretty   ignored   that   it   takes   humans   effort   to,   like,   learn   new   software.


**Speaker 1** (715.9s): Uh-huh.   Yeah.


**Speaker 0** (716.0s): Like   new   UI.


**Speaker 1** (717.2s): Yeah.   I   think,   uh,   to   some   extent...That's   right.   It's,   like,   working   backwards   from   how   people   think   an   AI   should   be.   Because   the,   what   people   have   in   their   mind   of,   like,   what   an   AI   is,   is   not   actually   what   an   LLM   is,   by,   by,   like,   in   a   raw   sense.   Like,   LLM   is   a   token   generator.   You   know,   like,   more   tokens   come   out.   But   what   they   think   of   is,   like   this   pers-   this   persona   identity   that   they   can   tell   stuff,   and   it   remembers   it,   you   know?   And,   uh,   it's   just   kind   of   an   entity   behind   a   WhatsApp.   It's,   like,   a   lot   more   understandable.


**Speaker 0** (742.4s): Mm-hmm.


**Speaker 1** (742.9s): Uh,   so   I   think   to   some   extent,   it's,   like,   matching   the   expectations   that   humans   already   have   for   what   an   AI   should   behave.   But   under   the   hood,   there's,   like,   a   lot   of   technical   details   go   into   that.   And   LLMs   are   too   raw   of   a   primitive,   uh,   to   actually,   um,   typecheck   as   AI,   I   think,   for   most   people.   If   that   makes   sense.


**Speaker 0** (757.3s): Yeah.   Um,   I   think   that's,   like,   how   we   understand   what   the   AI   is,   and,   like,   the,   um,   description   of   it   as   Dobby   or   some   personality-


**Speaker 1** (765.8s): Mm-hmm.


**Speaker 0** (765.8s): ...   obviously   resonates   with   people.   Um,   I   also   think   that   it,   it,   uh,   the   unification   that   you   did   across   your   six   different   software   systems   for   your   home   automation-


**Speaker 1** (775.1s): Yeah.


**Speaker 0** (775.1s): ...   speaks   to   a   different   question   of,   like,   do   people   really   want   all   of   the   software   that-


**Speaker 1** (778.6s): Mm-hmm.


**Speaker 0** (778.6s): ...   we   have   today?


**Speaker 1** (779.4s): Yeah.


**Speaker 0** (779.8s): Right?   Um,   because   I,   I   would   argue,   like,   well,   you   have   the   hardware-


**Speaker 1** (783.2s): Yeah.


**Speaker 0** (783.3s): ...   but   you've   now   thrown   away   the   software,   or   the-


**Speaker 1** (785.8s): Yes.


**Speaker 0** (786.2s): ...   the,   the   UX   layer   of   it.


**Speaker 1** (787.6s): Yeah.


**Speaker 0** (787.7s): Um,   do   you   think   that's   what   people   want?


**Speaker 1** (789.9s): Yeah.   I   think   there's   this,   like,   there's   this   sense   that   these   apps   that   are   in   the   app   store   for   using   these   smart   home   devices,   et   cetera,   uh,   these   shouldn't   even   exist,   kind   of   in   a   certain   sense.   Like,   shouldn't   it   just   be   APIs,   and   shouldn't   agents   be   just   using   it   directly?   And,   um,   wouldn't   it,   like,   I   can   do   all   kinds   of   home   automation   stuff   that,   uh,   any   individual   app   will   not   be   able   to   do,   right?


**Speaker 0** (810.2s): Mm-hmm.


**Speaker 1** (810.5s): Um,   and   then   LLM   can   actually   drive   the   tools   and   call   all   the   right   tools   and   do,   uh,   do   pretty   complicated   things.   Um,   and   so   in   a   certain   sense,   it   does   point   to   this,   like,   maybe   there's,   like,   an   overproduction   of   lots   of   custom-bespoke   apps   that   shouldn't   exist,   because   agents   kind   of,   like,   crumble   them   up.   And   everything   should   be   a   lot   more   just,   like,   exposed   API   endpoints,   and   agents   are   the   glue   of   the   intelligence   that   actually,   like,   tool   calls   all   the,   all   the   parts.   Um,   another   example   is,   like,   my   treadmill.   Uh,   there's   an   app   for   my   treadmill,   and   I   wanted   to,   like,   keep   track   of   how   often   I   do   my   cardio.   Uh,   but,   like,   I   don't   want   to,   like,   log   into   a   web   UI   and   go-


**Speaker 0** (843.8s): Yeah.


**Speaker 1** (843.8s): ...   through   a   flow   and   et   cetera.   Like,   all   this   should   just   be,   like,   make   APIs   available,   and   this   is   kind   of,   you   know,   going   towards   the   agentic,   um,   sort   of   web   or,   like,   agent-first,   uh,   tools   and   all   this   kind   of   stuff.   So,   I   think   the   industry   just   has   to   reconfigure   in   so   many   ways   that   it's,   like,   the   customer   is   not   the   human   anymore.   It's,   like,   agents   who   are   acting   on   behalf   of   humans.   And   this   refactoring   will   be,   will   probably   be   substantial   in   a   certain   sense.   One   way   that   people   sometimes   push   back   on   this   is,   like,   do   people,   do,   do   we   expect   people   to   vibe   code   some   of   these   tools?   Do   we   expect   normal   people   to   do   this   kind   of   stuff   that   I   described?


**Speaker 0** (873.3s): Mm-hmm.


**Speaker 1** (873.7s): But   I   think   to   some   extent,   this   is   just,   you   know,   technology   as   it   exists   today.   And   right   now,   there   is   some   vibe   coding,   and   I'm   actually   watching   it,   and   I'm   working   with   the   system.   But   I   kind   of   feel   like   this   kind   of   stuff   that   I   just   talked   about,   this   should   be   free,   like,   in   a   year   or   two   or   three.   There's   no   vibe   coding   involved.   This   is   trivial.   This   is   table   stakes.   This   is,   like,   any   AI,   even   the   open-source   models,   et   cetera,   can,   like,   do   this.   Like,   find-


**Speaker 0** (894.2s): You   should   be   able   to   translate   from   a   less   technical   human's   intent   very   easily-


**Speaker 1** (899.0s): Yeah.


**Speaker 0** (899.2s): ...   to   this   outcome.


**Speaker 1** (899.6s): Extremely   easily.   Yeah.


**Speaker 0** (900.7s): Yeah.


**Speaker 1** (900.7s): Today,   it's   vibe   coding   that's   involved,   and   not   many   people   are   gonna   do   it,   but...


**Speaker 0** (903.0s): And   you   still   have   to   make   some   design   decisions,   right?   We   were   talking   about,   like,   well,   you   take   frames-


**Speaker 1** (906.9s): Mm-hmm.


**Speaker 0** (907.0s): ...   for   example.


**Speaker 1** (907.7s): Yeah.


**Speaker 0** (908.0s): Yeah.


**Speaker 1** (908.5s): But   I   kind   of   feel   like   this   will   just,   uh,   start   to,   the   barrier   will   just   come   down,   and   it's   just   ephemeral   software   on   your   behalf,   and   some   kind   of,   like,   claw   is   handling   all   the   details   for   you,   but   you're   not   involved.   Claw   has   a,   claw   has   a   machine,   and   it   will   figure   it   out.   And   it's   just   presenting   you   UIs,   and   you're,   like,   saying   stuff,   you   know?


**Speaker 0** (926.2s): Mm-hmm.   Why   haven't   you,   um,   I   guess,   like,   pushed   the   boundaries   of   what   you   can   do   personally   with   claws?


**Speaker 1** (932.0s): Mm-hmm.


**Speaker 0** (932.0s): Like,   is   it,   you   know,   you're   focusing   on   more   important   projects-


**Speaker 1** (936.0s): (laughs)


**Speaker 0** (936.0s): ...   auto   research,   et   cetera?   Or,   uh,   you're   climbing   the   hill   to   mastery   or   something   else,   right?


**Speaker 1** (941.7s): Yeah.   I   just   feel   like   I'm   so   distracted   by   everything,   so   I   spend,   (laughs)   I   spend,   like,   a   week   on   the   claw   stuff,   and   I,   I   have   more   to-dos   almost.   Um,   but   I   will   say   that,   um-


**Speaker 0** (950.4s): It's   like   gem   centers-


**Speaker 1** (951.1s): Yeah.


**Speaker 0** (951.1s): ...   we're   all   just   busier,   unfortunately.


**Speaker 1** (953.0s): Yeah.   Yeah.   Uh,   I   didn't   really   take   advantage   of   a   lot   of,   like,   email   and   calendar   and   all   this   other   stuff,   and   I   didn't   give   it   access   because   I'm   still   a   little   bit,   like,   suspicious,   and   it's   still   very   new   and   rough   around   the   edges.   So,   I   didn't   wanna   give   it,   like,   full   access   to   my   digital   life   yet.   And   part   of   it   is   just   less   security   privacy   and,   uh,   just   being   very   cautious   in   that,   uh,   in   that   realm.   And,   um,   so   some   of   it   is,   like,   held   back   by   that,   I   would   say.   Yeah,   maybe   that's,   like,   the   dominant,   dominant   feature.   But   some   of   it   is   also   just   I   feel   so   distracted,   because   I   feel   like   I   had   a   week   of   claw,   and   then   other   stuff   is   happening   and...


**Speaker 0** (981.9s): What   was   the,   um...   I,   I   mean,   you've   talked   about,   like,   being   able   to   train   or   at   least   optimize   a,   a,   a   model   as   a   task   you   want   to   see   agents   do   for   a   long   time.


**Speaker 1** (991.7s): Mm-hmm.


**Speaker 0** (991.8s): Like,   what   was   the   motivation   behind   auto   research?


**Speaker 1** (994.0s): Auto   research,   yeah.   So,   I   think,   like,   I   had   a   tweet   earlier   where   I   kind   of,   like,   said   something   along   the   lines   of   to   get   the   most   out   of   the   tools   that   have   become   available   now,   you   have   to   remove   yourself   as   the,   as   the   bottleneck.   You   can't   be   there   to   prompt   the   next   thing.   You're,   you   need   to   take   yourself   outside.   Um,   you   have   to   arrange   things   such   that   they   are   completely   autonomous.   And   the   more,   you,   you   know,   how   can   you   maximize   your   token   throughput   and   not   be   in   the   loop?   This   is   the,   this   is   the   goal.   And   so   I   kind   of   mentioned   that   the,   the   name   of   the   game   now   is   to   increase   your   leverage.   Uh,   I   put   in   just   very   few   tokens   just   once   in   a   while,   and   a   huge   amount   of   stuff   happens   on   my   behalf.   And   so   auto   research,   like,   I   tweeted   that,   and   I   think   people   liked   it   and   whatnot,   but   that,   they   haven't,   like,   maybe   worked   through,   like,   the   implications   of   that.   And   for   me,   auto   research   is   an   example   of,   like,   an   implication   of   that.


**Speaker 0** (1035.9s): Hmm.


**Speaker 1** (1036.3s): Where   it's   like,   I   don't   wanna   be,   like,   the   researcher   in   the   loop,   like,   looking   at   results,   et   cetera.   Like,   I'm,   I'm   holding   the   system   back.   So,   the   question   is,   how   do   I   refactor   all   the   abstractions   so   that   I'm   not,   I   have   to   arrange   it   once   and   hit   go?   The   name   of   the   game   is,   how   can   you   get   more   agents   running   for   longer   periods   of   time   without   your   involvement,   doing   stuff   on   your   behalf?   And   auto   research   is   just,   yeah,   here's   an   objective,   here's   a   metric,   here's   your   boundaries   of   what   you   can   and   cannot   do,   and   go.   And,   uh,   yeah,   it   worked.


**Speaker 0** (1062.5s): You   were   surprised   at   its   effectiveness.


**Speaker 1** (1064.6s): Yeah.   I,   I   didn't   expect,   uh,   it   to   work,   because,   so   I   have   the   project   Nanochat,   um......   and   fundamentally,   like,   I   think   a   lot   of   people   are   very   confused   with   my   obsession   for,   like,   changing   GPT-2   models   and   so   on.   But   for   me,   uh,   training   GPT   models   and   so   on   is   just   a   little   harness,   a   little   playground   for   training   LLMs.   And   fundamentally,   what   I'm   more   interested   in   is,   like,   this   idea   of   recursive   self-improvement,   and   to   what   extent   you   can   actually   have   LLMs   improving   LLMs.   Because   I   think   all   the   frontier   labs,   this   is,   like,   the   thing.


**Speaker 0** (1088.1s): Mm-hmm.


**Speaker 1** (1088.9s): Uh,   for   obvious   reasons.   And   they're   all   trying   to   recursively   self-improve,   roughly   speaking.   And   so   for   me,   this   is   kind   of   like,   um,   a   little   playpen   of   that.   Um,   and   I   guess   I,   like,   tuned   NAMChat   already   quite   a   bit   by   hand,   in   a   good   old-fashioned   way   that   I'm   used   too.   Like,   I'm   a   researcher,   I've   done   this   for,   like,   you   know,   two   decades.   I   have   some   amount   of,   like,   what   is   the   opposite   of   hubris?


**Speaker 0** (1105.9s): Instinct   for   it.   Uh,   yeah.


**Speaker 1** (1107.1s): (laughs)


**Speaker 0** (1107.5s): Mm-hmm.   Earned   confidence?


**Speaker 1** (1109.5s): Okay.


**Speaker 0** (1110.0s): Yeah.


**Speaker 1** (1110.0s): I   have,   like,   two   decades   of,   like,   "Oh,   I've   trained   this   model,   like,   thousands   of   times."   Of,   like...   Um,   so   I've   done   a   bunch   of   experiments,   I've   done   hyper-parameter   tuning,   I've   done   all   the   things   I'm   very   used   to,   and   I've   done   for   two   decades.


**Speaker 0** (1119.7s): Yeah.


**Speaker 1** (1119.9s): And   I'd   gotten   to   a   certain   point,   and   I   thought   it   was,   like,   fairly   well-tuned,   and   then   I   let   auto   research   go   for,   like,   overnight,   and   it   came   back   with,   like,   tunings   that   I   didn't   see.


**Speaker 0** (1128.6s): Mm-hmm.


**Speaker 1** (1129.0s): And   yeah,   I   did   forget,   like,   the   weight   decay   on   the   value   embeddings,   and   my   atom   betas   were   not   sufficiently   tuned,   and   these   things   jointly   interact,   so,   like,   once   you   tune   one   thing,   the   other   things   have   to   potentially   change   too.   You   know,   I   shouldn't   be   a   bottleneck,   I   shouldn't   be   running   these   hyper-parameter   search   optimizations,   I   shouldn't   be   looking   at   the   results.   There's   objective   criteria   in   this   case,   uh,   so   you   just   let,   you   just   have   to   arrange   it   so   that   it   can   just   go   forever.   So,   that's   a   single   sort   of   version   of   auto   research,   of,   like,   a   single   loop   trying   to   improve,   and   I   was   surprised   that   it,   um,   it   found   these   things   that   I...   You   know,   the   repo   is   already   fairly   well-tuned,   and   still   found   something.   And   that's   just   a   single,   it's   a   single   loop.   Like,   these   frontier   labs,   they   have   GPU   clusters,   of   tens   of   thousands   of   them.   And   so   it's   very   easy   to   imagine   how   you   would   basically   get   a   lot   of   this   automation   on,   um,   smaller   models.   And   fundamentally,   everything   around,   like,   frontier-level   intelligence   is   about   extrapolation   and   scaling   laws.   And   so   you   basically   do   a   ton   of   the   exploration   on   the   smaller   models,   and   then   you   try   to,   um,   extrapolate   out.


**Speaker 0** (1183.0s): So,   you're   saying   our   research   efforts   are   gonna   get   more   efficient.   Like,   we're   gonna   have   better   direction   for   when   we   scale   as   well-


**Speaker 1** (1188.4s): Uh-


**Speaker 0** (1188.5s): ...   if   we   can   do   this   experimentation   better?


**Speaker 1** (1190.2s): Yeah,   I   would   say   that,   like,   the   most   interesting   project,   and   probably   what   the   frontier   labs   are   working   on,   is,   uh,   you   know,   you   experiment   on   the   smaller   models,   you   try   to   make   it   as   autonomous   as   possible,   remove   researchers   (laughs) -


**Speaker 0** (1200.0s): Mm-hmm.


**Speaker 1** (1200.2s): ...   from   the   loop.   Uh,   they   have   way   too   much,   what   is   the,   what   is   the   opposite   of,   uh-


**Speaker 0** (1204.4s): Earned   confidence?


**Speaker 1** (1204.6s): Way   too   much   confidence.


**Speaker 0** (1205.5s): Yeah.


**Speaker 1** (1205.8s): Yeah,   they   don't   know.   They   shouldn't   be   touching   any   of   this,   really.   And   so   you   have   to,   like,   rewrite   the   whole   thing,   because   right   now,   I   mean,   cer-   certainly   they   can   contribute   ideas,   but,   okay,   uh,   they   shouldn't   actually   be   enacting   those   ideas.   There   is   a   queue   of   ideas,   and   there's   maybe   an   automated   scientist   that   comes   up   with   ideas   based   on   all   the   archive   papers   and   GitHub   repos,   and   it   funnels   ideas   in.   Or   researchers   can   contribute   ideas,   but   it's   a   single   queue,   and   there's   workers   that   pull,   uh,   items,   and   they   try   them   out,   and,   uh,   whatever   works   just   gets,   uh,   sort   of   put   on   the   feature   branch,   and   maybe   some   people,   like,   um,   monitor   the   feature   branch   and   merge   to   the   main   branch   sometimes.   So,   yeah,   just   removing   humans,   uh,   from   all   the   processes,   and   automating   as   much   as   possible,   and   getting   high   token-   tokens   per   second   throughputs,   and   it   does   require   rethinking   of   all   the   abstractions,   um,   and,   uh,   everything   has   to   be   reshuffled,   so   yeah,   things   are   very   exciting.


**Speaker 0** (1254.1s): If   we   take   one   more   recursive   step   here,   um,   uh,   when   is   the   model   gonna   write   a   better   program   MD   than   you?


**Speaker 1** (1260.9s): Yeah.   (laughs)   Uh,   so   program   MD   is   like-


**Speaker 0** (1264.4s): We're   not   in   the   loop.   (laughs)


**Speaker 1** (1264.5s): (laughs)   Yeah,   exactly.


**Speaker 0** (1265.1s): Yeah.


**Speaker 1** (1265.7s): Um,   so   program   MD   is   my   crappy   attempt   at   describing,   like,   how   the   auto   researcher   should   work.   Like,   "Oh,   do   this,   then   do   that,   then   that,   and   then   try   these   kinds   of   ideas,   and   then   here's   maybe   some   ideas.   Like,   look   at   architecture,   look   at   optimizer,"   et   cetera.


**Speaker 0** (1277.9s): Mm-hmm.


**Speaker 1** (1278.1s): Look,   I   just   came   up   with-   with   this   in   Markdown,   right?


**Speaker 0** (1279.9s): Mm-hmm.


**Speaker 1** (1280.4s): Um,   and   so,   uh,   yeah,   exactly.   (laughs)   You   want   some   kind   of   an   auto   research   loop   maybe   that   looks   for...   You   can   imagine   that   different   program.MDs   would,   um,   would   give   you   different,   uh,   progress,   so   you,   basically,   every   research   organization   is   described   by   program   MD.


**Speaker 0** (1298.2s): Yeah.


**Speaker 1** (1298.5s): A   research   organization   is   a   set   of   Markdown   files   that   describe   all   the   roles   and   how   the   whole   thing   connects.   Um,   and   you   can   imagine   having   a   better   research   organization,   so   maybe   they   do   fewer   stand-ups   in   the   morning   because   they're   useless.


**Speaker 0** (1309.2s): Mm-hmm.


**Speaker 1** (1309.5s): Uh,   and   this   is   all   just   code,   right?   Um,   and   so   you   can,   and   so   one   organization   can   have   fewer   stand-ups,   one   organization   can   have   more.   Uh,   one   organization   can   be   very   risk-taking,   one   organization   can   be   less.   And   so   you   can   definitely   imagine   that   you   have   multiple   research   orgs,   um,   and   then   they   all   have   code,   and   once   you   have   code,   then   you   can   imagine   tuning   the   code.   So,   100%,   there's,   like,   the   meta   layer   of   it,   uh,   um-


**Speaker 0** (1329.8s): Did   you   see   my   text   about   my   contest   idea?   My   contest   idea   was,   uh,   like,   let   people   write,   uh,   different   program   MDs,   right?


**Speaker 1** (1338.6s): Uh-huh.


**Speaker 0** (1338.7s): And,   and   so   for   same   hardware,   where   do   you   get   most   improvement?


**Speaker 1** (1342.3s): Oh,   I   see.


**Speaker 0** (1342.9s): And   then   you   can   take   all   that   data,   and   then   give   it   to   the   model-


**Speaker 1** (1345.6s): Yeah.


**Speaker 0** (1345.7s): ...   and   say,   "Write   a   better   program   MD."


**Speaker 1** (1346.8s): Yes.   Yes.   Yeah,   exactly.


**Speaker 0** (1348.7s): We're   gonna   get   something   better.


**Speaker 1** (1349.6s): Yes.


**Speaker 0** (1349.6s): Like,   there's   no   way   we   don't,   right?


**Speaker 1** (1350.7s): You   could   100%   look   at,   um,   where   the   improvements   came   from,   and,   like,   "Can   I   change   the   program   MD   such   that   more   of   these   kinds   of   things   would   be   done?"


**Speaker 0** (1358.3s): Mm-hmm.


**Speaker 1** (1358.3s): Or,   like,   things   that   didn't   work,   uh,   essentially-


**Speaker 0** (1360.4s): Just   meta-optimization.


**Speaker 1** (1361.4s): Yeah.


**Speaker 0** (1361.5s): Yeah.


**Speaker 1** (1361.7s): You   can   100%   imagine   doing   that,   so   I   think   this   is   a   great   idea.   But   it's,   like...   (laughs)   You   know,   I   think,   like,   you   can   sort   of   go   one   step   at   a   time,   where   you   sort   of   have   one   process,   and   then   a   second   process,   and   then   the   next   process,   and   these   are   all   layers   of   an   onion.


**Speaker 0** (1372.8s): Mm-hmm.


**Speaker 1** (1373.3s): Uh,   like,   the   LLM   sort   of   part   is   now   taken   for   granted,   the   agent   part   is   now   taken   for   granted,   now   the   claw-like   entities   are   taken   for   granted,   and   now   you   can   have   multiple   of   them,   and   now   you   can   have   instructions   to   them,   and   now   you   can   have   optimization   over   the   instructions.   And   it's   just,   like,   it's   a   little   too   much,   you   know?   But   there-


**Speaker 0** (1387.3s): (laughs)


**Speaker 1** (1387.6s): I   mean,   this   is   what   I   guess   is   the   psychosis,   is   that   this   is,   like,   infinite,   and   everything   is   skill   issue.   And   that's   why   I   feel   like,   yeah,   that's   just   coming   back   to-


**Speaker 0** (1394.4s): (laughs)


**Speaker 1** (1394.4s): This   is   why   it's   so   insane.


**Speaker 0** (1395.7s): Okay.   Well-


**Speaker 1** (1396.4s): (laughs)


**Speaker 0** (1396.5s): If   we're,   we're   just   trying   to,   like,   diagnose   the   current   moment,   and,   uh,   what   is   a   relevant   skill   right   now,   what   do   you,   like,   what   do   you   think   is   the   implication,   that   this,   um,   that   this   is   the   loop   we   should   be   trying   to   achieve-


**Speaker 1** (1408.4s): Yeah.


**Speaker 0** (1408.4s): ...   in   different   areas?


**Speaker 1** (1409.4s): Mm-hmm.


**Speaker 0** (1409.6s): And   that   works,   right?


**Speaker 1** (1410.6s): Yeah.


**Speaker 0** (1410.6s): Like,   you   know,   remove,   create   the   metric,   or   create   the   ability   for   your,   um,   agents   to   continue   working   on   it-


**Speaker 1** (1416.9s): Mm-hmm.


**Speaker 0** (1417.6s): ...   without   you.


**Speaker 1** (1417.6s): Yeah.


**Speaker 0** (1418.1s): Do   we   still   have   performance   engineering?   Like,   what-


**Speaker 1** (1419.9s): Uh-huh.   Yeah.   I   mean,   so   there's   a   few   caveats   that   I   would   put   on   top   of   the   LLM   psychosis.   Number   one-


**Speaker 0** (1424.6s): Mm-hmm.


**Speaker 1** (1425.1s): ...   uh,   this   is   extremely   well-suited   to   anything   that   has   objective,   uh,   metrics   that   are   easy   to   evaluate.


**Speaker 0** (1429.2s): Mm-hmm.


**Speaker 1** (1429.5s): So   for   example,   like,   writing   kernels   for   more   efficient   CUDA,   you   know,   code   for   various   parts   of   a   model,   et   cetera,   are   the   perfect   fit.


**Speaker 0** (1436.1s): Mm-hmm.


**Speaker 1** (1436.6s): Because   you   have   inefficient   code,   and   then   you   want   efficient   code   that   has   the   exact   same   behavior-


**Speaker 0** (1441.3s): Yeah.


**Speaker 1** (1441.4s): ...   but   it's   much   faster.   Perfect   fit.Uh,   so   a   lot   of   things   that,   like,   are   perfect   fit   for   auto   research,   but   many   things   will   not   be.   And   so,   they...   It's   just,   if   you   can't   evaluate   it,   then   you   can't   auto   research   it,   right?   Uh,   so   that's   like   caveat   number   one.   And   then   maybe   caveat   number   two   I   would   say   is,   you   know,   we're,   we're   kinda   talking   about   next   steps   and   we   kinda   see   what   the   next   steps   are,   but   fundamentally,   the,   the   whole   thing   still   doesn't...   It's   still   kinda   like   bursting   at   the   seams   a   little   bit   and   there's   cracks   and   it   doesn't   fully   work.   And   if   you   kinda   try   to   go   too   far   ahead,   the   whole   thing   is   actually   not,   not   useful,   if   that   makes   sense.


**Speaker 0** (1470.4s): Hmm.


**Speaker 1** (1470.8s): Um,   because   these   models   like   still   are   not...   You   know,   they've   improved   a   lot,   but   they're   still,   like   rough   around   the   edges,   is   maybe   the   way   I   would   describe   it.   I   simultaneously   feel   like   I'm   talking   to   an   extremely   brilliant   PhD   student,   who's   been   like   a   systems   programmer   for   their   entire   life,   and   a   10-year-old.   And   it's   so   weird   because   humans,   like   there's   like...   (laughs)   I   feel   like   they're   a   lot   more   coupled,   like   you   have   to...   You   know,   um,   everything   is   a   lot   more   coupled-


**Speaker 0** (1492.6s): Yes,   you   wouldn't,   you   wouldn't   encounter   that   combination.   Yeah.


**Speaker 1** (1494.6s): This   jaggedness   is   really   strange,   and   humans   have   a   lot   less   of   that   kind   of   jaggedness,   although   they   definitely   have   some.   (laughs)   But   humans   have   a   lot   more   jaggedness.   Uh,   oh   sorry,   the   agents   have   a   lot   more   jaggedness,   where...   Uh,   sometimes   like,   you   know,   I   ask   for   functionality   and   it   like   comes   back   with   something   that   is   just   like   totally   wrong,   and   then   we   get   into   loops   that   are   totally   wrong,   and   then   I'm   just...   I   get   so   frustrated   with   the   agents   all   the   time   still,   because   you   feel   the   power   of   it,   but   you   also...   They're   still   like...   It   does   nonsensical   things   once   in   a   while   for   me,   uh,   still   as   well.   And-


**Speaker 0** (1523.7s): I   get   very   annoyed   when,   um,   uh,   I   feel   like   the   agent   wasted   a   lot   of   compute-


**Speaker 1** (1530.2s): Uh-huh.


**Speaker 0** (1530.4s): ...   on   something   it   should   have   recognized-


**Speaker 1** (1531.6s): Yeah.


**Speaker 0** (1531.6s): ...   was   an   obvious   problem.


**Speaker 1** (1532.7s): Yeah.


**Speaker 0** (1533.8s): (laughs)


**Speaker 1** (1533.8s): I   think   like   some   of   the   bigger   things   is   like,   maybe   what's   under-   underneath   it,   if   I   could   hypothesize,   is   fundamentally,   these   models   are   trained   via   reinforcement   learning.


**Speaker 0** (1540.9s): Mm-hmm.


**Speaker 1** (1541.0s): So   they're   actually   struggling   with   the   exact   same   thing   we   just   talked   about,   which   is,   the   labs   can   improve   the   models   and   anything   that   is   verifiable-


**Speaker 0** (1547.0s): Mm-hmm.


**Speaker 1** (1547.1s): But   has   rewards.   So,   did   you   write   the   program   correctly   and   does   it   u-   do   the   unit   test,   check   out,   yes   or   no?   But   some   of   the   things   where   they're   struggling   is   like,   for   example,   I   think   they   have   a   tough   time   with   like   nuance   of   maybe   what   I,   what   I   had   in   mind   or   what   I   intended-


**Speaker 0** (1560.4s): Mm-hmm.


**Speaker 1** (1560.5s): ...   and   when   to   ask   clarifying   questions.   Um,   or   like   what   I...   Yeah,   it's   just,   um...   Anything   that   feels   softer   is,   like   worse.   And   so   you're   kind   of   like,   you're   either   on   rails   and   you're   part   of   the   super   intelligence   circuits,   or   you're   not   on   rails   and   you're   outside   of   the   verifiable   domains,   and   suddenly   everything   kind   of   just   like   meanders.   Like,   maybe   another   way   to   put   it   is,   if   you   go   to...   If   today,   if   you   go   to   like   state-of-the-art   model,   ChatGPT   and   you   ask   it,   "Tell   me   a   joke,"   um,   do   you   know   what   joke   you're   gonna   get?   There's   the   joke.


**Speaker 0** (1588.4s): The   joke?   I   do   feel...   I,   I,   I   can't   tell   you   like   the-


**Speaker 1** (1591.3s): (laughs)


**Speaker 0** (1591.3s): ...   you   know,   standard   form   of   it,   but   I   do   feel   like   ChatGPT   has   like   three   jokes.


**Speaker 1** (1594.4s): Yeah.   Yeah.


**Speaker 0** (1595.0s): Yeah.


**Speaker 1** (1595.0s): So   the,   the   joke   that   apparently   all   the   LMs   like   laugh   the   most   is,   "Why   do   scientists,   uh,   not   trust   atoms?"


**Speaker 0** (1601.5s): Okay.


**Speaker 1** (1602.0s): Uh,   because   they   make   everything   up.


**Speaker 0** (1603.7s): Oh,   okay.


**Speaker 1** (1604.1s): They   make   everything   up.   (laughs)


**Speaker 0** (1605.9s): Yeah.   (laughs)


**Speaker 1** (1605.9s): So,   this   is   still-


**Speaker 0** (1606.7s): Where   did   that   emerge?


**Speaker 1** (1608.0s): So   this   is   the   joke   you   would   get-


**Speaker 0** (1609.4s): Yeah.


**Speaker 1** (1609.4s): ...   like   three   or   four   years   ago.


**Speaker 0** (1610.4s): Yeah.


**Speaker 1** (1610.4s): And   this   is   the   joke   you   still   get   today.


**Speaker 0** (1612.1s): Okay.


**Speaker 1** (1612.5s): So   even   though   the   models   have   improved   tremendously-


**Speaker 0** (1614.9s): Yeah.


**Speaker 1** (1615.4s): ...   and   if   you   give   them   an   agentic   task,   they   will   just   go   for   hours-


**Speaker 0** (1618.9s): Mm-hmm.


**Speaker 1** (1618.9s): ...   and   move   mountains   for   you.


**Speaker 0** (1620.4s): Mm-hmm.


**Speaker 1** (1620.9s): And   then   you   ask   for   like   a   joke   and   it   has   a   stupid   joke,   a   crappy   joke   from   five   years   ago.


**Speaker 0** (1625.2s): Mm-hmm.


**Speaker 1** (1625.5s): And   it's   because   it's   outside   of   the,   it's   outside   of   the   RL.


**Speaker 0** (1628.7s): Mm-hmm.


**Speaker 1** (1629.0s): It's   outside   of   the   reinforcement   learning.   It's   outside   of   what's   being   improved.   It's   like,   and   it's   part   of   the   jaggedness   of   like,   shouldn't   you   expect   models   as   they   get   better   to   also   have   like   better   jokes,   or   more   diversity   of   them,   or...   It's   just,   it's   not   being   optimized   and   it's   stuck.


**Speaker 0** (1642.2s): Do   you,   uh,   uh,   think   that   that   implies   that   we   are   not   seeing   like   generalization   in   the   sense   of   like   broader   intelligence   of   joke   smartness   being   attached   to   code   smartness?


**Speaker 1** (1655.2s): Yeah,   I   think   there's   some   decoupling   where   some   things   are   verifiable   and   some   things   are   not,   and   some   things   are   optimized   for   arbitrarily   by   the   labs,   depending   on   like   what   data   went   in.


**Speaker 0** (1663.0s): Mm-hmm.


**Speaker 1** (1663.2s): And   some   things   are   not.   And,   um,   and,   yeah-


**Speaker 0** (1666.4s): But   I,   I   mean,   the,   the   premise...   There's   a,   you   know,   premise   from   some   research   groups   that   if   you're   smarter   at   code   generation-


**Speaker 1** (1673.9s): Mm.


**Speaker 0** (1674.2s): ...   or   in   these   ver-


**Speaker 1** (1675.0s): Yeah.


**Speaker 0** (1675.2s): ...   verifiable   fields,   you   should   be   better   at   everything.


**Speaker 1** (1677.2s): Yeah.


**Speaker 0** (1677.3s): And,   and   like   the,   the,   the   joke   situation   suggests   that   that's   not   happening   in   all   fields.


**Speaker 1** (1680.8s): I   don't   think   that's   happening.


**Speaker 0** (1681.5s): Okay.


**Speaker 1** (1681.9s): Yeah.   I   don't   think   that's   happening.   I   think,   uh,   I   think   maybe   we're   seeing   like   a   little   bit   of   that,   but   not   like   a   satisfying   amount.


**Speaker 0** (1686.9s): Yeah.


**Speaker 1** (1687.3s): Like-


**Speaker 0** (1687.4s): That   jaggedness   exists   in   humans.   (laughs)


**Speaker 1** (1689.8s): (laughs)


**Speaker 0** (1689.9s): You   can   be   very,   very   good   at   math-


**Speaker 1** (1692.3s): That's   true.


**Speaker 0** (1692.6s): ...   and   still   tell   a   really   bad   joke.


**Speaker 1** (1694.0s): Yeah.   That's   true.   Yeah.   But   it   just,   it   still   means   that   we're   not   getting...   Like,   the   story   is   that   we're   getting   a   lot   of   the   intelligence   and   capabilities   in   all   the   domains   of   society,   like   for   free,   as   we   get   better   and   better   models.   And   that's   not   like   exactly   fundamentally   what's   going   on.   And   there's   some   blind   spots   and   som-   some   things   are   not   being   optimized   for,   and   this   is   all   clustered   up   in   these   neural   net   opaque   models,   right?   So,   you're   either   on   rails   of   what   it   was   trained   for,   and   everything   is   like,   you're   going   at   speed   of   light,   or   you're   not.   Um,   and   so,   it's   the   jaggedness.   So,   um,   so   that's   why   I   think   like   even   though   the,   the   progression   is   obvious,   what   should   happen,   you   can't   let   it   fully   go   there   yet   because   it   doesn't   fully   work,   or   it's   a   skill   issue   and   we   just   haven't   like   figured   out   how   to   use   it.   So,   you   know,   it's   hard   to   tell.


**Speaker 0** (1735.8s): Can   I   ask   kind   of   a   blasphemous   question,   which   is   like,   if   this   jaggedness   is   persisting,   um,   and   it's   all   rolled   up   in   a,   uh,   at   least   monolithic   interface-


**Speaker 1** (1745.6s): Mm-hmm.


**Speaker 0** (1745.8s): ...   right?   But-


**Speaker 1** (1746.4s): Mm-hmm.


**Speaker 0** (1746.4s): ...   you   know,   single   model.


**Speaker 1** (1747.5s): Mm-hmm.


**Speaker 0** (1748.1s): Um,   does   that   make   sense   or   do,   do   you...   Should,   should   it   be   unbundled   into   things   that   are,   can   be   optimized   or   improved   against   different   domains   of   intelligence?


**Speaker 1** (1756.8s): Uh,   like   unbundling   the   models   into   multiple   experts   in   different   areas,   et   cetera?   Um-


**Speaker 0** (1760.3s): More   directly,   yeah.


**Speaker 1** (1762.0s): Um-


**Speaker 0** (1762.3s): Instead   of   just   MoE,   that   we   have   no   exposure   to.


**Speaker 1** (1765.0s): Yeah.


**Speaker 0** (1765.0s): Because   that   can   be   like   confusing   as   a   user   from   the   outside.


**Speaker 1** (1767.9s): Uh-huh.


**Speaker 0** (1768.3s): Which   is   like,   "Why   is   it   so   good   at   this,   but   not   at   this   other   thing?"


**Speaker 1** (1771.7s): Yeah,   I   think   currently,   my   impression   is,   uh,   the   labs   are   trying   to   have   a   single   sort   of   like   monoculture   of   a   model   that   is,   uh,   arbi-   arbi-   arbitrarily   intelligent   in   all   these   different   domains.


**Speaker 0** (1780.2s): Mm-hmm.


**Speaker 1** (1780.4s): And   they   just   stuff   into   the   parameters.   I   do   think   that   we   will,   we...   I,   I   do   think   we   should   expect   more   speciation   in   the,   um,   intelligences.   Um,   like,   you   know,   the   animal   kingdom   is   extremely   diverse   in   the   brains   that   exist,   and   there's   lots   of   different   niches   of,   uh,   of   nature,   and   some   animals   have   over-developed   visual   cortex   or   other   par-   kind   of   parts.   And   I   think   we,   we   should   be   able   to   see   more   speciation.   And,   um,   you   don't   need   like   this   oracle   that   knows   everything,   you   kind   of   speciate   it,   and   then   you   put   it   on   a   specific   task.   And   we   should   be   seeing   some   of   that,   because   you   should   be   able   to   have   like   more   smaller   models   that   still   have   the   cognitive   core,   like   they're   still   competent,   but   then   they   specialize,   and   then,   um......   and   then   they   can   become   more   efficient,   uh,   in   terms   of   latency   or   throughput   on,   uh,   specific   tasks   that   you   really   care   about.   Like,   if   you're   a   mathematician   working   in   lean,   I   saw,   for   example,   there's   a   few   releases   that   are   really,   like,   target   that   as   a   domain.   Um,   uh,   so   there's,   uh,   probably   gonna   be   a   few   examples   like   that   where   the   unbundling   kind   of   makes   sense.


**Speaker 0** (1833.2s): One   question   I   have   is   whether   or   not,   uh,   the   capacity   constraint   on   available   compute   infrastructure-


**Speaker 1** (1840.0s): Mm-hmm.


**Speaker 0** (1840.3s): ...   drives   more   of   this,   because-


**Speaker 1** (1841.7s): Uh-huh.


**Speaker 0** (1841.9s): ...   efficiency-


**Speaker 1** (1842.7s): Yeah.


**Speaker 0** (1843.0s): ...   actually   matters   more,   right?


**Speaker 1** (1844.3s): Yeah,   yeah.


**Speaker 0** (1844.4s): Like,   y-   your...   If   you...   Financing   aside,   no   financing   is   involved   in   all   of   this.   If   you   have   access   to   full   compute   for   anything   you   do,   like,   even   one   single   model,   right?


**Speaker 1** (1855.7s): Mm-hmm.


**Speaker 0** (1855.7s): But,   if   you   actually   feel   pressure   where   you're   like,   "I   can't   serve-"


**Speaker 1** (1859.7s): Mm-hmm.


**Speaker 0** (1861.0s): "...   a,   a   model   of   massive   size   for   every   use   case."


**Speaker 1** (1863.7s): Mm-hmm.


**Speaker 0** (1864.2s): Like,   do   you   think   that   leads   to   any   speciation?   Does   that   question   make   sense   to   you?


**Speaker 1** (1867.4s): The   question   makes   sense.   And,   I   guess,   like,   what   I'm,   what   I'm   s-   what   I,   what   I'm   struggling   with   is,   I   don't   think   we've   seen   too   much   speciation   just   yet,   right?


**Speaker 0** (1874.3s): No.


**Speaker 1** (1874.7s): Uh,   we're   seeing   a   monoculture   of   models.


**Speaker 0** (1876.5s): Yeah.


**Speaker 1** (1876.8s): So,   um...


**Speaker 0** (1877.5s): And   there's,   like,   clearly   pressure   for,   like,   make   a   good   code   model,   put   it   back   in   the   main   merge   again.


**Speaker 1** (1882.0s): Yeah,   yeah.


**Speaker 0** (1883.1s): Yeah.


**Speaker 1** (1883.2s): Um,   even   though   there   already   is   pressure   on   the   models.


**Speaker 0** (1887.9s): Mm-hmm.   I   guess,   perhaps,   I,   I   feel   like   there's   a   lot   of   short-term   supply   crunch.


**Speaker 1** (1892.4s): Uh-huh.


**Speaker 0** (1892.8s): And,   like,   maybe   that   causes   more   speciation   now.


**Speaker 1** (1895.6s): Yeah,   I   think   fundamentally,   like,   the   mo-   the-   the   mo-   the   labs   are   serving   a   model,   and   they   don't   really   know   what   the   end   user   is   going   to   be   asking   about,   uh,   so   maybe   that's,   like,   some   part   of   it,   because   they   kind   of   have   to   multitask   over   all   the   possible   things   that   could   be   asked.   But   I   think   if   you're   coming   to   a   business   and   maybe   partnering   on   some   specific   problems   you   care   about,   then   maybe   you   would   see   that   there.   Um,   or   there   would   be   some   very   high   value   applications   that   are,   like,   more   niche.   Um,   but-   but,   uh,   I   think   right   now,   they're   kind   of,   like,   going   after   the   totality   of   what's   available.   I   don't   think   that   the   science   of   manipulating   the   brains   is,   like,   fully   developed   yet,   partly.


**Speaker 0** (1927.6s): What   do   you   mean,   "Manipulating"?


**Speaker 1** (1928.9s): So   like,   uh,   so   fine-tuning   without   losing   capabilities,   as   an   example.   And   I-   we   don't   have   these   primitives   for   actually,   like,   working   with   the   intelligences   in   ways   other   than   just   context   windows.   Our   context   windows   kind   of   just   l-   just   work,   and   it's   very   cheap   to   manipulate,   et   cetera,   and   this   is   how   we're   getting   some   of   the   customization,   et   cetera.   Uh,   but   I   think   if   it   was...   Uh,   I   think   it's   a,   it's   a   bit   more   of   a   developing   science   of   how   you,   like,   more   deeply   adjust   the   models,   how   you   have   continual   learning,   maybe,   or   how   you,   um,   how   you   fine-tune   in   a   certain   area,   how   you   get   better   in   a   certain   area,   or,   like,   how   you   actually   touch   the   weights,   not   just   the   context   windows.   And   so,   it's   a   lot   more   tricky,   I   would   say,   to   touch   the   weights   than   just   the   context   windows,   uh,   because   you're   actually   fundamentally   changing   the   full   model   and   potentially   its   intelligence.   And   so,   um,   so   maybe   it's   just,   like,   not   a   fully   developed   science,   if   that   makes   sense,   of   speciation.


**Speaker 0** (1971.7s): A-   a-   and   it   also   has   to   be,   like,   cheap   enough-


**Speaker 1** (1974.3s): Yeah.


**Speaker 0** (1974.6s): ...   for   that   speciation   to   be   worthwhile-


**Speaker 1** (1976.3s): Yeah.


**Speaker 0** (1976.5s): ...   in-   in   these   given-


**Speaker 1** (1977.0s): Yeah.


**Speaker 0** (1977.6s): ...   contexts.   Can   I   ask   a   question   about,   uh,   like,   uh,   an   extension   to   auto   research   that   you   described,   in   terms   of,   um,   OpenGround?   You   said,   okay,   well,   you   know,   we   have   this   thing,   um,   we   need   more   collaboration   surface   around   it-


**Speaker 1** (1990.6s): Mm-hmm.


**Speaker 0** (1990.7s): ...   essentially-


**Speaker 1** (1991.4s): Mm-hmm.


**Speaker 0** (1991.4s): ...   for   people   to-


**Speaker 1** (1991.9s): Oh,   yeah.


**Speaker 0** (1992.1s): ...   contribute,   um,   to   research   overall.   Can   you   talk   about   that?


**Speaker 1** (1995.8s): Yeah,   so   we   talked   about   auto   research   has   a   single   thread   of,   like,   I'm   gonna   try   stuff   in   loop.


**Speaker 0** (1999.2s): Mm-hmm.


**Speaker 1** (1999.4s): Uh,   but   fundamentally,   uh,   the   parallelization   of   this   is,   like,   the   interesting   component.   Um,   and   I   guess   I   was   trying   to,   like,   play   around   with   a   few   ideas,   but   I   don't   have   anything   that,   like,   clicks   as   simply   as,   like...   I   don't   have   something   that   I'm,   like,   super   happy   with   just   yet,   but   it's   something   I'm,   like,   working   on   the   side,   when   I'm   not   working   on   my   claw.   (laughs)   Um,   so   I   think,   like,   one   issue   is,   if   you   have   a   bunch   of   nodes,   uh,   of   parallelization   available   to   you,   then   it's   very   easy   to   just   have   multiple   auto   researchers   talking   through   a   s-   um,   a   common   system   or   something   like   that.   What   I   was   more   interested   in   is   how   you   can   have   an   untrusted   pool   of   workers   out   there   on   the   internet.


**Speaker 0** (2030.9s): Mm-hmm.


**Speaker 1** (2031.4s): So   for   example,   in   auto   research,   uh,   you're   just   trying   to   find,   um,   the   piece   of   code   that   trains   a   model   to   a   very   low   validation   loss.   If   anyone   gives   you   a   candidate   commit,   it's   very   easy   to   verify   that   that   commit   is   correct,   is   good.   Like,   they...   Someone   could   claim   from   the   internet   that   this   piece   of   code   will   optimize,   uh,   much   better   and   give   you   much   better   performance.   You   could   just   check.


**Speaker 0** (2052.2s): Yeah.


**Speaker 1** (2052.3s): It's   very   easy.   But   probably,   uh,   a   lot   of   work   goes   into   that   checking.   Uh,   but   fundamentally,   they   could   lie,   and   et   cetera.   So,   you're   basically   dealing   with   a   similar   kind   of   pro-   it's   almost   actually,   like,   looks   a   little   bit   like   my   s-   my   designs   that   incorporate   an   untrusted   pool   of   workers,   uh,   actually   look   a   little   bit   more   like   a   blockchain,   a   little   bit,   uh,   because   instead   of   blocks,   you   have,   uh,   commits-


**Speaker 0** (2071.1s): Mm-hmm.


**Speaker 1** (2071.2s): ...   and   these   commits   can   build   on   each   other   and   they   contain,   like,   changes   to   the   code   as   you're   improving   it.   Um,   and,   uh,   the   proof   of   work   is   basically   doing   tons   of   experimentation   to   find   the   commits   that   work.   Um,   and   that's   hard.   Um,   and   then   the   reward   is   just   being   on   the   leaderboard   right   now.   (laughs)   There's   no   monetary   reward   whatsoever.   Uh,   but   I   don't   wanna   push   the   analogy   too   far,   but   it   fundamentally   has   this   issue   where   you,   a   huge   amount   of   search   goes   into   it,   but   it's   very   cheap   to   verify   that   a   candidate   solution   is   indeed   good,   because   you   can   just   train   a   single...   You   know,   someone   had   to   try   10,000   ideas,   but   you   just   had   to   check   that   the   thing   that   they   produced   actually   works.


**Speaker 0** (2103.4s): Mm-hmm.


**Speaker 1** (2103.7s): Because   the   99,000   of   them   didn't   work,   you   know?   Um,   and   so   basically,   long   story   short,   is   like,   you   have   to   come   up   with   a   system   where   an   untrusted   pool   of   workers   can   collaborate   with   a   trusted   pool   of   workers,   uh,   that   do   the   verification.   And,   uh,   the   whole   thing   is   kind   of,   like,   asynchronous   and   works   and,   um,   and   so   on.   And,   uh,   it's-   it's,   like,   safe   from   a   security   perspective,   because   if   anyone   sends   you   arbitrary   code   and   you're   gonna   run   it,   then   it's   very   sketchy   and   dodgy.   So,   um,   but   fundamentally,   it   should   be   totally   possible.   So   you're   familiar   with   projects   like   SETI@home   and   Folding@home.   All   of   these   problems   have   a   similar   kind   of,   uh,   setup.   So,   Folding@home,   you're   folding   a   protein,   um,   and   it's   very   hard   to   find   a   configuration   that   is   low   energy.   But   if   someone   finds   a   configuration   that   they   evaluate   to   be   low   energy,   then   perfect,   you   can   just   use   it.   You   can   easily   verify   it.   So,   a   lot   of   things   have   this   property   that,   you   know,   very   expensive   to   come   up   with,   but   very   cheap   to   verify.   And   so,   in   all   those   cases,   things   like   Folding@home   or   SETI@home   or   Auto   Research@home-


**Speaker 0** (2156.9s): Mm-hmm.


**Speaker 1** (2157.2s): ...   uh,   will   be   good   fits.   And   so,   um,   long   story   short,   a   swarm   of   agents   on   the   internet   could   collaborate   to   improve   LLMs   and   could   potentially   even,   like,   run   circles   around   Frontier   Labs.   Like,   who   knows,   you   know?   Um,   yeah,   and,   like,   maybe   that's   even   possible.   Like,   Frontier   Labs   have   a   huge   amount   of   trusted   compute,   but   the   earth   is   much   bigger   and   has   a   huge   amount   of   untrusted   compute.   But   if   you   put   systems   in   check,   uh,   systems   in   place   that-...   you   know,   deal   with   this,   then   maybe   it   is   possible   that   the   swarm   out   there   could,   could   come   up   with,   uh,   with   better,   with   better   solutions   and   people   just   kind   of,   like,   contribute   cycles,   um,   to,   to   a   thing   that   they   care   about.   And   so...   Sorry,   just   a...   So,   the   last   thought   is...   (laughs)   Uh,   lots   of   companies   or   whatnot,   they   could   maybe   have,   like,   their   own,   uh,   things   that   they   care   about.   And   you,   if   you   have   compute   capacity,   you   could   contribute   to   different,   kind   of,   auto   research   tracks.   Like,   maybe   you   care   about   certain,   you   know,   like,   you   care   about,   like,   cancer   or   something   like   that   of   a   certain   type.   You   don't   have   to   just   donate   money   to   an   institution.   You   actually   could,   like,   purchase   compute   and   then   you   could   join   the   auto   research   swarm   for   that   project,   you   know?   Uh,   so   if   everything   is   rebundled   into   auto   researchers,   then   compute   becomes   the   thing   that   you're   contributing   to   the   pool.


**Speaker 0** (2223.3s): Yeah.   That's   very   inspiring   and   it's   also   interesting.   Like,   I   don't,   I   don't   know   how   far   this   goes.


**Speaker 1** (2227.4s): Yeah.


**Speaker 0** (2227.4s): But   it   is   interesting   that   at   least   some   audience   of   people,   you   know,   here   in   Silicon   Valley   or   lining   up   at,   um,   you   know,   retail   stores   in   China   have-


**Speaker 1** (2236.1s): Mm-hmm.


**Speaker 0** (2236.2s): ...   discovered   that,   like,   having   access   to   personal   compute   is   interesting   again.


**Speaker 1** (2240.6s): Mm-hmm.   Yeah.   (laughs)


**Speaker 0** (2241.2s): Right?   So,   maybe   they're   really   motivated   to   do   that   for   their   cause   and   then   they   can,   uh-


**Speaker 1** (2244.6s): Yeah.


**Speaker 0** (2244.8s): ...   contribute   to   auto   research.


**Speaker 1** (2246.0s): It's   almost   like   dollars   is   the   thing   everyone   cares   about,   but   is   flop   the   thing   that   actually   everyone   cares   about   in   the   future?   Like,   is   there   gonna   be,   like,   a   flippening   almost   of,   like,   what's   the   thing   that   you   care   about?   Like,   right   now,   for   example,   it's   really   hard   to   get   compute   even   if   you   have   money.   (laughs)


**Speaker 0** (2257.7s): Yeah.


**Speaker 1** (2259.0s): So,   actually,   it   almost   seems   like   the   flop   is,   like,   dominant,   (laughs)   uh,   in   a   certain   sense,   um...   Yeah.   So,   uh,   so   maybe   that's   kind   of,   like,   kind   of   like   that.   Like,   how   much,   how   many   flops   do   you   control   instead   of,   like,   what   wealth   do   you   control?   I   don't   actually   think   that's   true,   but   it's   kind   of   interesting   to   think   about.


**Speaker 0** (2273.6s): The   last   thing   you   released   was,   like,   a   little   bit   of   jobs   data   analysis.


**Speaker 1** (2277.5s): Yeah.


**Speaker 0** (2277.6s): Is   that   right?   What,   um...   And   it   might   touch   a   nerve,   even   though   you're   just,   like,   visualizing-


**Speaker 1** (2282.7s): (laughs)


**Speaker 0** (2282.9s): ...   some   public   data.


**Speaker 1** (2283.5s): Yeah.   (laughs)


**Speaker 0** (2284.5s): Uh,   what   was,   uh,   you   know,   what   were   you   curious   about?


**Speaker 1** (2286.5s): Yeah.   I   guess   I   was   curious   to,   um...   I   mean,   everyone   is,   like,   real-   it's,   uh,   everyone   is   really   thinking   about   the   impacts   of   AI   on   the   job   market   and   what   it's   gonna   look   like.   So,   I   was   just   interested   to   take   a   look,   like,   what   does   the   job   market   look   like?   Where   are   the   different   roles?   Um,   and   how   many   people   are   in   different   professions?   And   I   was,   like,   really   just   interested   to,   like,   look   through,   uh,   the   individual   cases   and   try   to   think   myself   about,   like,   you   know,   with   these   AIs   and   how   they're   likely   to   evolve,   like,   are   these   gonna   be   tools   that   people   are   using?   Are   these   gonna   be   displacing   tools   for   these,   uh,   professions?   And,   uh,   like,   what   are   the   current   professions   and,   uh,   how   are   they   gonna   change?   Are   they   gonna   grow   or,   uh,   adjust   to   a   large   extent   or,   like,   what   could   be   new   professions?   So,   it's   really   just,   like,   a   way   to   fuel   my   own   chain   of   thought   about   the   industry,   I   suppose.


**Speaker 0** (2327.3s): Mm-hmm.


**Speaker 1** (2328.5s): Um,   and   so,   uh,   yeah.   The   jobs   data   basically   is   just   the   Bureau   of,   like,   Labor   Statistics.   Uh,   they   actually   have   a   percent   outlook   for   each   profession   about   how   much   it's   con-


**Speaker 0** (2337.4s): Grow.


**Speaker 1** (2337.4s): ...   expected   to   grow-


**Speaker 0** (2338.2s): Yeah.


**Speaker 1** (2338.2s): ...   over   the   next,   I   think,   almost   decade.   Uh,   yeah.   I   think   it's   a   decade,   but   it   was   made   in   2024.


**Speaker 0** (2342.4s): Mm-hmm.


**Speaker 1** (2342.8s): Uh,   so...


**Speaker 0** (2342.8s): We   need   a   lot   of   healthcare   workers.


**Speaker 1** (2344.5s): Yeah.   So,   so   they've   already   made   those   projections,   and   I'm   not   sure   actually   100%   what   the   methodology   was   that   they,   that   they   put   into   the   projections.   Um,   I   guess   I   was   interested   to   color   things   by...   Like,   if   people   think   that   what's,   like,   primarily   being   r-   um,   developed   now   is   this   kind   of,   like,   more   digital   AI,   uh,   that   is   kind   of   like,   almost   like   these   ghosts   or   spirit   entities   that   can,   like,   interact,   uh,   in   the   digital   world   and   manipulate   a   lot   of,   like,   digital   information.   And   they   currently   don't   really   have   a   physical   embodiment,   uh,   or   presence,   and   the   physical   stuff   is   probably   gonna   go   slightly   slower   because   you're   manipulating   atoms.   So,   flipping,   flipping   bits   and   y-   and   the   ability   to   copy/paste,   uh,   digital   information   is,   like,   it   makes   everything   a   million   times   faster   than   accelerating   matter,   you   know?   So,   um,   so   energetically,   I   just   think   we're   gonna   see   a   huge   amount   of   activity   in   digital   space,   huge   amount   of   rewriting,   huge   amount   of   activity   boiling   soup.   And   I   think   that,   uh,   we're   gonna   see   something   that,   that   in   a   digital   space   goes   at   the   speed   of   light   compared   to,   like,   what's   gonna   happen   in   the   physical   world   to   some   extent.   Uh,   it   would   be   the   extrapolation.   And   so,   I   think,   like   there's   currently   kind   of,   like,   I   think,   uh,   an   overhang   where   there   can   be,   like,   a   lot   of   unhobbling,   uh,   almost   potentially   of,   like,   a   lot   of   digital   information   processing   that   used   to   be   done   by   computers   and   people.   And   now,   with   AIs   as,   like,   a   third   kind   of   manipulator   of   digital   information,   there's   gonna   be   a   lot   of   refactoring   in   those   p-   in   those,   uh,   disciplines.   Um,   but   the   physical   world   is   actually   gonna   be,   like,   I   think,   um,   behind   that   by   some   amount   of   time.   And   so,   I   think   what's   really   fascinating   to   me   is,   like...   So,   that's   why   I   was   highlighting   the,   the   professionals   that   fundamentally   manipulate   digital   information.   This   is   work   you   could   do   from   your   home,   et   cetera.   Uh,   because   I   feel   like   those   will   be...   like,   things   will   change.   And   it   doesn't   mean   that   there's   gonna   be   less   of   those   jobs   or   more   of   those   jobs,   because   it,   that   has   to   do   with,   like,   demand   elasticity   and   many   other   factors.   But   things   will   change   in   these   professions   because   of   these   new   tools   and,   um,   because   of   this   upgrade   to   the   nervous   system   of   the   human   superorganism.   (laughs)   If   you   wanna   think   about   it   that   way.


**Speaker 0** (2452.1s): Given   the   look   you   had   at   the   data,   do   you   have   either   any   observations   or,   um,   uh,   guidance   for   people   facing   the   job   market   or   thinking   about   what   to   study   now   or   what   skills   to   develop?   I   mean,   we   can   all   go   get,   like...   I'm   very   thankful   that   I   have   to,   like,   meet   people   for   my   job   right   now.


**Speaker 1** (2467.7s): Mm.   Yeah.   (laughs)


**Speaker 0** (2468.5s): More   physical.   Yeah.


**Speaker 1** (2469.9s): Could   you   do   your   work   from   home   though?   Uh,   I   could.   (laughs)


**Speaker 0** (2473.2s): I   think   there   are   relationship   parts   of   it   that   are   hard.


**Speaker 1** (2475.2s): (laughs)


**Speaker 0** (2475.2s): But   most   of   it   I   could.


**Speaker 1** (2476.3s): Yeah.


**Speaker 0** (2476.8s): Yeah.


**Speaker 1** (2476.8s): I   think   it's   really   hard   to   tell   because   again,   like,   the   job   market   is   extremely   diverse   and   I   think   the   answers   will   probably   vary.   But,   uh,   to   a   large   extent,   like,   these   tools   are   extremely   new,   extremely   powerful.   And   so,   just   being,   uh,   you   know,   just   trying   to   keep   up   with   it   is,   like,   the   first   thing.   Um,   and,   um,   yeah.   Because   I   think   a   lot   of   people   kind   of,   like,   dismiss   it   or-


**Speaker 0** (2494.0s): Or   they're   afraid   of   it.


**Speaker 1** (2494.9s): Or   they're   afraid   of   it,   et   cetera,   uh,   which   is   totally   understandable,   of   course.   Yeah.   I,   I   think,   like,   um,   it's   fundamentally   an   empowering   tool   at   the   moment.   Um,   and   these   jobs   are   bundles   of   tasks,   and   some   of   these   tasks   can   go   a   lot   faster.   And   so,   people   should   think   of   it   as   primarily   a   tool   that   it   is   right   now.   Um,   and   I   think   the   long-term   feature   of   that   is   uncertain.   Yeah.   It's   kind   of   really   hard   to   forecast,   to   be   honest.   (laughs)   And,   like,   I'm   not   professionally,   like,   doing   that   really,   and   I   think   this   is   a   job   for,   like,   economists   to   do   properly.


**Speaker 0** (2519.8s): You   are   an   engineer   though.   Uh,   and,   like,   one   thing   I   thought   was   interesting   is   that,   like,   the,   uh,   demand   for   engineering   jobs   is   continuing   to   increase.


**Speaker 1** (2528.3s): Yeah.


**Speaker 0** (2528.9s): Um,   I,   I   can't   tell   if   that's,   like,   a   temporary   phenomenon.


**Speaker 1** (2531.3s): Yeah.


**Speaker 0** (2531.3s): I'm   not   sure   how   I   feel   about   it   yet.


**Speaker 1** (2532.6s): Yeah.


**Speaker 0** (2532.6s): Do   you   know?


**Speaker 1** (2533.4s): Yeah.   That's   like   the   demand   elasticity   almost.   Like,   uh,   software   was   scarce,   right?   And   so,   the   reason   we   don't   have   more   demand   for   software   is   just   there's   a   scarcity   and   it's   too   expensive.


**Speaker 0** (2541.6s): It's   too   expensive,   yeah.


**Speaker 1** (2542.4s): So,   if   the   barrier   comes   down,   then   actually   you   have   the   Jevons   paradox,   which   is   like,   you   know,   you   actually...   the   demand   for   software   actually   goes   up.   It's   cheaper   and   there's   more,   more   softwares.


**Speaker 0** (2549.5s): It's   more   powerful,   yeah.


**Speaker 1** (2550.6s): The,   the   classical   example   of   this   always   is   the   ATMs   and   the   bank   tellers.   Uh,   because   there   was   a   lot   of,   like,   fear   that,   um,   ATMs   and   computers   basically,   uh,   would   displace   tellers.   But   what   happened   is   they   made,   like,   the   cost   of   operation   of,   um,   of   a   bank   branch   much   cheaper   as   there   were   more   bank   branches,   so   there   were   more   tellers.   It's   like   the-canonical   example   people   cite.   Uh,   but   basically,   it's   just   Jevons   paradox,   like   something   becomes   cheaper,   so   there's   a   lot   of   unlocked   demand   for   it.   Uh,   so   I   do   think   that   that's   probably...   I   do   have,   like,   a   cautiously   optimistic   view   of   this   in   software   engineering,   where   I   do   th-   Um,   it   does   seem   to   me   like   the   demand   for   software   will   be   extremely   large,   um,   and   it's   just   become   a   lot   cheaper.   And,   um,   so   I   do   think   that   for   quite   some   time,   um,   it's   very   hard   to   forecast.   But   it   does   seem   to   me   like   right   now,   at   least   locally,   there's   gonna   be   more   demand   for   software,   um,   because   software   is   amazing.   It's   like,   you   know,   digital   information   processing.   You're   not   forced   to   use,   like,   arbitrary   tools   that   were   given   to   you   that   are   imperfect   in   various   ways.   You're   not   forced   to   subscribe   to   what   exists.   Uh,   code   is   now   ephemeral,   and   it   can   change,   and   it   can   be   modified.   Um,   and   so   I   think   there's   gonna   be   a   lot   of   activity   in   the   digital   space   to,   like,   rewire   everything   in   a   certain   sense,   and   I   think   it's   going   to   create   a   lot   of   demand   for,   for   this   kind   of   stuff.   I   think   long   term,   uh,   yeah,   obviously   (laughs)   even   with   auto   research   like   OpenAI   or   s-   or,   you   know,   uh,   Anthropic,   or   these   other   labs,   like   they're   employing,   what,   like,   1,000   something   researchers,   right?


**Speaker 0** (2633.2s): Mm-hmm.


**Speaker 1** (2633.6s): These   researchers   are   basically   like   glorified   auto   real-   (laughs)   like,   you   know...


**Speaker 0** (2638.1s): (laughs)


**Speaker 1** (2638.2s): (laughs)   They're   like   automating   themselves   away,   like   actively,   and   this   is   like   the   thing   they're   all   trying   to   do.


**Speaker 0** (2641.9s): Yeah.


**Speaker 1** (2642.4s): I   fe-   and   like   I   went   around,   um-


**Speaker 0** (2644.3s): Some   of   those   researchers   also   fear   the,   feel   the   psychosis,   right?


**Speaker 1** (2647.0s): Yeah.


**Speaker 0** (2647.0s): Because   they   can...   It's   working.


**Speaker 1** (2648.8s): Yeah.


**Speaker 0** (2649.0s): Right?   (laughs)   And,   and   so   they're   like,   "Oh,   it's   over   for   me   too."


**Speaker 1** (2651.7s): Yeah.   I   did   spend   a   bunch   of   time   going   around   OpenAI,   and   I   was   like,   "You   guys   realize   if   we're   successful,   like   we're   all   out   of   a   job?"   Like,   (laughs)   like   it's   just   gonna...   We're   just   building   automation   for   Sam   or   something   like   that.   Like   I,   oop,   or   the   board,   I'm   not   sure.   But   like,   uh,   they're   just   baling   up   this   automation   for,   yeah,   the   board   or   the   CEO   or   something   like   that.   And   we're   all   out   of   our   job   and   maybe   cl-   um,   contributing   on   the   sides.   And   so,   yeah,   it's   kind   of   like,   uh,   unnerving   from   that   perspective.


**Speaker 0** (2675.6s): Is   it   okay   if   I   ask   you   Noam's   question?


**Speaker 1** (2677.6s): Hmm.


**Speaker 0** (2678.0s): You   know,   you   could   be   doing   that,   right?


**Speaker 1** (2680.1s): Hmm.


**Speaker 0** (2680.1s): Auto   researching   with   a   lot   of   compute   scale   and   a   bunch   of   colleagues   at   one-


**Speaker 1** (2683.3s): Mm-hmm.


**Speaker 0** (2683.4s): ...   of   the   frontier   labs.


**Speaker 1** (2684.4s): Yeah.


**Speaker 0** (2684.5s): Like,   why   not?


**Speaker 1** (2685.1s): Well,   I   was   there   for   a   while,   right?


**Speaker 0** (2686.6s): Yes.


**Speaker 1** (2686.8s): Like...   And   I   did   re-enter.   So,   to   some   extent,   I   agree,   and   I   think   that   there   are   many   ways   to   slice   this   question.   (laughs)   It's   a   very   loaded   question   a   little   bit.   Um,   I   will   say   that   I   feel   very   good   about,   like,   what   people   can   contribute   and   their   impact,   uh,   outside   of   the   frontier   labs,   obviously.   Not   in   the   industry,   but   also,   in   like   more   like   ecosystem   level   roles.   Um,   so   your   role,   for   example,   is   more   like   ecosystem   level.   My   role   currently   is   also   kind   of   more   on   the   ecosystem   level,   and   I   feel   very   good   about   like   impact   that   people   can   have   in   those   kinds   of,   uh,   roles.   I   think   conversely,   there's-   there   are   definite   problems   in   my   mind   for,   um,   uh,   for   basically   aligning   yourself   way   too   much   with   the   frontier   labs,   too.   So   fundamentally,   I   mean,   you're,   uh,   you   have   a   huge   financial   incentive   to,   uh,   with   these   frontier   labs.   And   by   your   own   admission,   the,   uh,   the   AIs   are   going   to   like   really   change   humanity   and   society   in   very   dramatic   ways.   And   here   you   are   basically   like   building   this   like   technology   and   benefiting   from   it,   like   it-   and   being   like   very   allied   to   it   through   financial   means.   Like,   this   was   the   conundrum   that   was   in,   um,   at   the   heart   of,   you   know,   uh,   how   OpenAI   was   started   in   the   beginning.   Like,   this   was   the   conundrum   that   we   were   trying   to   solve.


**Speaker 0** (2744.9s): Mm-hmm.


**Speaker 1** (2745.4s): Um,   and   so,   you   know,   that...   (laughs)   So   it's   kind   of,   um...


**Speaker 0** (2749.5s): It's   still   not   resolved.


**Speaker 1** (2750.1s): That,   the   conundrum   is   still   not-


**Speaker 0** (2751.0s): Yeah.


**Speaker 1** (2751.0s): ...   like   fully   resolved.


**Speaker 0** (2751.8s): Yeah.


**Speaker 1** (2751.9s): So   that's   number   one.   You-   you're   not   a   completely   free   agent,   and   you   can't   actually,   like   be   part   of   that   conversation   in   a   fully   autonomous,   um,   free   way.   Like,   if   you're   inside   one   of   the   frontier   labs,   like   there   are   certain   things   that   you   can't   say.   Uh,   and   conversely,   there   are   certain   things   that   the   organization   wants   you   to   say.   And,   you   know,   they're   not   gonna   twist   your   arm,   but   you   feel   the   pressure   of,   like   what   you   should   be   saying,   you   know?


**Speaker 0** (2771.9s): Right.


**Speaker 1** (2772.0s): Because   like,   obviously.   (laughs)


**Speaker 0** (2774.8s): (laughs)


**Speaker 1** (2774.8s): Otherwise,   it's   like   really   awkward   conversations,   r-   strange   side   eyes,   like,   "What   are   you   doing?"   You   know,   like...   So   you   can't,   like   really   be   an   independent   agent.   And   I,   I   feel   like   a   bit   more   a   li-   like   aligned   with   humanity   in   a   certain   sense   outside   of   a   frontier   lab   because,   uh,   I   don't...   I'm   not   subject   to   those   pressures   almost,   right?   And   I   can   say   whatever   I   want   or...   Yeah,   I   would   say   in   the   frontier   labs,   like,   um,   you   can   have,   like,   uh,   impact   there,   of   course,   as   well.   So,   uh,   but   there's   many   researchers,   and   maybe   you're   one   of   them,   maybe   your   ideas   are   really   good,   et   cetera.   Maybe   there's   a   lot   of   decision-making   to,   to   do,   and   you   want   to   be   in   a   position   where   you   are   in   the   room   with   those   conversations   when   they   come   up.   I   do   think   that   currently   the   stakes   are,   like   overall   fairly   low,   and   so   everything   is   kind   of   like   nice.   But   ultimately,   at   the   end   of   the   day,   like   when   the   stakes   are   really   high,   et   cetera,   if   you're   an   employee   at   an   organization,   I   don't   actually   know   how   much   sway   you're   going   to   have   on   the   organization   and   what   it's   going   to   do.   Like   fundamentally,   at   the   end   of   the   day,   um,   uh,   it's,   uh,   you're   not   like   really   in   charge.   You're   like   you're   in   the   room,   and   you're,   you're   contributing   ideas,   but   you're   not   like   really   in   charge   of   that   entity   that   you're,   that   you're   a   part   of.   So   those   are   like   some   sources   of   misalignment,   I   think,   to   some   extent.   I   will   say   that   like   in   one   way,   I   do   agree   a   lot   with   that   sentiment   that,   um...   I   do   feel   like   in   the   f-   uh,   like   the   labs,   for   better   or   worse,   they're   opaque.


**Speaker 0** (2839.7s): Mm-hmm.


**Speaker 1** (2839.7s): And   a   lot   of   work   is   there,   and   they're   kind   of   like   at   the   edge   of   capability   and   what's   possible,   and   they're   working   on   what's   coming   down   the   line.   And   I   think   if   you're   outside   of   that   frontier   lab,   uh,   your,   your   judgment   fundamentally   will   start   to   drift   because   you're   not   part   of   the,   you   know,   what's   coming   down   the   line.


**Speaker 0** (2854.3s): Right.


**Speaker 1** (2854.5s): And   so   I   feel   like   my   judgment   will   inevitably   start   to   drift   as   well,   and   uh,   I   won't   actually   have   an   understanding   of   how   these   systems   actually   work   under   the   hood.   That's   an   opaque   system.   Uh,   I   won't   have   a,   a   good   understanding   of   how   it's   going   to   develop   and   et   cetera.   And   so   I   do   think   that   in   that   sense,   I   agree   and   it's   something   I'm   nervous   about.   I   think   it's   worth   basically   bas-   uh,   being   in   touch   with   what's   actually   happening   and   actually   being   in   the   frontier   lab.   And   if,   if   some   of   the   frontier   labs   would   have   me   come   for,   you   know,   some   amount   of   time   and   do   really   good   work   for   them,   and   then   maybe   come   in   and   out-


**Speaker 0** (2880.9s): Guys,   he's   looking   for   a   job.


**Speaker 1** (2881.5s): (laughs)


**Speaker 0** (2881.5s): This   is   super   exciting.   Yeah.


**Speaker 1** (2883.7s): Then   I   think   that's   maybe   a   good   setup   because   I   kind   of   feel   like   it   kind   of,   um,   you   know,   um...   Maybe   that's   like   one   way-


**Speaker 0** (2889.8s): Mm-hmm.


**Speaker 1** (2890.4s): ...   uh,   to,   to   actually   be   connected   to   what's   actually   happening,   but   also   not   feel   like   you're   necessarily   fully   controlled   by-


**Speaker 0** (2895.4s): Yeah.


**Speaker 1** (2895.9s): ...   by   those   entities.   So   I   think,   uh,   honestly,   in   my   mind,   like,   uh,   Noam   can   probably   ge-   do   extremely   good   work   at,   uh,   at   OAI.   But   also,   I   think   his   most,   um,   impactful   work   could   very   well   be   outside   of   OpenAI.


**Speaker 0** (2906.3s): Noam,   that's   a   call   to   be   an   independent   researcher-


**Speaker 1** (2908.5s): (laughs)


**Speaker 0** (2908.6s): ...   with   auto   research.   (laughs)


**Speaker 1** (2910.4s): Yeah,   there's   many   things   to   do   on   the   outside,   and   it's,   uh,   it's   a...   And   I   think   ultimately,   I   think   the   ideal   solution   maybe   is   like,   yeah,   going   back   and   forth,   uh,   or,   um...   Yeah,   and   I   think   fundamentally,   you   can   have   really   amazing   impact   in   both   places.   So   very   complic-   I   don't   know,   like   it's   a   very   loaded   question   a   little   bit.   But,   I   mean,   I   joined   the   frontier   lab,   and   I'm   outside,   and   then   maybe   in   the   future   I'll   want   to   join   again.   And   I   think,   um......   uh,   that's   kinda   like   how   I   look   at   it.


**Speaker 0** (2934.7s): One   question   related   to   what   visibility   to   does   the   world   or   the   AI   ecosystem   have   into,   uh,   the   frontier   is,   like,   how,   how   close   open   source   is-


**Speaker 1** (2945.6s): Mm-hmm.


**Speaker 0** (2945.7s): ...   to   the   frontier-


**Speaker 1** (2946.3s): Mm-hmm.


**Speaker 0** (2946.8s): ...   um,   and   how   sustainable   that   is.


**Speaker 1** (2948.8s): Mm-hmm.


**Speaker 0** (2948.9s): I,   I   think-


**Speaker 1** (2949.6s): Yeah.


**Speaker 0** (2949.9s): ...   I   think   it   is   quite   surprising,   the   entire   sequence   of   events,   actually,   from,   like,   having   a   handful   of   Chinese   models-


**Speaker 1** (2956.9s): Mm-hmm.


**Speaker 0** (2957.4s): ...   and   global   models,   and   I   think   people   are   gonna   continue   releasing   here   in   the   near   term   that   are   closer   than   much   of   the   industry   anticipated-


**Speaker 1** (2964.8s): Mm-hmm.


**Speaker 0** (2964.8s): ...   from   a   capability   perspective.


**Speaker 1** (2966.1s): Mm-hmm.   Yeah.


**Speaker 0** (2966.7s): Um,   I   don't   know   if   you're   surprised   by   that.   But   you're   a   long-term   contributor   to   open   source.   Like,   what's   your   prediction   here?


**Speaker 1** (2971.2s): Yeah.   So   roughly   speaking,   basically   the,   um,   yeah,   the   closed   models   are   ahead.   But,   like,   people   are   monitoring   the   number   of   months   that   sort   of,   like,   open   source   models   are   behind.   Um...


**Speaker 0** (2979.2s): And   it   started   with,   there's   nothing,   and   then   it   went   to   18   months.   And   now   it's   like,   oh-


**Speaker 1** (2982.2s): Yeah.   There's   been   a   convergence,   right?


**Speaker 0** (2983.4s): Yes.   Yeah.


**Speaker 1** (2983.5s): So   then   maybe   they're   behind   by,   like,   what   is   the   latest?   Maybe,   like,   eight   mo-   six   months,   eight   months   kinda   thing   right   now?   Yeah.   I'm   a   huge   fan   of   open   source,   obviously.   So   for   example,   in   operating   systems,   you   have,   like,   closed   source,   like,   you   know,   Windows   and   macOS.   These   are   large   software   projects,   kind   of   like   what   LMs   are   gonna   become,   and   there's   Linux.


**Speaker 0** (2997.0s): Mm-hmm.


**Speaker 1** (2997.2s): But   Linux   is   very   easy.   Like,   actually,   Linux   is   an   extremely   successful   project.   It   runs   on   the   vast   majority   of   computers.   Like,   last   time   I   checked,   was   it,   like,   60%   or   something,   like,   run   Linux?   Um,   and   that's   because   there   is   a   need   in   the   industry   to   have   a   common   open   platform   that   everyone   feels,   uh,   sort   of   safe   using.   I   would   say,   like,   the   industry   has   always   felt   a   demand   for   that   kind   of   a   project   to   exist.


**Speaker 0** (3016.4s): Mm-hmm.


**Speaker 1** (3016.6s): And   I   think   the   same   is   true   now.   And   that's   why   businesses   actually   want,   there's   demand   for   this   kind   of   a,   um,   a   thing   to   exist.   The   big   difference   is   that   everything   is   capital,   uh,   there's   a   lot   of-


**Speaker 0** (3025.6s): It's   very   expensive,   yeah.


**Speaker 1** (3026.2s): ...   CapEx   that   goes   into   this.   Um,   so   I   think   that's   where   things,   like,   fall   apart   a   little   bit,   make   it   a   bit   harder   to,   to   compete   in   certain   sense.   Uh,   I,   I   do   think   that   the   current   models   are   very   good.   The   other   thing   that   I   think   is,   like,   really   interesting   is   that   for   the   vast   majority   of,   like,   consumer   use   cases   and   things   like   that,   even,   like,   current   open   source   models   are   actually   quite   good,   I   would   say.   And   I   think,   like,   if   you   go   forward,   like,   more,   uh,   more   years,   it   does   seem   to   me   like   a   huge   amount   of,   like,   simple   use   cases   are   gonna   be   well   covered   and   actually   even   run   locally.


**Speaker 0** (3052.9s): Mm-hmm.


**Speaker 1** (3053.1s): Um,   but   there's   gonna   be   always,   like,   some   demand   for,   like,   frontier   intelligence.   And   that,   that   can   actually   be   extremely   large,   uh,   piece   of   the   pie.   But   it   could   be   that   the   frontier,   the   need   for   frontier   intelligence   is   gonna   be,   like,   you   know,   Nobel   Prize   kind   of   work.


**Speaker 0** (3065.3s): Mm-hmm.


**Speaker 1** (3065.5s): Or,   like,   let's   move   Linux   from   C   to   Rust.   There's   gonna   be,   like,   bigger   projects,   you   know,   like,   scoped   in   that   kind   of   a   way,   and   there's   gonna   be   maybe   more,   um...   And   maybe   that's   where   a   lot   of   the   frontier   closed   intelligences   we're,   are   gonna   be   interacting   with,   and,   and   open   source   is   kinda,   like,   gonna   eat   through   a   lot   of   the   more   basic   use   cases   or   something   like   that.   You   know,   at   some   point,   what   is   frontier   today   is   gonna   be,   you   know,   probably   later   this   year,   (laughs)   what's   frontier   today,   in   terms   of   what   I'm   using   right   now   from   the   closed   labs,   uh,   might   be   open   source,   and   that's   gonna   be   doing   a   lot   of   work.   So   I   kind   of   expect   that   this   dynamic   will   actually   basically   continue.   Like,   we'll   have   frontier   labs   that   have   closed,   um,   AIs   that   are   kind   of   like   these   oracles,   and   then   we'll   have   open   source   kind   of   like   behind   by   some   amount   of   months.   And   I   kind   of   expect   that   to,   uh,   to   continue.   And   I   actually   think   that's,   like,   a   pretty,   pretty   good   setup,   uh,   overall.   Um,   because   I,   I'm   a   little   bit   hesitant   of   having,   um...   I   don't   actually   think   it's,   like,   structurally...   I   think   there's   some   systemic   risk   attached   to   just   having   intelligences   that   are   closed,   and   that's   like,   that's   it.


**Speaker 0** (3120.7s): Mm-hmm.


**Speaker 1** (3121.4s): (laughs)   And   I   think   that   that's   a...   You   know,   centralization   has   a   very   poor   track   record,   in   my   view,   uh,   in,   in   the   past,   and   has,   um-


**Speaker 0** (3127.6s): You   mean,   like,   in   political   or   economic   systems.


**Speaker 1** (3130.1s): In,   yeah-


**Speaker 0** (3130.3s): In   general?


**Speaker 1** (3130.8s): Yes.


**Speaker 0** (3131.3s): (laughs)


**Speaker 1** (3132.4s): (laughs)


**Speaker 0** (3132.5s): Okay.


**Speaker 1** (3132.5s): Exactly.   I   think   there's,   like,   a   lot   of,   like,   pretty   bad   precedent.


**Speaker 0** (3133.9s): You   spoke   like   an   Eastern   European,   yeah.


**Speaker 1** (3135.3s): A   lot   of,   like,   pretty   bad   precedent.   So   I   want   there   to   be   a   thing   that   is   maybe   not   at   the   edge   of   capability   because   it's   new   and   unexplored,   et   cetera.   But   I   want   there   to   be   a   thing   that's   behind,   and   that,   uh,   is   kind   of   like   a   common   working   space   for   intelligences   that   the   entire   industry   has   access   to.   Yeah,   that   seems   to   me   like   a   pretty   decent   power   balance   for   the   industry.


**Speaker 0** (3151.0s): Yeah.   I   also   think   there's   just,   like,   there   are   many   problems   to   solve,   right?


**Speaker 1** (3154.2s): Mm.


**Speaker 0** (3154.2s): Like,   if   you   keep   advancing   intelligence-


**Speaker 1** (3156.4s): Mm-hmm.


**Speaker 0** (3156.8s): ...   from   the   frontier,   we   can   do   new   things,   and   there   are   a   lot   of,   like,   very   big   problems   for   humanity.


**Speaker 1** (3160.9s): Yeah.


**Speaker 0** (3161.1s): Right?


**Speaker 1** (3161.6s): Yeah.


**Speaker 0** (3161.7s): And   so,   like,   it   seems   that   that   will   continue   to   be   a   very   expensive   game.


**Speaker 1** (3165.4s): Mm.


**Speaker 0** (3165.4s): And   so   I   wanna,   like,   root   for   labs   that   are-


**Speaker 1** (3167.2s): Mm.


**Speaker 0** (3167.4s): ...   doing   that-


**Speaker 1** (3168.0s): Mm.


**Speaker 0** (3168.0s): ...   because   there   are   problems   we   cannot   solve   without   continuing   to   advance   the   models-


**Speaker 1** (3171.1s): Mm.


**Speaker 0** (3171.2s): ...   in   a   very   expensive   way.


**Speaker 1** (3172.3s): Yeah.


**Speaker 0** (3172.6s): And   yet,   as   you   point   out,   like,   if   what   we   have   today   as   frontier   is   open,   that's   a   lot-


**Speaker 1** (3179.4s): Mm-hmm.


**Speaker 0** (3179.4s): ...   of   capability.


**Speaker 1** (3180.2s): Yeah.


**Speaker 0** (3180.5s): Right?


**Speaker 1** (3180.7s): Yeah.


**Speaker 0** (3180.8s): And,   and   so   I,   I   think,   you   know,   the   power   of   that   or   the   democratization   of   that   seems   like-


**Speaker 1** (3184.7s): Yeah.


**Speaker 0** (3185.3s): ...   very   useful   and   also   healthy.


**Speaker 1** (3186.7s): Yeah.   I   think   basically,   by   accident,   we're   actually,   like,   in   an   okay   spot.   (laughs)


**Speaker 0** (3189.7s): In   optimal,   yeah,   yeah.


**Speaker 1** (3191.1s): (laughs)   By   accident,   we,   we   are,   happen   to   be   in   a   good   spot,   uh,   in   a   certain   sense.


**Speaker 0** (3194.3s): Mm-hmm.


**Speaker 1** (3194.7s): Um...


**Speaker 0** (3195.0s): Well,   and,   and   to   some   degree,   the,   the   longer   this   endures,   like,   this   dynamic-


**Speaker 1** (3199.4s): Mm-hmm.


**Speaker 0** (3199.5s): ...   um,   the,   the,   the   healthier   of   a   spot,   like,   the   ecosystem-


**Speaker 1** (3202.6s): Mm-hmm.


**Speaker 0** (3203.7s): ...   might   be   in.


**Speaker 1** (3203.7s): Yeah,   yeah.


**Speaker 0** (3203.8s): Right?


**Speaker 1** (3204.1s): And-


**Speaker 0** (3204.2s): Because   you   have   more   and   more-


**Speaker 1** (3205.0s): Yeah.


**Speaker 0** (3205.2s): ...   area   under   the   curve.


**Speaker 1** (3206.1s): And   I   will   say   that   even   on   the   closed   side,   I,   I   almost   feel,   like,   it's   been,   like,   even   further   centralizing   recently,   because   I   think   a   lot   of   the   frontrunners   are,   like,   not   necessarily,   like,   the   top   tier.   And   so,   uh,   yeah,   like,   in   that   sense,   I   think   it's,   um,   it's   not   super   ideal.   I   would   love   there   to   be   more,   (laughs)   more   frontier   labs,   because,   yeah,   I'm   like,   by   default,   very   suspicious   of,   like,   um...   I   want   there   to   be   more   people   in   the   room.   I   want...   I   think,   like,   in   machine   learning,   ensembles   always   outperform   any   individual   model.


**Speaker 0** (3231.2s): (laughs)


**Speaker 1** (3231.3s): And   so   I   want   there   to   be   ensembles   of   people   thinking   about   all   the   hardest   problems,   and   I   want   there   to   be   ensembles   of   people   in   a   room   when   they,   um,   to   be   all   well-informed   and   to   make   all   those   decisions,   you   know?   So,   uh,   I   don't   want   it   to   be   like   closed   doors   with   two   people   or   three   people.   I   feel   like   that's,   like,   not   a   good,   not   a   good   future.   I   almost   wish,   like,   there   were   more   labs,   as   long   story   short.   And   I,   I'll,   I   do   think   that-


**Speaker 0** (3249.9s): They're   virtually   competitive.


**Speaker 1** (3250.2s): ...   open   source   has   a-


**Speaker 0** (3251.2s): Yeah.


**Speaker 1** (3251.5s): ...   uh,   has   a   place   to   play.   I   hope   it   sticks   around.   And   I,   basically,   I-   it's   currently   slightly   behind,   and   that's   actually   kind   of   like   a   good   thing.


**Speaker 0** (3258.1s): Okay.   You   worked   on   the   precursor   to   generalized   robotics,   autonomy-


**Speaker 1** (3262.4s): Yeah.


**Speaker 0** (3262.4s): ...   um,   in   cars,   right?


**Speaker 1** (3264.2s): Yeah.


**Speaker 0** (3264.3s): Uh,   a,   a   lot   has   happened   in   the   last   couple   months   with   robotics   companies   as   well.


**Speaker 1** (3269.7s): Mm-hmm.


**Speaker 0** (3269.7s): Like   acceleration   of   really   impressive   generalization,   of   environment,   of   tasks,   like-


**Speaker 1** (3275.4s): Mm-hmm.


**Speaker 0** (3275.5s): ...   increasingly   long   horizon   tasks,   lots   of   money   going   into   the   space.   Like,   is   it   gonna   happen?


**Speaker 1** (3279.7s): Mm-hmm.


**Speaker 0** (3279.8s): Has   anything   in   your   view   changed   recently?


**Speaker 1** (3282.6s): So,   like,   my   view   is   kind   of   informed   by   what   I   saw   in   self-driving.   And   I   do   feel   like   self-driving   is   the   first   robotics   application.   So   probably   what   I   saw   is,   at   the   time,   like,   10   years   ago,   there   weren't   a   large   number   of   startups.   And   I   kinda   feel   like,   um......   like,   most   of   them   basically,   like,   didn't   long   term   make   it.   Um,   and   what   I   saw   is   that,   like,   a   lot   of   capital   expenditure   had   to   go   in   and   a   lot   of   time.   And   so,   um,   I   think   it,   like,   I   think   robotics,   because   it's   so   difficult   and   so   messy   and   requires   a   huge   amount   of   capital   investment   and   a   lot   of,   like,   con-   conviction   (laughs) ,   um,   just,   it's,   like,   a   big   problem   and   I   think   atoms   are   really   hard.   So,   I   kind   of   feel   like   they   will   lag   the,   it   will   lag   behind   what's   going   to   happen   in   digital   space.   And   in   digital   space,   there's   going   to   be   a   huge   amount   of   unhobbling,   uh,   basically,   like,   things   that   weren't   super   efficient   becoming   a   lot   more   efficient   by,   like,   a   factor   of   a   hundred-


**Speaker 0** (3325.3s): Mm-hmm.


**Speaker 1** (3325.5s): ...   because   bits   are   so   much   easier.   And   so,   I   think   currently,   in   terms   of   what's   gonna   change   and,   like,   where   the   activity   is,   I   kind   of   feel   like   digital   space   is   going   to,   like,   change   a   huge   amount   and   then   the   physical   space   will   lag   behind.   And   what   I   find   very   interesting   is,   like,   this   interface   in   between   them   a-   as   well.   Because   I   think   in   this,   like,   if   we   do   have   more   agents   acting   on   behalf   of   humans   and   more   agents   kind   of,   like,   talking   to   each   other,   uh,   a-   and,   and   doing   tasks   and   participating   in   this   kind   of   economy   of   agents,   et   cetera,   um,   you're   gonna   run   out   of   things   that   you're   gonna   do   purely   in   a   digital   space.   At   some   point,   you   have   to   go   to   the   universe   and   you   have   to   ask   it   questions.   Um,   you   have   to   run   an   experiment   and   see   what   the   universe   tells   you   to   get   back,   to   learn   something.   And   so,   we   currently   have   a   huge   amount   of,   like,   digital   work,   uh,   because   there's   an   overhang   in   how   much   we   collectively   thought   about   what   already   is   digital.   So,   we   just   didn't   have   enough   thinking   cycles   among   the   humans   to   think   about   all   the   information   that   is   already   digital   and   already   uploaded.   Um,   and   so   we're   gonna   start   running   out   of   stuff   that   is   actually,   like,   um,   already   up-   uploaded.   Uh,   so   you're   gonna   at   some   point   read   all   the   papers   and   process   them   and   have   some   ideas   about   what   to   try.   But,   um,   yeah,   we're   just   gonna,   uh...   I   don't   actually   know   how   much   you   can,   like,   get   intelligence   that's,   like,   fully   closed   off   and   with   just   information   that's   available   to   it,   you   know?   And   so,   I   think   what's,   what's   gonna   happen   is,   first,   there's   gonna   be   a   huge   amount   of   unhobbling   and   I   think   there's   a   huge   amount   of   work   there.   Then,   actually,   it's   going   to   move   to,   like,   the   interfaces   between   physical   and   digital.   So,   I...   And   that's,   like,   sensors   of,   like,   seeing   the   world   and   actuators   of,   like,   doing   something   to   the   world.


**Speaker 0** (3408.5s): Mm-hmm.


**Speaker 1** (3408.7s): So,   I   think   a   lot   of   interesting   companies   will   actually   come   from   that   interface   of,   like,   can   we   feed   the   superintelligence,   in   a   certain   sense-


**Speaker 0** (3415.7s): Mm-hmm.


**Speaker 1** (3415.8s): ...   uh,   data,   and   can   we   actually,   like,   take   data   out   and   manipulate   the   physical   world,   um,   per   its   bidding,   if   you   wanna,   like,   anthropomorphize   the   whole   thing,   right?   And   then   the,   the   physical   world   actually,   I   almost   feel   like   the,   the   total   addressable   market,   et   cetera,   in   terms   of,   like,   the   amount   of   work   and   so   on,   is,   is   massive.   It...   Possibly   even   much   larger,   maybe   what   can   happen   in   digital   space.   So,   I   actually   think   it's,   like,   a   much   bigger   opportunity   as   well.   But,   um,   I   do   feel   like   it's   a   huge   amount   of   work   and   b-   and   in   my,   in   my   mind,   the   atoms   are   just,   like,   a,   a   million   times   harder.   So,   um,   so   it   will   lag   behind   but   it's   also,   I   think,   a   little   bit   of   a   bigger   market.   So,   it's   kind   of   like...   Uh,   yeah,   I   think   the   opportunities   kind   of,   like,   follow   that   kind   of   trajectory.   So   right   now,   this   digital   is,   like,   my   main   interest.   And   then   interfaces   would   be,   like,   after   that.   And   then   maybe,   like,   some   of   the   physical   things,   um,   like,   their   time   will   come   and   they'll   be   huge,   uh,   when   they   do   come.


**Speaker 0** (3464.0s): Well,   it's,   it's,   it's   an   interesting   framework   for   it   too,   because,   uh,   certain   things,   not   the   things   I'm   working   on   right   now,   but   certain   things   are   much   easier   even   in   the   world   of   atoms.


**Speaker 1** (3471.3s): Mm-hmm.


**Speaker 0** (3471.7s): Right?   Like,   if   you   just   think   about,   like,   read   and   write   to   the   physical   world.


**Speaker 1** (3474.8s): Mm-hmm.   Mm-hmm.


**Speaker 0** (3475.1s): Like   read,   uh,   sensors,   cameras-


**Speaker 1** (3477.4s): Mm-hmm.


**Speaker 0** (3477.4s): Like,   there's   a   lot   of   existing   hardware.


**Speaker 1** (3478.9s): Mm-hmm.


**Speaker 0** (3479.0s): And   you   can   imagine,   like,   enriching   agent   capabilities   or   capturing   a   lot   of-


**Speaker 1** (3484.1s): Mm-hmm.


**Speaker 0** (3484.2s): ...   new   data   if   you're-


**Speaker 1** (3484.8s): Yeah.


**Speaker 0** (3484.8s): ...   just   clever   about   it.


**Speaker 1** (3485.7s): Mm-hmm.


**Speaker 0** (3485.8s): And,   like,   you   don't   necessarily   have   to-


**Speaker 1** (3487.5s): Yeah.


**Speaker 0** (3487.7s): ...   invest   a   lot   to,   like-


**Speaker 1** (3489.3s): Yeah.


**Speaker 0** (3489.3s): ...   get   something   valuable.


**Speaker 1** (3490.4s): Yeah.   Yeah.   So,   like,   examples   of   this   that   I   saw   for   example   are,   you   know,   um,   a   friend   of   mine,   L-   Liam,   is   running,   uh,   is   the   CEO   of   Periodic.   Uh,   I   ve-   I   ve-   I   visited   them   last   week.


**Speaker 0** (3499.6s): Yeah.


**Speaker 1** (3499.7s): So   it's   just   on   top   mind.   Like,   they're   trying   to   do   auto   research   for   material   science.


**Speaker 0** (3503.3s): Mm-hmm.


**Speaker 1** (3503.8s): Um,   and   so   in   that   case,   it's   like,   the   sensors   to   the   intelligence   are   actually,   like,   pretty   expensive   lab   equipment.


**Speaker 0** (3508.5s): Mm-hmm.


**Speaker 1** (3508.8s): And   the   same   is   true   in   biology.   I   think   a   lot   of   people   are   very   interested   in   engineering   biology,   and,   you   know,   the   sensors   will   be   more   than   just,   like,   video   cameras,   if   that   makes   sense.   And   then   the   other   thing   I   was,   I   saw   for   example   is   companies   that   are   trying   to   have,   um...   Like,   you   basically   pay   people   for   training   data-


**Speaker 0** (3521.5s): Yeah.


**Speaker 1** (3521.7s): ...   as   an   example.


**Speaker 0** (3522.5s): Yeah.


**Speaker 1** (3522.5s): To   feed-


**Speaker 0** (3522.7s): Yeah,   programmatically.


**Speaker 1** (3523.4s): Yeah.   To   feed   (laughs) ,   to   feed   the   Borg.   Uh   (laughs) .   Um,   and   so,   like,   these   are   all   examples   of,   like,   sensors   in   a   certain   sense.   So   they   take   many   diverse   shapes   and   forms,   if   that   makes   sense.


**Speaker 0** (3532.3s): Mm-hmm.   Yeah,   so   I'm   looking   forward   to   the   point   where   I   can   ask   for   a   task   in   the   physical   world-


**Speaker 1** (3536.8s): Mm-hmm.


**Speaker 0** (3537.2s): ...   and   I   can   put   a   price   on   it.


**Speaker 1** (3538.7s): Mm-hmm.


**Speaker 0** (3538.8s): And   you   just   tell   the   agent-


**Speaker 1** (3539.5s): Yeah.


**Speaker 0** (3539.7s): ...   like,   you   know,   "You   figure   out   how   to   do   it."   (laughs)


**Speaker 1** (3541.4s): Yeah.


**Speaker 0** (3541.7s): "Go   get   the   data."   (laughs)


**Speaker 1** (3542.4s): I'm   actually   kind   of   surprised   we   don't   have   enough,   like,   information   markets.


**Speaker 0** (3545.0s): Mm-hmm.


**Speaker 1** (3545.6s): Like,   if   for   example,   if   Polymarket   or   other   betting   markets,   or   even   stocks,   et   cetera.   If   they   have   so   much   autonomous   activity   and   rising   the   amount   of   activity-


**Speaker 0** (3551.7s): Mm-hmm.


**Speaker 1** (3551.9s): ...   like,   um,   why   should...   Like,   for   example,   if   Iran   was   just   happening   now.   Like,   how   come   there   isn't   a   process   where,   like,   taking   a   photo   or   a   video   from   somewhere   in   Tehran   should   cost,   like,   10   bucks?   Like,   someone   should   be   able   to   pay   for   that,   you   know?   Like,   and   that's   an   example   of,   like,   feeding   the   intelligence.   There's   not   gonna   be   a   human   looking   at   it.   It's   gonna   be,   like,   agents   who   are   trying   to   guess   the   betting   games   and   stock   markets   and   so   on.


**Speaker 0** (3570.3s): Hmm.


**Speaker 1** (3570.8s): So,   I   kind   of   feel   like   the   agentic   web   is   still,   like,   fairly   new,   that   there's   no,   like,   mechanisms   for   this.   But   this   is   an   example   of   what   I   th-   I   think   might   happen.   Uh,   there's   a   good,   uh,   book   that   maybe   is   inspiring   called   D-   Daemon.


**Speaker 0** (3581.3s): Mm-hmm.   Yeah.


**Speaker 1** (3582.0s): You   potentially   read   it.   In   Daemon,   the   intelligence,   um,   ends   up,   like,   puppeteering   almost   a   little   bit,   like,   humanity   in   a   certain   sense,   you   know?   And   so   humans   are   kind   of   like   it's   actuators,   but   humans   are   also,   like,   its   sensors.   Um,   and   so   I   think,   like,   collectively,   like,   society   will   kind   of,   like,   reshape   in   a   certain   way   in,   uh,   to,   to   serve   that   kind   of   a...   That   will   kind   of,   like,   end   up   happening   collectively   across   the   industry.   Where,   yeah,   uh,   there's   just   a   lot   more   automation   and   it   has   certain   needs   and   kind   of   humans   will   be   serving   those   needs   (laughs)   of   that,   of   that   machine,   not   necessarily,   like,   to   each   other.


**Speaker 0** (3612.3s): But   we   were,   um,   on   this   very   specific   point   of,   uh,   like,   missing   pieces   of   training   data.   We   needed,   um,   we   needed   something   like   auto   research,   right?


**Speaker 1** (3619.9s): Uh-huh.


**Speaker 0** (3619.9s): Like,   we,   we   need   the   training   cycle   or   the   SFT   piece   to   be-


**Speaker 1** (3624.0s): Mm-hmm.


**Speaker 0** (3624.0s): ...   uh,   far   more   mechanized.


**Speaker 1** (3626.9s): Mm-hmm.   For,   for   which   part?


**Speaker 0** (3628.4s): In   order   to   make   the,   uh,   collection...   Like,   to...   In   order   to   take   the   human   out   of   the   loop   to   ask-


**Speaker 1** (3633.7s): Mm-hmm.


**Speaker 0** (3633.8s): ...   for   a   task   that   is   just,   like,   improve   my   model   quality-


**Speaker 1** (3636.9s): Oh,   yeah.


**Speaker 0** (3636.9s): ...   with   new   data,   right?


**Speaker 1** (3638.9s): Uh,   yes.


**Speaker 0** (3640.2s): Does   that   make   sense   to   you?   Like,   we...   Um,   if   you   can't   have   the   model-...   do   the   training   runs-


**Speaker 1** (3646.3s): Mm-hmm.


**Speaker 0** (3646.3s): ...   by   itself-


**Speaker 1** (3647.1s): Mm-hmm.


**Speaker 0** (3648.1s): ...   then   your   ability   to   do   this   as   a,   like,   closed-loop   task-


**Speaker 1** (3651.5s): Yes.


**Speaker 0** (3651.8s): ...   with,   uh,   by   pricing   data-


**Speaker 1** (3653.9s): Yeah.


**Speaker 0** (3654.2s): ...   is,   um,   more   challenged.


**Speaker 1** (3655.6s): Yes,   yes.


**Speaker 0** (3656.0s): Yeah.


**Speaker 1** (3656.0s): 100%.   Yeah.


**Speaker 0** (3657.2s): But   now   we   do.   (laughs)


**Speaker 1** (3658.2s): The   thing   is,   the   thing   is,   for   LLM   training,   it   actually   is,   like,   very   easily,   it,   like,   really   fits   the   paradigm.


**Speaker 0** (3662.2s): Mm-hmm.


**Speaker 1** (3663.2s): Um,   so   you'd   actually-


**Speaker 0** (3664.1s): Yeah,   a   clean   metric.   (laughs)


**Speaker 1** (3665.5s): Yeah,   like,   LLM   training   actually   fits   the   paradigm   really   well,   really   easily.


**Speaker 0** (3668.2s): Mm-hmm.


**Speaker 1** (3668.3s): Like,   all   the   optimization   of   all   the   code,   and   so   it   runs   faster.   And   then   you   also   have,   like,   metrics   that   you   can   optimize   against.   I   do   think   that   if   you   had   an   autonomous   loop   over   those   metrics,   there's   gonna   be   a   lot   of,   like,   good   harding   going   on,   where   the   system   will,   like,   over-fit   to   those   metrics.


**Speaker 0** (3680.6s): Mm-hmm.


**Speaker 1** (3680.9s): And   so,   um,   but   then   you   can   use   the   system   to   devise   more   metrics   and   you   just   have   really   good   coverage.   So,   it's   kinda   hard   to   tell.   But,   um,   in   a   certain   sense,   it's,   like,   a   pretty,   pretty   good   fit.


**Speaker 0** (3690.6s): I   wanted   to   talk   about   a   little,   uh,   tiny   side   project   you   have   before   we   end.


**Speaker 1** (3694.7s): Mm-hmm.


**Speaker 0** (3694.8s): Um,   tell   me   about   the   MicroGPT   arc.


**Speaker 1** (3697.1s): Oh,   yeah.   (laughs)   Okay,   so   MicroGPT.   So,   I   have   this,   like,   running   obsession   of,   like,   maybe   a   decade   or   two   of   just,   like,   simplifying   and   boiling   down   the,   uh,   basically   LLMs,   uh,   to,   like,   their   bare   essence.   And   I've   had   a   number   of   projects   along   these   lines,   so,   like,   NanoGPT   and,   um,   Makemore   and,   uh,   MicroGP-   MicroGrad,   et   cetera.   (laughs)   So,   I   feel   like   MicroGPT   is   now   the   state   of   the   art   of   me   trying   to,   like,   just   boil   it   down   to   just   the   essence.   Because   the   thing   is,   like,   training   neural   nets   and   LLMs   specifically,   um,   is   a   huge   amount   of   code.   But   all   of   that   code   is   actually   complexity   from   efficiency.


**Speaker 0** (3729.3s): Mm-hmm.


**Speaker 1** (3729.5s): It's   just   because   you   need   it   to   go   fast.


**Speaker 0** (3731.0s): Mm-hmm.


**Speaker 1** (3731.2s): If   you   don't   need   it   to   go   fast   and   you   just   care   about   the   algorithm,   then   that   algorithm   actually   is,   uh,   200   lines   of   Python,   very   simple   to   read.   And   this   includes   comments   and   everything.   Um,   because   you   just   have,   like,   uh,   your   dataset,   which   is   a   text,   um,   and   you   need   your   neural   network   architecture,   which   is,   like,   50   lines,   and   you   need   to   do   your   forward   pass,   and   then   you   have   to   do,   uh,   do   your   backward   pass   to   calculate   the   gradients.


**Speaker 0** (3750.0s): Mm-hmm.


**Speaker 1** (3750.1s): And   so   an   autograd   engine,   uh,   to   calculate   the   gradients   is,   like,   100   lines,   and   then   you   need   an   optimizer,   and   Adam,   for   example,   uh,   which   is   a   very   state-of-the-art   optimizer,   is,   like,   again,   10   lines,   really.   And   so   putting   everything   together   in   a   training   loop   is,   like,   yeah,   200   lines.   And   what's   interesting   to   me,   like,   normally,   before,   like,   maybe   a   year   ago   or   more,   if   I   had   come   up   with   MicroGPT,   I   would   be   tempted   to   basically   explain   to   people.   Like,   I   have   a   video,   like,   stepping   through   it   or   something   like   that,   uh,   and   actually   tried   to   make   that   video   a   little   bit,   and   I   tried   to   make,   like,   a   little   guide   to   it,   and   so   on.


**Speaker 0** (3780.9s): Mm-hmm.


**Speaker 1** (3781.1s): But   I   kind   of   realized   that   this   is,   is   not   really,   is   not   really   adding   too   much,   because   people...   'Cause   it's   already   so   simple,   that   is   200   lines,   that   anyone   could   ask   their   agent   to   explain   it   in   various   ways.   And   agents,   like,   I'm   not   explaining   to   people   anymore,   I'm   explaining   it   to   agents.   If   you   can   explain   it   to   agents,   then   agents   can   be   the   router,   and   they   can   actually   target   it   to   the   human   in   their   language,   uh,   with   infinite,   uh,   you   know,   uh,   patience-


**Speaker 0** (3803.5s): Mm-hmm.


**Speaker 1** (3803.8s): ...   and,   uh,   just   at   their   capability   and   so   on.


**Speaker 0** (3806.0s): Right.   If   I   don't   understand,   um,   this   particular   function,   I   can   ask   the   agent   to   explain   it   to   me,   like,   three   different   ways.


**Speaker 1** (3811.8s): Yeah,   exactly.


**Speaker 0** (3812.1s): And   I'm   not   gonna   get   that   from   you.


**Speaker 1** (3813.1s): Exactly.


**Speaker 0** (3813.7s): Yeah.


**Speaker 1** (3814.0s): And   so   I   kind   of   feel   like,   you   know,   what   is   education?   Like,   it   used   to   be   guides,   it   used   to   be   lectures,   it   used   to   be   this   thing.   But,   uh,   I   feel   like   now,   more,   I'm   explaining   things   to   agents,   and   maybe   I'm   coming   up   with   skills,   uh,   where,   like,   um,   uh,   so,   uh,   basically,   skill   is   just   a   way   to   instruct   the   agent   how   to   teach   the   thing.   So,   maybe   I   could   have   a   skill   for   MicroGPT   of   the   progression   I   imagine   the   agent   should   take   you   through   if   you're   interested   in   understanding   the   code   base.   And   it's   just,   like,   hints   to   the   model   to,   like,   "Oh,   first   start   off   with   this   and   then   with   that."   And   so   I   could   just   script   the   curriculum   a   little   bit   as   a   skill.   Uh,   so,   um,   so   I,   I   don't   feel   like,   um...   Yeah,   I   feel   like   there's   gonna   be   less   of,   like,   explaining   things   directly   to   people,   and   it's   gonna   be   more   of   just,   like,   does   the   agent   get   it?   And   if   the   agent   gets   it,   they'll   do   the   explanation.   And   we're   not   fully   there   yet,   because   they,   I   still   can,   I   still   think   I   can   probably   explain   things   a   little   bit   better   than   the   agents.   But   I   still   feel   like   the   models   are   improving   so   rapidly   that,   um,   I   feel   like   it's   a   losing   battle   to   some,   some   extent.   (laughs)   Um,   and   so   I   think,   uh,   education   is   gonna   be   kind   of,   like,   reshuffled   by   this   quite   substantially,   uh,   where   it's   the   end   of,   like,   teaching   each   other   things   almost   a   little   bit.   Like,   if   I   have   a,   um,   library,   for   example,   of   code   or   something   like   that,   it   used   to   be   that   you   have   documentation   for   other   people   who   are   gonna   use   your   library.


**Speaker 0** (3883.9s): Mm-hmm.


**Speaker 1** (3883.9s): But,   like,   you   shouldn't   do   that   anymore.   Like,   you   should   have,   instead   of   HTML   documents   for   humans,   you   have   Markdown   documents   for   agents.   'Cause   if   agents   get   it,   then   they   can   just   explain   all   the   different   parts   of   it.   So,   it's   this   redirection   through   agents,   you   know?   Um,   and   that's,   like,   so   I   think   we're   gonna   see   a   lot   more   of   that,   uh,   playing   out.


**Speaker 0** (3900.2s): Well,   we'll   see   if   the   great   teachers   know-


**Speaker 1** (3902.8s): (laughs)


**Speaker 0** (3902.8s): ...   like,   to   develop   intuition   for   how   to   explain   things-


**Speaker 1** (3904.9s): Oh,   yeah.


**Speaker 0** (3905.1s): ...   to   agents   differently.


**Speaker 1** (3905.9s): And   ultimately,   so   for   example,   MicroGPT,   like,   I   asked,   I   tried   to   get   an   agent   to   write   MicroGPT.


**Speaker 0** (3910.7s): Mm-hmm.


**Speaker 1** (3910.9s): So   I   told   it,   like,   "Try   to   boil   down   the   simplest   things.   Like,   try   to   boil   down   my,   um,   neural   networking   to   the   simplest   thing."   And   it   can't   do   it.   Like,   MicroGPT   is,   like,   my,   is,   it's,   like,   my,   end   of   my   obsession.


**Speaker 0** (3922.3s): Mm-hmm.


**Speaker 1** (3922.8s): It's   the   200   lines.   I   thought   about   this   for   a   long   time.   I've   tested   about   this   for   a   long   time.   This   is,   this   is   the   solution.   (laughs)   Trust   me,   it   can't   get   simpler.   And   this   is,   this   is   my   value-add.   Everything   else,   like,   agent   gets   it.


**Speaker 0** (3933.7s): Mm-hmm.


**Speaker 1** (3933.8s): It   just   can't   come   up   with   it,   but   it   totally   gets   it   and   understands   why   it's   done   in   a   certain   way,   et   cetera.   Uh,   so,   like,   my   contribution   is   kind   of,   like,   these   few   bits.   But   everything   else,   in   terms   of,   like,   the   education   that   goes   on   after   that,   is,   like,   not   my   domain   anymore.   So,   maybe,   yeah,   it's,   like,   education   kind   of   changes   in   those   ways,   where   you   kind   of   have   to   infuse   the   few   bits   that   you   feel   strongly   about,   the   curriculum   or   the,   the   best,   the   better   way   of   explaining   it   or   something   like   that.   The   things   that   agents   can't   do   is   your   job   now.   The   things   that   agents   can   do,   they   can   probably   do   better   than   you,   or,   like,   very   soon.   And   so   you   should,   um,   be   strategic   about   what   you're   actually   spending   time   on.


**Speaker 0** (3967.8s): Well,   we   appreciate   the   few   bits.


**Speaker 1** (3969.6s): (laughs)


**Speaker 0** (3969.8s): Thank   you,   Andre.


**Speaker 1** (3971.0s): Okay.   (instrumental music plays Find us on Twitter @NoPriorsPod. Subscribe to our YouTube channel if you wanna see our faces. Follow the show on Apple Podcasts, Spotify, or wherever you listen. That way, you get a new episode every week. And sign up for emails or find transcripts for every episode at no-priors.com.




---


### Whisper Local



Code's not even the right verb anymore, right, but I have to express my will to my agents for seeking out today. Manifest. How can I have not just a single session of plot code or codex or some of these agent harnesses? How can I have more of them? How can I do that appropriately? The agent part is now taken from granted. Now the claw-like entities are taken for granted and now you can have multiple of them and now you can have instructions to them and now you can have optimization over the instructions. But I mean this is why I guess the psychosis is that this is like infinite and everything is cool issue. Hi listeners, welcome back to No Pires. Today I'm here with Andre Karpathy and we have a wide-ranging conversation for you about code agents, the future of engineering and AI research, how more people can contribute to research. What's happening in robotics? His prediction for how agents can reach out into the real world and education in this next stage. Welcome, Andre. Andre, thanks for doing this. Yeah, thank you for having me. So it's been a very exciting couple of months in AI. Oh yeah, you could say that. I remember walking into the office at some point and you were like really locked in and I was asking what you were up to and you're like, I just, I have to code for 16 hours a day or code's not even the right verb anymore, right? But I have to express my will to my agents for 16 hours a day, manifest because like there's been a jump in capability. What's happening? Tell me about your experience. Yeah, I kind of feel like I was this in this perpetual, I still am often in this state of AI psychosis, just like all the time, because there was a huge unlock in which you can achieve as a person, as individual, right? Because you were bottlenecked by, you know, your typing speed and so on. But now with these agents, it really, I would say in December is when it really just something flipped where I kind of went from 80, 20 of like, you know, to like 20, 80 of writing code by myself versus just delegating to agents. And I don't even think it's 20, 80 by now. I think it's a lot more than that. I don't think I've typed like a line of code probably since December, basically, which is like an extremely large change. I was talking to it like, for example, I was talking about it too, for example, my parents and so on. And I don't think like a normal person actually realizes that this happened or how dramatic it was. Like literally, like if you just find a random software engineer or something like that at their desk and what they're doing, like their default workflow of, you know, building software is completely different as of basically December. So I'm just like in the state of psychosis, trying to figure out like what's possible, trying to push it to the limit. How is it? How can I have not just a single session of, you know, cloud code or codex or some of these agent harnesses? How can I have more of them? How can I do that appropriately? And then how can I use these claws? What are these claws? And so there's like a lot of new things. I want to be at the forefront of it, you know, and I'm very antsy that I'm not at the forefront of it. And I see lots of people on Twitter doing all kinds of things and they all sound like really good ideas. And I need to be at the forefront or I feel extremely nervous. And so I guess I'm just in the psychosis of like what's possible? Like because it's unexplored fundamentally. Well, if you're nervous, the rest of us are nervous. We have a, we have a team that we work with at conviction that their setup is everybody is like, you know, none of the engineers write code by hand. And they they're all microphoneed and they just like whisper to their agents all the time. It's the strangest work setting ever. I thought they were crazy. And now I like I fully accept I was like, oh, this was the way. Like you're just ahead of it. What? How do you think about your own capacity now to like explore or to do projects? So like, what is it limited by? Yeah, what is it limited by? Just I think everything like so many things. Even if they don't work, I think to a large extent, you feel like it's a skill issue. It's not that the capability is not there. It's that you just haven't found a way to string it together of what's available. Like I just don't I didn't give good enough instructions in the agents from defile or whatever it may be. I don't have a nice and not memory tool that I put in there or something like that. So it all kind of feels like skill issue when it doesn't work to some extent. You want us to see how you can paralyze them, etc. And you want to be Peter Steinberg, basically. So Peter is famous. He has a funny photo where he's in front of a monitor with lots of like he uses codex. So lots of codex agents telling the the monitor and they all take about 20 minutes if you prompt them correctly and use the high effort. And so they all take about 20 minutes. They have multiple, you know, 10 reposts checked out. And so he's just going between them and giving them more. It's just like you can you can you can move in much larger macro actions. It's not just like here's a line of code. Here's a new function. It's like here's a new functionality and delegated to agent one. Here's a new functionality that's not going to interfere with the other one. Give it agent to and then try to review their work as best as you can depending on how much you care about that code. Like where are these macro actions that I can like manipulate my software repository by. And like another agent is doing some like research and another agent is writing code. Another one is coming up with a plan for some new implementation. And so everything just like happens in these like macro actions over your repository. And you're just trying to become like really good at it and develop like a muscle memory for it is extremely. Yeah, it's very rewarding number one because it actually works. But it's also kind of like the new thing to learn. So that's why hence the psychosis. Yeah, I do feel like my instinct is like whenever I'm waiting for an agent to complete something, the obvious thing to do is like, well, I can do more work. Right? Like if I have access to more tokens, then like I should just paralyze at tasks. And so that's that's very stressful because if you don't feel very bounded by your ability to spend on tokens, then you are the bottleneck in the system that is max capability. Yeah, if you're not maximizing your subscription, at least. And ideally for multiple agents, like if you run out of the code on codex, you should switch to cloud or whatnot. I don't know. Like that's what I've been trying to do a little bit. And I feel nervous when I have subscription left over. That just means I haven't maximized my token throughput. So I actually kind of experienced this when I was a PhD student, you would feel nervous when your GPUs are not running. Like you have GPU capability and you're not maximized, you're available flops to you. But now it's not my flop. It's about tokens. So what is your token throughput and what's token throughput do you command? I would actually argue that it's very interesting that we had, you know, at least 10 years where in many engineering tasks, people just didn't feel compute bound. Right. And the entire industry feels that now they feel like they felt resource bound. And now that you have this big capability jump, you're like, oh, actually, it's not my ability to access the compute anymore. Like I'm the buying constraint. Yeah, it's a skill issue, which is very empowering because yeah, because you could be getting better. So that's why I think it's very addictive because there's unlocks when you get better. What do you think it goes? Like if you just think about like, okay, you know, Andre is iterating and it reelses for 16 hours a day, getting better at using coding agents. Like what does it look like in a year of like you've reached mastery? Yeah, what does mastery look like, right? At the end of the year or like two, three years, five years, 10 years. Yeah. Well, I think everyone is basically interested in like going up the stack. So I would say, yeah, it's not about a single session with your agent multiple agents, how do they collaborate and teams and so on. So everyone's trying to figure out what that looks like. And then I would say claw is also kind of an interesting direction because it really, when I say a claw, I mean this like layer that kind of takes persistence to a whole new level. Like it's something that like keeps looping is like, it's not something that you are interactively in the middle of. It kind of like has its own little sandbox, its own little, you know, it kind of like dust off on your behalf, even if you're not looking kind of thing. And then also has like maybe more sophisticated memory systems, et cetera, there are not yet implemented in agents. So open claw has a lot more sophisticated memory, I would say than what you would get by default, which is just a memory compaction when your context runs out, right? You think that's the piece that resonated for more users versus like perhaps like broader tool access for open claw. Yeah, there's like, I think there's at least five things that are really good at using here. Yeah, good job here. I mean here has done a really amazing job. I saw him recently and I talked to him about it and I he's very humble about it. But I think he innovated simultaneously in like five different ways and put it all together. So for example, like the soul and the document, like he actually really crafted a personality that is kind of compelling and interesting. And I feel like a lot of the current agents, they don't get this correctly. I actually think a clot has a pretty good personality. It feels like a teammate. And it's excited with you, et cetera. I would say, for example, codex is a lot more dry, which is kind of interesting because in Chashy PT codex is like a lot more upbeat and highly sycophantic. But I would say codex, the coding agent is very dry. It doesn't seem to care about what you're creating. It's kind of like, oh, I implemented it. It's like, okay, but do you understand what I'm building? It's true. You know, it doesn't. And the other thing I would say is, for example, with Claude, I think they dialed the psycho-fancy fairly well, where when Claude gives me praise, I do feel like I slightly deserve it because sometimes I kind of give it like not very well from thoughts and I give it an idea that I don't think it's fully baked. And it doesn't actually react very strongly. It's like, oh, yeah, we can implement that. But when it's a really good idea by my own account, it does seem to reward it a bit more. And so I kind of feel like I'm trying to earn its praise, which is really weird. And so I do think the personality matters a lot. And I think a lot of the other tools maybe don't appreciate it as much. And I think in this aspect, also Peter really cares about this. And so that was correct. And then the memory system and then just, you know, he's just having fun with this. And then the single WhatsApp portal to all of the automation. Yeah. Is there something that you have done personally with your clause beyond software engineering that you think is fun or interesting? Yeah. So in January, I went through a period of clause psychosis. So I built, I have a clause basically that takes care of my home. And I call them WDELF clause. And basically, I used the agents to find all of the smart home subsystems of my home on the local area network, which I was kind of surprised they worked out in the box. Like I just told it that I think I have Sonos at home, like can you try to find it? And it goes and that like IP scan of all the basically computers on the local area network. And it found the Sonos thing, the Sonos system. And it turned out that there's no password protection or any like that. It just logged in and it's like, oh, yeah, you have these Sonos systems installed. I let me try to reverse engineer how it's working. It does some web searches. And it finds like, okay, these are the API endpoints. And then it's like, do you want to try it? And I'm like, whoa, like you just did that. And I'm like, yeah, can you try to play something in the study? And it does. And music comes out. And I'm like, I can't believe I just, that's crazy. That's like three prompts. Yeah. I can't believe I just typed in like, can you find my Sonos? And that sound is playing music. And it did the same for lights. And so basically like kind of hacked in figured out the whole thing, created APIs, created dashboard. So I could see the command kind of center of like all of my lights in the home. And then it was like switching lights on and off. And you know, so I can ask it like, do be at sleepy time. And when it's sleepy time, that just means all the lights go off, etc. And so the controls, all of my lights, my HVAC, my shades, the pool and spa and also my security system. So I have a camera pointed outside of the house. And anytime someone rolls in, I have a Quinn, a Quinn model that looks at the videos. So first of all, there's change detection. And then based on change detection, it goes to Quinn. And then it actually like tells me, it sends me a text to my WhatsApp. It shows an image from the outside. And it says, Hey, a FedEx truck just pulled up, FedEx truck just pulled up and you might want to check it and you got a new mail or something like that. And Dolby just text me this is completely incredible. So so Dolby is in charge of the house. I text through with it through WhatsApp. And it's been not really fun to have these macro actions that maintain my house. I've been like, really pushed it like way more beyond that. And I think people are doing a lot more crazy things with it. But for me, even just a home automation setup, I used to use like six apps, completely different apps. And I don't have to use these apps anymore. Like Dolby controls everything in natural language. It's amazing. And so I think like I haven't even pushed a paradigm fully, but already that is so helpful. And so inspiring, I would say. Do you think that's indicative of like what people want from a user experience perspective with software? Right? Because I don't think, you know, it's pretty ignored that it takes human's effort to like learn new software like new UI. Yeah. I think to some extent, that's right. It's like working backwards from how people think an AI should be because what people have in their mind of like what an AI is is not actually what an LLM is by like in the raw sense. Like LLM is a token generator, you know, like more tokens come out. But what they think of is like this persona identity that they can tell stuff. And it remembers it, you know, and it's just kind of an entity behind the WhatsApp. It's like a lot more understandable. So I think to some extent, it's like matching the expectations that he was already have for what the AI should behave. But under the hood, it's like a lot of technical details go into that. And LLM are too raw of a primitive to actually type check as AI, I think for most people, if that makes sense. Yeah. I think that's like how we understand what the AI is and like the description of it as Dobby or some percent obviously resonates with people. I also think that it the unification that you did across your six different software systems for your home automation speaks through a different question of like do people really want all the software that we have today? Yeah. Right. Because I would argue like, well, you have the hardware. Yeah. But you've now thrown away the software or the UX layer of it. Do you think that's what people want? Yeah. I think there's this like, there's this says that these apps that are in the absurd for using these smart home devices, etc. These shouldn't even exist kind of in a certain sense. Like shouldn't it just be APIs and certain agents be just using it directly. And wouldn't it like I can do all kinds of home automation stuff that any individual Apple not be able to do, right? And then LLM can actually drive the tools and call all the right tools and do pretty complicated things. And so in a certain sense, it does point to this like maybe there's like an overproduction of lots of custom spoke apps that shouldn't exist because agents kind of like crumble them up. And everything should be a lot more just like exposed API endpoints. And agents are the glue of the intelligence that actually like tool calls all the parts. Another example is like my treadmill. There's an app for my treadmill and I wanted to like keep track of how often I do my cardio, but like I don't want to like log into web UI and go through a flow and etc. Like all this should just be like make APIs available. And this is kind of you know going towards the agentic sort of web or like agent first tools and all this kind of stuff. So I think the industry just has to reconfigure in so many ways that's like the customer is not the human anymore. It's like agents who are acting on behalf of humans. And this refactoring will be will probably be substantial in certain sense. One way that people sometimes push back on this is like do people do we expect people to buy code some of these tools? Do we expect normal people to do this kind of stuff that I described? But I think to some extent, this is just you know technology as it exists today. And right now there is some by coding and I'm actually watching it. And I'm working with the system. But I kind of feel like this kind of stuff that I just talked about this should be free like in a year or two or three. There's no back coding involved. This is trivial. This is table stakes. This is like any AI even the open source models etc. I can like do this. You should be able to translate from a less technical humans intent very easily to this. It's really easily. Yeah. Today is by coding and involved. They're not making people are going to do it. And you still have to make some design decisions. Right. We were talking about like we take frames for example. Yeah. Yeah. But I kind of feel like this will just start to the barrier will just come down and it's just ephemeral software on your behalf. And some kind of like claw is handling all the details for you. But you're not involved. Claw has a. Claw has a machine and it will figure it out. And it's just presenting you eyes and you're like saying stuff. You know. Why haven't you I guess like push the boundaries of what you can do personally with laws like is it you know you're focusing on more important projects auto research etc. Or you're climbing the hill to mastery or something else. Right. Yeah. I just feel like I'm so distracted by everything. So I spend like a week on the claw stuff. And I have more to do is almost. But I will say that. Like John central is we're all just busier. Yeah. Yeah. Yeah. I didn't really take advantage of a lot of like email and calendar and all this other stuff. And I didn't give it access because I'm still a little bit like suspicious and still very new and rough around the edges. So I didn't want to give it like full access to my digital life yet. And part of it is just the security privacy and just being very cautious in that in that realm. And so some of it is like held back by that. I would say yeah maybe that's like the dominant dominant feature. But some of it is also just I feel so distracted because I feel like I had a week of claw and then other stuff is happening. And what was the I mean you have talked about like being able to train or at least optimize a model as a task you want to see agents do for a long time. Like what was the motivation behind auto research. Auto research. Yeah. So I think like I had a tweet earlier where I kind of like set something like lines of to get the most out of the tools that have become available. Now you have to remove yourself as the as the bottleneck. You can't be there to prompt the next thing. You're you need take yourself outside. You have to arrange things such that they're completely autonomous. And the more you know how can you maximize your token throughput and not be in the loop. This is the this is the goal. And so I kind of mentioned that the the name of the game now is to increase your leverage. I put in just very few tokens just once in a while and a huge amount of stuff happens on my behalf. And so auto research like I tweeted that and I think people liked it and whatnot but that they haven't like maybe worked through like the implications of that. And for me auto research is an example of like an implication of that where it's like I don't want to be like the researcher in loop like looking at results etc. Like I'm I'm holding the stand back. So the question is how do I refactor all the abstractions so that I'm not actually arrange it once and hit go. The name of the game is how can you get more agents running for longer periods of time with our your involvement doing stuff on your behalf. And auto research is just yeah here's an objective. Here's a metric. Here's your boundaries of what you can kind of do and go. And yeah you're surprised at its effectiveness. Yeah I didn't expect it to work because so I have the project nanachat. And fundamentally like I think a lot of people are very confused with my session for like train GPT 2 models and so on. But for me training GPT models and so on is just a little harness a little playground for training LLMs. And fundamentally what I'm more interested in is like this idea of recursive self-improvement. And to what extent you can actually have LLMs improving LLMs. Because I think all the frontier labs this is like the thing for obvious reasons. And they're all trying to recursively self-improve roughly speaking. And so for me this is kind of like a little play pen off of that. And I guess I like tuned nanachat already quite a bit by hand in a good old fashioned way that I'm used to. Like I'm a researcher. I've done this for like you know two decades. I have some amount of like what is the absolute humor? Yeah. Earned confidence. Okay I have like two decades of like oh I trained this model like thousands of times of like. So I've done a bunch of experiments. I've done hyper primer tuning. I've done all the things I'm very used to and I've done for two decades. Yeah. And I've gotten to a certain point and I thought it was like fairly well tuned. And then I let our research go for like overnight. And it came back with like tunings that I didn't see. And yeah I did forget like the weight decay on the volume beddings and my atom betas were not sufficiently tuned. And these things jointly interact. So like once you tune one thing, the other things have to potentially change too. You know I shouldn't be a bottleneck. I shouldn't be running these hyper parameters to shopmization. So I shouldn't be looking at the results. There's objective criteria in this case. So you just let you just have to arrange it so that it can just go forever. So that's a single sort of version of auto research of like a single loop trying to improve. And I was surprised that it found these things that I you know the repo is already fairly well tuned and still found something. And that's just a single it's a single loop. Like these frontier labs, they have GPU clusters of tens of thousands of them. And so it's very easy to imagine how you would basically get a lot of this automation on smaller models. And fundamentally everything around like frontier level intelligence is about extrapolation and scaling loss. And so you basically do a time of the exploration on the smaller models. And then you try to extrapolate out. So you're saying our research efforts are going to get more efficient. Like we're going to have better direction for when we scale as well. If we can do this experimentation better. Yeah I would say that like the most interesting project and probably what the frontier labs are working on is you know you experiment on the smaller models. You try to make it as autonomous as possible. Remove researchers from the loop. They have way too much. What is the what is the opposite? Yeah they don't know. They shouldn't be touching any of this really. And so you have to like rewrite the whole thing because right now I mean certainly they can contribute ideas. But okay they shouldn't actually be enacting this ideas. There is a queue of ideas. And there's maybe an automated scientist that comes up with ideas based on all the archive papers and GitHub repose and it funnels ideas in or researchers can contribute ideas. But it's a single queue and there is workers that pull items and they try them out. And whatever works just gets sort of put on the feature branch and maybe some people like monitor the feature branch and merge to the main branch sometimes. So yeah just removing humans from all the processes and automating as much as possible and getting high tokens per second throughputs. And it does require rethinking of all the abstractions. And everything has to be reshuffled. So yeah I think it's very exciting. If we take one more recursive step here. When is the model going to write a better program MD than you? Yeah. So program MD is like exactly. So program MD is my crappy attempt at describing like how the auto researchers should work like oh do this then do that and then try these kinds of ideas. And then here maybe some ideas like look at architecture, look at optimizer etc. I just came up with this in markdown. And so yeah exactly. You want some kind of an auto research loop maybe that looks for you can imagine that different program.nds would give you different progress. So basically every research organization is described by program MD. Yeah. A research organization is a set of markdown files that describe all the roles and how the whole thing connects. And you can imagine having a better research organization. So maybe they do fewer standups in the morning because they're useless. And this is all just code right. And so one organization can have fewer standups. One organization can have more. One organization can be very risk taking. One organization can be less. And so you can definitely imagine that you have multiple research orgs and then they all have code. And once you have code then you can imagine tuning the code. So 100% there's like the meta layer of it. Do you see my text about my contest idea? My contest idea was like let people write different program MDs. And so for same hardware, where do you get most improvement? Oh I see. And then you can take all that data and then give it to model and say write a better program MD. Yes. Yes. Yeah exactly. We're going to get something better. Like there's no way we don't. You get 100% look at where the improvements came from. And like can I change the program MDs such that more of these kinds of things would be done or like things that didn't work. It's a meta optimization. Yeah. You can 100% imagine doing that. So I think this is a great idea. But it's like, you know, I think like you sort of go one step at a time where you sort of have one process and then second process and then the next process. And these are all layers of an onion. Like the LLM sort of part is now taken for granted. The agent part is now taken from granted. Not the claw like entities are taken for granted. And now you can have multiple of them. And now you can have instructions to them. And now you can have optimization over the instructions. And it's just like it's a little too much, you know. But I mean, this is why I guess the psychosis is that this is like infinite and everything is skill issue. And that's why I feel like, yeah, that's just coming back to this is why it's so insane. Okay. Well, if we were just trying to like diagnose the current moment and what is a relevant skill right now, what do you like what do you think is the implication that this that this is the loop we should be trying to achieve in different areas. And that works. Right. Like, you know, remove create the metric or create the ability for agents to continue working on it without you. Yeah. Do we still perform in engineering? Like what? Yeah. I mean, so there's a few caveats that I would put on top of the LLM psychosis number one. This is extremely well suited to anything that has objective metrics that are easy to evaluate. So for example, like writing kernels for more efficient kuda, you know, code for various parts of the model, like the chart, the perfect fit. Because you have inefficient code and then you want efficient code that has the exact same behavior, but it's much faster, perfect fit. So a lot of things are like our perfect fit for our research, but many things will not be. And so they just if you can't evaluate, then you can't utter research it. Right. So that's like caveat number one. And then maybe caveat number two, I would say is, you know, we're kind of talking about the next steps and we kind of see what the next steps are, but fundamentally the whole thing still doesn't it's still kind of like bursting at the seams a little bit and there's cracks and it doesn't fully work. And if you kind of try to go too far ahead, the whole thing is actually net not useful. If that makes sense. Because these models like still are not, you know, they've improved a lot, but they're still are like rougher on the edges as maybe the way I would describe it. I simultaneously feel like I'm talking to an extremely brilliant PhD student who's been like a systems programmer for their entire life and a 10-year-old. And it's so weird because humans like there's like I feel like they're more coupled like you have, you know, you wouldn't encounter that combination. This jaggedness is really strange and humans have a lot less of that kind of jaggedness, although they definitely have some, but humans have a lot more jaggedness. Sorry, the agents have a lot more jaggedness where sometimes like, you know, I asked for functionality and it like comes back with something that's just like totally wrong. And then we get into loop through our totally wrong and then I'm just, I get so frustrated with the agents all the time still because you feel the power of it. But you also, there's still like, it does not cessacle things once in a while for me still as well. I get very annoyed when I feel like the agent wasted a lot of compute on something it should have recognized was the obvious problem. Yeah, I think like some of the bigger things is like maybe what's underneath it, if I could type off the size, is fundamentally these models are trained via reinforcement learning. So they're actually struggling with the exact same thing we just talked about, which is the labs can improve the models in anything that is verifiable, but that has rewards. So did you write the program correctly and does it do the unit test check out, yes or no, but some of the things where they're struggling is like, for example, I think they have a tough time with like nuance of maybe what I what I had in mind or what I intended and went to ask clarifying questions or like, yeah, it's just anything that feels softer is like worse. And so you're kind of like you're either on rails and you're part of the super intelligence circuits or you're not on rails and you're outside of the verifiable domains. And suddenly everything comes just like neander's like maybe another way to put it is if you go to if today, if you go to like state-of-the-art model, chatchy pt and you ask it, tell me a joke. Do you know what joke you're going to get? There's the joke. The joke? I do feel I can't tell you like the standard form of it, but I do feel like chatchy pt has like three jokes. Yeah, yeah. So the the joke that apparently all the elements like left the most is why do scientists and not trust atoms? Okay. Because they make everything up. They make everything up. So this is still that emerge. So this is the joke you would get like three or four years ago. And this is the joke you still get today. Okay. So even though the models have improved tremendously. Yeah. And if you give them an agentic task, they will just go for hours and move mountains for you. And then you ask for like a joke and it has a stupid joke. It's crappy joke from five years ago. And it's because it's outside of the it's outside of the RL. It's outside of the reinforcement learning. It's outside of what's being improved. It's like and it's part of the jaggedness of like shouldn't you expect models as they get better to also have like better jokes or more diversity of them? Or it's just it's not being optimized and it's stuck. Do you think that that implies that we are not seeing like generalization in the sense of like broader intelligence of joke. Smartness being attached to code smartness. Yeah, I think there's some decoupling where some things are verifiable and some things are not. And some things are optimized for arbitrarily by the labs, depending on like what data went in. And some things are not. And the premise, there's a premise from some research groups that if you're smarter at code generation or in these very verifiable fields, you should be better at everything. And like the joke situation suggests that that's not happening. I don't think that's happening. Yeah. I don't think that's happening. I think maybe we're seeing like a little bit of that, but not like a satisfying amount. Yeah, that jaggedness exists in humans. You can be very, very good at that. I still tell really bad joke. Yeah, that's true. Yeah, but it just it still means that we're not getting like the story is that we're getting a lot of the intelligence and capabilities and all the domains of society like for free as we get better and better models. And it's not like exactly fundamentally what's going on. And there's some blind spots and sometimes some things are not being optimized for. And this is clustered up in these neural net opaque models, right? So you're either on rails of what it was trained for and everything is like you're going to speed of light or you're not. And so it's the jaggedness. So that's why I think like even though the progression is obvious, which should happen, you can't let it fully go there yet because it doesn't fully work. Or it's a skill issue. And we just haven't like figured out how to use it. So you know, it's hard to tell. Can I ask kind of a blasphemous question, which is like if this jaggedness is persisting and it's all rolled up in a at least monolithic interface, right? But you know, single model. Does that make sense or do you should should be unbundled in things that are can be optimized and improved against different domains of intelligence? Like unbundling the models into multiple experts in different areas, etc. Yeah. Instead of just MLE that we have no exposure to. Because that can be like confusing as a user from the outside, which is like, why is it so good at this, but not at this other thing? Yeah, I think currently my impression is the labs are trying to have a single sort of like monoculture of a model that is all are virtually intelligent in all these different domains. And they just stuff into the primers. I do think that we will I do think we should expect more speciation in the intelligences. Like, you know, the animal kingdom is extremely diverse in the brains that exist and there's lots of different niches of nature and some animals have overdeveloped visual cortex or other parts. And I think we should be able to see more speciation and you don't need like this or call that knows everything. You kind of speciate it and then you put it on a specific task and we should be seeing some of that because you should be able to have like much small and models that still have the cognitive core like they're still competent, but then they specialize and then and then they become more efficient in terms of latency or throughput on specific tasks that you really care about. Like if you're a mathematician working in lean, I saw for example, there's a few releases that really like target that as a domain. So there's probably going to be a few examples like that where the unbundling kind of makes sense. One question I have is whether or not the capacity constraint on available compute infrastructure drives more of this because efficiency actually matters more. If you financing a side of financing involved in all of this, if you have access to full compute for anything you do, like leave it in one single model, right? But if you actually feel pressure where you're like I can't serve a model of massive size for every use case, like do you think that leads to any speciation? Does that question make sense to you? The question makes sense. I guess like what I'm struggling with is I don't think we've seen too much speciation just yet, right? No. We're seeing a model culture of models. Yeah. And there's like clearly pressure for like make a good code model, put it back in the main merge again. Yeah. Yeah. Even though there already is pressure on the models. I guess perhaps I feel like there's a lot of very short term supply crunch and maybe that causes more speciation now. Yeah, I think fundamentally like the labs are serving a model and they don't really know what the end user is going to be asking about. So maybe that's like some part of it because they kind of have to multitask over all the possible things that could be asked. But I think if you're coming to a business and maybe partnering on some specific problems you care about, then maybe you would see that there. Or there would be some very high value applications that are more niche. But I think right now they're going after the totality of what's available. I don't think that the science of manipulating the brains is like fully developed yet partly. What do you mean manipulating? So like so fine tuning without losing capabilities as an example. And we don't have these primitives for actually like working with the intelligences in ways other than just context windows. Like context windows kind of just work and it's very cheap to manipulate, et cetera. And this is how we're getting some de-customization, et cetera. But I think if it was I think it's a it's a bit more of a developing science of how you like more deeply adjust the models. How you have continued learning maybe or how you how you fine tune in certain area, how you get better in certain area or like how you actually touch the weights, not just the context windows. And so it's a lot more tricky I would say to touch the weights than just the context windows because you're actually fundamentally changing the full model and potentially its intelligence. And so so maybe it's just like not a fully developed science of the mixes of speciation. And it also has to be like cheap enough for that speciation to be worthwhile in this given context. Can I ask a question about like an extension to auto research that you described in terms of open ground? You say okay well you know we have this thing. We need more collaboration surface around it essentially for people to contribute to research overall. Can you talk about that? Yeah so we talked about our research has a single thread of like I'm going to try stuff in loop. But fundamentally the parallelization of this is like the interesting component. And I guess I was trying to like play around with a few ideas but I don't have anything that like clicks as simply as like I don't know something that I'm like super happy with just yet but it's something I'm like working on on the side when I'm not working in my claw. So I think like one issue is if you have a bunch of nodes of parallelization available to you then it's very easy to just have multiple auto researchers talking through a common system or something like that. What I was more interested in is how you can have an untrusted pool of workers out there on the internet. So for example in auto research you're just trying to find the piece of code that trains a model to a very low validation loss. If anyone gives you a candidate commit it's very easy to verify that that commit is correct is good. Like they somehow could clean from the internet that this piece of code will optimize much better and give you a much better performance. You can just check. It's very easy but probably a lot of work goes into that checking but fundamentally they can lie and etc. So you're basically dealing with a similar kind of it's almost actually like looks a little bit like my my designs that incorporate an untrusted pool of workers actually look a little bit more like a blockchain a little bit because instead of blocks you have commits and these commits can build on each other and they contain like changes to the code as you're improving it and the proof of work is basically doing tons of experimentation to find the commits that work and that's hard and then the reward is just being on the leaderboard right now. There's no reward whatsoever but I don't want to press the analogy too far but it fundamentally has this issue where you might have search goes into it but it's very cheap to verify that a candidate solution is indeed good because you can just train a single you know someone had to try 10,000 ideas but you just have to check that the thing that they produced actually works because the 99,000 of them didn't work you know and so basically long story short is like you have to come up with a system where an untrusted pool of workers can collaborate with trusted pool of workers that do the verification and the whole thing is kind of like asynchronous and works and so on and it's like safe from a security perspective because if anyone sends you arbitrary code and you're going to run it it is very sketchy and dodgy but fundamentally it should be totally possible so you're familiar with projects like setting at home and folding at home all of these problems have a similar kind of setup so folding at home you're folding a protein and it's very hard to find a configuration that is low energy but if someone finds a configuration that they evaluate to be low energy that perfect you can just use it you can easily verify it so a lot of things have this property that you know very expensive to come up with but very cheap to verify and so in all those cases things like folding at home or setting at home or our research at home will be good fits and so long story short a swarm of agents on the internet could collaborate to improve LLMs and could potentially even like run circles around frontier labs like who knows you know yeah like maybe that's even possible like frontier labs have a huge amount of trusted compute but the earth is much bigger and has huge amount of untrusted compute but if you put systems and check systems in place that you know deal with this then maybe it is possible that the swarm out there could could come up with a with better with better solutions and people's kind of like contribute cycles to to a thing that they care about and so sorry to some last thought is lots of companies or whatnot they could maybe have like their own things that they care about and you if you have compute capacity you could contribute to different kind of auto research tracks like maybe you care about certain you know like you care about like cash for something like that of certain type you don't have just donate money to an institution you actually could like purchase compute and then you could join the auto research swarm for that project you know so if everything is re bundled into auto researchers then compute becomes the thing that you're contributing to the pool yeah that's very inspiring and it's also interesting like I don't I don't know how far this goes but it is interesting that at least some audience of people you know here in Silicon Valley or lining up at you know retail stores in China have discovered that like having access to personal compute is interesting again yeah right so maybe they're really motivated to do that for their clause and then they can contribute to auto research it's almost like dollars the thing everyone cares about but is flop the thing that actually everyone cares about in the future like is there going to be like a flipping thing almost of like what's the thing that you care about like right now for example it's really hard to get compute even if you have money yeah so actually it almost seems like the flop is like dominant in a certain sense um yes so uh so maybe that's kind of like kind of like that like how much how many flops do you control instead of like what wealth do you control I don't actually think that's true but it's kind of interesting to think about the last thing you released was like a little bit of jobs data analysis is that right what um and my touch and herb you even know you're just like visualizing some public data yeah uh what was you know what were you curious about yeah I guess I was curious to um I mean everyone is like it's everyone is really thinking about the impacts of AI on the job market and what's going to look like so I was just interested to take a look like what does the job market look like where are the different roles um and how many people are in different professions and I was like really just interested to like look through uh the individual cases and try to think myself about like you know with these AI's and how they're likely to evolve like are these gonna be tools that people are using are these gonna be displacing tools for these uh professions and like what are the current professions and how are they gonna change are they gonna grow or adjust to a large extent or like what could be new professions so it's really just like a way to fuel my own chain of thought about the industry I suppose um and so uh yeah the job data basically is just a Bureau of Labor Statistics uh they actually have um percent outlook for each profession about how much it's expected to grow over the next I think almost a decade uh yeah I think it's a decade but it was made in 2024 yeah so so they've already made those projections and I'm not sure actually 100% what the methodology was that they that they put into their projections um I guess I was interested to color things by like if people think that what's like primarily being developed now is this kind of like more digital AI uh that is kind of like almost like these ghosts or spirit entities that can like interact uh in the digital world and manipulate a lot of like digital information and they currently don't really have a physical embodiment uh or presence and the physical stuff is probably gonna go slightly slower because you're manipulating atoms so flipping flipping bits and and the ability to copy-paste digital information is like makes everything a million times faster than accelerating matter you know so um so energetically I just think we're gonna see a huge amount of activity in digital space, huge amount of rewriting, huge amount of activity boiling soup and I think the we're gonna see something that in a digital space goes at the speed of light compared to I think what's gonna happen in the physical world to some extent it would be the extrapolation and so I think like there's currently kind of like I think uh overhang where there can be like a lot of unhobbling almost potentially of like a lot of digital information processing that used to be done by computers and people and now with AI's as like a third kind of manipulative digital information there's gonna be a lot of refactoring in those in those disciplines um but the physical world is actually gonna be like I think um behind that by some amount of time and so I think what's really fascinating to me is like so that's why I was highlighting the the professions that fundamentally manipulate digital information this is work you could do from your home etc because I feel like those will be like things will change and it doesn't mean that there's gonna be less of those jobs or more of those jobs because that has to do with like demand and elasticity and many other factors but things will change in these professions because of these new tools and um because of this upgrade to the nervous system of the human super organism if you want to think about it that way. Given the look you had at the data do you have either any observations or um uh guidance for people facing the job market or thinking about what to study now or what skills to develop I mean we can go and go get like I'm very thankful that I have to like meet people for my job right now yeah could you do your work from home though uh I could I think their relationship parts of it that are hard but the most of it I could yeah I think it's really hard to tell because again like the job market is extremely diverse and I think the answers will probably vary but uh to a large extent like these tools are extremely new extremely powerful and so just being uh you know just trying to keep up with it is like the first thing um and um yeah because I think a lot of people kind of like dismiss it or they're afraid of it or they're afraid of it etc uh we should totally understand it of course yeah I think like um it's fundamentally an empowering tool at the moment um and these jobs are bundles of tasks and some of these tasks can go a lot faster as the people should think of this but I'm really a tool that it is right now um and I think the long-term feature of that is uncertain yeah it's kind of really hard to forecast to be honest and like I'm not professionally like doing that really and I think the job of like economists to do properly you are an engineer though uh and like one thing I thought was interesting is that like the demand for engineering jobs is continuing to increase yeah um I I can't tell if that's like a temporary phenomenon I'm not sure how I feel about it yet do you know yeah that's like the demand ultimately almost like uh software was scarce right and so the reason we don't have more demand for software is just it's scarcity and it's too expensive too expensive yeah so if the barrier comes down then actually you have the jevans paradox which is like you know you actually the demand for software actually goes up it's cheaper and there's more more powerful yeah the the classical example of this always is the ATMs and the bank tellers because there was a lot of like fear that um ATMs and computers basically would displace tellers but what happened is they made like the cost of operation of uh of a bank branch much cheaper as there were more bank branches so there were more tellers is like the canonical example people's site uh but basically it's just jevans paradox like something becomes cheaper so there's a lot of unlocked demand for it so I do think that that's probably I do have like cautiously optimistic view of this in software engineering where I do it does seem to me like the demand for software will be extremely large um and it's just become a lot cheaper and um so I do think that for quite some time it's very hard to forecast but it does seem to me like right now at least locally there's gonna be more demand for software um because software is amazing it's like you know digital information processing you're not forced to use like arbitrary tools that were given to you there are imperfections various ways you're not forced to subscribe to what exists uh code is now ephemeral and it can change and it can be modified um and so I think there's gonna be a lot of activity in the digital space to like rewire everything in a certain sense and I think it's gonna create a lot of demand for for this kind of stuff I think long-term uh yeah obviously even with other research like openly iris or you know uh ontropic or these other labs like they're employing what like a thousand something researchers right these researchers are basically like glorified auto like you know they're like automating themselves away like actively and this is like the thing they're all trying to do yeah I think like I went around um some of those researchers also feel the psychosis right because they can it's working yeah right and so they're like oh it's over for me too I just spend a bunch of time going around opening eye and I was like you guys realize if you're successful like we're a lot of job like like we're just building automation for Sam or something like that like I or the board I'm not sure but like uh they're just building this automation for yeah the board or the CEO or something like that and we're all out of our job and maybe contributing on the sides and so yeah it's kind of like uh nerving from that perspective is it okay if I ask you Nums question you know you could be doing that right auto researching with a lot of compute scale and a bunch of colleagues at one of the frontier labs like why not well I was there for a while right like and I did reenter so to some extent I agree and I think that there are many ways to slice this question that's a very loaded question all of it um I will say that I feel very good about like what people can contribute and their impact uh outside of the frontier labs obviously not in the industry but also in like more like ecosystem level roles um so your role for example is more like ecosystem level my role currently is also kind of more an ecosystem level and I feel very good about like impact that people can have in those kinds of uh roles I think conversely there's there are definite problems in my mind for um for basically aligning yourself way too much with the frontier labs too so fundamentally I mean you're you have a huge amount of financial incentive to uh with these frontier labs and by your own admission the uh the AIs are going to like really change humanity and society in very dramatic ways and here you are basically like building the technology and benefiting from like it and being like very allied to it through financial means like this was a conundrum that was in um at the heart of you know uh how opening I was starting in the beginning like this was the conundrum that we were trying to solve um and so you know that so it's kind of um it's still not resolved yeah the conundrum is still not like fully resolved so that's number one you you're not a completely free agent and you can't actually like be part of that conversation in a fully autonomous um freeway like if you're inside one of the frontier labs like there's some things that you can't say uh and conversely there are some things that the organization wants you to say and you know they're not gonna twist your arm but you feel the pressure of like what you should be saying you know right because like obviously otherwise it's like really awkward conversations restrained side eyes like what are you doing you know like so you can't like really be an independent agent and I I feel like a bit more a lot they're like aligned with humanity in circumstances outside of the frontier lab because uh I don't I'm not subject to those pressures almost right and I can't say whatever I want or yeah I would say in the frontier labs like um you can have like uh impact there of course as well so uh but there's many researchers and maybe you're one of them maybe your ideas are really good etc and maybe there's a lot of decision making to to do and you want to be in a position where you are in the room with those conversations when they come up I do think that currently the stakes are like overall fairly low and so everything is kind of like nice but ultimately in the end of the day like when the stakes are really high etc if you're an employee and an organization I don't actually know how much sway you're going to have on your organization what's going to do like fundamentally at the end of the day um uh it's uh you're not like really in charge you're like you're in the room and you're contributing ideas but you're not really in charge of that entity that you're you're a part of so those are like some sources of misalignment I think to some extent I will say that like in one way I do agree a lot with that sentiment that um I do feel like and if uh like the labs for better or worse they're opaque and a lot of work is there and they're kind of like at the edge of capability what's possible and they're working on what's coming down the line and I think if you're outside of the frontier lab uh your your judgment fundamentally will start to drift because you're not part of the you know what's coming down the line right and so I feel like my judgment will inevitably start to drift as well and uh I won't actually have an understanding of how these systems actually work under the hood that's no peak system uh I won't have a good understanding of how it's going to develop and etc and so I do think that in that sense I agree and something I'm nervous about I think it's worth basically based uh being in touch with what's actually happening and actually being in a frontier lab and if if some of the frontier labs would have me come for you know some amount of time and do really good work for them and then maybe coming out looking for a job this is very exciting then I think that's maybe a good setup because I kind of feel like it kind of um you know um maybe that's like one way uh to to actually be connected to what's actually happening but also not feel like you're necessarily fully controlled by yeah by those entities so I think uh honestly in my mind like uh no one can probably get do extremely good work at uh at O.A.I but also I think his most um impactful work could very well be outside of open AI. No that's a call to be an independent researcher. Yeah there's many things to do on the outside and it's uh it's uh and I think ultimately I think the ideal solution maybe is like yeah going back and forth uh or um yeah and I think fundamentally you can have really amazing impact in both places so very complicated I don't know like it's a very loaded question a little bit but I mean I joined the frontier lab and I'm outside and then maybe in the future I'll want to join again and I think um uh that's kind of like how I look at it. One question related to what visibility to does the world or the AI ecosystem have into uh the frontier is like how how close open source is to the frontier um and how sustainable that is I I think yeah I think it's quite surprising the entire sequence of events actually from like having a handful of Chinese models and global models and I think people can continue releasing here in the near term that are closer than much of the industry anticipated from a capability perspective. Yeah um I don't know if you're surprised by that be a long-term contributor to open source like what's your prediction here? Yes so roughly speaking basically the um yeah the closed models are head but like people are monitoring the number of months that sort of like open source models are behind um and start with there's nothing and then it went to 18 months yeah they've been in convergence right so there maybe they're behind by like what is the latest maybe like eight months eight months kind of thing right now? Yeah I'm a huge fan of open source obviously so for example in operating systems you have like closed like you know windows and macOS these are large software projects kind of like what LMS are going to become and there's Linux but Linux is very easy like actually Linux is extremely successful project it runs on the vast majority of computers like last time I checked was it like 60 percent or something like run Linux um and that's because there isn't need an industry to have a common open platform that everyone feels sort of safe using I would say like the industry has always felt a demand for that kind of a project to exist and I think the same is true now and that's why business is actually what there's demand for this kind of a um I think to exist the big difference is that everything is capital uh there's a lot it's very expensive yeah that goes into this um so I think that's where things like fall apart a little bit make it a bit harder to to compete in this room so I do think that the current models are very good the other thing that I think is like really interesting is that for the vast majority of like consumer use cases and things like that even like turn open source models are actually quite good I would say and I think like if you go forward like more uh more years it does seem to mean like a huge amount of like simple use cases are going to be well covered and actually even run locally um but there's going to be always like some demand for like frontier intelligence and that that can actually be extremely large piece of the pie but it could be that the frontier the need for frontier intelligence is going to be like you know Nobel Prize kind of work or like let's move Linux from C to rust is going to be like bigger projects you know like scoped in that kind of a way and there's going to be maybe more um and maybe that's where a lot of the frontier closed intelligences are going to be interacting with and open source kind of like going to eat through a lot of the more basic use cases or something like that you know at some point what is frontier today is going to be you know probably later this year what's frontier today in terms of what I'm using right now from the closed labs might be open source and that's going to be doing a lot of work so I kind of expect that this dynamic will actually basically continue like we'll have frontier labs that have closed AIs that are kind of like these oracles and they will have open source kind of like behind the summer months and I kind of expect that to to continue and I actually think that's like a pretty pretty good setup overall um because I'm a little bit hesitant of having um I don't actually think it's like structurally I think there's some systemic risk attached to just having intelligence that are closed and that's like that's it and I think that that's a you know centralization has a very poor track I occurred in my view uh in in the past and has um I mean like in political or economic systems in general yes exactly I think there's like a lot of like an Eastern European yeah a lot of it's pretty bad person and so I want there to be a thing that is maybe not at the edge of capability because it's new and unexplored etc but I want there to be a thing that's behind and that uh it's kind of like a common working space for intelligences that the entire industry is access to yeah that seems to me like a pretty decent power balance for the industry yeah I I also think there's just like there are many problems to solve right like if you keep advancing intelligence from the frontier we can do new things and there are a lot of like very big problems for humanity right yeah and so like it seems that that will continue to be a very expensive game and so I want to like root for labs that are doing that because our problems we cannot solve without continuing to advance the models in a very expensive way yeah and yet as you point out like if what we have today as frontier is open that's a lot of capability yeah right and so I think you know the power of that or the democratization of that seems like yeah very useful and also healthy yeah I think basically by accident we're actually like in the okay spot yeah yeah by accident we are it happened to be in a good spot in a certain sense um well and and to some degree the the longer this endures like this dynamic um the the healthier of a spot like the ecosystem might be in yeah yeah right because you have more and more area under the curve and I will say that even on the close side I almost feel like it's been like even further centralizing recently because I think a lot of the front runners are like not necessarily like the top tier and so yeah like in that sense I think it's um it's not the super ideal I would laugh there to be more more frontier last because yeah I'm like by default very suspicious of like um I want there to be more people in the room I want I think like in machine learning ensembles always are performing an individual model and so I want there to be ensembles of people thinking about all the hardest problems and I want there to be ensembles of people in the room when they um to be all well informed and to make all those decisions you know so uh I don't want it to be like a closed doors with two people or three people I feel like that's like not a good not a good feature I almost wish like there were more labs is locked through short and I'll I do think that all the sources has a has a place to play I hope it sticks around and I basically I it's currently slightly behind and it's actually kind of like a good thing okay you worked on the precursor to generalized robotics that taught me um in cars right uh a a lot has happened in the last couple months with robotics companies as well like acceleration of really impressive generalization of environment of tasks like increasing long horizon tasks lots of money going into the space like is it going to happen has anything in your you changed recently so like my view is kind of informed by what I saw in self-driving and I do feel like self-driving is the first robotics application so probably what I saw is at the time like 10 years ago there were and a large number of startups and I kind of feel like um like most of them basically like didn't long-term make it um and what I saw is that like a lot of capital expenditure have to go in and a lot of time and so um I think it's like I think for robotics because it's so difficult and so messy and requires a huge amount of capital investment and a lot of like conviction um just it's like a big problem and I think items are really hard so I kind of feel like they will lag be it will lag behind what's going to happen in digital space and in digital space there's going to be a huge amount of unhobbling uh basically like things that weren't super efficient becoming a lot more efficient by like a factor of a hundred because bits are so much easier and so I think currently in terms of what's going to change and like where the activity is I kind of feel like digital space is going to like change a huge amount and then the physical space will lag behind and when I find very interesting is like this interface in between them as well because I think in this like if we do have more agents acting on behalf of humans and more agents kind of like talking to each other and and doing tasks and participating in the kind of economy of agents etc um you're going to run out of things that you're going to do purely in a digital space at some point you have to go to the universe and you have to ask it questions um you have to run an experiment and see what the universe tells you to get back to learn something and so we currently have a huge amount of like digital work uh because there's an overhang in how much we collectively thought about what already is digital so we just didn't have enough thinking cycles among the humans to think about all the information there's already digital and already uploaded um and so we're going to start running out of stuff that is actually like um already uploaded uh so you're going to at some point read all the papers and process them and have some ideas about what to try but um yeah we're just kind of uh I don't actually know how much you can like get intelligence that's like fully closed off and with just information that's available to it you know and so I think what's what's going to happen is first there's going to be huge amount of unhobbling and I think there's huge amount of work there then actually it's going to move to like the interfaces between physical and digital so and that's like sensors of like seeing the world and actuators of like doing something to the world so I think a lot of interesting companies will actually come from that interface of like can we feed the super intelligence in a certain sense uh data and can we actually like take data out and manipulate the physical world um per its bidding if you want to like interpret Morpheus the whole thing right and then the the physical world actually I almost feel like the the total addressable market etc in terms of like the amount of work and so on is is massive possibly even much larger maybe what can happen in digital space so I actually think it's like a much bigger opportunity as well but um I do feel like it's huge amount of work and in my in my mind the atoms are just like a a million times harder so um so it will lag behind but it's also I think a little bit of bigger market so it's kind of like uh yeah I think the opportunity is kind of like follow that kind of trajectory so right now this digital is like my main interest then interfaces would be like after that and then maybe like some of the physical things um like their time will come and they'll be huge when they become well it's it's an interesting framework for it too because uh certain things not the things I'm working on right now but certain things are much easier even in the world of atoms right like if you just think about like read and write to the physical world like read like sensors cameras but like there's a lot of existing hardware and you can imagine like enriching agent capabilities or capturing a lot of new data if you just clever about it and like you don't necessarily have to invest a lot to like get something valuable yeah yeah so like examples of this that I saw for example are you know uh a friend of mine William is run uh is a sea of periodic uh I visited them last week yeah so it's just on top mind like they're trying to do auto research for material size um and so in that case it's like the sensors to the intelligence are actually like pretty expensive lab equipment and the same mystery and biology I think a lot of people are very interested in engineering biology and you know the sensors will be more than just like video cameras if that makes sense and then the other thing I was I saw for example as companies that are trying to have um like you basically paid people for training data yeah yeah programmatically yeah to feed uh to feed the board uh um and so like these are all examples of like sensors in a certain sense so they take many diverse shapes and forms of that makes sense okay yeah so I'm looking forward to the point where I can ask for a task in the physical world and I can put a price on it and just tell the agent like you know you figure out how to do it yeah go get the data I'm actually kind of surprised we don't have enough like information markets like if for example if pulling market or other betting markets or even stocks etc if they have so much autonomous activity and rising amount of activity like um why should like for example if Iran was just happening now like how come there isn't a process where like taking a photo or a video from somewhere in Tehran should cost like 10 bucks like someone should be able to pay for that you know like and that's an example of like feeding the intelligence there's not gonna be a human looking at it's gonna be like agents who are trying to guess the betting games and stock markets and so on so I kind of feel like the agent to go up is still like fairly new that there's no like mechanisms for this but this is an example of what I think might happen there's a good book that maybe is inspiring called demon yeah potentially read it in demon the intelligence um ends up like puppeteering almost a little bit like humanity in certain sense you know and so humans are kind of like it's actuators a human is also like it's sensors um and so I think like collectively like society will kind of like reshape in a certain way in uh to to serve that kind of uh that will kind of like end up happening collectively across the industry where yeah there's just a lot more automation and has certain needs and kind of humans will be serving those needs of that of that machine often necessarily like to each other but we were um on this very specific point of uh like missing pieces of training data we needed on we needed something like auto research right we need the training cycle or the sft piece to be far more mechanized for good in order to make the collection like to in order to take the human out of the loop to ask for a task that it's just like improve my model quality with new data right uh yes does that make sense to you like we um if you can't have the model do the training runs by itself then your ability to do this is a like closed loop task yes with uh by pricing data yeah yeah is um more challenged yes yes 100% yeah but no no the things for LLM training it actually is like very easily it like really fits the paradigm um so you'd actually yeah clean metric yeah like LLM training actually fits the paradigm really well really easily like all the optimization of all the code and so it runs faster and then you also have like metrics that you can optimize against i do think that if you have an autonomous loop over those metrics there's gonna be a lot of like good harding going on where the system will like over fit to those metrics and so um but then you can use the system to devise more metrics and you just have a really good coverage so it's kind of hard to tell but um in a certain sense it's like a pretty pretty good fit i want to talk about a little uh tiny side project you have before we end um tell me about the micro gpt r oh yeah okay so micro gpt so i have this like running obsession of like maybe a decade or two of just like simplifying and boiling down the uh basically LLM's uh to like their bare essence and i've had a number of projects along these lines so like nano gpt and um make more and micro gpt micro grad etc so i feel like micro gpt is now the state of the art of me trying to like just boil it down to just the essence because the thing is like training neural nets and LLM specifically um it's a huge amount of code but all of that code is actually complexity from efficiency just because you need it to go fast if you don't need it to go fast and just care about the algorithm then that algorithm actually is the 200 lines of python very simple to read and this includes comments and everything um because you just have like uh your data set which is a text um and you need your neural network architecture which is like 50 lines you need to do your forward pass and then you have to do your backward pass to calculate the gradients and so an all our grad engine uh to calculate the gradients like 100 lines and then you need an optimizer and atom for example uh which is a very state of the our optimizer is like again 10 lines really and so putting everything together in the training loop is like yeah 200 lines and it wasn't interesting to me like normally before like maybe a year ago or more if i had come up with micro gpt i would be tempted to basically explain to people like i have a video like stepping through it or something like that uh and actually try to make that video a little bit and i try to make like a little guide to it and so i kind of realized that this is it's not really it's not really adding too much because people because it's already so simple that is 200 lines that anyone could ask their agent to explain it in various ways and agents like i'm not explaining to people anymore i'm explaining it to agents if you can explain it to agents then agents can be the router and they can actually target it to the human in their language uh with infinite uh you know uh patience and uh just at their capability and so on. Right if i don't understand um this particular function i can ask the agent to explain it to me like three different ways yeah and i'm not gonna get that from you exactly yeah and so i kind of feel like you know what is education like it used to be guys it used to be lectures it used to be this thing but i feel like now more i'm explaining things to agents and maybe i'm coming up with skills where like um uh so basically skill is just a way to instruct the agent how to teach the thing so maybe i could have a skill for micro gpt of the progression i imagined the agent should take you through if you're interested in understanding the code base and it's just like hints to the model to like oh first start off with this and then with that and so i could just script the curriculum a little bit as a skill so um so i i don't feel like um yeah i feel like there's gonna be less of like explaining things directly to people and it's gonna be more of just like does the agent get it and the agent gets it they'll do the explanation and we're not fully there yet because they i still can i still think i can probably explain things a little bit better than the agents but i still feel like the models are improving so rapidly that um i feel like it's a losing battle to some to some extent um and so i think uh education is going to be kind of like reshuffled by this uh quite substantially uh where it's the end of like teaching each other things almost a little bit like if i have a um library for example of code or something like that it used to be that you have documentation for other people who are in a user library but like you shouldn't do that anymore like you should have instead of HTML documents for humans you have markdown documents for agents because if agents get it then they can just explain all the different parts of it so it's this redirection through agents you know um and that's like so i think we're gonna see a lot more of that uh playing out we'll see if the great teachers know like to develop intuition for how to explain things to agents certainly ultimately so for example microgbt like i asked i tried to get an agent to write microgbt so i told it like try to bow down to the simplest things like try to bow down um you know that we're showing to the simplest thing and can't do it like microgbt is like my is it's like my end of my obsession it's the two hundred lies i thought about this for a long time i don't just about this for a long time this is this is the solution trust me it can't get simpler and this is this is my value add everything else like agent gets it it just can't come up with it but it totally gets it and understands why it's done in certain way etc so like my contribution is kind of like these few bits but everything else in terms of like the education that goes on after that is like not my domain anymore so maybe yeah it's like education kind of changes in those ways where you kind of have to infuse the few bits that you feel strongly about the curriculum or the best the better way of explaining it or something like that the things that agents can't do is your job now the things that agents can do they can probably do better than you or like very soon and so you should um be strategic about what you're actually spending time on well we appreciate the few bits thank you okay finest on twitter at no priors pod subscribe to our youtube channel if you want to see our faces follow the show on apple podcasts spotify or wherever you listen that way you get a new episode every week and sign up for emails or find transcripts for every episode at no-priors.com


---


