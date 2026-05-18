---
title: "GitHub Actions are DEAD. (Use Agentic Workflows instead)"
channel: "Better Stack"
video_id: "-DXkF2Q69Jw"
url: "https://www.youtube.com/watch?v=-DXkF2Q69Jw"
duration: "7:07"
published: "2026-02-22"
liked_at: "2026-02-24"
category: "technology"
subcategory: "programming, artificial intelligence"
tags: ["github", "actions", "agentic-workflows", "ci-cd", "automation", "artificial-intelligence", "code-quality", "performance-optimization"]
transcript_sources: ["youtube_auto", "elevenlabs_api", "whisper_local"]
processed_at: "2026-02-25T18:32:01"
---

# GitHub Actions are DEAD. (Use Agentic Workflows instead)

**Channel**: Better Stack
**Duration**: 7:07
**Published**: 2026-02-22

[Watch on YouTube](https://www.youtube.com/watch?v=-DXkF2Q69Jw)


## Summary

The video discusses a new tool called Agentic Workflows from GitHub, which aims to simplify CI/CD pipeline management using natural language programming and AI-powered agents to provide intelligent assistance with tasks like code optimization and documentation updates.


## Key Takeaways


- Agentic Workflows builds on top of the existing GitHub Actions ecosystem, inheriting features like team visibility, secrets management, and auditable permissions

- The AI agents in Agentic Workflows have minimal default permissions and must get explicit approval to perform write operations, providing security guardrails

- Agentic Workflows allows users to describe workflow instructions in plain Markdown, which are then compiled into robust GitHub Actions workflows

- The presenter demonstrates setting up an Agentic Workflow agent to automatically analyze code changes for inefficient algorithms and suggest optimizations




## Topics


- Agentic Workflows

- GitHub Actions

- CI/CD pipeline automation

- AI-powered developer tools

- Code optimization and performance




## Tags


`github` 

`actions` 

`agentic-workflows` 

`ci-cd` 

`automation` 

`artificial-intelligence` 

`code-quality` 

`performance-optimization`




## Transcripts



### Youtube Auto



GitHub just launched a very interesting tool. It's called Agentic Workflows and it aims to simplify the CI/CD pipeline management by providing a way to orchestrate workflows using natural language programming. It's a pretty cool idea and it might just modernize the way we maintain and moderate our repositories. In this video, we'll take a closer look of how GitHub agentic workflows work and I'll show you how to set it up for your own repository. It's going to be a lot of fun. So let's dive into it. So GitHub agentic workflows is a new project by GitHub next and Microsoft research as part of a broader vision they call continuous AI. The goal is to move past dumb automation and into a concept they call productive ambiguity. So the idea is that traditional GitHub actions are deterministic. If X happens, you should do Y. But tasks like triaging a bug, updating documentation, or catching architectural flaws require a touch of judgment. And agentic workflows allow you to describe that judgment in plain markdown and execute on it. But that also means that there need to be some guard rails in place. And that's why it aims to take an actions first approach. Basically, it inherits the entire GitHub actions ecosystem like team visible logs, secrets management, and auditable permissions. So you get the intelligence of an agent with the guard rails of a standard CI/CD pipeline. These agents run with minimal permissions by default, meaning they can analyze your code and suggest improvements, but they can't perform write operations without explicit approval through predefined sanitized pathways. So basically, the idea is to create an AI DevOps assistant, but with the security guard rails around it. And setting it up is super straightforward. You just need to add it using the GitHub CLI extension and you're good to go. The workflow itself happens in a two-step process. You first create a markdown file with the instructions for your agent, then run gh aw compile on that markdown file, and then the system reads your natural language instructions and transforms them into a robust lockdown GitHub actions workflow stored in a designated.lo.yaml file. You then push those changes to your repo and the agent is activated automatically. So let's do a little demo to see how it works in action. Here I have created an empty project and first I'm just going to create a simple Python file with some data variables for now. We'll get back to this file in a moment but for now that's all we need. Now we need to create a GitHub folder and then also a workflows subfolder inside of it. and make sure you follow this naming convention so Agentic Workflows knows where to look when compiling the markdown files. And then let's create a markdown file called agent.m MD. And this file basically consists of two parts. The first part is the header where you specify what permissions this agent will have. And you also need to specify which AI provider you will be using for it. In my case, I will be using C-pilot. And everything after that is just free interpretation. You just use natural language to describe what the agent needs to do. In this demo, I'll create this bigo auditor whose job is to check the code commits, calculate the bigo complexity of any new code, and if it's inefficient, identify and suggest a better way to optimize it, and I will also ask it to display the findings in a markdown formatted table for a quick overview. And now I'll go back to the root directory and run gh aw compile. And if everything is correct, we should get this message saying that we have compiled a new workflow. And if we now look at our file tree, you'll notice that we now have alock.yammo file which was automatically compiled by the script and also a new folder called AW which contains a GitHub actions lock file. So we can now push these changes to our repository. And last thing you should do is set the API key of your chosen AI provider as a secret so Agentic Workflows can access it. In my case, I chose Copilot as the engine. So I'm providing my Copilot GitHub token here. Now that that is all done, I will push all of these changes to GitHub. And at this point, the Agentic workflow should be set and ready to be activated. And since I configured my workflow to be activated on any new pull requests, let's go ahead and make a new pull request to test it out. I will now create a new branch for my repository. And in this new branch, I will add a new function to our main.py file that will search for matching records. But I deliberately wrote this function to have a very inefficient bigo complexity of O of N squared. So if I open a pull request with this code, our agent should identify this function as inefficient and suggest some improvements. So let's try that now. So I've added the code, pushed the changes, and back on GitHub. Let's now open a new pull request. And now you'll notice once I open the request, the Agentic Workflow pipeline will immediately activate and start processing our code changes. And it took the pipeline roughly 3 minutes to finish. And now we see that our big O auditor has indeed identified our function as inefficient. And it gives us a detailed explanation as to why with a well- formatted table like I asked followed by a section where it proposes a better solution. And look at that it even calculates the performance impact we could gain by implementing the optimized solution. So I hope this example shows you how with a minimal setup we can use agentic workflows to put some additional safety checks around our codebase. This is where that productive ambiguity comes into play. We can ask the agent to use its own judgment to solve high-level goals like maintaining code quality and performance. Now, obviously, this is still a research prototype from GitHub next, and you're probably going to run into some latency, and you definitely still need that human in the loop to verify the final checks. But this is a broader vision of continuous AI where we can leverage the power of AI agents to monitor and manage our CI/CD pipelines autonomously. And speaking of self-governing systems, if you're managing production environments, you know that keeping everything running smoothly is a 247 job. That's why I recommend checking out Better Stack because we've recently launched our own AI S sur that helps you handle on call incidents while you sleep so you can stop chasing fires and focus on actually shipping code. So, there you have it, folks. If you found this video useful and informative, let me know by clicking that like button underneath the video. And don't forget to subscribe to our channel. This has been Andress from Better Stack and I will see you in the next videos. [music] [music]


---


### Elevenlabs Api


*Speakers detected: 1*




**Speaker 0** (0.3s): (GitHub sound effect)   Agentic   Workflows   is   a   new   project   by   GitHub   Next   and   Microsoft   Research   as   part   of   a   broader   vision   they   call   Continuous   AI.   The   goal   is   to   move   past   dumb   automation   and   into   a   concept   they   call   productive   ambiguity.   So   the   idea   is   that   traditional   GitHub   actions   are   deterministic.   If   X   happens,   you   should   do   Y.   But   tasks   like   triaging   (Git sound effect)   a   bug,   updating   documentation,   or   catching   architectural   flaws   require   a   touch   of   judgment,   and   Agentic   Workflows   allow   you   to   describe   that   judgment   in   plain   Markdown   and   execute   on   it.   But   that   also   means   that   there   need   to   be   some   guardrails   in   place,   and   that's   why   it   aims   to   take   an   actions-first   approach.   Basically,   it   inherits   the   entire   GitHub   Actions   ecosystem,   like   team-visible   logs,   secrets   management,   and   auditable   permissions.   So   you   get   the   intelligence   of   an   agent   with   the   guardrails   of   a   standard   CI/CD   pipeline.   These   agents   run   with   minimal   permissions   by   default,   meaning   they   can   analyze   your   code   and   suggest   improvements,   but   they   can't   perform   write   operations   without   explicit   approval   through   predefined   sanitized   pathways.   So   basically,   the   idea   is   to   create   an   AI   DevOps   assistant,   but   with   the   security   guardrails   around   it.   And   setting   it   up   is   super   straightforward.   You   just   need   to   add   it   using   the   GitHub   CLI   extension,   and   you're   good   to   go.   The   workflow   itself   happens   in   a   two-step   process.   You   first   create   a   Markdown   file   with   the   instructions   for   your   agent,   then   run   gh   aw   compile   on   that   Markdown   file,   and   then   the   system   reads   your   natural   language   instructions   and   transforms   them   into   a   robust,   locked-down   GitHub   Actions   workflow   stored   in   a   designated   .lock.yml   file.   You   then   push   those   changes   to   your   repo,   and   the   agent   is   activated   automatically.   So   let's   do   a   little   demo   to   see   how   it   works   in   action.   Here   I   have   created   an   empty   project,   and   first   I'm   just   going   to   create   a   simple   Python   file   with   some   data   variables   for   now.   We'll   get   back   to   this   file   in   a   moment,   but   for   now   that's   all   we   need.   Now   we   need   to   create   a   .github   folder   and   then   also   a   workflows   sub-folder   inside   of   it.   And   make   sure   you   follow   this   naming   convention   so   Agentic   Workflows   knows   where   to   look   when   compiling   the   Markdown   files.   And   then   let's   create   a   Markdown   file   called   agent.md,   and   this   file   basically   consists   of   two   parts.   The   first   part   is   the   header   where   you   specify   what   permissions   this   agent   will   have,   and   you   also   need   to   specify   which   AI   provider   you   will   be   using   for   it.   In   my   case,   I   will   be   using   Copilot.   And   everything   after   that   is   just   free   interpretation.   You   just   use   natural   language   to   describe   what   the   agent   needs   to   do.   In   this   demo,   I'll   create   this   Big   O   Auditor   whose   job   is   to   check   the   code   commits,   calculate   the   big   O   complexity   of   any   new   code,   and   if   it's   inefficient,   identify   and   suggest   a   better   way   to   optimize   it.   And   I   will   also   ask   it   to   display   the   findings   in   a   Markdown   formatted   table   for   a   quick   overview.   And   now   I'll   go   back   to   the   root   directory   and   run   gh   aw   compile,   and   if   everything   is   correct,   we   should   get   this   message   saying   that   we   have   compiled   a   new   workflow.   And   if   we   now   look   at   our   file   tree,   you'll   notice   that   we   now   have   a   .log.yml   file,   which   was   automatically   compiled   by   the   script,   and   also   a   new   folder   called   AW,   which   contains   a   GitHub   Actions   lock   file.   So   we   can   now   push   these   changes   to   our   repository.   And   last   thing   you   should   do   is   set   the   API   key   of   your   chosen   AI   provider   as   a   secret   so   Agentic   Workflows   can   access   it.   In   my   case,   I   chose   Copilot   as   the   engine,   so   I'm   providing   my   Copilot   GitHub   token   here.   Now   that   that   is   all   done,   I   will   push   all   of   these   changes   to   GitHub,   and   at   this   point,   the   Agentic   Workflow   should   be   set   and   ready   to   be   activated.   And   since   I   configured   my   workflow   to   be   activated   on   any   new   pull   requests,   let's   go   ahead   and   make   a   new   pull   request   to   test   it   out.   I   will   now   create   a   new   branch   for   my   repository,   and   in   this   new   branch,   I   will   add   a   new   function   to   our   main.py   file   that   will   search   for   matching   records.   But   I   deliberately   wrote   this   function   to   have   a   very   inefficient   big   O   complexity   of   O   of   N   squared.   So   if   I   open   a   pull   request   with   this   code,   our   agent   should   identify   this   function   as   inefficient   and   suggest   some   improvements.   So   let's   try   that   now.   So   I've   added   the   code,   pushed   the   changes,   and   back   on   GitHub,   let's   now   open   a   new   pull   request.   And   now   you'll   notice   once   I   open   the   request,   the   Agentic   Workflow   Pipeline   will   immediately   activate   and   start   processing   our   code   changes.   And   it   took   the   pipeline   roughly   three   minutes   to   finish,   and   now   we   see   that   our   Big   O   Auditor   has   indeed   identified   our   function   as   inefficient,   and   it   gives   us   a   detailed   explanation   as   to   why   with   a   well-formatted   table   like   I   asked,   followed   by   a   section   where   it   proposes   a   better   solution.   And   look   at   that,   it   even   calculates   the   performance   impact   we   could   gain   by   implementing   the   optimized   solution.   So   I   hope   this   example   shows   you   how   with   a   minimal   setup   we   can   use   Agentic   Workflows   to   put   some   additional   safety   checks   around   our   code   base.   This   is   where   that   productive   ambiguity   comes   into   play.   We   can   ask   the   agent   to   use   its   own   judgment   to   solve   high-level   goals   like   maintaining   code   quality   and   performance.   Now   obviously,   this   is   still   a   research   prototype   from   GitHub   Next,   and   you're   probably   going   to   run   into   some   latency,   and   you   definitely   still   need   that   human   in   the   loop   to   verify   the   final   checks.   But   this   is   a   broader   vision   of   Continuous   AI,   where   we   can   leverage   the   power   of   AI   agents   to   monitor   and   manage   our   CI/CD   pipelines   autonomously.   And   speaking   of   self-governing   systems,   if   you're   managing   production   environments,   you   know   that   keeping   everything   running   smoothly   is   a   24/7   job.   That's   why   I   recommend   checking   out   BetterStack,   because   we've   recently   launched   our   own   AI   SRE   that   helps   you   handle   on-call   incidents   while   you   sleep   so   you   can   stop   chasing   fires   and   focus   on   actually   shipping   code.   So   there   you   have   it,   folks.   If   you   found   this   video   useful   and   informative,   let   me   know   by   clicking   that   like   button   underneath   the   video,   and   don't   forget   to   subscribe   to   our   channel.   This   has   been   Andris   from   BetterStack,   and   I   will   see   you   in   the   next   videos.   (upbeat music)




---


### Whisper Local



GitHub just launched a very interesting tool. It's called Agentec Workflows and it aims to simplify the CICD pipeline management by providing a way to orchestrate workflows using natural language programming. It's a pretty cool idea and it might just modernize the way we maintain and moderate our repository. In this video we'll take a closer look of how GitHub Agentec Workflows work and I'll show you how to set it up for your own repository. It's going to be a lot of fun so let's dive into it. So GitHub Agentec Workflows is a new project by GitHub Next and Microsoft Research. As part of a broader vision they call continuous AI. The goal is to move past dumb automation and into a concept they call productive ambiguity. So the idea is that traditional GitHub actions are deterministic. If x happens you should do but tasks like triaging a bug, updating documentation or catching architectural flaws require a touch of judgment. And Agentec Workflows allow you to describe that judgment in plain markdown and execute on it. But that also means that there need to be some guardrails in place and that's why it aims to take an actions first approach. Basically it inherits the entire GitHub actions ecosystem like team visible logs, secrets management and auditable permissions. So you get the intelligence of an agent with the guardrails of a standard CICD pipeline. These agents run with minimal permissions by default meaning they can analyze your code and suggest improvements but they can't perform right operations without explicit approval through predefined sanitized pathways. So basically the idea is to create an AI DevOps assistant but with the security guardrails around it. And setting it up is super straightforward. You just need to add it using the GitHub CLI extension and you're good to go. The workflow itself happens in a two-step process. You first create a markdown file with the instructions for your agent then run GHAW compile on that markdown file and then the system reads your natural language instructions and transforms them into a robust lockdown GitHub actions workflow stored in a designated .log.yaml file. You then push those changes to your repo and the agent is activated automatically. So let's do a little demo to see how it works in action. Here I have created an empty project and first I'm just going to create a simple Python file with some data variables for now. We'll get back to this file in a moment but for now that's all we need. Now we need to create a .github folder and then also a workflows subfolder inside of it. And make sure you follow this naming convention so agent workflows knows where to look when compiling the markdown files. And then let's create a markdown file called agent.md and this file basically consists of two parts. The first part is the header where you specify what permissions this agent will have and you also need to specify which AI provider you will be using for it. In my case I will be using co-pilot. And everything after that is just free interpretation. You just use natural language to describe what the agent needs to do. In this demo I'll create this bigo auditor whose job is to check the code commits, calculate the bigo complexity of any new code and if it's inefficient identify and suggest a better way to optimize it. And I will also ask it to display the findings in a markdown form at a table for a quick overview. And now I'll go back to the root directory and run ghaw compile. And if everything is correct we should get this message saying that we have compiled a new workflow. And if we now look at our file tree you'll notice that we now have a dot lock dot YAML file which was automatically compiled by the script and also a new folder called AW which contains a github actions log file. So we can now push these changes to our repository. And last thing you should do is set the API key of your chosen AI provider as a secret so agent workflows can access it. In my case I chose co-pilot as the engine so I'm providing my co-pilot github token here. Now that that is all done I will push all of these changes to github and at this point the agent workflow should be set and ready to be activated. And since I configured my workflow to be activated on any new pull requests let's go ahead and make a new pull request to test it out. I will now create a new branch for my repository and in this new branch I will add a new function to our main dot py file that will search for matching records. But I deliberately wrote this function to have a very inefficient big old complexity of O of N squared. So if I open a pull request with this code our agent should identify this function as inefficient and suggest some improvements. So let's try that now. So I've added the code, pushed the changes and back on github let's now open a new pull request. And now you'll notice once I open the request the agentic workflow pipeline will immediately activate and start processing our code changes. And it took the pipeline roughly three minutes to finish. And now we see that our big old auditor has indeed identified our function as inefficient and it gives us a detailed explanation as to why with a well formatted table like I asked followed by a section where it proposes a better solution. And look at that it even calculates the performance impact we could gain by implementing the optimized solution. So I hope this example shows you how with a minimal setup we can use agentic workflows to put some additional safety checks around our code base. This is where that productive ambiguity comes into play. We can ask the agent to use its own judgment to solve high level goals like maintaining cold quality and performance. Now obviously this is still a research prototype from github next and you're probably going to run into some latency and you definitely still need that human in the loop to verify the final checks. But this is a broader vision of continuous AI where we can leverage the power of AI agents to monitor and manage our CICD pipelines autonomously. And speaking of self-governing systems if you're managing production environments you know that keeping everything running smoothly is a 24-7 job. That's why I recommend checking out a better stack because we've recently launched our own AI SRE that helps you handle on call incidents while you sleep so you can stop chasing fires and focus on actually shipping code. So there you have it folks. If you found this video useful and informative let me know by clicking that like button underneath the video and don't forget to subscribe to our channel. This has been Andres from BetterStack and I will see you in the next videos.


---


