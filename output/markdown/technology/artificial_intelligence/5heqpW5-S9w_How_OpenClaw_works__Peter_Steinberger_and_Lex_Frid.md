---
title: "How OpenClaw works | Peter Steinberger and Lex Fridman"
channel: "Lex Clips"
video_id: "5heqpW5-S9w"
url: "https://www.youtube.com/watch?v=5heqpW5-S9w"
duration: "8:42"
published: "2026-02-18"
liked_at: "2026-02-20"
category: "technology"
subcategory: "artificial intelligence"
tags: ["openclaw", "ai-architecture", "mcp", "cli-integration", "agent-loop", "proactive-ai", "lex-fridman", "peter-steinberger"]
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-02-20T13:00:45"
---

# How OpenClaw works | Peter Steinberger and Lex Fridman

**Channel**: Lex Clips
**Duration**: 8:42
**Published**: 2026-02-18

[Watch on YouTube](https://www.youtube.com/watch?v=5heqpW5-S9w)


## Summary

This video discusses the inner workings of the OpenClaw system, a framework for building AI agents. It covers key components like the gateway, chat clients, agent loop, and skills hub, and explores the trade-offs between using MCPs (Micro-Service Callables) versus building CLI integrations.


## Key Takeaways


- The agent loop is a fundamental building block of AI systems, similar to 'hello world' in programming

- Giving the AI agent proactive abilities, like regularly checking in on the user, can make it more relatable and useful

- MCPs (Micro-Service Callables) can be replaced by CLI integrations, which are more composable and avoid context pollution

- Skills in OpenClaw provide a natural way to extend the model's capabilities via simple CLI commands




## Topics


- OpenClaw architecture and components

- Advantages of CLI-based integrations over MCPs

- Techniques for making AI agents more proactive and user-centric




## Tags


`openclaw` 

`ai-architecture` 

`mcp` 

`cli-integration` 

`agent-loop` 

`proactive-ai` 

`lex-fridman` 

`peter-steinberger`




## Transcripts



### Elevenlabs Api


*Speakers detected: 2*




**Speaker 0** (3.1s): Can   I   ask   you   about...   We've   talked   about   it   quite   a   bit,   but   maybe   just   zooming   out   about   how   OpenClaw   works.   We   talked   about   different   components.   I   want   to   ask   if   there's   some   interesting   stuff   we   missed.   So   there's   the   gateway,   there's   the   chat   clients,   there's   the   harness,   uh,   there's   the   agentic   loop.   You   said   somewhere   that   everybody   should   im-   implement   an   agent   loop   at   some   point   in   their   life.


**Speaker 1** (28.7s): Yeah,   because   it's   like   the,   it's   like   the   hello   world   in   AI-


**Speaker 0** (32.5s): (laughs)


**Speaker 1** (32.5s): ...   you   know?   And   it's   actually   quite   simple.


**Speaker 0** (34.5s): Yeah.


**Speaker 1** (34.6s): And,   uh,   it,   it's   good   to   understand   that   that   stuff's   not   magic.   You   can,   you   can   easily   build   it   yourself.   So   writing   your   own   little   Clawed   code.   I,   I   even   did   this   at   a   conference   in   Paris   for   people,   to,   like,   introduce   them   to   AI.   I   think   it's,   it's,   uh,   it's   a   fun   little   practice.   Um,   you,   you   covered   a   lot.   I   think   one,   one   silly   idea   I   had   that   turned   out   to   be   quite   cool   is   I   built   this   thing   with   full   system   access,   so   it's   like,   you   know,   with   great   power   becomes   great   responsibility,   and   I   was   like,   "How   can   I   up   the   stakes   a   little   bit   more?"


**Speaker 0** (76.6s): (laughs)   Yeah,   right.


**Speaker 1** (78.4s): And   I   just   made   a...   I   made   it   proactive.   So   I   added   a   prompt.   Initially,   it   was   just   a   prompt,   "Surprise   me,"   uh,   every,   like,   half   an   hour.   "Surprise   me,"   you   know?   And   later   on,   I   changed   it   to   be,   like,   a   little   more   specific   in,   in   the   definition   of   surprise.


**Speaker 0** (97.8s): (laughs)


**Speaker 1** (98.9s): Um,   but   the   fact   that   I   made   it   proactive,   and   that   it   knows   you   and   that   it   cares   about   you,   uh,   it's-   at   least   it's   programmed   to   that,   prompted   to   do   that.   And   that,   that   is   a   follow-on   on   your   current   session   makes   it   very   interesting,   because   it   would   just   sometimes   ask   a   follow-up   question   or,   like,   "How's   your   day?"   I   mean,   again,   it's   a   little   creepy   or   weird   or   interesting.   But   heartbeat,   very,   in   the   beginning,   and   still   today,   it   doesn't...   the   model   doesn't   choose   to   use   it   a   lot.


**Speaker 0** (140.9s): By   the   way,   we're-   we're-   we're   talking   about   heartbeat,   as   you   mentioned,   the   thing   that   regularly,   uh-


**Speaker 1** (147.0s): Yeah,   like   this.


**Speaker 0** (148.1s): ...   acts.


**Speaker 1** (148.1s): You   just   kick   off   the   loop.


**Speaker 0** (149.8s): Isn't   that   just   a   cron   job,   man?


**Speaker 1** (152.1s): Yeah,   right   on.


**Speaker 0** (153.2s): (laughs)


**Speaker 1** (153.3s): It's   like...


**Speaker 0** (153.8s): The   cr-   the   criticisms   that   you   get   are   hilarious.


**Speaker 1** (156.1s): You   can,   you   can   deduce   any   idea   to,   like,   a   silly...   Yeah,   it's   just,   it's   just   a   cron   job   in   the   end.   I   have,   like,   cron-   separate   cron   jobs.


**Speaker 0** (165.8s): Isn't   love   just,   uh,   evolutionary   biology   manifesting   itself   in   the...   Isn't...   Aren't   you   guys   just   using   each   other?


**Speaker 1** (173.4s): And   then,   yeah,   and   the   project   is   all   just   glue   of   a   few   different   dependencies-


**Speaker 0** (177.1s): Yeah.


**Speaker 1** (177.1s): ...   and   there's   nothing   original.   Why   do   people...   Well,   you   know,   isn't   Dropbox   just   FTP   with   extra   steps?


**Speaker 0** (184.2s): Yeah.


**Speaker 1** (185.1s): I   found   it   surprising   where   I   had   this,   uh,   I   had   a   shoulder   operation   a   few   months   ago,   so.


**Speaker 0** (191.1s): Mm-hmm.


**Speaker 1** (192.3s): And   the   model   rarely   used   heartbeat,   but   then   I   was   in   the   hospital,   and   it   knew   that   I   had   the   operation   and   it   checked   up   on   me.   It's   like,   "Are   you   okay?"   And   I   just...   It's   like,   again,   apparently,   like,   if   something   significant's   in   the   context,   that   triggered   the   heartbeat   when   it   rarely   used   the   heartbeat.   Um,   and   it   does   that   sometimes   for   people,   and   that   just   makes   it   a   lot   more   relatable.


**Speaker 0** (220.9s): Uh,   let   me   look   this   up   on   Perplexity,   how   OpenClaw   works,   just   to   see   if   I'm   missing   any   of   the   stuff.   Uh,   local   agent   runtime,   high-level   architecture.   There's...   Oh,   we   haven't   talked   much   about   skills,   I   suppose.   SkillHub,   the   tools   in   the   skill   layer.   But   that's   definitely   a   huge   component,   and   there's   a   huge   growing   set   of   skills-


**Speaker 1** (239.5s): You   know,   you   know   what   I   love?   That   half   a   year   ago,   like,   everyone   was   talking   about   MCPs.


**Speaker 0** (246.9s): Yeah.


**Speaker 1** (247.2s): And   I   was   like,   "Screw   MCPs."   Uh,   every   MCP   would   be   better   as   a   CLI.   And   now,   this   stuff   doesn't   even   have   MCP   support.   I   mean,   it,   it   has   with   asterisks,   but   not   in   the   core   layer,   and   nobody's   complaining.


**Speaker 0** (267.8s): Mm-hmm.


**Speaker 1** (268.4s): So   my   approach   is,   if   you   want   to   extend   the   model   with   more   features,   you   just   build   a   CLI.   And   the   model   can   call   the   CLI,   probably   gets   it   wrong,   calls   the   help   menu,   and   then   on   demand   loads   into   the   context   what   it   needs   to   use   the   CLI.   It   just   needs   a   sentence   to   know   that   the   CLI   exists,   if   it's   something   that   the   model   doesn't   know   by   default.   And   even   for   a   while,   I-   I   didn't   really   care   about   skills.   But   skills   are   actually   perfect   for   that,   because   they,   they   boil   down   to   a   single   sentence   that   explains   the   skill.   And   then   the   model   loads   the   skill,   and   that   explains   the   CLI.   And   then   the   model   uses   the   CLI.   Some   skills   are,   like,   raw,   but   most   of   the   time,   that   works.


**Speaker 0** (320.9s): It's   interesting.   I'm-   I'm-   I'm   asking,   uh,   Perplexity   MCP   versus   skills,   'cause,   uh,   this   kind   of   requires   a   hot   take   that's   quite   recent.   Because   your   general   view   is   MCPs   are   dead-ish.   So   MCPs   is   a   more   structured   thing.   So   if   you,   uh,   listen   to   Perplexity   here,   MCP   is   what   can   I   reach?   So   APIs,   database,   services,   files,   via   protocol.   So   a   structured   protocol   of   how   you   communicate   with   a   thing.   And   then   skills   is   more   how   should   I   work?   Procedures,   how   style   helper   scripts   and   prompts,   uh,   often   written   in   a   kind   of   semi-structured,   natural   language,   right?   And   so   technically,   skills   could   replace   MCP   if   you   have   a   smart   enough   model.


**Speaker 1** (364.3s): I   think   the   main   beauty   is-   is   that   models   are   really   good   at   calling   Unix   commands.   So   if   you   just   add   another   CLI,   that's   just   another   Unix   command   in   the   end.   And   MCPs,   that   has   to   be   added   in   training.   That's   not   a   very   natural   thing   for   the   model.   It   requires   a   very   specific   syntax.   And   the   biggest   thing,   it's   not   composable.   So   imagine   if   I   have   a   service   that   gives   me   better   data   and   gives   me   the   temperature,   the   average   temperature,   rain,   wind,   and   all   the   other   stuff,   and   I   get,   like,   this   huge   blob   back.   As   a   model,   I   always   have   to   get   the   huge   blob   back.   I   have   to   fill   my   context   with   that   huge   blob   and   then   pick   what   I   want.   There's   no   way   for   the   model   to   naturally   filter   unless   I   think   about   it   proactively   and   add   a   filtering   way   into   my   MCP.   But   if   I   would   build   the   same   as   a   CLI   and   it   would   give   me   this   huge   blob,   it   could   just   add   a   JQ   command   and   filter   itself,   and   then   only-   only   get   me   what   I   actually   need.   Or   maybe   even   compose   it   into   a   script   to,   like,   do   some   calculations   with   the   temperature   and   only   give   me   the   exact   output   and   the   mo-   and,   uh-   the-   you   have   no   context   pollution.   Uh,   again,   you   can   solve   that   with,   like,   sub-agents   and   more   charades,   but   it's   just,   like,   workarounds   for   something   that   might   not   be   the   optimal   way.   There's...   it   definitely...   it   was,   you   know,   it   was   good   that   we   had   MCPs   because   it   pushed   a   lot   of   companies   towards   building   APIs.   And   now   I-   I   can,   like,   look   at   an   MCP   and   just   make   it   into   a   CLI.


**Speaker 0** (461.2s): Mm-hmm.


**Speaker 1** (462.0s): Um,   but   this-   this   inherent   problem   that   MCPs   by   default   clutter   up   your   context,   plus   the   fact   that   most   MCPs   are   not   made   good,   in   general,   make   it   just   not   a   very   useful   paradigm.   There's   some   exceptions,   like,   uh,   Playwright,   for   example,   that   require   state,   and   it's   actually   useful.   That   is   a   acceptable   choice.


**Speaker 0** (489.9s): So   Playwright   used   for   browser   use,   which   I   think   is   already   in   OpenClaw   is   quite   incredible,   right?


**Speaker 1** (495.8s): Yeah.


**Speaker 0** (496.3s): You   can   basically   do   everything,   most   things   you   can   think   of,   using   browser   use.




---


### Whisper Local



Can I ask you about, we've talked about it quite a bit, but maybe it's just zooming out about how OpenClaw works. We've talked about different components, I want to ask if there's some interesting stuff we missed. So there's the gateway, there's the chat clients, there's the harness, there's the agentic loop. You said somewhere that everybody should implement an agent loop at some point in the last minute. It's like the hello world in AI, and then it's actually quite simple, and it's good to understand that there's stuff not magic, you can even easily build it yourself. So writing your own little cloud code, I even did this at a conference in Paris for people to like introduce them to AI, I think it says has a fun little practice. You cover a lot, I think one silly idea I had that turned out to be quite cool is I built this thing with full system access, so it's great power, it becomes great responsibility, and I was like, how can I up the stakes a little bit more? And I just made it, I made it proactive. So I added a prompt, initially it was just a prompt, surprise me, I really like half an hour, surprise me, you know, and later on I changed it to be like a little more specific and in the definition of surprise, but the fact that I made it proactive and that it knows you, and there's it cares about you, at least it's programmed to that prompt that to do that, and that that is a follow on on your current session, makes it very interesting because it would just sometimes ask a follow up question or like, how's your day? I mean, again, it's a little creepy or weird or interesting, but hype it very in the beginning is still today, it doesn't, the model doesn't choose to use it a lot. By the way, we're talking about heartbeat as you mentioned, the thing that regularly acts, you just kick off the loop. Isn't that just a crime job, man? Yeah. The criticism is like, you can, you can deduce any idea to like a silly, yeah, it's just, it's just a crime job in the end, I have like, crime, separate crime shops. Isn't love just evolutionary biology, manifesting itself and isn't it aren't you guys just using each other in it? Yeah, and the project is also a clue of a few different dependencies and there's nothing original. Why do people, you know, isn't Dropbox just FTP with extra steps? Yeah. I found it surprising where I had this, I had a shoulder operation a few months ago. So, and the model rarely used heartbeat, but then I was in the hospital and it knew that I had the operation and it checked up on me, it's like, are you okay? And I just, it's like again, apparently like if something significant in the context that triggered the heartbeat, then it's rarely used to heartbeat and it does that sometimes for people and that just makes it a lot more relatable. Let me look this up on complexity, how OpenClaw works just to see if I'm missing any of the stuff. Luckily, in runtime, how level architecture, there's, oh, we haven't talked much about skills, I suppose, skill hub, the tools and the skill layer, but that's definitely a huge component and there's a huge growing, you know what I love, that half a year ago, like everyone was talking about MCPs and I was like screw MCPs, every MCP would be better as a CLI. And now this stuff doesn't even have MCPs support, I mean it has with asterisk, but not in the core layer and nobody's complaining. So my approach is, if you want to extend the model with more features, you just build the CLI and the model can call the CLI, probably gets it wrong, calls to help menu and then on demand loads into the context what it needs to use to CLI. It just needs a sentence to know that the CLI exists if it's something that the model doesn't know by default. And even for a while, I didn't really care about skills, but skills are actually perfect for that because they boil down to a single sentence that explains the skill and then the model loads the skill and that explains the CLI and then the model uses the CLI. Some skills are like raw, but most of the time networks. It's interesting, I'm asking Proplexity, MCP versus Skills because this kind of requires a hot take, that's quite recent because your general view is MCPs are dead-ish. So MCPs is a more structured thing, so if you listen to Proplexity here, MCP is what can I reach? So APIs, they based services files via protocol, so structure protocol of how you communicate with a thing and then skills is more, how should I work, procedures, how style, help or scripts and prompts, often written, a kind of semi-structured natural language, right? And so technically skills could replace MCP if you have a smart enough model. I think the main beauty is that models are really good at calling Unix commands, so if you just add another CLI, that's just another Unix command in the end. And MCPs, that has to be added in training, that's not a very natural thing for the model, it requires a very specific syntax and the biggest thing is not composable, so imagine if I have a service that gives me better data and it gives me the temperature, the average temperature, rain, wind and all the other stuff and I get like this huge blob back as a model, I always have to get the huge blob back, I have to fill my context with that huge blob and then pick what I want. There's no way for the model to naturally filter unless I think about it proactively and add a filtering way into my MCP, but if I would build the same as a CLI and it would give me this huge blob, it could just add a JQ command and filter itself and then only get me what I actually need, or maybe even compose it into a script to do some calculations with the temperature and only give me the exit output and you have no context pollution. Again, you can solve that with sub agents and more charades, but it's just like work around for something that might not be the optimal way. It definitely was good that we had MCPs because it pushed a lot of companies towards building APIs and now I can look at an MCP and just make it into a CLI, but this inherent problem that MCPs by default clutter up your context, plus the fact that most MCPs are not make good in general, make it just not a very useful paradigm. There's some exceptions like a playwright, for example, that requires state and it's actually useful that is an acceptable choice. So playwright used for browser use, which I think is already in OpenClaw is quite incredible, right? You can basically do everything. Most things you could think of using browser use.


---


