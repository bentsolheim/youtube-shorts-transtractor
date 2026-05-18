---
title: "Playwright Can't Do This... But This MCP Can."
channel: "Augment Code"
video_id: "CYKzGwffWr8"
url: "https://www.youtube.com/watch?v=CYKzGwffWr8"
duration: "4:32"
published: "2025-08-13"
liked_at: "2025-08-15"
category: "technology"
subcategory: "programming, web development"
tags: ["web automation", "MCP Chrome", "Playwright", "Augment Code", "web scraping", "browser automation", "Chrome extension", "task management", "programming tools"]
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-01-29T19:59:21"
---

# Playwright Can't Do This... But This MCP Can.

**Channel**: Augment Code
**Duration**: 4:32
**Published**: 2025-08-13

[Watch on YouTube](https://www.youtube.com/watch?v=CYKzGwffWr8)


## Summary

The video showcases a new MCP (Multi-Channel-Parallel) tool called MCP Chrome by Hangwin, which the creator prefers over Playwright for web automation tasks. The tool provides several features like maintaining original browser session, cross-tab context, and a built-in vector database.


## Key Takeaways


- MCP Chrome by Hangwin is an alternative to Playwright for web automation tasks

- It allows maintaining the original browser session, which is useful for login states and other configurations

- The tool has cross-tab context and a built-in vector database with over 20 additional tools

- The creator demonstrates using the tool with the Augment Code CLI to perform web scraping and report writing tasks




## Topics


- Web automation tools

- Comparison between Playwright and MCP Chrome

- Features and capabilities of MCP Chrome

- Integration of MCP Chrome with Augment Code CLI




## Tags


`web automation` 

`MCP Chrome` 

`Playwright` 

`Augment Code` 

`web scraping` 

`browser automation` 

`Chrome extension` 

`task management` 

`programming tools`




## Transcripts



### Elevenlabs Api


*Speakers detected: 1*




**Speaker 0** (0.1s): So,   this   is   a   new   MCP   tool   I'm   trying   out,   MCP   Chrome   by   Hangwin.   It   has   over   5,000   stars.   And   I   know   a   lot   of   people   use   Playwright   for   their   MCP   browser   use,   but,   um,   I   think   these   Chrome   ones,   there's   a   few   of   them,   I've   tried   a   lot   of   them,   but   this   one   looks   like   it   has   a   lot   of   functionality.   For   instance,   um,   it   keeps   your   original   browser.   This   is   the   main   reason   why   I   use   this   over   Playwright.   Playwright   spawns   a   headless   browser,   which   is   good   in   some   cases,   but   when   you   have   login   states   and   other   configuration   on   your   own   browser   and   you   want   the   agent   to   use   that,   this   becomes   really   handy.   So   you   don't   have   to   keep   doing   authentication   and   stuff.   There's   other   reasons   why   this   is   cool,   like   cross-tab   context.   This   agent   is   actually   able   to   use   multiple   tabs.   Playwright,   I   think,   typically   just   has   one   window.   Um,   it   can   spawn   multiple   windows,   but   there's   no,   like,   true   cross-window,   um,   functionality.   There's   a   built-in   vector   database.   I   haven't   truly   tested   this   yet.   And   20-plus   tools,   including   screenshots,   network   monitoring.   This   one's   pretty   big.   Interactive   operations,   bookmark   management,   browsing   history,   and   20   other   tools.   So   a   lot   of   functionality   packed   into   this   MCP   server.   You   do   have   to   install   the   Chrome   extension   and   the   MPM   thing.   So   I've   got   the   Chrome   extension   here.   It   gives   you   the   MCP   server   config.   Now,   I   did   have   to   change   this   type   from   streamable   HTTP   just   to   HTT-   So,   here   I've   got,   uh,   MCP   config.json   where   I've   just   got   this   one   HTTP   server,   the   Chrome   server   here,   and   we   can   actually   launch   the   augi   CLI   here   with   MCP   config   and   then   the   path.   So   now   it'll   launch,   uh,   augi,   the   Augment   Code   CLI   tool,   with   our   MCP   so   we   can   have   the   agent   have   access   to   everything   that   I   can   do   in   Chrome.   Typically,   the   main   use   case   is   for   web   development.   So   if   you're   coding   web   projects   with   which   many   of   us   are,   instead   of   having,   like,   hard-coded   tests,   you   can   get   the   agent   to   test   stuff   on   the   fly   as   it's   adding   new   features.   It's   super   powerful.   Though   that's   not   what   we're   going   to   be   doing   today.   We're   going   to   do   something   fun.   And   we   have   a   new   task   list   in   Augment   Code.   So   we   can   go   slash   task   and   bring   up   the   task   manager,   press   A   to   add   a   new   task,   go   to   Reddit   and   find   three   posts   on   AI   coding   from   13th   of   August,   and   then   let's   add   a   new   one.   Go   to   x.com   and   find   three   posts   on   AI   coding   on   13th   August,   and   then   finally,   write   a   report   about   the   posts   we   saw   on   notepad.js.org.   So   notepadjs.org   is   a   web   app   where   you   can   just   type   anything   like   a   notepad   here,   as   you   see   on   the   right.   And   now   we   can   just   say,   um,   execute   the   task   list   using   Chrome,   and   now   it   should   use   the   new   Chrome   MCP   we're   testing   out.   You   can   see   it's   also   using   the   new   task   list,   it   started   the   three   tasks,   go   to   Reddit,   go   to   X,   write   a   report.   Um,   starting   with   the   first   task,   here   we   go.   We're   on   Reddit.   Amazing.   I'm   not   touching   anything.   This   is   all   the   augi   agent,   uh,   piloting   the   Chrome   MCP.   Okay,   it's   found   three   posts.   It's   trying   to   scroll.   I've   had...   Okay,   so   one   issue   I've   had   with   every   single   MCP   tool   that   uses   Chrome   is   they   cannot   scroll   down   on   Reddit   or   x.com.   I'm   not   sure   what   the   issue   is,   but   one   great   thing   is   these   are   all   open   source.   So   I   can   go   into   it,   find   the   issue,   hopefully   submit   a   PR   or   run   my   own   version   that   has   the   fix.   Here   we   go.   Now   we're   on   x.com   Okay,   here   we   go.   Now   it's   got   three   posts   on   X   that   it's   found.   So   it   looks   like   it's   updating   the   second   task.   Now   we're   in   Notepad   and   hopefully,   we   will   see   it   write   the   report   that   I   wanted   right   here.   There   we   go.   There's   our   report.   AI   coding   post   report,   August   13th,   2025.   And   we   got   the   three   Reddit   posts   and   the   three   x.com   posts.   Amazing.   And   that,   yeah,   that   was   all   done   with   the   Chrome   MCP   and   augi   CLI.   You   also   got   to   see   the   new   task   list   task   manager   in   augi   CLI,   which   was   shipped   today,   actually,   August   fif-   August   thir-   did   I   say   15th?   August   13th.   Yeah.   Hope   you   enjoyed   it.




---


### Whisper Local



So this is a new mcp tool I'm trying out mcp chrome by hangwin it has over 5,000 stars and I know a lot of people use playwright for their mcp browser use but I think these chrome ones as a few of them I've tried a lot of them but this one looks like it has a lot of functionality for instance it keeps your original browser this is the main reason why I use this over playwright playwright spawns a headless browser which is good in some cases but when you have login states and other configuration on your own browser and you want the agent to use that this becomes really handy so you don't have to keep doing authentication and stuff there's other reasons why this is cool like cross tab context this agent is actually able to use multiple tabs playwright I think typically just has one window it can spawn multiple windows but there's no like true cross window functionality there's a built-in vector database I haven't truly tested this yet and 20 plus tools including screenshots network monitoring this one's pretty big interactive operations bookmark management browsing history and 20 other tools so a lot of functionality packed into this mcp server you do have to install the chrome extension and the mpm thing so I got the chrome extension here it gives you the mcp server config now I did have to change this type from streamable hgtp just to hgtp so here I've got mcp config dot json where I've just got this one hgtp server the chrome server here and we can actually launch the augy CLI here with mcp config and then the puff so now it'll launch augy the augment code CLI tool with our mcp so we can have the agent have access to everything that I can do in chrome typically the main use case is for web development so if you're coding web projects with which many of us are instead of having like hard coded tests you can get the agent to test off on the fly as it's adding new features it's super powerful though that's not where we're going to be doing today we're going to do something fun and we have a new task list in augment code so we can go slash task and bring up the task manager press eight add a new task go to reddit and find three posts on AI coding from 13th of august and then let's add a new one go to x.com and find three posts on AI coding on 13th august and then finally write a report about the posts we saw on notepad.js.org so notepad.js.org is a web app where you can just type anything like a notepad here as you see on the right and now we can just say execute the task list using chrome and now it should use the new chrome mcp we're testing out you see it's also using the new task list it started the three tasks go to reddit go to x write a report starting with the first task here we go we're on reddit amazing I'm not touching anything this is all the ogie agent piloting the chrome mcp okay it's found three posts it's trying to scroll I've had okay so one issue I've had with every single mcp tool that uses chrome is they cannot scroll down on reddit or x.com I'm not sure what the issue is but one great thing is these are all open source so I can go into it find the issue hopefully submit a PR or run my own version that has the fix here we go now we're on x.com okay here we go now it's got three posts on x that it's found so looks like it's updating the second task now we're in notepad and hopefully we will see it write the report that I wanted right here there we go there's a report AI coding post report August 13th 2025 and we got the three reddit posts and the three x.com posts amazing and that yeah that was all done with the chrome mcp and the ogie CLI you also go to see the new task list task manager in ogie CLI which was shipped today actually August 15th August 13th yeah hope you can join


---


