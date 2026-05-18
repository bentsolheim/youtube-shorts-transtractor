---
title: "From One AI to Any AI: JetBrains rethinks the approach to AI tooling"
channel: "JetBrains"
video_id: "J8fHU4WFd_c"
url: "https://www.youtube.com/watch?v=J8fHU4WFd_c"
duration: "8:40"
published: "2026-04-28"
liked_at: "2026-04-28"
category: "technology"
subcategory: "software development and AI tooling"
tags: ["JetBrains", "AI tooling", "IDE", "software development", "AI models", "open platform", "agent protocol", "Claude", "ChatGPT", "developer tools"]
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-05-02T08:26:46"
---

# From One AI to Any AI: JetBrains rethinks the approach to AI tooling

**Channel**: JetBrains
**Duration**: 8:40
**Published**: 2026-04-28

[Watch on YouTube](https://www.youtube.com/watch?v=J8fHU4WFd_c)


## Summary

JetBrains announces a strategic pivot away from being a single AI provider toward building an open IDE platform that supports multiple AI models and agents. The company acknowledges its previous approach was flawed and is now focusing on giving developers the freedom to choose and integrate their preferred AI tools, models, and subscriptions directly within the IDE.


## Key Takeaways


- JetBrains is shifting from proprietary AI provider to an open platform supporting any AI model (Claude, GPT, Gemini, Codex, etc.)

- Developers can bring their own AI keys/subscriptions and use multiple AI tools seamlessly within the IDE without vendor lock-in

- The company is developing the Agent Client Protocol (ACP) as a standard for agents to work with IDEs, similar to an App Store for coding agents

- Developer accountability and code ownership remain central to JetBrains' philosophy - AI should enhance human developers, not replace their responsibility

- The strategy acknowledges that the AI landscape changes rapidly and developers shouldn't be forced to rebuild workflows when better tools emerge




## Topics


- AI model integration and interoperability

- IDE platform architecture and extensibility

- Developer tooling and software engineering practices

- Vendor lock-in versus open ecosystem trade-offs

- AI agent standardization and the Agent Client Protocol




## Tags


`JetBrains` 

`AI tooling` 

`IDE` 

`software development` 

`AI models` 

`open platform` 

`agent protocol` 

`Claude` 

`ChatGPT` 

`developer tools`




## Transcripts



### Elevenlabs Api


*Speakers detected: 1*




**Speaker 0** (0.4s): We   screwed   up.   This   isn't   an   announcement.   It's   an   explanation   behind   everything   we've   been   shipping   lately.   For   the   past   year,   JetBrains   tried   to   be   your   only   AI   provider.   Classic   vendor   play.   Use   the   models   we   provide,   stay   in   our   world.   Meanwhile,   you   were   out   there   duct-taping   three   different   tools   together   just   to   get   the   work   done.   Here's   what   we're   building   now.   I'm   not   here   to   relitigate   2024.   I'm   here   because   what   we're   building   instead   actually   matters.   Especially   if   you're   tired   of   everyone   telling   you   their   AI   tool   is   the   one   and   that   the   latest   model   release   is   absolutely   going   to   change   everything.   Someone   in   your   Slack   swears   by   one   tool,   some   influencer   says   you're   not   going   to   make   it   if   you   aren't   using   model   X,   while   your   company   just   signed   an   enterprise   deal   so   now   that's   what   you're   supposed   to   use.   And   meanwhile,   you're   just   trying   to   ship   code   and   every   tool   wants   you   to   adapt   your   workflows.   Now,   there's   a   flavor   of   AI   coding   that's   having   a   moment   right   now.   Ship   the   thing,   don't   look   back,   vibes   only.   And   honestly,   that's   sometimes   perfect.   When   the   code   is   disposable,   a   tiny   script,   a   vibe-coded   app,   a   weekend   hack,   something   that   dies   the   moment   the   problem   goes   away.   The   only   thing   that   matters   is   what   you   can   observe.   Skip   tests,   skip   structure,   skip   everything,   fine.   But   most   of   the   code   that   runs   the   world,   it's   the   opposite   of   disposable.   It   has   to   survive,   it   has   to   make   sense   next   month,   it   has   to   be   readable   by   someone   who's   not   you.   It   has   to   perform   under   load,   fail   in   predictable   ways,   and   fit   into   a   larger   system   full   of   constraints   and   trade-offs   and   real   risks.   That's   the   line   we   are   drawing.   Here's   the   thing   nobody   wants   to   admit.   The   AI   model   leaderboard   is   pure   chaos.   Anthropics   winning,   then   OpenAI   drops   something   new,   then   Google,   then   some   startup.   It   changes   every   month.   It's   exhausting.   So   if   you've   gone   all   in   on   one   tool,   if   your   whole   workflow   depends   on   whatever   you   picked   staying   best   in   class   forever,   I   mean,   good   luck   with   that.   And   right   now,   you've   basically   got   two   options.   Option   one,   pick   a   tool,   any   tool,   and   hope   it   stays   good,   lock   yourself   into   the   ecosystem,   their   way   of   doing   things.   Option   two,   don't   pick.   Use   three   different   tools,   different   tasks,   and   spend   half   your   day   being   your   own   integration   layer.   Neither   of   those   options   are   great.   And   in   2024,   JetBrains   AI   did   exactly   that.   It   was   basically   us   saying,   "We're   your   single   AI   provider   now.   Use   our   backend,   pay   our   subscription,   trust   us   to   keep   up   with   the   market."   Which,   in   hindsight,   was   the   wrong   bet.   The   AI   space   moves   too   fast   for   anyone   to   be   the   provider.   We   were   asking   you   to   bet   on   us   winning   a   race   that   doesn't   have   a   finish   line.   So,   we   changed   course,   and   this   is   the   part   I'm   actually   excited   about.   We're   working   towards   a   future   of   software   built   faster   by   developers   who   stay   accountable,   with   tools   that   respect   their   choices.   Juni   keeps   getting   better,   so   does   Codex,   so   does   everything   else.   You   should   be   able   to   use   whichever   one   you   think   is   best   for   your   job.   That's   why   we're   building   the   IDE   to   be   the   place   where   all   those   tools   come   together.   Juni,   Claude,   Gemini,   Codex,   GPT,   Groq,   Heavy-Tiers   Coding   Agent   3000,   your   company's   internal   model.   And   it   just   works,   inside   the   IDE   you   love.   Practically   speaking,   that   means   bring   your   own   key   or   subscription.   Your   company   already   has   an   Anthropic   contract?   Use   it.   You've   got   OpenAI   credits   sitting   around?   Use   those   or   just   use   your   OpenAI   subscription.   We   will   overflow   it.   Done.   Okay,   but   if   we're   an   open   system   for   everyone,   what   are   we   actually   providing?   Why   would   you   use   the   IDE   at   all   instead   of   just   a   terminal   and   whatever   model   you   like?   Here's   the   mental   model   we   are   betting   on.   The   IDE   is   a   toolset.   Agents   are   users   of   that   toolset.   Developers   are   still   the   owners   of   the   work.   That   I   in   IDE,   it   stands   for   integrated.   And   honestly,   it   matters   way   more   in   the   agent   era   than   it   did   in   the   autocomplete   era.   We're   not   building   a   whatever-it-compiles   vending   machine.   We're   building   for   professional   coding   where   you   stay   responsible   for   the   code   base,   whether   a   change   was   typed   by   you,   your   teammate,   or   suggested   by   an   AI.   When   I   say   open   ecosystem,   I   mean   it   practically.   You   want   to   use   Claude?   Great.   Gemini?   Fine.   Codex?   Sure.   Your   company's   internal   model   that   can't   send   code   to   external   servers?   That   works   too.   The   point   is,   it's   your   call.   You   know   your   constraints,   your   preferences,   your   workflow.   We're   not   going   to   pretend   we   know   better.   And   if   you   don't   want   to   choose,   Juni   is   right   there.   We're   shipping   improvements   constantly   and   on   a   lot   of   tasks,   and   we   see   great   benchmark   scores.   But   you   don't   have   to   take   my   word   for   it.   That's   exactly   the   point.   Compare   it   yourself.   And   this   isn't   just   about   chat   models.   It's   agents   too.   We're   working   with   Zed   on   something   called   the   Agent   Client   Protocol,   ACP.   Think   of   it   like   the   App   Store,   but   for   agents.   You   pick   the   agent   and   the   IDE   provides   the   tools.   Everyone   speaks   the   same   language.   That   means   external   coding   agents,   CLI-first   agent,   even   Juni,   which   we're   adding   ACP   support   to.   Same   open   foundation,   and   if   we're   betting   on   the   standard,   our   own   agent   should   be   first   in   line.   And   if   another   agent   works   better   for   you   than   Juni   in   your   code   base,   use   that   one.   You   get   all   the   options.   And   once   an   agent   speaks   ACP,   it   gets   access   to   the   stuff   that   makes   the   ID   actually   useful.   Run   your   tests,   understand   your   project   structure,   access   your   refactoring   tools,   the   stuff   that   turns   the   agentic   loop   into   actual   software   engineering.   Here's   our   heuristics   for   what   done   looks   like.   It's   pretty   simple.   No   red   code,   no   mystery   change,   no,   "Trust   me,   bro."   If   an   agent   touches   20   files,   fine.   That   can   be   a   superpower,   but   the   IDE   has   to   make   it   easy   to   see   what   happened   and   roll   back   fast   if   it's   not   right.The   idea   is   the   safety   net.   Ultimately,   if   the,   it's   the   developer   who's   accountable.   AI   is   going   to   write   a   lot   of   code,   but   the   future   we   want   isn't   code   without   owners.   It's   better   software   built   faster   by   software   developers   who   know   what's   going   on.   Here's   why   this   matters.   The   AI   you're   using   today   probably   won't   be   the   one   you're   using   in   six   months,   maybe   not   even   three.   And   if   your   whole   workflow   is   built   around   one   specific   tool,   you're   stuck.   You   have   to   start   over,   relearn   everything,   reconfigure   everything,   or   you   just   don't   switch   and   you   fall   behind.   Neither   option   is   good   for   you   or   us.   Our   job   is   to   make   switching   effortless.   Vendor   login   would   be   easier.   We're   choosing   the   harder   path   on   purpose.   You,   you   shouldn't   have   to   rebuild   your   workflow   every   time   something   better   comes   along.   The   IDE   should   just   work   with   whatever   you   throw   at   it.   That's   what   we're   building   towards.   Look,   I   know   what   you   might   be   thinking.   "This   sounds   like   JetBrains   couldn't   keep   up,   so   now   they're   calling   themselves   a   platform."   You   can   read   it   that   way.   I'm   not   going   to   pretend   otherwise.   But   here's   what   I   actually   believe.   You   shouldn't   need   permission   from   your   IDE   vendor   to   use   the   AI   tools   you   want.   You   shouldn't   have   to   wait   for   us   to   integrate   something   before   you   can   try   it.   The   best   thing   we   can   do   is   get   out   of   the   way   and   make   the   environment   work   for   you,   not   the   other   way   around.   That's   the   bet   we're   making.   Now,   I   want   to   be   honest   about   where   we   are.   We've   made   real   progress.   Bring   your   own   key   works,   OAuth   for   Codex   is   live.   You   can   log   in   and   just   use   it   with   ChatGPT.   ACP   means   you   can   bring   in   a   lot   of   agents   into   the   IDE   already,   not   just   the   ones   we've   handpicked   and   used   them   without   JetBrains   AI   even.   But   there's   always   more   to   build.   So,   that's   where   we're   headed   next.   OAuth   Flow   for   more   providers,   being   able   to   use   your   existing   subscriptions   directly   instead   of   just   bringing   your   own   key,   making   the   just   log   in   and   go   experience   the   default,   not   the   exception.   On   top   of   that,   we   want   to   provide   a   better   experience   around   MCPs   and   skills.   It's   not   there   yet,   but   the   direction   is   clear.   I   wanted   to   make   this   video   because   honestly,   our   strategy   was   buried   under   feature   announcement.   This   is   us   trying   to   be   transparent   about   the   why   behind   what   we're   building.   And   if   you   think   we're   still   getting   this   wrong,   tell   me   in   the   comments.   We've   been   wrong   before.   Better   course   correct   now.




---


### Whisper Local



We screwed up. This isn't an announcement. It's an explanation behind everything we've been shipping lately. For the past year, JetBrains tried to be your only AI provider. Classic vendor play. Use the models we provide, stay in our world. Meanwhile, you are out there duct-taping three different tools together just to get the work done. Feels what we're building now. I'm not here to really get in 2024. I'm here because what we're building instead actually matters. Especially if you're tired of everyone telling you their AI tool is the one and that the latest model release is absolutely going to change everything. Someone in your slacks wears by one tool, some influencer says you're not going to make it if you aren't using Model X. Well, your company just signed an enterprise deal so now that's what you're supposed to use. Meanwhile, you're just trying to ship code and every tool wants you to adapt your workflows. Now, there's a flavor of AI coding that's having a moment right now. Ship the thing, don't look back, vibes only. And honestly, that's sometimes perfect. When the code is disposable, a tiny script, a vibe-coded app, a weak end tag, something that dies the moment the problem goes away. The only thing that matters is what you can observe. Skip tests, skip structure, skip everything, fine. But most of the code that runs the world, it's the opposite of disposable. It has to survive, it has to make sense next month, it has to be readable by someone who's not you. It has to perform on the load, fail in predictable ways, and fit into a larger system full of constraints and trade-offs, and real risks. That's the line we're drawing. Here's the thing nobody wants to admit. The AI model leaderboard is pure chaos, and tropics winning, then open AI, drop something new, then Google, then some startup, it changes every month. It's exhausting. So if you've gone all in on one tool, if your whole workflow depends on whatever you pick, staying best in class forever, I mean, good luck with that. And right now, you've basically got two options. Outch in one, pick a tool, any tool, and hope it stays good, lock yourself into their ecosystem, their way of doing things. Option two, don't pick. Use three different tools, different tasks, and spend half your day being your own integration layer. Neither of those options are great. And in 2024, JetBrains.i did exactly that. It was basically us saying, we're your single AI provider now. Use our backend, pay our subscription, trust us to keep up with the market, which, in hindsight, was the wrong bet. The AI space moves too fast for anyone to be the provider. We were asking you to bet on us winning a race that doesn't have a finish line. So we changed course, and this is the part I'm actually excited about. We're working towards a future of software built faster by developers who stay accountable with tools that respect their choices. Juni keeps getting better, so does codecs, so does everything else. You should be able to use whichever one you think is best for your job. That's why we're building the IDE to be the place where all those tools come together. Juni, Claude, Gemini, Codex, GPT, Grog, Heavy Tears, Coding Agent 3000, your company's internal model, and it just works. Inside the IDE, you love. Practically speaking, that means bring your own key or subscription. Your company already has an anthropic contract, use it. You've got open AI credit sitting around? Use those, or just use your open AI subscription via OAuth Lock-In. Done. Okay, but if we're an open system for everyone, what are we actually providing? Why would you use the IDE at all instead of just a terminal and whatever model you like? Here's the mental model we're betting on. The IDE is a toolset. Agents are users of that toolset. Developers are still the owners of the work. That I, an IDE, it stands for Integrated. And honestly, it matters way more in the agent era than it did in the autocomplete era. We're not building a whatever it compiles, vending machine. We're building for professional coding, where you stay responsible for the codebase, whether a change was typed by you, your teammate, or suggested by an AI. When I say open ecosystem, I mean it practically. You want to use Claude? Great. Gemini, fine. Codex, sure. Your company's internal model that can't send code to external servers? That works too. The point is, it's your call. You know your constraints, your preferences, your workflow. We're not going to pretend we know better. And if you don't want to choose, June is right there. We're shipping improvements constantly, and on a lot of tasks, and we see great benchmark scores. But you don't have to take my word for it. That's exactly the point. Compare it yourself. And this isn't just about chat models. It's agents too. We're working with Zad on something called the agent client protocol, ACP. Think of it like the App Store. But for agents, you pick the agent, and the IDE provides the tools. Everyone speaks the same language. That means external coding agents, CLI first agent, even June, which we're adding ACP support to, same open foundation, and if we're betting on this standard, our own agent should be first online. And if another agent works better for you than June, in your code base, use that one. You get all the options, and once an agent speaks ACP, it gets access to the stuff that makes the IDE actually useful. Run your tests, understand your project structure, access your refactoring tools, the stuff that turns the agentic loop into actual software engineering. Here's our heuristics for what done looks like. It's pretty simple, no red code, no mystery change, no trust me, bro. If an agent touches 20 files, fine, there can be a superpower. But the IDE has to make it easy to see what happened and roll back fast if it's not right. The IDE is the safety net, ultimately if it's the developer who's accountable. AI is going to write a lot of code, but the future we want isn't code without owners. It's better software, build faster by software developers who know what's going on. Here's why this matters. The AI you're using today probably won't be the one you're using in six months, maybe not even three. And if your whole workflow is built around one specific tool, you're stuck. You have to start over, relearn everything, reconfigure everything. Or you just don't switch. And you fall behind. Needle option is good for you or us. Our job is to make switching effortless. But no login would be easier. We're choosing the harder path on purpose. You shouldn't have to rebuild your workflow every time something better comes along. The IDE should just work with whatever you throw at it. That's what we're building towards. Look, I know what you might be thinking. This sounds like JetBrains couldn't keep up, so now they're calling themselves a platform. You can read it that way. I'm not going to pretend otherwise. But here's what I actually believe. You shouldn't need permission from your IDE vendor to use the AI tools you want. You shouldn't have to wait for us to integrate something before you can try it. The best thing we can do is get out of the way and make the environment work for you. Not the other way around. That's about where we're making. Now, I want to be honest about where we are. We've made real progress. Bring your own key works or for code access live. You can log in and just use it with JetGPT. ACP means you can bring in a lot of agents into the IDE already. Not just the ones we've handpicked and use them without JetBrains AI even. But there's always more to build. So, that's where we're headed next. All else flow for more providers. Being able to use your existing subscriptions directly instead of just bringing your own key. Making the just login and go experience a default. Not the exception. On top of that, we want to provide a better experience around MCPs and skills. It's not there yet, but the direction is clear. I wanted to make this video because honestly, our strategy was buried under feature announcement. This is us trying to be transparent about the why behind what we're building. And if you think we're still getting this wrong, tell me in the comments. We've been wrong before. Better of course correct now.


---


