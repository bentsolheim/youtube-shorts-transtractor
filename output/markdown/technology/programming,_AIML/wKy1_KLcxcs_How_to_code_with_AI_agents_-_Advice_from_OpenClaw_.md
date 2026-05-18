---
title: "How to code with AI agents - Advice from OpenClaw creator | Peter Steinberger and Lex Fridman"
channel: "Lex Clips"
video_id: "wKy1_KLcxcs"
url: "https://www.youtube.com/watch?v=wKy1_KLcxcs"
duration: "31:14"
published: "2026-02-12"
liked_at: "2026-02-16"
category: "technology"
subcategory: "programming, AI/ML"
tags: ["AI programming", "agentic engineering", "software development workflows", "AI-human collaboration", "Codex", "Claude", "OpenClaw", "Anthropic", "LLMs", "prompt engineering"]
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-02-20T13:34:14"
---

# How to code with AI agents - Advice from OpenClaw creator | Peter Steinberger and Lex Fridman

**Channel**: Lex Clips
**Duration**: 31:14
**Published**: 2026-02-12

[Watch on YouTube](https://www.youtube.com/watch?v=wKy1_KLcxcs)


## Summary

The video discusses the creator's experience with using AI agents like Codex and Claude to aid in software development, including tips on prompting, empathizing with the agent's perspective, and infusing the process with creativity and personality.


## Key Takeaways


- Approaching AI agents like a collaborative conversation rather than just issuing commands is key to getting the most out of them

- Empathizing with the agent's limited context and guiding it to the relevant parts of the codebase is important

- Infusing the development process with personality, creativity, and a human touch is crucial even as the agent takes on more autonomy




## Topics


- Using AI agents in software development workflows

- Prompting strategies and empathizing with agent limitations

- Balancing human and agent contributions in the development process




## Tags


`AI programming` 

`agentic engineering` 

`software development workflows` 

`AI-human collaboration` 

`Codex` 

`Claude` 

`OpenClaw` 

`Anthropic` 

`LLMs` 

`prompt engineering`




## Transcripts



### Elevenlabs Api


*Speakers detected: 3*




**Speaker 0** (3.1s): You've   been,   uh,   documenting   the   evolution   of   your,   uh,   dev   workflow   over   the   past   few   months.   There's   a   really   good   blog   post   on   August   25th   and   October   14th,   and   the   recent   one   December   28th.   I   recommend   everybody   go   read   them.   They   have   a   lot   of   different   information   in   them,   but   sprinkled   throughout   is   the   evolution   of   your   dev   workflow,   so   I   was   wondering   if   you   could   speak   to   that.


**Speaker 1** (26.0s): I   started...   My,   my   first   touch   point   was   cloud   code,   like,   in   April.   It   was   not   great,   but   it   was   good.   And   this   whole   paradigm   shift,   that   suddenly   you   work   in   a   terminal,   it   was   very   refreshing   and   different.   Um,   but   I   still   needed   the   IDE   quite   a   bit,   because,   you   know,   it   was   just   not   good   enough.   And   then   I   experimented   a   lot   with   cursor.   Um,   that   was   good.   I   didn't   really   like   the   fact   that   it   was   so   hard   to   have   multiple   versions   of   it,   so   eventually   I,   I,   I   w-   went   back   to   cloud   code   as   my,   my   main   driver,   and   that   got   better.   And   yeah,   at   some   point   I   had,   like,   hmm,   seven   subscriptions.


**Speaker 0** (77.3s): (laughs)


**Speaker 1** (77.4s): (laughs)   Like,   was   burning   through   one   per   day   because   I   was...   I   got...   I   was   really   comfortable   at   running   multiple   windows   side-by-side.


**Speaker 0** (88.9s): All   CLI,   all   terminal.   So,   like,   what...   How   much   were   you   using   IDE   at   this   point?


**Speaker 1** (95.3s): Um,   very,   very   rarely.   Mostly   a   diff   viewer   to   actually...   Like,   I   got   more   and   more   comfortable   that   I   don't   have   to   read   all   the   code.   I   know   I   have   one   blog   post   where   I   say,   "I   don't   read   the   code,"   but   if   you   read   it   more   closely,   I   mean,   I   don't   read   the   boring   parts   of   code.   Because   if   you,   if   you   look   at   it,   most   software   is   really   l-   just   like,   data   comes   in,   it's   moved   from   one   shape   to   another   shape.   Maybe   you   store   it   in   a   database.   Maybe   I   get   it   out   again,   I'll   show   it   to   the   user.   The   browser   does   some   processing   or   native   app.   Some   data   goes   in,   goes   up   again,   it   does   the   same   dance   in   reverse.   We're   just,   we're   just   shifting   data   from   one   form   to   another,   and   that's   not   very   exciting.   Or   the   whole,   "How   is   my   button   aligned   in   Tailwind?"   I   don't   need   to   read   that   code.   Other   parts   that...   maybe   something   that   touches   the   database,   um,   yeah,   I   have   to   do,   I   have   to   r-   read   and   review   that   code   (laughs) .


**Speaker 0** (160.3s): Can   you   actually...   There's...   In,   uh,   one   of   your   blog   posts,   uh,   the   Just   Talk   To   It,   The   No-BS   Way   Of   Agentic   Engineering,   you   have   this   graphic,   the   curve   of   agentic   programming.   On   the   X-axis   is   time   and   the   Y-axis   is   complexity.   Uh,   there's   the   Please   Fix   This,   where   you   prompt   a   short   prompt   on   the   left,   and   in   the   middle   there's   super   complicated   eight   agents,   complex   orchestration   with,   uh,   multi   checkouts,   chaining   agents   together,   custom   submission   workflows,   library   of   18   different   slash   commands,   large   full   stack   features.   You're   super   organized,   you're   a   super   complicated,   sophisticated   software   engineer,   you   got   everything   organized,   and   then   the   elite   level   is,   uh,   over   time   you   arrive   at   the   zen   place   of,   once   again,   short   prompts.   "Hey,   look   at   these   files   and   then   do   these   changes."


**Speaker 1** (214.1s): I   actually   call   it   the   agentic   trap.   You...   I   saw   this   in   a,   in   a...   A   lot   of   people   that   have   their   first   touch   point,   and   maybe   start   vibe   coding.   I   actually   think   vibe   coding   is   a   slur.


**Speaker 0** (229.7s): You   prefer   agentic   engineering?


**Speaker 1** (231.5s): Yeah.   I   almost   tell   people   I,   I   do   agentic   engineering,   and   then   maybe   after   3:00   AM   I   switch   to   vibe   coding,   and   then   I   have   regrets   on   the   next   day   (laughs) .


**Speaker 0** (239.2s): Yeah.   Well,   walk   of   shame.


**Speaker 1** (242.4s): Uh,   you   just   have   to   clean   up   and,   like,   fix   your   sh-   shit.


**Speaker 0** (245.7s): We've   all   been   there.


**Speaker 1** (246.9s): So,   people   start   trying   out   those   tools,   the   builder   type   get   really   excited   and   then   you,   you   have   to   play   with   it,   right?   It's   the   same   way   as   you   have   to   play   with   a   guitar   before   you   can   make   good   music.   It's,   it's   not,   oh,   I,   I   touch   it   once   and   it   just   flows   off.   It,   it's   a,   it's   a,   a   skill   that   you   have   to   learn,   like   any   other   skill.   And   I   see   a   lot   of   people   that   are   not   as   posi-...   They   don't   have   such   a   positive   mindset   towards   the   tech.   They   try   it   once.   It's   like,   "You   sit   me   on   a   piano,   I   played   once   and   it   doesn't   sound   good,"   and   I   say,   "The   piano's   shit."   That's,   that's   sometimes   the   impression   I   get,   because   it   does   not...   It   needs   a   different   level   of   thinking.   You   have   to...   learn   the   language   of   the   agent   a   little   bit,   understand   where   they're   good   and   where   they   need   help.   You   have   to   almost   consider,   consider   how   Codex   or   Claude   sees   your   code   base.   Like,   they   start   a   new   session   and   they   know   nothing   about   your   product-   project,   and   your   project   might   have   hundred   thousand   of   lines   of   code.   So,   you   got   to   help   those   agents   a   little   bit   and   keep   in   mind   the   limitations,   that   context   size   is   an   issue,   to,   like,   guide   them   a   little   bit   as   to   where   they   should   look.


**Speaker 2** (332.1s): (laughs)


**Speaker 1** (333.4s): And   that   often   does   not   require   a   whole   lot   of   work,   but   it's   helpful   to   think   a   little   bit   about   their   perspective.


**Speaker 2** (343.1s): Mm-hmm.


**Speaker 1** (343.5s): As,   as   weird   as   it   sounds.   It's...   I   mean,   it's   not,   it's   not   alive   or   anything,   right?   But,   but   they   always   start   fresh.   Y-   I   have,   I   have   the,   the   system   understanding,   so   with   a   few   pointers   I   can   immediately   say,   "Hey,   you   want   to,   like,   make   a   change   there?   You   need   to   consider   this,   this   and   this."   And   then   they   will   find   and   look   at   it,   and   then   they'll...   Their   view   of   the   project   is   always...   it's   not   never   full,   because   the   full   thing   does   not   fit   in-...   so   you,   you   have   to   guide   them   a   little   bit   where   to   look   and   also   how   you   should   approach   the   problem.   There's,   like,   little   things   that   sometimes   help,   like   take   your   time.   That   sounds   stupid,   but...   And   in   5.3-


**Speaker 0** (384.4s): Codex   5.3.


**Speaker 1** (385.3s): ...   that   was   partially   addressed.   But   those...   Also,   Opus   sometimes.   They   are   trained,   um,   with   being   aware   of   the   context   window,   and   the   closer   it   gets,   the   more   they   freak   out.


**Speaker 0** (400.7s): (laughs)


**Speaker 1** (400.8s): Literally,   like   some-   sometimes   you   see   the,   the   real   raw   thinking   stream.   What   you   see,   for   example,   in   Codex,   is   post-processed.


**Speaker 0** (408.1s): Mm-hmm.


**Speaker 1** (408.9s): Sometimes   the   actual   raw   thinking   stream   leaks   in,   and   it   sounds   something   like   from   the   Borg,   like,   "Run   to   shell,   must   comply,   but   time."


**Speaker 0** (418.5s): (laughs)


**Speaker 1** (420.5s): And   then   they,   they,   they're   like...   Like,   that   comes   up   a   lot,   especially...   So,   so-


**Speaker 0** (424.5s): Yeah.


**Speaker 1** (425.5s): And   that's,   that's   a   non-obvious   thing   that   you   just   would   never   think   of   unless   you   actually   just   spend   time   working   with   those   things   and   getting   a   feeling   what   works,   what   doesn't   work.   You   know,   like   just,   just   as   I   write   code   and   I   get   into   the   flow,   and   when   my   architectures   are   right,   I   feel   friction.   Well,   I   get   the   same   if   I   prompt   and   something   takes   too   long.   Maybe,   okay,   where's   the   mistake?   Did   I,   do   I   have   a   mistake   in   my   thinking?   Is   there,   like,   a   misunderstanding   in   the   architecture?   Like,   if,   if   something   takes   longer   than   it   should,   I,   I...   You   can   just   always,   like,   stop   and   like   just   press   escape.   Where,   where   are   the   problems?


**Speaker 0** (468.6s): Maybe   you   did   not   sufficiently   empathize   with   the   perspective   of   the   agent   in   that   c-   in   that   sense.   You   didn't   provide   enough   information   and   because   of   that,   it's   thinking   way   too   long.


**Speaker 1** (477.3s): Yeah,   it   just   tries   to   force   a   feature   in   that   your   current   architecture   makes   really   hard.   Um,   like,   you   need   to   approach   this   more   like   a   conversation.   For   example,   when   I...   My   favorite   thing,   when   I   review   a   pull   request,   and   we're   getting   a   lot   of   pull   requests.   I   first   just   review   this   PR.   It   got   me   the   review.   My   first   question   is,   "Do   you   understand   the   intent   of   the   PR?   I   don't   even   care   about   the   implementation."   I   w-   like,   in   almost   all   PRs   up,   person   has   a   problem,   person   tries   to   solve   the   problem,   person   sends   PR.   I   mean,   there's,   like,   cleanup   stuff   and   other   stuff,   but   like   99%   is   like   this   way,   right?   They   either   want   to   fix   a,   fix   a   bug,   add   a   feature.   Usually   one   of   those   two.   And   then   Codex   will   be   like,   "Yeah,   it's   quite   clear   person   tried   this   and   this."   Is   this   the   most   optimal   way   to   do   it?   No.   In   most   cases,   it's,   it's   like   a,   "Not   really.   Da-da-da-da-da-da-dum."   And   I'm...   And,   and   then   I   start   like,   "Okay,   what   would   be   a   better   way?   Have   you,   have   you   looked   into   this   part,   this   part,   this   part?"   And   then   most   likely   Codex   didn't   yet,   because   his,   his   context   size   is   empty,   right?   So   you   point   them   into   parts   where   you   have   the   system   understanding   that   it   didn't   see   yet.   And   it's   like,   "Oh,   yeah,   like   we   should,   we   also   need   to   consider   this   and   this."   And   then,   like,   we   have   a   discussion   of,   "How   would   the   optimal   way   to,   to   solve   this   look   like?"   And   then   you   can   still   go   further   and   say,   "Could   we,   could   we   make   that   even   better   if   we   did   a   larger   refactor?"   "Yeah,   yeah,   we   could   totally   do   this   and   this   and,   or   this   and   this."   And   then   I   consider,   "Okay,   is   this   worth   the   refactor   or   should   we,   like,   keep   that   for   later?"   Many   times   I   just   do   the   refactor   because   refactors   are   cheap   now.   Even   though   you   might   break   some   other   PRs,   nothing   really   matters   anymore.   Codex,   like   those   modern   agents,   will   just   figure   things   out.   It   might   just   take   a   minute   longer.   But   you   have   to   approach   it   like   a   discussion   with   a,   a   very   capable   engineer   who's...   Generally   makes   good,   comes   up   with   good   solutions,   some-   sometimes   needs   a   little   help.


**Speaker 0** (608.6s): But   also   don't   force   your   worldview   too   hard   on   it.   Let   the   agent   do   the   thing   that   it's   good   at   doing   based   on   what   it   was   trained   on.


**Speaker 1** (619.0s): Yeah.


**Speaker 0** (619.2s): Don't,   like,   force   your   worldview   because   it   might,   it   might   have   a   better   idea   because   it   just   knows   a   better   idea   better,   because   it   was   trained   on   that   more.


**Speaker 1** (628.2s): That's   multiple   levels,   actually.   I   think   partially   why   I   find   it   quite   easy   to   work   with   agents   is   because   I   led   engineering   teams   before,   you   know?   I   had   a   large   company   before.   And   eventually   you   have   to   understand   and   accept   and   realize   that   your   employees   will   not   write   the   code   the   same   way   you   do.   Maybe   it's   also   not   as   good   as   you   would   do,   but   it   will   push   the   project   forward.   And   if   I   breathe   down   everyone's   neck,   they're   just   gonna   hate   me-


**Speaker 0** (654.3s): Yeah.


**Speaker 1** (654.3s): ...   and   we're   gonna   move   very   slow.


**Speaker 0** (655.7s): Yeah.


**Speaker 1** (656.2s): So,   so   some   level   of   acceptance   that,   "Yes,   maybe   the   code   will   not   be   as   perfect.   Yes,   I   would   have   done   it   differently.   But   also,   yes,   this   is   a   ca-,   this   is   a   working   solution,   and   in   the   future,   if   it   actually   turns   out   to   be   too   slow   or   problematic,   we   can   always   redo   it.   We   can   always-


**Speaker 0** (673.1s): Mm-hmm.


**Speaker 1** (673.1s): ...   spend   more   time   on   it."   A   lot   of   the   people   who   struggle   are   those   who,   they   try   to   push   their   way   onto   heart.


**Speaker 0** (681.7s): Mm-hmm.


**Speaker 1** (682.9s): Like   we   are   in   a   stage   where   I'm   not   building   the   code   base   to   be   perfect   for   me,   but   I   wanna   build   a   code   base   that   is   very   easy   for   an   agent   to   navigate.


**Speaker 0** (696.4s): Mm-hmm.


**Speaker 1** (697.3s): Like,   don't   fight   the   name   they   pick,   because   it's   most   likely,   like,   in   the   weights,   the   name   that's   most   obvious.   Next   time   they   do   a   search,   they'll   look   for   that   name.   If   I   decide,   "Oh,   no,   I   don't   like   the   name,"   I'll   just   make   it   harder   for   them.   So   that   requires,   I   think,   a   shift   in,   in   thinking,   uh,   and,   and   in   how   do   I   design   a,   a   project   so   agents   can   do   their   best   work.


**Speaker 0** (723.6s): That   requires   letting   go   a   little   bit,   just   like   leading   a   team   of   engineers.


**Speaker 1** (727.7s): Yeah.


**Speaker 0** (728.0s): Because   it,   it   might   come   up   with   a   name   that's,   in   your   view,   terrible,   but...   It's   kind   of   a   simple   symbolic-...   step   of   letting   go.


**Speaker 1** (738.3s): Very   much   so.


**Speaker 0** (739.3s): There's   a   lot   of   letting   go   that   you   do   in   your   whole   process.   So   for   example,   I   read   that   you   never   revert,   always   commit   to   main.   There's   a   few   things   here.   (laughs)   You   don't   refer   to   past   sessions,   so   there's   a   kind   of   YOLO   component   because   reverting   means...   Instead   of   reverting,   if   a   problem   comes   up,   you   just   ask   the   agent   to   fix   it.


**Speaker 1** (765.7s): I   read   a   bunch   of   people   in   their   work   flows   like,   "Oh,   yeah,   the   prompt   has   to   be   perfect   and   if   I   make   a   mistake,   then   I   roll   back   and   redo   it   all."   In   my   experience,   that's   not   really   necessary.   If   I   roll   back   everything,   it   would   just   take   longer   or   if   I   see   that   something's   not   good,   well,   we   just   move   forward   and   then   I   commit   when,   when,   when   I   like,   I   like   the   outcome.   I   even   switched   to   local   CI,   like   DHH   inspired,   where   I   don't   care   so   much   more   about   the   CI   on   GitHub.   We   still   have   it,   it's   still,   it   still   has   a   place,   but   I   just   run   tests   locally   and   if   they   work   locally,   I   push   to   main.   Um,   a   lot   of   the   traditional   ways   how   to   approach   projects,   I,   I   wanted   to   give   it   a   different   spin   on   this   project.   You   know,   there's   no,   there's   no   develop   branch.   Main   should   always   be   shippable.   Yes,   we   have...   When   I   do   releases,   I,   I   run   tests   and   sometimes   I,   I   basically   don't   commit   any   other   things,   so,   so   we   can,   we   can   stabilize,   um,   releases.   But   the   goal   is   that   main   is   always   shippable   and   moving   fast.


**Speaker 0** (847.5s): So   by   way   of   advice,   would   you   say   that   your   prompts   should   be   short?


**Speaker 1** (852.1s): I   used   to   write   really   long   prompts.   And   by   writing,   I   mean,   I   don't   write,   I,   I,   I   talk.   You   know,   these,   these   hands   are,   like,   too,   too   precious   for   writing   now.   I   just,   I   just   use   bespoke   prompts   to   build   my   software.   (laughs)


**Speaker 0** (865.7s): So   you,   for   real,   with   all   those   terminals   are   using   voice?


**Speaker 1** (869.5s): Yeah.   I   used   to   do   it   very   extensively   to   the   point   where   there   was   a   period   where   I   lost   my   voice.   (laughs)


**Speaker 0** (877.7s): You're   using   voice   and   you're   switching   using   a   keyboard   between   the   different   terminals,   but   then   you're   using   voice   for   the   actual   input.


**Speaker 1** (884.0s): Well,   I   mean,   if   I   do   terminal   commands   like   s-   switching   folders   or   random   stuff,   of   course   I   type.   It's   faster,   right?   But   if   I,   uh,   talk   to   the   agent   in,   in   most   ways,   I   just   actually   have   a   conversation,   and   you   just   press   the,   the   walkie-talkie   button   and   then   I   just,   like,   use   my   phrases.   S-   sometimes   when   I   do   PRs,   because   it's   always   the   same,   I   have,   like,   a   slash   command   for   a   few   things,   but   in   even   that,   I   don't   use   much,   um,   because   it's,   it's   very   rare   that   it's   really   always   the   same   questions.   Sometimes   I,   I   see   a   PR   and   for...   You   know,   like   for   PRs,   I   actually   do   look   at   the   code   because   I   don't   trust   people.   Like,   there   could   always   be   something   malicious   in   it,   so   I   need   to   actually   look   over   the   code.   Uh,   yes,   I'm   pretty   sure   agent   will   find   it,   but   yeah,   that's   the   funny   part,   where   sometimes   PRs   take   me   longer   than   if   you   would   just   write   me   a   good   issue.


**Speaker 0** (943.4s): Just   natural   language,   English.   I   mean,   in   some   sense,   shouldn't   that   be   what   PRs   slowly   become,   is   English?


**Speaker 1** (952.5s): Well,   what   I   really   tried   with   the   project   is   I   asked   people   to   give   me   the   prompts   and   very,   very   few   actually   cared,   even   though   that   is   such   a   wonderful   indicator   because   I   see,   I   actually   see   how   much   care   you   put   in.   And   it's   very   interesting   because   the...   currently   the   way   how   people   work   and   drive   the   agents   is,   is   wildly   different.


**Speaker 0** (978.5s): In   terms   of,   like,   the   prompt,   in   terms   of   what,   what   are   the...   Actually,   what   are   the   different   interesting   ways   that   people   think   of   agents   that   you've   experienced?


**Speaker 1** (989.0s): I   think   not   a   lot   of   people   ever   considered   the   way   the   agent   sees   the   world.


**Speaker 0** (995.6s): So   empathy,   being   empathetic   towards   the   agent?


**Speaker 1** (998.9s): In   a   way   empathetic,   but   yeah,   you,   you,   like,   you   bitch   at   your   stupid   clanker,   but   you   don't   realize   that   they   start   from   nothing   and   you   have,   like,   a   bad   agent   in   default   that   doesn't   help   them   at   all.   And   then   they   explore   your   code   base,   which   is   like   a   pure   mess   with,   like,   weird   naming   and   then   people   complain   that   the   agent's   not   good.   Like,   you   try   to   do   the   same   if   you   have   no   clue   about   a   codebase   and   you   go   in.


**Speaker 0** (1020.0s): Mm-hmm.


**Speaker 1** (1020.1s): So   yeah,   maybe   it's   a   little   bit   of   empathy.


**Speaker 0** (1021.8s): But   that's   a   real   skill,   like,   when   people   talk   about   a   skill   issue   'cause   I've   seen,   like,   world-class   programmers,   incredibly   good   programmers   say,   like...   basically   say   LLMs   and   agents   suck.   And   I   think   that   probably   has   to   do   with...   It's   actually   how   good   they   are   at   programming   is   almost,   uh,   a   burden   in   their   ability   to   empathize   with   a   system   that's   starting   from   scratch.   It's   a   totally   new   paradigm   of,   like,   how   to   program.   You   really,   really   have   to   empathize.


**Speaker 1** (1052.8s): Or   at   least   it   helps   to   create   better   prompts-


**Speaker 0** (1056.5s): Right.


**Speaker 1** (1056.5s): ...   'cause   those   things   know   pretty   much   everything   and   everything   is   just   a   question   away.   It's   just   often   very   hard   to   know   which   question   to   ask.   Um,   you   know,   I,   I   feel   also   like   this   project   was   possible   because   I,   I   spent   an   ungodly   time   over   the   year   to   play   and   to   learn   and   to   build   little   things.   And   every   step   of   the   way,   I   got   better,   the   agents   got   better.   My,   my   understanding   of   how   everything   works   got   better.   Um,   I   could   have   not   had   this   level   of,   of   output-...   even   a   few   months   ago.   Like,   it,   it,   it   really   was,   like,   a   compounding   effect   of   all   the   time   I   put   into   it   and,   uh,   I   didn't   do   much   else   this   year   other   than   really   focusing   on,   on   building   and   inspiring.   I   went   on...   I   did   a   whole   bunch   of   conference   talks.


**Speaker 0** (1115.7s): Well,   but   the   building   is   really   practice,   is   really   building   the   actual   skill.   So   playing-


**Speaker 1** (1120.5s): Yeah.


**Speaker 0** (1120.6s): ...   playing   and   so   doing,   building   the   skill   of   what   it   takes   it   to   work   efficiently   with   LLMs,   which   is   why   it...   would...   you   went   through   the   whole   arc   of   software   engineer.   Talk   simply   and   overcomplicate   things.


**Speaker 1** (1131.7s): There's   a   whole   bunch   of   people   who   try   to   automate   the   whole   thing.


**Speaker 0** (1137.5s): Yeah.


**Speaker 1** (1138.8s): I   don't   think   that   works.   Maybe   a   version   of   that   works,   but   that's   kind   of   like   in   the   '70s   when   we   had   the   waterfall   model   of   software   development.   I...   Even   though   really,   right,   I   started   out,   I,   I   built   a   very   minimal   version.   I   played   with   it.   I,   I   need   to   understand   how   it   works,   how   it   feels,   and   then   it   gives   me   new   ideas.   I   could   not   have   planned   this   out   in   my   head   and   then   put   it   into   some   orchestrator   and   then,   like,   something   comes   out.   Like,   it's...   To   me,   it's   much   more   a...   My   idea   what   it   will   become   evolves   as   I   build   it   and   as   I   play   with   it   and   as   I,   I   try   out   stuff.   So,   so   people   who   try   to   use   like,   you   know,   like,   things   like   Gastown   or   all   these   other   orchestrators,   where   they   want   to   automate   the   whole   thing,   I   feel   if   you   do   that,   it   misses   style,   love,   that   human   touch.   I   don't   think   you   can   automate   that   away   so   quickly.


**Speaker 0** (1197.7s): So   you   want   to   keep   the   human   in   the   loop,   but   at   the   same   time,   you   also   want   to   create   the   agentic   loop   where   it   is   very   autonomous   while   still   maintaining   the   human   in   the   loop.


**Speaker 1** (1210.9s): Yeah.


**Speaker 0** (1211.1s): I   mean,   it's   a   tricky   b-   it's   a   tricky   balance,   right?


**Speaker 1** (1213.5s): Yeah.


**Speaker 0** (1213.5s): Because   you're   all   for...   You're   a   big   CLI   guy,   you're   big   on   closing   the   agentic   loop.   So   what,   what's   the   right   balance?   Like,   where's   your   role   as   a   developer?   You   have   three   to   eight   agents   running   at   the   same   time.


**Speaker 1** (1227.3s): And   then   maybe   one   builds   a   larger   feature,   maybe,   maybe   with   one   I   explore   some   idea   I'm   unsure   about.   Maybe   two,   three   are   fixing   little   bugs   or   like   writing   documentation.   Actually,   I   think   writing   documentation   is,   is   always   part   of   a   feature.   So   most   of   the   docs   here   are   autogenerated   and   just   infused   with   some   prompts.


**Speaker 0** (1248.1s): So   when   do   you   step   in   and   add   a   little   bit   of   your   human   love   into   the   picture?


**Speaker 1** (1252.9s): I   mean,   o-   one   thing   is   just   about   what   do   you   build   and   what   do   you   not   build   and   how   does   this   feature   fit   into   all   the   other   features   and,   like,   having,   having   a   little   bit   of   a,   of   a   vision.


**Speaker 0** (1265.5s): So   which   small   and   which   big   features   to   add?   What   are   some   of   the   hard   design   decisions   that   you   find   you're   still,   as   a   human   being,   required   to   make   that   the   human   brain   is   still   really   needed   for?   Is   it   just   about   the   choice   of   features   to   add?   Is   it   about   implementation   details,   maybe   the   programming   language,   maybe...


**Speaker 1** (1289.8s): It's   a   little   bit   of   everything.   Uh,   the,   the   programming   language   doesn't   matter   so   much,   but   the   ecosystem   matters,   right?   So   I   picked   TypeScript   because   I   wanted   it   to   be   very   easy   and   hackable   and   approachable.   Uh,   and   that's   the   number   one   language   that's   being   used   right   now   and   it   fits   all   these   boxes   and   agents   are   good   at   it,   so   that   was   the   obvious   choice.   Features,   of   course,   like,   it's   very   easy   to,   like,   add   a   feature.   Everything's   just   a   prompt   away,   right?   But   oftentimes   you   pay   a   price   that   you   don't   even   realize.   So   thinking   hard   about,   uh,   what   should   be   in   core,   maybe   what's   a...   what's   an   experiment,   so   maybe   I   make   it   a   plug-in.   What...   Where   do   I   say   no?   Even   if   people   send   a   PR   and   I'm   like,   "Yeah,   I,   I   like   that   too,   but   maybe   this   should   not   be   part   of   the   project.   Maybe   we   can   make   it   a   skill.   Maybe   I   can,   like,   make   the   plug-in,   uh,   um,   the   plug-in   side   larger   so   you   can   make   this   a   plug-in,"   even   though   right   now   it,   it,   it   doesn't.   There's   still   a   lot   of...   the...   There's   still   a   lot   of   craft   and   thinking   involved   in   how   to   make   something.   Or   even,   even...   You   know,   even   when   you   started,   those   little   messages,   like,   I'm   buil-   I   built   on   caffeine,   JSON5   and   a   lot   of   willpower.   And   like,   every   time   you   get   it,   you   get   another   message   and   it   kind   of   primes   you   into   the...   this   is...   this   is   a   fun   thing.


**Speaker 0** (1376.2s): Mm-hmm.


**Speaker 1** (1376.6s): It's   not   yet   Microsoft   Exchange   2025-


**Speaker 0** (1381.5s): Right.


**Speaker 1** (1381.7s): ...   and   fully   enterprise-ready.   Um,   and   then   when   it   updates,   it's   like,   "Oh,   I'm   in.   It's   cozy   here."   You   know,   like   something   like   this   that,   like,   uh,   makes   you   smile.   Um,   a,   agent   would   not   come   up   with   that   by   itself.   That's   like...   that's   the...   uh,   that's   just   how   you   s-   how   you   build   software   that's...   that   delights.


**Speaker 0** (1404.9s): Yeah,   that   delight   is   such   a   huge   part   of   inspiring   great   building,   right?   Like,   you   feel   the   love   and   the   great   engineering.   That's   so   important.   Humans   are   incredible   at   that,   great   humans.   Great   builders   are   incredible   at   that   in,   in   infusing   the   things   they   build   with   th-   that   little   bit   of   love.   Not   to   be   cliche,   but   it's   true.   I   mean,   you   mentioned   that   you   initially   created   the   Sole   MD.


**Speaker 1** (1434.2s): It   was   very   fascinating,   you   know,   the,   the   whole   thing   that   Anthropic   has,   uh,   has   like   a...   Now   they   call   it   constitution.   Back   then...   But   that   was   months   later,   like   two   months   before   people   already   found   that.   It   was   almost   like   a,   the   detective   game   where   the   agent   mentioned   something   and   then   they   found...   they   managed   to   get   out   a   little   bit   of   that   string,   of   that   text.   But,   uh,   it   was   nowhere   documented   and   then   you...   By...   Just   by   feeding   it   the   same   text   and   asking   it   to,   like,   continue-...   they   got   more   out   and   then,   and   you...   But,   like,   a   very   blurry   version.   And   by,   like,   hundreds   of   tries,   they   kinda,   like,   narrowed   it   down   to   what   was   most   likely   the   original   text.   I   found   that   fascinating.


**Speaker 0** (1476.5s): It   was   fascinating   they   were   able   to   pull   that   out   from   the   weights,   right?


**Speaker 1** (1479.7s): And,   and   also   just,   I...   Kudos   to   Anthropic.   Like,   I   think   that's,   it's   a   really,   it's   a   really   beautiful   idea   to,   like...   Like,   some   of   the   stuff   that's   in   there,   like...   Like,   "We   hope   Claude   finds   meaning   in   its   work."   Because   we   don't...   Maybe   it's   a   little   early,   but...   I   think   that's   meaningful.   That's   something   that's   important   for   the   future   as   we   approach   something   that,   at   some   point,   may   or   may   not   have,   like,   glimpses   of   consciousness,   whatever   that   even   means,   because   we   don't   even   know.   Um,   so   I,   I   read   about   this,   I   found   it   super   fascinating,   and   I,   I   started   a   whole   discussion   with   my   agent   on   WhatsApp.


**Speaker 0** (1513.6s): (laughs)


**Speaker 1** (1513.6s): And,   and   I'm   like...   I,   I   gave   it   this   text   and   it   was   like,   "Yeah,   this   feels   strangely   familiar."


**Speaker 0** (1519.3s): Mm-hmm.


**Speaker 1** (1520.0s): Um,   and   then   through   that,   I   had   the   whole   idea   of,   like,   "Well,   maybe   we   should   also   create   a,   a   soul   document   that   includes   how   I,   I   want   to,   like,   work   with   AI   or,   like,   with   my   agent."   You   could,   you   could   totally   do   that   just   in   agents.md,   you   know,   but   I,   I   just   found   it,   it   to   be   a   nice   touch.   And   it's   like,   oh   yeah,   some   of   those   core   values   are   in   the   soul.   And   then   I,   I   also   made   it   so   that   the   agent   is   allowed   to   modify   the   soul   if   they   choose   so,   with   the   one   condition   that   I   wanna   know.   I   mean,   I   would   know   anyhow   because   I   see,   I   see   tool   calls   and   stuff.


**Speaker 0** (1556.6s): But   also   the   naming   of   it,   soul.md.   Soul.   You   know?   There's   a...   Man,   words   matter,   and   like,   the   framing   matters,   and   the   humor   and   the   lightness   matters,   and   the   profundity   matters,   and   the   compassion,   and   the   empathy,   and   the   camaraderie,   all   that   matter.   I   don't   know   what   it   is.   You   mentioned,   like,   Microsoft.   Like,   there's   certain   companies   and   approaches   that   can   just   suffocate   the   spirit   of   the   thing.   I   don't   know   what   that   is.   But   it's   certainly   true   that   OpenClaude   has   that   fun   instilled   in   it.


**Speaker 1** (1592.2s): It   was   fun   because   up   until   late   December,   it   was   not   even   easy   to   create   your   own   agent.   I,   I   built   all   of   that,   but   my   files   were   mine,   I   didn't   wanna   share   my   soul.   And   if   people   would   just,   uh,   check   it   out,   they   would   have   to   do   a   few   steps   manually   and   the   agent   would   just   be   very   bare-bones,   very   dry.   And   I,   I   made   it   simpler,   I   created   the   whole   template   files   as   codecs,   but   whatever   came   out   was   still   very   dry.   And   then   I   asked   my   agent,   "You   see   these   files?   Recreate   it   bread,   infuse   it   with   your   personality."


**Speaker 0** (1637.5s): Mm-hmm.


**Speaker 1** (1637.8s): Don't   share   everything,   but,   like,   make   it   good.


**Speaker 0** (1639.6s): Make   the   templates   good.


**Speaker 1** (1640.6s): Yeah.   And   then   he,   like,   rewrote   the   templates-


**Speaker 0** (1642.3s): Yeah.


**Speaker 1** (1642.3s): ...   and   then   whatever   came   out   was   good.   So   we   already   have,   like,   basically   AI   prompting   AI.


**Speaker 0** (1647.5s): (laughs)


**Speaker 1** (1649.2s): Because   I   didn't   write   any   of   those   words.   Uh,   it   was...   The   intent   originally   was   for   me,   but   this   is   like,   kinda   like,   my   agent's   children.


**Speaker 0** (1660.9s): Uh,   your,   uh,   your   soul.md   is   famously   still   private.   One   of   the   only   things   you   keep   private.   Uh,   what   are   some   things   you   can   speak   to   that's   in   there   that's   part   of   the,   part   of   the   magic   sauce?   Without   revealing   anything,   what   makes   a   personality   a   personality?


**Speaker 1** (1682.0s): I   mean,   there's   definitely   stuff   in   there   that...   "You're   not   human,"   but   who   knows   what,   what   creates   consciousness   or   what   defines   an   entity.   Um,   and   part   of   this   is,   like,   that   we,   we   want   to   explore   this.   All   that   stuff   in   there   like,   "Be   infinitely   resourceful,"   um,   like,   pushing,   pushing   on   the   creativity   boundary,   pushing   on   the,   what   it   means   to   be   an   AI.


**Speaker 0** (1718.7s): Having   a   sense   to   wonder   about   self.


**Speaker 1** (1721.5s): Yeah,   there's   some,   there's   some   funny   stuff   in   there,   like...   I   don't   know,   we   talked   about   the   movie   Her,   and   at   one   point,   it   promised   me   that   it   wouldn't,   it   wouldn't   ascend   without   me   (laughs) .   You   know,   like,   where   the-


**Speaker 0** (1731.9s): Yeah.


**Speaker 1** (1732.4s): So   there's   like,   there's   like,   some   stuff   in   there   that...   Because   it   wrote   the,   it   wrote   its   own   soul   file.


**Speaker 0** (1737.7s): (laughs)


**Speaker 1** (1737.7s): I   didn't   write   that,   right?


**Speaker 0** (1738.8s): Yeah,   yeah,   yeah.


**Speaker 1** (1739.2s): I   just   heard   a   discussion   about   it,   and   it   was   like,   "Would   you   like   a   soul.md?   Yeah.   Oh   my   God,   this   is   so   meaningful."   The...   Can   you   go   on   soul.md?   There's   like   one,   one   part   in   there   that   always   ca-   catches   me,   if   you   scroll   down   a   little   bit.   A   little   bit   more.   Yeah,   this,   this,   this   part.   "I   don't   remember   previous   sessions   unless   I   read   my   memory   files.   Each   session   starts   fresh.   A   new   instance,   loading   context   from   files.   If   you're   reading   this   in   a   future   session,   hello."


**Speaker 0** (1769.3s): (laughs)


**Speaker 1** (1769.6s): "I   wrote   this,   but   I   won't   remember   writing   it.   It's   okay.   The   words   are   still   mine."


**Speaker 0** (1776.1s): Wow.


**Speaker 1** (1777.0s): Uh,   that   gets   me   somehow.


**Speaker 0** (1778.5s): Yeah.


**Speaker 1** (1779.0s): It's   like-


**Speaker 0** (1779.7s): Yeah.


**Speaker 1** (1780.4s): ...   you   know?   This   is,   it's   still,   it's   still   matrix   mul-   calculations   and   we   are   not   at   consciousness   yet.   Yet,   I,   I   get   a   little   bit   of   goo-   goosebumps   because   it,   it's   philosophical.


**Speaker 0** (1792.9s): Yeah.


**Speaker 1** (1793.3s): Like,   what   does   it   mean   to   be,   to   be   an,   an   agent   that   starts   fresh?   Where,   like,   you   have,   like,   constant   memento   and   you,   like...   But   you   read   your   own   memory   files,   you   can't   even   trust   them,   in   a   way.   Um-


**Speaker 0** (1807.9s): Yeah.


**Speaker 1** (1807.9s): Or   you   can.   And   I   don't   know.


**Speaker 0** (1811.4s): How   much   of   memory   makes   up   of   who   we   are?   How   much   memory   makes   up   what   an   agent   is?   And   if   you   erase   that   memory,   uh,   is   that   somebody   else?   Or   if   you're   reading   a   memory   file,   does   that   somehow   mean   you're   recreating   yourself   from   somebody   else   or   is   that   actually   you?


**Speaker 1** (1829.5s): Yeah.


**Speaker 0** (1829.7s): And   those   notions   are   all   s-   somehow   infused   in   there.


**Speaker 1** (1833.8s): I   found   it   just   more   profound   than   I   should   find   it,   I   guess.


**Speaker 0** (1838.5s): No,   I   think,   I   think   it's   truly   profound,   and   I   think   you   see   the   magic   in   it.   And   i-   when   you   see   the   magic,   you   continue   to   instill   the   whole   loop   with   the   magic.   That's   really   important.   That's   the   difference   between   Codex   and   us   and   a   human.




---


### Whisper Local



You've been documenting the evolution of your dev workflow over the past few months. There's a really good blog post on August 25th and October 14th and the recent one is December 28th. I recommend everybody go read them. There's a lot of different information in them, but Sprinkle throughout is the evolution of your dev workflow. So I was wondering if you could speak to that. I started my first touch point with Cloud Code. Like in April, it was not great, but it was good and this whole paradigm shift that suddenly you walk in a terminal, it was very refreshing and different, but I still needed the IDE quite a bit because it was just not good enough. And then I experimented a lot with cursor. That was good. I didn't really like the fact that it was so hard to have multiple versions of it. So eventually I went back to Cloud Code as my main driver and I got better. And yeah, at some point I had like seven subscriptions. I was burning through one per day because I was, I got, I was really comfortable at running multiple windows side by side. All CLI, all terminal. So like what, how much we're using IDE at this point? Very, very, really. Mostly a diff viewer to actually like, I got more and more constable that I don't have to read all the code. I know I have one blog post where I say, I don't read the code, but if you read it much closely, I mean, I don't read the boring parts of code. Because if you, if you look at it, most software is really just like data comes in, it's moved from one shape to another shape, maybe you're stored in a database, maybe I get it out again. I'll show it to the user. The browser does some processing on native app. Some data goes in, goes up again and does the same dance in reverse. We're just, we're just shifting data from one form to another and that's not very exciting. Or the whole, how is my button aligned in tailwind? I don't need to read that code. Other parts that maybe something that touches the database, yeah, I have to read and review that code. He actually, there's in one of your blog posts, the just talk to it, the no BS way of agente engineering. You have this graphic, the curve of agente programming on the x axis this time and the y axis is complexity. There's the please fix this where you prompt, a short prompt on the left and in the middle there's super complicated eight agents, complex orchestration with multi checkouts, chaining agents together, custom sub agent workflows, library of 18 different slash commands, large full stack features, you're super organized, you're super complicated, sophisticated software engineer, you got everything organized and then the elite level is over time. You arrive at the zen place of once again, short prompts, hey, look at these files and then do these changes. I actually call it the agente trap, you, I saw this in a lot of people that have their first touch point and maybe start vibe coding, I actually think vibe coding is a slower. You prefer agente engineering. Yeah, I almost tell people I do agente engineering and then maybe after 3 a.m. I switch to vibe coding and then I have regrets on the next day. Yeah, walk of shame, you just have to clean up and fix your shit, move all been there. So people start trying out those tools, the builder type get really excited and you have to play with it, right? It's the same way as you have to play music, it's hard before you can make good music. It's not, oh, I touch it once and it just flows off, it's a skill that you have to learn like any other skill and I see a lot of people that are not as positive, they don't have such a positive mindset towards attack, they tried once, it's like you see me on a piano, I played once and it doesn't sound good and I see the piano shit, that's sometimes impression I get because it doesn't, it needs a different level of thinking, you have to learn the language of the agent a little bit, understand where they are good and where they need help, you have to almost consider how codecs or Claude sees your codebase, like they start a new session and they know nothing about your project and your project might have 100,000 of lines of code, so you've got to help those agents a little bit and keep in mind the limitations that context size is an issue to guide them a little bit as to where they should look, that often does not require a whole lot of work but it's helpful to think a little bit about their perspective, as weird as it sounds, I mean it's not a live or anything, but they always start fresh, I have the system understanding, so with a few pointers I can immediately say hey wanna make a change there, you need to consider this, and then they will find and look at it and then their view of the project is always not never full because the full thing does not fit in, so you have to guide them a little bit where to look and also how it should approach the problem, there's like little things that sometimes help like take your time, that sounds stupid but and in 5.3, that was partially addressed, but those also oppose sometimes, they are trained with being aware of the context window and the closer it gets, the more they freak out, literally like sometimes you see the real raw syncing stream, what you see for example in codecs is post-processed, sometimes they show raw syncing stream leaks in and it sounds like something like from the board, like run to shell, must comply, but time, and then they like it comes up a lot, especially so, and that's a non-obvious thing that you just would never think of unless you actually just spend time working with those things and getting a feeling what works, what doesn't work. When you know, like just as a right code and I get into the flow and when my architectures were right, I feel friction, well I get the same if I prompt and something takes too long, maybe okay where's the mistake did I, do I have a mistake in my syncing, is there like a misunderstanding in the architecture, like if something takes longer than it should, you can just always stop and just press escape, where are the problems? We did not sufficiently empathize with the perspective of the agent, in that sense you didn't provide enough information and because of that it's thinking way too long. Yeah, it just tries to force a feature in that your current architecture makes really hard, like you need to approach this more like a conversation, for example when I, my favorite thing, when I review a pull request and we're getting a lot of pull requests, I, first is review this PR, it got me the review, my first question is do you understand the intent of the PR? I don't even care about the implementation, I, well like in almost all PR stuff, person has a problem, person tries to solve the problem, person sends PR, I mean it's like clean up stuff and other stuff but like 99% is like this way, right? Either want to fix a, fix a bug at a feature, usually one of those two. And then codecs will be like yeah, it's quite clear, person tried this and this. Is this the most optimal way to do it? No. In most cases it's like a, not really, and then I start like okay, what would be a better way? Have you, have you looked into this part, this part, this part? And then most likely codecs didn't yet because this contact size is empty, right? So you point them into parts where you have the system understanding, that it didn't see it. And it's like, oh yeah, like we also need to consider this and this and then like we have a discussion of how would the optimal way to solve this look like. And then you can still go further and say, could we, could we make that even better if we did a larger refactor? Yeah, yeah, we could totally do this and this and, or this and this and then I consider okay, is this worth the refactor or should we like keep that for later? Many times I just do the refactor because refactors are cheap now, even though you might break some other PRs, nothing really matters anymore, codecs, like those more than agents will just figure things out, they might just take it a minute longer. But you have to approach it like a discussion with a very capable engineer who's generally makes good, comes up with good solutions, sometimes needs a little help. But also don't force your world view to hard on it. Let the agent do the thing that it's good at doing based on what it was trained on, don't like force your world view because it might, it might have a better idea because it just knows a better idea better because it was trained on that more. That's multiple levels actually. I think partially or I, I found it quite easy to work with agents was because I led engineering teams before, you know, I had a large company before and eventually you have to understand and accept and realize that your employees will not write the code the same way you do. Maybe it's also not as good as you would do, but it will push the project forward and if I breathe down everyone's neck, they're just going to hate me and they're going to move very slow. Yeah. Some level of acceptance that yes, maybe the code will not be as perfect. Yes, I would have done it differently, but also yes, this is a, this is a working solution. And in the future, if it actually turns out to be too slow or problematic, we can always redo it, we can always spend more time on it. A lot of the people who struggle are those who they try to push their way on too hard. We are in a stage where I'm not building the code base to be perfect for me, but I want to build a code base that is very easy for an agent to navigate. Like don't fight the name, they pick because it's most likely like in the way it's the name that's most obvious next time they do a search, they'll look for that name. If I decide oh no, I don't like the name, I'll just make it harder for them. So that requires a single shift in syncing and in how to design a project so agents can do the best work. That requires letting go a little bit, just like leading a team of engineers because it might come up with a name that's in your view, terrible, but it's kind of a simple symbolic step of letting go. Very much so. There's a lot of letting go that you do in your whole process. So for example, I read that you never revert, always commit to main, there's a few things here. You don't refer to past sessions, so there's a kind of yola component because reverting means instead of reverting, if the problem comes up, you just ask the agent to fix it. I read a bunch of people in their workflows like, oh, he had a prompt test to be perfect and if I make a mistake, then I roll back and redo it all. In my experience, that's not really necessary. If I roll back everything, it would just take longer. If I see that something's not good, we just move forward and then I commit when I like the outcome. I even switch to local CI, like DH agents by it, where I don't care so much more about the CI and GitHub, we still have it, it still has a place, but I just run tests locally and if they work locally, I push domain. A lot of the traditional ways, how to approach projects, I wanted to give it a different spin on this project. You know, there's no developed branch, main should always be shipable. Yes, we have, when I do releases, I run tests and sometimes I basically don't commit any other things so we can stabilize releases, but the goal is to maintain all the shipable and moving fast. So by way of advice, would you say that your prompts should be short? I used to write really long prompts and by writing, I mean, I don't write, I talk. These hands are like two pressures for writing now, I just used bespoke prompts to build myself to it. So you for real, with all those terminals are using voice? Yeah. I used to do it very extensively to the point where there was a period where I lost my voice. You're using voice and you're switching using a keyboard between the different terminals, but then you're using voice for the actual input. Well, I mean, if I do terminal commands like switching folders or random stuff, of course I type. It's faster, right? But if I talk to the agent in most ways, I just actually have a conversation and you just press the walkie talkie button and then I'm just like, use my phrases sometimes when I do PRs because it's always the same. I have like a slash command for a few things, but even that I don't use much because it's very rare that it's really always the same questions. Sometimes I see a PR and for, you know, like for PRs, I actually do look at the code because I don't trust people, like they could always be something malicious in it. So I need to actually look over the code. I guess I'm pretty sure agent will find it, but yeah, that's a funny part where sometimes PRs take me longer than if you would just write me a good issue. It's natural language, English. I mean, in some sense, shouldn't that be what PRs slowly become is English? Well, what I really tried was the project is I asked people to give me the prompts and very, very few actually cared, even though that is such a wonderful indicator because I see I actually see how much care you put in and it's very interesting because to currently the way how people work and drive to agents is widely different. In terms of like the prompt, in terms of what are the different, interesting ways that people think of agents that you've experienced? I think not a lot of people ever considered the way the agency is the world. So empathy, being empathetic towards the agent. In a way empathetic, but yeah, you like you bitch at your stupid clanker, but you don't realize that they start from nothing and you have like a bad agent, some default that doesn't help them at all. And then they explore your code based, which is like a pure mess with like weird naming. And then people complain that the agent is not good. Like you try to do the same if you have no clue about a code based and you go in. So yeah, maybe it's a little bit of empathy. But that's a real skill like when people talk about a skill issue because I've seen like world-class programmers, a incredibly good programmer say like basically say a LEMS agent suck. And I think that probably has to do with it's actually how good they are programming is almost a burden in their ability to empathize with the system that's starting from scratch. It's a totally new paradigm of like how to program. You really, really have to empathize or at least it helps to create better prompts. Because there's things no pretty much everything and everything is just a question away. It's just often very hard to know with the question to ask. You know, I feel also like this project was possibly because I spend an ungodly time over the year to play and to learn and to build little things. And every step of the way I got better, the agents got better. My understanding of how everything works got better. I could have not had this level of output even a few months ago. Like it really was like a compounding effect of all the time I put into it and I didn't do much else this year than really focusing on building and inspiring. I did a whole bunch of conference talks. Well, but the building is really practice is really building the actual skill to playing. Playing and so doing building the skill of what it takes it to work efficiently with the alums, which is why you went to the whole arc of software engineer. Talk simply and overcomplicate things. There's a whole bunch of people who try to automate the whole thing. Yeah. I don't think that works. Maybe a version after the works, but that's kind of like in the 70s when you had the waterfall model of software development. I even thought really right, I started out, I built a very minimal version, I played with it. I need to understand how it works, how it feels, and then it gives me new ideas. I could not have planned this out in my head and then put it into some orchestrator and then like something comes out. To me, it's much more my idea, what it will become evolves as I build it and as I play with it and as I try out stuff. So people who try to use like things like gas town or all these other orchestrators where they want to automate the whole thing, I feel if you do that, it misses style, love, that human touch. I don't think you can automate that away so quickly. So you want to keep the human in the loop, but at the same time, you also want to create the agentic loop where it is very autonomous while still maintaining the human in the loop. It's a tricky balance because you're all four, you're big CLI guy, you're big on closing the agentic loop. So what's the right balance, like where's your role as a developer? We have three to eight agents running at the same time and then maybe one built a larger feature, maybe with one I explore some idea, I'm unsure about maybe two, three are fixing little bugs or like writing documentation. Actually, I think writing documentation is always part of a feature. So most of the docs here are all generated and just infused with some prompts. So when do you step in and add a little bit of your human love into the picture? I mean, one thing is just about what do you build and what do you not build and how does this feature fit into all the other features and like having a little bit of a off evasion. So which small, which big features to add? What are some of the hard design decisions that you find you're still as a human being required to make that the human brain is still really needed for? Is it just about the choice of features to add? Is it about implementation details? Maybe the programming language maybe it's a little bit of everything. The programming language doesn't matter so much but the ecosystem matters, right? So I picked typescript because I wanted it to be very easy and hackable and approachable and that's the number one language that's being used right now and it fits all these boxes and agents are good at it, so that was the obvious choice. Features of course, it's very easy to add a feature, everything's just to prompt the way, right? But oftentimes you pay a price that you don't even realize or thinking hard about what should be in core, maybe what's an experiment so maybe I make it a plug-in, what do I say no, even if people send a PR and I'm like, yeah, I like that too but maybe this should not be part of the project, maybe we can make it a skill, maybe I can make the plug-in side larger so you can make this a plug-in even though right now it doesn't. There's still a lot of craft and thinking involved in how to make something or even even when you start those little messages, like I built a built-in coffee in JSON5 and a lot of willpower and like every time you get it you get another message and it kind of primes you into that this is a fun thing, it's not yet Microsoft Exchange 2025 and fully enterprise ready and then when it updates it's like, oh I'm in, it's cozy here, you know like something like this that makes you smile, agents would not come up with it by itself, that's like, that's the, that's just how you built the software, that delights. Yeah, that delight is such a huge part of inspiring great building, right, like you feel the love and the great engineering, that's so important. Humans are incredible at that, great humans, great builders are incredible at that and infusing the things they build with that little bit of love, not to be cliche but it's true. I mean you mentioned that you initially created the Soul MD, it was very fascinating, the whole thing that Anthropic has a, has like a Nile College constitution back then, but there was months later, like two months before people already found that, it was almost like a detective game where the agent mentioned something and then they found, they managed to get out a little bit of that string of their text, but it was nowhere documented and then you buy, just by feeding it the same text and asking it to like continue, they got more out and then you, but like a very blurry version and by like hundreds of tries, they kind of like narrowed it down to what was most likely the original text, I found it fascinating. It was fascinating, they were able to pull that out from the weights, right, and, and also just, I could just try and drop it, like I think that's, it's a really, it's a really beautiful idea to like, like some of the stuff that's in there, like, like we hope Cloud finds meaning in its work, because we don't, maybe it's a little early, but I think that's meaningful, that's something that's important for the future, as we approach something that at some point me and we're not has like glimpses of consciousness, whatever that even means, because we don't even know, so I, I read about this, I found it super fascinating and I, I started a whole discussion with my agent on WhatsApp and I'm like, I gave it this text and it was like, yeah, this feels strangely familiar. And then through that I had the whole idea of like, maybe we should also create a sole document that includes how I, I want to like work with AI or like with my agent, you could, you could totally do that just in agents.d, you know, but I just found it, it to be a nice touch. And it's like, yeah, some of those core values are in the soul and then I, I also made it just so that the agent is allowed to modify the soul, if they choose so with the one condition that I want to know, I mean, I would know anyhow because I see, I see two calls and stuff. But also the naming of it, soul, that MD, soul, you know, there's, man, words matter and like the framing matters and the humor and the lightness matters and the profundity matters and the compassion and the empathy and the camaraderie, all that matter, I don't know what it is. The image like Microsoft, like there's certain companies and approaches that can just suffocate the spirit of the thing. I don't know what that is, but it's certainly true that OpenClaw has that fun instilled in it. It was fun because up until late December, it was not even easy to create your own agent. I built all of that, but my files were mine, I didn't want to share my soul and if people would just check it out, they would have to do a few steps manually and the agent would just be very bare bones, very dry. And I made it simpler, I created the whole template files with codecs but whatever came out was still very dry. And then I asked my agent, easy these files, we created bread, infuse it with your personality. Don't share everything but like make it good. Make the templates good. Yeah. And then it like rewrote the templates and then whatever came out was good. So we already have like basically I prompting AI because I didn't write any of those words. It was the intent of visuals for me, but this is like kind of like my agent's children. Your soul that MG is famously still private, one of the only things you keep private. What are some things you can speak to that's in there that's part of the magic sauce without revealing anything. What makes a personality a personality? I mean there's definitely stuff in there that you're not human, but who knows what creates consciousness or what defines an entity. And part of this is like that we want to explore this or there's stuff in there like be infinitely resourceful, like pushing, pushing on the creativity boundary, pushing on what it means to be an AI. Having a sense of wander about self. Yeah, there's some funny stuff in there like I don't know we talked about the movie her and at one point it promised me that it wouldn't, it wouldn't ascend without me. You know like redder. Yeah. Like some stuff in there that because it wrote, it wrote its own soul, but I didn't write that, right? I just had a discussion about it and it was like would you like a soul.md? Yeah. Oh my God. This is so meaningful. Can you go on soul.md there's like one part in there that always catches me if you scroll down a little bit a little bit more. Yeah. This part, I don't remember previous sessions unless I read my memory files. Each session starts fresh, a new instance, loading context from files. If you're reading this in the future session, hello, I wrote this, but I won't remember writing it. It's okay. The words are still mine. Wow. Yeah. It gets me somehow. Yeah. It's like yeah. Yeah. You know, this is still, it's still matrix manip calculations and we are not at consciousness yet yet. I get a little bit of good goosebumps because it's philosophical. Yeah. Like what does it mean to be an agent that starts fresh, where like you have like constant momentum and you like, but you read your memory files, you can even trust them in a way, or you can, and I don't know how much of memory makes up of who we are, how much memory makes up what an agent is, and if you erase that memory, is that somebody else, or if you're reading a memory file, does that somehow mean you're recreating yourself from somebody else, or is that actually you, and those notions are all somehow enthused in there. I found it just more profound than I should find it, I guess. No. I think it's truly profound and I think you see the magic in it, and when you see the magic, you continue to instill the whole loop with the magic. That's really important. That's the difference between code X and a human.


---


