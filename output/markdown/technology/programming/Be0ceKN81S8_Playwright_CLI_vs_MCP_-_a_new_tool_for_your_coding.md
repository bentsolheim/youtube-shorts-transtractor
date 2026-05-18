---
title: "Playwright CLI vs MCP - a new tool for your coding agent"
channel: "Playwright"
video_id: "Be0ceKN81S8"
url: "https://www.youtube.com/watch?v=Be0ceKN81S8"
duration: "6:12"
published: "2026-02-06"
liked_at: "2026-02-07"
category: "technology"
subcategory: "programming"
tags: ["playwright", "web automation", "cli", "mcp", "coding agent", "token efficiency", "language model", "web scraping", "testing", "development"]
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-02-09T17:56:58"
---

# Playwright CLI vs MCP - a new tool for your coding agent

**Channel**: Playwright
**Duration**: 6:12
**Published**: 2026-02-06

[Watch on YouTube](https://www.youtube.com/watch?v=Be0ceKN81S8)


## Summary

This video compares the Playwright CLI and MCP (Managed Chrome Proxy) tools for web automation, discussing their features, capabilities, and token efficiency for coding agent workflows.


## Key Takeaways


- Playwright CLI is more token-efficient by saving outputs to files instead of sending them to the language model

- Playwright CLI is better suited for coding agent workflows that can leverage the local file system, while MCP works better for more generic agent scenarios

- Playwright CLI exposes more commands and capabilities compared to MCP, which limits certain features to preserve token efficiency




## Topics


- Playwright CLI vs MCP comparison

- Token efficiency and context usage

- Capabilities and use cases for coding agents vs generic agents




## Tags


`playwright` 

`web automation` 

`cli` 

`mcp` 

`coding agent` 

`token efficiency` 

`language model` 

`web scraping` 

`testing` 

`development`




## Transcripts



### Elevenlabs Api


*Speakers detected: 1*




**Speaker 0** (0.4s): Hi,   there.   Let   me   show   you   what   Playwright   CLI   is.   It's   a   new   tool   in   the   Playwright   family.   In   this   video,   we're   gonna   talk   about   what   Playwright   CLI   is.   We'll   compare   it   to   MCP,   give   some   demos,   talk   about   token   efficiency,   uh,   some   capabilities,   and,   uh,   hopefully   you'll   have   a   better   idea   on   which   one   you   should   be   using   in   the   future.   Let   me   start   with   a   demo.   This   is   a   demo   of   the   Playwright   CLI   functionality.   I'm   starting   in   an   empty   folder,   uh,   demo-cli,   and,   uh,   I'm   going   to   install   Playwright   CLI   globally.   It   means   that   it'll   be   available   in   all   the   locations.   And   the   first   thing   I   do,   is   I'm   initializing   my   workspace.   I'm   saying   playwright   cli   install,   which,   uh,   creates   an   empty   folder,   uh,   called   playwright,   uh,   playwright,   and   that's   it.   And   we   are   using   that   to   differentiate   between   different   workspaces   on   your   disk.   Each   of   these   workspaces,   uh,   is   going   to   have   its   own   set   of   browsers   that   it's   gonna   use.   More   about   that   later.   But   I'd   like   to   also   install   some   skills   in   this   workspace.   I'm   calling   install-skills,   and,   uh,   it   installs   a   bunch   of,   uh,   Claude   skills   in   my   workspace.   Let   me   start   Claude   and   give   it   a   task.   I'm   going   to   ask   it   to   open   playwright.dev,   which   is   a   webpage,   search   for   locators,   which   is   just   a   word,   and   check   that   the   doc   is   available   for   each   language.   And,   uh,   by   the   language   we   mean   that   it's   available   for   JavaScript,   Python,   Java,   and   .NET.   And   I'm   also   asking   it   to   take   screenshots   for   each,   uh,   of   the   language   docs.   So,   let's   see   how   it   does   it.   What   we   are   looking   at   is   a   16X,   uh,   time-lapse   of   what   was   happening.   And,   uh,   what   was   happening   is   just   Claude   was   talking   to   a   browser   using   the   CLI   utility.   Let's   see   the   result   is   there.   Let's   look   at   the   context,   which,   uh,   allows   us   to   see   how   much   tokens   we   have   spent,   but   we   won't   stop   here   for   a   long   time,   and   we   are   going   to   proceed   with   the   MCP   version   of   the   same   task.   Um,   let   me   start   Claude.   And   here,   um,   I   see   MCP   server   installed,   Playwright   MCP   is   installed.   No   skills   are   installed   in   this   work   folder,   so   what   I'm   gonna   do   is   I'm   going   to   give   it   exactly   the   same   task.   And   again,   16X   time-lapse,   and,   uh,   it's   done.   Let's   also   open   the   context   stats   here   to   see   how   much   tokens   we   have   consumed.   All   right.   So,   what   we   are   seeing   here   is   that   we   have,   uh,   taken   114,000   tokens   for   this   operation,   which   is   quite   costly.   Let's   compare   this   to   what   we   have   gotten   with   CLI.   And   the   CLI   has   taken   only   26.8   thousand   tokens.   So,   what   we   have   seen   in   the   demo   was   that   MCP   consumed   more   context,   but   why?   Let's   dig   a   little   deeper.   This   is   what   MCP   was   doing.   So   let's   explore   these   two   calls.   First,   it   tried   to   navigate   to   a   page,   and   playwright.dev   is   a   doc   resource   page.   It's   pretty   big.   It   has   a   lot   of   content,   a   lot   of,   uh,   DOM   control   strips,   et-   et   cetera.   And   even   though   Playwright   MCP   is,   uh,   very   efficient   in,   uh,   conveying   only   the   accessibility   snapshot   to   the   LLM,   it   still   replied   with   entirety   of   it,   and   it   all   has   gotten   into   the   context   window.   And   we   can   see   here   that   result   exceeds   the   maximum   amount   of   tokens.   And   after   that,   it   took   a   screenshot.   But   when,   uh,   MCP   is   taking   a   screenshot,   LLM   is,   uh,   asking   it   to   do   so,   so   we   are   replying   with   all   those   bytes   to   the   LLM   itself.   And   again,   the   image   tokens   end   up   in   the   context.   And   in   this   case,   that   wasn't   the   goal.   All   we   wanted   was   to   capture   a   screenshot   and   save   it   on   disk.   Let's   compare   it   to   what   CLI   was   doing.   CLI   said,   "I'd   like   to   go   to   a   location."   And   then   without   even   capturing   a   snapshot   or   reading   a   file   with   a   snapshot   from   the   disk,   which   was   created   as   a   result   of   this   call,   it   immediately   took   a   screenshot   and   saved   it   as   file.   As   a   result,   it   saved   context.   None   of   these,   uh,   tokens   got   into   it   because   LLM   didn't   actually   need   them.   So,   what   CLI   is   doing   is,   uh,   all   of   the   data   that   it   emits,   it   saves   into   files,   and   then   your   coding   agent   is   going   to   make   a   decision   of   whether   it   needs   to   go   to   LLM   or   not.   Let's   talk   about   capabilities.   We   saw   how   MCP   worked,   but   you   will   see   that   MCP   only   used   a   couple   of   dozens   of   commands.   And   that   is   not   because   of,   uh,   we   don't   have   those.   We   do   have   them.   In   fact,   all   the   CLI   capabilities   are   also   present   through   MCP.   We   just   don't   enable   them   by   default   because   they   are   consuming   context.   On   the   other   hand,   in   CLI,   we   don't   have   that   limitation,   so   we   can   expose   all   of   these   commands   and   more.   All   right.   So,   we've   seen,   uh,   the   token   use.   We've   talked   about   capabilities.   Now,   seems   like   it's   a   no-brainer.   You   should   be   using   CLI,   right?   Well,   let's   talk   about   it   a   little   bit.   CLI   is   the   new   tool,   and   it   shines   when   it's   being   used   as   a   part   of   the   coding   agent.   And   the   coding   agent   is,   uh,   your   Claude   code   or   GitHub   Copilot   or   any   other   agent   that   can   edit   files   that   has   access   to   your   workspace.   We   can   be   efficient   there.   We   can   capture   those   snapshots,   save   them   on   disk,   save   those   screenshots   on   disk,   and   let   coding   agent   decide   whether   it   wants   to   read   them   in   full   or   it   wants   to   send   the   entirety   into   the   LLM.   So,   it   becomes   token-efficient   that   way.   So,   CLI   requires   a   coding   agent   to   be   efficient.   Uh,   other   than   that,   it   is   skill-based,   and   you   can   add   knowledge   about   Playwright   and   your   scenarios   into   the   skills,   so   it's   interoperable   with   other   skill-based   tools.   It   also   is   headless   by   default   because   we   assume   that   you're   going   to   run   a   lot   of   background   agents   in   your   coding   agents   with   them.   On   the   other   hand,   MCP   is   going   to   work   with   any   generic   agent.   It's   a   strict   standard,   and   tools   know   what   to   expect,   how   to   call   these   MCP   tools,   what   the   results   are.   But   in   this   case,   everything   is   in   the   hands   of   the   LLM,   so   all   of   the   replies   are   most   likely   going   to   make   their   way   back   into   the   LLM   and   are   potentially   going   to   overwhelm   its   context.   You   can   still   have   multiple   browsers   in   MCP,   no   problem.   And   the   efficiency   of   MCP   can   actually   be   configured.   You   can,   uh,   allow   and   disallow   those   tools   and   see   what   you   need.   It's   a   little   bit   more   manual   in   that   regard.   Also,   historically,   MCP   has   had   it   by   default.   So,   to   recap,   if   you're   using   a   coding   agent,   if   your   tasks   are   coding,   testing,   you're   using   Claude,   GitHub   Copilot,   you   probably   wanna   use   CLI.   On   the   other   hand,   if   you   are   authoring   an   agentic   loop   that   is   performing   certain   tasks   for   your   scenarios,   MCP   is   still   the   way   to   go.   That's   about   it.   Happy   testing.




---


### Whisper Local



Hi there. Let me show you what Playwright CLI is. It's a new tool in the Playwright family. In this video we're going to talk about what Playwright CLI is. We'll compare it to MCP, give some demos, talk about token efficiency, some capabilities, and hopefully you'll have a better idea on which one you should be using in the future. Let me start with the demo. This is a demo of the Playwright CLI functionality. I'm starting in an empty folder, demo CLI, and I'm going to install Playwright CLI globally. It means that it'll be available in all the locations. And the first thing I do is I'm initializing my workspace, I'm seeing Playwright CLI install, which creates an empty folder called Playwright, and that's it. And we are using that to differentiate between different workspaces on your disk. Each of these workspaces is going to have its own set of browsers that it's going to use. More about that later. But I'd like to also install some skills in this workspace. I'm calling install skills, and it installs a bunch of Claude skills in my workspace. Let me start Claude and give it a task. I'm going to ask it to Open Playwright Dev, which is a web page, search for the keyers, which is just a word, and check that the dock is available for each language. And by the language we means that it's available for JavaScript, Python, Java, and botnet. And also asking it to take screenshots for each of the language docs. So let's see how it does it. What we're looking at is 16X time lapse of what was happening. And what was happening is just Claude was talking to a browser using the CLI utility. Let's see, the result is there. Let's look at the context, which allows us to see how much tokens we have spent. But we won't stop here for a long time. We are going to proceed with the MCP version of the same task. Let me start Claude. And here, I see MCP server installed, Playwright MCP is installed. No skills are installed in this folder. So what I'm going to do is I'm going to give it exactly the same task. And again, 16X time lapse, and it's done. Let's also open the context stats here to see how much tokens we have consumed. All right. So what we are seeing here is that we have taken 114,000 tokens for this operation, which is quite costly. Let's compare this to what we have done with CLI. And the CLI has taken only 26.8000 tokens. So what we have seen in the demo was that MCP consumes more context. But why? Let's dig a little deeper. This is what MCP was doing. So let's explore these two calls. First, I tried to navigate to a page. And Playwright Dev is a Docker's or a speech. It's pretty big. It has a lot of content, a lot of DOM controls, chips, et cetera. And even though Playwright MCP is very efficient in conveying only the accessibility snapshot to the LLM, it's still replied with entirety of it, and it all has gotten into the context window. And we can see here that result exceeds the maximum amount of tokens. And after that, it took a screenshot. But when MCP is taking a screenshot, LLM is asking it to do so. So we are replying with all those bytes to the LLM itself. And again, the image tokens end up in the context. And in this case, that wasn't the goal. All we wanted was to capture a screenshot and save it on disk. Let's compare it to what CLI was doing. CLI said, I'd like to go to a location. And then, without even capturing a snapshot, or reading a file with a snapshot from the disk, which was created as a result of this call, it immediately took a screenshot and saved it as file. So it saved context. None of this tokens got into it, because LLM didn't actually need them. So what CLI is doing is all of the data that it emits, it saves into files, and then your coding agent is going to make a decision of whether it needs to go to LLM or not. Let's talk about capabilities. We saw how MCP worked, but you will see that MCP only used a couple of dozens of commands. And that is not because of, we don't have those. We do have them. In fact, all the CLI capabilities are also present through MCP, which just don't enable them by default, because they are consuming context. On the other hand, on CLI, we don't have that limitation, so we can expose all of these commands and more. All right, so we've seen the token use. We've talked about capabilities. Now, seems like it's a no-brainer. You should be using CLI, right? Well, let's talk about it a little bit. CLI is the new tool, and it shines when it's being used as a part of the coding agent. And the coding agent is your plot code, or gear up copilot, or any other agent that can edit files that has access to your workspace. We can be efficient there. We can capture those snapshots, save them on disk, save those screenshots on disk, and let coding agent decide whether it wants to read them in full, or it wants to send the entirety into the LLM. So it becomes token efficient that way. So CLI requires a coding agent to be efficient. Other than that, it's a skill-based, and you can add knowledge about the right and your scenarios into the skills. So it's interoperable with other skill-based tools. It also is headless by default, because we assume that you're going to run a lot of background agents in your coding agents with them. On the other hand, the MCP is going to work with any generic agent. It's a strict standard, and tools know what to expect, how to call these MCP tools, what the results are. But in this case, everything isn't the hands of the LLM, so all of the replies are most likely going to make their way back into the LLM, and are potentially going to overwhelm its context. You can still have multiple browsers in MCP, no problem. And the efficiency of the MCP can actually be configured. You can allow and disallow those tools and see what you need. It's a little bit more manual in that regard. Also, historically, MCP is headed by default. So to recap, if you're using a coding agent, if your tasks are coding, testing, you're using cloud, gira, co-pilot, you probably want to use CLI. On the other hand, if you are authoring an agentic loop that is performing certain tests for your scenarios, MCP is still the way to go. That's about it. Happy testing!


---


