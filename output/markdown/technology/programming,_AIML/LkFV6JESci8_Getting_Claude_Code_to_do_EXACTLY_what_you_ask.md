---
title: "Getting Claude Code to do EXACTLY what you ask"
channel: "Making AI Agents"
video_id: "LkFV6JESci8"
url: "https://www.youtube.com/watch?v=LkFV6JESci8"
duration: "5:59"
published: "2025-07-02"
liked_at: "2025-07-03"
category: "technology"
subcategory: "programming, AI/ML"
tags: ["Claude Code", "AI coding assistant", "programming best practices", "coding standards", "AI safety", "AI control", "hooks", "TypeScript", "Bun", "npm", "pnpm", "Yarn"]
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-01-29T19:59:23"
---

# Getting Claude Code to do EXACTLY what you ask

**Channel**: Making AI Agents
**Duration**: 5:59
**Published**: 2025-07-02

[Watch on YouTube](https://www.youtube.com/watch?v=LkFV6JESci8)


## Summary

The video discusses a new feature in Claude Code, a coding agent, called "hooks" which allow users to create guardrails and safety nets to control how the agent performs certain tasks, such as enforcing the use of specific tools like Bun instead of npm.


## Key Takeaways


- Claude Code's new "hooks" feature allows users to create rules and constraints that the AI agent must follow when performing coding tasks

- The hooks feature can be used to enforce standards and best practices, such as requiring the use of certain tools or libraries

- The hooks feature provides a level of control and consistency that is difficult to achieve with traditional rules or guidelines

- The hooks feature is seen as potentially more powerful and useful than Claude Code's existing MCP (Manychat Persona) functionality




## Topics


- Controlling AI coding agents

- Enforcing programming best practices and standards

- Implementing guardrails and safety nets for AI-assisted coding

- Advantages of the "hooks" feature in Claude Code




## Tags


`Claude Code` 

`AI coding assistant` 

`programming best practices` 

`coding standards` 

`AI safety` 

`AI control` 

`hooks` 

`TypeScript` 

`Bun` 

`npm` 

`pnpm` 

`Yarn`




## Transcripts



### Elevenlabs Api


*Speakers detected: 1*




**Speaker 0** (1.2s): Hi,   there.   I'm   Julian,   and   I'm   going   to   talk   today   about   a   feature   in   Claude   Code,   a   coding   agent   that   has   become   very   popular   recently.   The   feature   I'm   going   to   be   talking   about   is,   I   think,   potentially   more   useful   than   MCP,   which   I   think   is   saying   something.   Day-to-day,   a   lot   of   people   are   excited   about   MCP   that   not   really   sure   how   much   is   practically   applicable.   Anyway,   here's   the   real   problem.   How   do   you   keep   a   bridle   on   this   wild   horse   that   we're   unleashing   on   our   code   base?   And   you   can   have   rules,   and   they're   good,   but   they're   kind   of   more   like   suggestions.   So   the   feature   I'm   going   to   be   talking   about   is   hooks,   and   basically,   with   hooks,   you   can   have   a   series   of   guardrails   or   safety   nets   that   can   guide   how   the   agent   does   things.   I   will   show   you   a   very   specific   problem   I   have.   So   I   have,   when   I   create   TypeScript   node   projects,   I   always   want   to   use   Bun   instead   of   npm   or   pnpm   or   Yarn.   And   y-   I   had   a   rule   in   the   past   in   the   claude.md   file   or   the   rules   files   that   say   use   Bun,   but   somehow,   it   kind   of   sneaks   in   there,   the   odd   npm   command,   and   there   are   some   nuances   that   mean   that   that's   just   confusing   and   difficult   and   actually   often   can   cause   failures.   So   I   want   it   to   be   consistent.   So   how   do   you   do   that?   Well,   let's   go   to   the   big   game,   like   what   happens   and,   and   the   old   way   and   what   happens   in   the   new   shiny   way.   So   here's   a   new   project.   I'm   just   gonna   run   Claude   here,   and   I'm   just   gonna   ask   it   create   a   node   project.   Okay.   Very   simple.   And   what's   it   gonna   do?   It's   going   to   use   collectively   what   is   the   most   common   response   to   that,   which   is   npm   as   you   can   see,   uh,   in   a   second.   There   you   go,   npm   init   -y.   There   it   is,   right?   So   it's   trying   to   run   that   command,   and   that   makes   sense,   but   actually,   npm   is   kind   of   out   of   date.   I   want   to   use   Bun.   So   in   this   magic   new   shiny   project,   let's   see   what   happens.   I'm   going   to   do   exactly   the   same   thing,   and   I'm   actually   going   to,   just   to   be   really   clear,   I'm   gonna   copy   and   paste   this   exact   command   into   this   other   project,   which   I've   called   awesome-claude-hooks,   uh,   public   repo   where   e-   we   could   potentially   have   a   shared   repository   of   useful   things   that   people   can   do.   So   create   a   node   project.   What's   gonna   happen   in   this   magic   project?   Okay.   What's   it   doing?   Drum   roll.   To-dos...   Oh,   okay.   What   did   it   do?   It   said   it   tried   running   npm,   but   it,   uh,   it   actually   bounced   back   and   said   there's   a   hook   called   bundler.   It   says,   "NPM   is   not   allowed   in   this   project.   Please   use   Bun   instead."   Okay.   And   then   it   says,   "Bun   init."   Amazing.   This   is   really   exciting.   If   you   think   about   the   consequences   of   this,   it's   really   quite   profound.   Uh,   so   that's   really   the   most   interesting   part.   I'm   now   going   to   slide   to   part   two   of   this   where   I'll   dig   into   a   little   bit   of   the   how.   Okay.   Um,   the   how   is   there   is   a   configuration   in   .claude   called   settings   which   says   we've   got   a   pre-tool   use.   I'm   gonna   zoom   this   up   now   and   see.   I   can   hide   all   these   things   away   a   bit,   and   we   can   have   a   look   more   at   the   code.   And   we've,   we've   got   a   command   called   bundler   standard,   and,   uh,   so   bundler   standard,   it's,   it's,   um,   a   type-   TypeScript,   um,   command.   And   we   have,   um,   a   command   where   it   basically   looks   for   certain   commands,   and   then   it   then   comes   up   with   alternate   suggestions.   And   this   particular   script,   which   we   don't   need   to   go   into   too   much,   basically   identifies   there's   a   whole   suite   of   alternate   subcommands   that   are   exactly   the   same,   and   it   does   those.   But   specifically,   the,   the   most   important   thing   here   is   that   it's   returning   exit   code   2.   That   means   send   this   as   an   error   to   Claude,   and   then   it'll   actually   look   for   the   or-   look   at   the   error   message,   and   it'll   say,   "Oh,   okay,   yeah,   that's   the   alternative,"   and   it   tries   it.   And   there   we   go.   That's   the   alternative.   So   the   old   way,   sad   face,   npm.   New   way,   shiny,   Bun.   Guaranteed.   In   the   world   of   AI   agents   and   language   models,   guarantees   are   few   and   far   between.   So   that's   why,   to   recap,   I   think   that   Claude   hooks   are   potentially   more   significant   than   MCP,   eh,   sufficiently   so   that   I   expect   pretty   much   every   other   tool   to   quickly   scramble   and   add   their   own   hooks   as   well.   So   the   Anthropic   guys   are   really   innovative   because   they're   the   ones   that   came   out   with   MCP,   and   they've   come   up   with   this.   These   are   not   radical,   radical   ideas,   but   in   the   context   of   language   models   and   in   terms   of   what   it   enables,   as   you   can   see,   this   is   significant.   Can   you   imagine   all   the   possibilities?   Testing   standards,   architecture   standards,   'cause   there's,   this   is   pre-tool   use,   but   there's   also   post-tool   use   and   other   things   as   well.   I'll   be   sharing   more   about   this   kind   of   stuff   in   future,   but   for   now   enjoy   that   exciting   new   journey.   Have   a   look   at   that   repo   called   awesome-claude-hooks,   I   think   it's   called,   and,   uh,   happy   AI   coding,   or   at   least   on   you,   happy   giving   a   coding   agent   instructions   to   code   for   you.   All   right,   until   next   time




---


### Whisper Local



Hi there, I'm Julian and I'm going to talk today about feature in Claude Code, a coding agent that has become very popular recently. The feature I'm going to be talking about is I think potentially more useful than MCP, which I think is saying something, day-to-day, a lot of people are excited about MCP that it's not really sure how much is practically applicable anyway. Is the real problem? How do you keep a bridal on this wild horse that we're unleashing on our code base? And you can have rules and they're good, but they're kind of more like suggestions. So the feature I'm going to be talking about is hooks. And basically with hooks, you can have a series of guard rails or safety nets that can guide how the agent does things. I'll show you a very specific problem I have. So I have, when I create TypeScript node projects, I always want to use bun instead of NPM or PNPM or Yarn. And I had a rule in the past in the Claude.md file, other rules files that say, use bun. But somehow it kind of sneaks in there, the odd NPM command. And there are some nuances that mean that it's just confusing and difficult and actually often can cause failures. So I wanted to be consistent, so how do you do that? Well, let's go to the big game like what happens and the old way and what happens in the new shiny way. So here's a new project, I'm just going to run Claude here and I'm just going to ask it to create a node project, okay, very simple. And what's it going to do? It's going to use collectively what is the most common response to that, which is NPM. As you can see, in a second, there you go, NPM and net dash Y, there it goes, right? So it's trying to run that command and it makes sense. But actually NPM is kind of out of date. I want to use bun. So in this magic new shiny project, let's see what happens. I'm going to do exactly the same thing. And I'm actually going to just to be really clear, I'm going to copy and paste this exact command into this other project, which are called awesome Claude hooks, public repo, where we could potentially have a shared repository of useful things that people can do. So create a node project, what's going to happen in this magic project, okay? What's it doing from role to do is, okay, what did it do? It's sad, it tried running NPM, but it actually bounced back and said there's a hook called bundles as NPM is not allowed in this project, please use bun instead, okay? And then it says bun and net. Amazing. This is really exciting. If you think about the consequences of this is really quite profound. So that's really the most interesting part. I'm now going to slide to part two of this where I'll dig into a little bit of the how, okay? The how is, there is a configuration in dot Claude called settings, which says we've got a pre-tool use, so I'm going to zoom this up now, I can see, I can hide all these things in the web, and I can have a look more of the code. And we've got a command called bundless standard. And so bundless standard, it's a type, type script command. And we have a command where it basically looks for certain commands, and then it then comes up with alternate suggestions. And this particular script, which we don't need to go to too much, basically identifies as a whole suite of alternate sub-commands that exactly the same in it does those. But specifically, the most important thing here is that it's returning exit code two. That means send this as an error to Claude, and then it'll actually look for you, look at the error message, and it'll say, oh, okay, yeah, that's the alternative. And it tries it. And there we go. That's the alternative. The old way, sad face in PM, new way, shiny, bun, guaranteed. In the world of AI agents and language models, guarantees a few and far between. So that's why to recap, I think that Proud Hooks are potentially more significant than MCP sufficiently so that I expect pretty much every other tool to quickly scramble and add their own hooks as well. So the anthropod guys are really innovative because they're the ones that came out with MCP and they've come up with this. These are not radical, radical ideas, but in the context of language models and in terms of what it enables, as you can see, this is significant. Can you imagine all the possibilities? Testing standards, architecture standards, because this is pre-tool use, but there's also post-tool use and other things as well. I will be sharing more about this kind of stuff in future, but for now, enjoy that exciting new journey. Have a look at that repo called AwesomeClaude Hooks, I think it's called, and happy AI coding or at least on you, happy giving a coding agent instructions to code for you. All right. Until next time.


---


