---
title: "Claude Skills 2.0: How to use Skill Creator to build new Skills"
channel: "Nick Babich"
video_id: "rihf3-mpNG4"
url: "https://www.youtube.com/watch?v=rihf3-mpNG4"
duration: "5:07"
published: "2026-03-08"
liked_at: "2026-03-15"
category: "technology"
subcategory: "programming"
tags: ["claude", "ai", "skills", "skill creator", "programming", "web design", "landing page", "automation", "no-code", "artificial intelligence"]
transcript_sources: ["youtube_auto", "elevenlabs_api", "whisper_local"]
processed_at: "2026-03-15T19:33:37"
---

# Claude Skills 2.0: How to use Skill Creator to build new Skills

**Channel**: Nick Babich
**Duration**: 5:07
**Published**: 2026-03-08

[Watch on YouTube](https://www.youtube.com/watch?v=rihf3-mpNG4)


## Summary

The video demonstrates how to use the Skill Creator feature in the Claude AI assistant to build new skills, including automating the skill creation process, testing the output, and generating a landing page design.


## Key Takeaways


- The Skill Creator is a dedicated skill within Claude that helps automate the process of creating new skills

- The Skill Creator evaluates the quality of the output it produces by writing tests and improving the skill based on the test results

- The Skill Creator can be used to generate complete designs and code for a landing page based on a provided description




## Topics


- Artificial Intelligence

- Skill development

- Automation

- Web design

- Landing page creation




## Tags


`claude` 

`ai` 

`skills` 

`skill creator` 

`programming` 

`web design` 

`landing page` 

`automation` 

`no-code` 

`artificial intelligence`




## Transcripts



### Youtube Auto



Hello, I'm Nick. In this video, I want to show you the new process of creating cloud skills. This process is so powerful that the cloud community has started to call it skills 2.0. But before diving into how Entropic improved the process of creating new skills, let's quickly cover what a cloud skill is. In a nutshell, clo skills are instructions. Skills teach clo how to complete specific task in a repeatable way. When it comes to format, skill is basically a markdown file. This file contains two parts. Front matter between horizontal dash markers that tells Clot when to use the skill and markdown content with a set of actions that clo follows when the skill is invoked. Typically, it's a workflow. And recently added a new meta skill called skill creator. It's a dedicated skill that takes a new skill description and turns it into a very strong and effective skill. The entropic team provides a very detailed summary of how this skill works, but I want to highlight the most important attribute of this skill. I'm talking about its ability to evaluate the quality of output it produces. So, it creates a new skill markdown file based on description you provide. Then, it measures the skill performance by writing tests and improve the original skill markdown file based on results of testing. And next, I want to show you how to use it. I will do it in four simple steps and the first step is install the skill creator. I will use VS code environment with a clo code extension. We are in empty project right now and the clo code extension is open. First I will type a command manage plugins. This will show me the plugins I have. Search for skill creator and click install. CL will allow you to install it for you or per project. If you want to make the skill available for all your projects, you should go with install for you. Let's double check to ensure that everything is in order. Type manage plugins again and you should see the skill creator in this list. I also suggest to submit this prompt. Do you have skill creator available for creating new skills? And if Claude says yes, we can go to the next step. Now we can prompt Claude to create a new skill. I will create a skill for front- end design. My goal is to craft a skill called super landing page that will use a landing page description I provide, clarify it, and turn it into a page that looks like Apple design. All these I will frame in this prompt. Let's submit it. And you can see that cloth is running skill creator to craft this new skill. And the process of creating is fully automated, meaning that we don't have to direct the skill creator to do anything. It will build a new skill for us and it will start by drafting a todo plan with a set of actions it will perform. And one of the steps is to create a test cases to evaluate the newly created skill. The process of skill creation for this type of skill takes around 10 minutes. And at the end of this process, you will see a table that will show you the results of testing. And here you can see the benefits of running tests to improve the super landing page skill. It addit animations and CSS variables. And now we can use a newly created skill. To do that, I will prompt use super landing page to code this page and copy and paste a prompt with a landing page description for a food delivery app. The description will cover the following things. Page layout, text tag, structure, responsive behavior, accessibility, and deliverables. Once I get the complete prompt, I can submit it. So, super landing page skill will do the job. Just like before, we have a to-do list that the skill will go through. And you see that it starts to write code for us. Before showing you the final result of the page it created for us. Let's do three things. First, I want to confirm that skill creator was used to code the super landing page skill. So I will ask load did it use it. Second I can ask load to show what skills I have in my system by submitting a prompt show skills. Finally I can check the markdown file with actual super landing page skill to see what the final skill look like. And as you can see it's very detailed. And here is a design of landing page that the skill generated for us. This has many attributes we typically associate with Apple design, such as minimalism and nice animated effects. Note that the prompt I submitted in step four did not mention Apple's style. Skill creator designed a super landing page skill according to the instructions I provided in the second step. And that's all. Let me know what you think about Skill Creator in the comments. Thank you.


---


### Elevenlabs Api


*Speakers detected: 1*




**Speaker 0** (0.5s): Hello.   I'm   Nick.   In   this   video,   I   want   to   show   you   the   new   process   of   creating   Claude   skills.   This   process   is   so   powerful   that   the   Claude   community   has   started   to   call   it   "Skills   2.0."   But   before   diving   into   how   Anthropic   improved   the   process   of   creating   new   skills,   let's   quickly   cover   what   a   Claude   skill   is.   In   a   nutshell,   Claude   skills   are   instructions.   Skills   teach   Claude   how   to   complete   specific   task   in   a   repeatable   way.   When   it   comes   to   format,   skill   is   basically   a   markdown   file.   This   file   contains   two   parts,   front   matter   between   horizontal   dash   markers   that   tells   Claude   when   to   use   the   skill,   and   markdown   content   with   a   set   of   actions   that   Claude   follows   when   the   skill   is   invoked.   Typically,   it's   a   workflow.   And   Claude   recently   added   a   new   meta-skill   called   "Skill   Creator".   It's   a   dedicated   skill   that   takes   a   new   skill   description   and   turns   it   into   very   strong   and   effective   skill.   The   Anthropic   team   provides   a   very   detailed   summary   of   how   this   skill   works,   but   I   want   to   highlight   the   most   important   attribute   of   this   skill.   I'm   talking   about   its   ability   to   evaluate   the   quality   of   output   it   produces.   So,   it   creates   a   new   skill   markdown   file   based   on   description   you   provide.   Then   it   measures   the   skill   performance   by   running   tests,   and   improve   the   original   skill   markdown   file   based   on   results   of   testing.   And   next,   I   want   to   show   you   how   to   use   it.   I   will   do   it   in   four   simple   steps,   and   the   first   step   is   install   the   Skill   Creator.   I   will   use   VS   Code   environment   with   a   Claude   Code   extension.   We   are   in   empty   project   right   now,   and   the   Claude   Code   extension   is   open.   First,   I   will   type   a   command   "manage   plugins".   This   will   show   me   the   plugins   I   have.   Search   for   "skill   creator"   and   click   "install".   Claude   will   allow   you   to   install   it   for   you   or   per-project.   If   you   want   to   make   the   skill   available   for   all   your   projects,   you   should   go   with   "install   for   you".   Let's   double-check   to   ensure   that   everything   is   in   order.   Type   "manage   plugins"   again,   and   you   should   see   the   Skill   Creator   in   this   list.   I   also   suggest   to   submit   this   prompt:   "Do   you   have   Skill   Creator   available   for   creating   new   skills?"   And   if   Claude   says   yes,   we   can   go   to   the   next   step.   Now,   we   can   prompt   Claude   to   create   a   new   skill.   I   will   create   a   skill   for   front-end   design.   My   goal   is   to   craft   a   skill   called   "Super   Landing   Page"   that   will   use   a   landing   page   description   I   provide,   clarify   it,   and   turn   it   into   a   page   that   looks   like   a   Apple   design.   All   this,   I   will   frame   in   this   prompt.   Let's   submit   it.   And   you   can   see   that   Claude   is   running   Skill   Creator   to   craft   this   new   skill.   And   the   process   of   creating   is   fully   automated,   meaning   that   we   don't   have   to   direct   the   Skill   Creator   to   do   anything.   It   will   build   a   new   skill   for   us,   and   it   will   start   by   drafting   a   to-do   plan   with   a   set   of   actions   it   will   perform.   And   one   of   the   steps   is   to   create   the   test   cases   to   evaluate   the   newly   created   skill.   The   process   of   skill   creation   for   this   type   of   skill   takes   around   10   minutes,   and   at   the   end   of   this   process,   you   will   see   a   table   that   will   show   you   the   results   of   testing.   And   here,   you   can   see   the   benefits   of   running   tests   to   improve   the   Super   Landing   Page   skill.   It   added   animations   and   CSS   variables.   And   now   we   can   use   the   newly   created   skill.   To   do   that,   I   will   prompt   "Use   Super   Landing   Page   to   code   this   page",   and   copy   and   paste   the   prompt   with   the   landing   page   description   for   food   delivery   app.   The   description   will   cover   the   following   things:   page   layout,   tech   stack,   structure,   responsive   behavior,   accessibility,   and   deliverables.   Once   I   get   the   complete   prompt,   I   can   submit   it   so   Super   Landing   Page   skill   will   do   the   job.   Just   like   before,   we   have   a   to-do   list   that   the   skill   will   go   through,   and   you   see   that   it   starts   to   write   code   for   us.   Before   showing   you   the   final   result   of   the   page   it   created   for   us,   let's   do   three   things.   First,   I   want   to   confirm   that   Skill   Creator   was   used   to   code   the   Super   Landing   Page   skill.   So,   I   will   ask   Claude,   "Did   it   use   it?"   Second,   I   can   ask   Claude   to   show   what   skills   I   have   on   my   system   by   submitting   a   prompt   "Show   skills."   Finally,   I   can   check   the   markdown   file   with   the   actual   Super   Landing   Page   skill   to   see   what   the   final   skill   look   like.   And   as   you   can   see,   it's   very   detailed.   And   here   is   a   design   of   landing   page   that   the   skill   generated   for   us.   This   has   many   attributes   we   typically   associate   with   Apple   design,   such   as   minimalism   and   nice   animated   effects.   Note   that   the   prompt   I   submitted   in   step   four   did   not   mention   Apple   style.   Skill   Creator   designed   a   Super   Landing   Page   skill   according   to   the   instructions   I   provided   in   the   second   step.   And   that's   all.   Let   me   know   what   you   think   about   Skill   Creator   in   the   comments.   Thank   you.




---


### Whisper Local



Hello, I'm Nick, and this video I want to show you the new process of creating Cloud Skills. This process is so powerful that the Cloud community has started to call it Skills 2.0. But before diving into how entropic improve the process of creating new skills, let's quickly cover what a Cloud Skill is. In a nutshell, Cloud Skills are instructions. Skills teach Cloud how to complete specific tasks in a repeatable way. When it comes to format, Skill is basically a markdown file. This file contains two parts. Front matter, between horizontal dash markers, the tells Cloud when to use the skill, and mark down content with a set of actions that Cloud follows when the skill is invoked. Typically, it's a workflow. And Cloud recently added a new meta skill, called Skill Creator. It's a dedicated skill that takes a new skill description and turns it into a very strong and effective skill. An entropic team provides a very detailed summary of how this skill works, but I want to highlight the most important attribute of this skill. I'm talking about its ability to evaluate the quality of output it produces. So it creates a new skill markdown file based on the description you provide, then it measures the skill performance by writing tests, and improve the original skill markdown file based on results of testing. And next, I want to show you how to use it. I will do it in four simple steps, and the first step is install the Skill Creator. I will use VS Code environment with the Cloud Code extension. We are in the empty project right now, and the Cloud Code extension is open. First, I will type a command, manage plugins. This will show me the plugins I have. Search for Skill Creator, and click Install. Cloud will allow you to install it for you or per project. If you want to make the skill available for all your projects, you should go with install for you. Let's double check to ensure that everything is in order. Type manage plugins again, and you should see the Skill Creator in this list. I also suggest to submit this prompt, do you have Skill Creator available for creating new skills? And if Cloud says yes, we can go to the next step. Now we can prompt Cloud to create a new skill. I will create a skill for front end design. My goal is to craft a skill called Super Landing Page, that will use a landing page description I provide, clarify it, and turn it into a page that looks like Apple design. All these I will frame in this prompt. Let's submit it. And you can see that Cloud is running Skill Creator to craft this new skill. And the process of creating is fully automated, meaning that we don't have to direct the skill creator to do anything. It will build a new skill for us, and it will start by drafting a 2D plan, with a set of actions it will perform. And one of the steps is to create the test cases to evaluate the newly created skill. The process of skill creation for this type of skill takes around 10 minutes. And at the end of this process you will see a table that will show you the results of testing. And here you can see the benefits of running tests to improve the Super Landing Page skill. Create Edit Animations and CSS variables. And now we can use a newly created skill. To do that I will prompt, use Super Landing Page to code this page. And copy and paste the prompt with the landing page description for a full delivery app. The description will cover the following things, page layout, text stack, structure, responsive behavior, accessibility, and deliverables. Once I get the complete prompt, I can submit it, so Super Landing Page Skill will do the job. Just like before, we have a 2D list that the skill will go through. And you see that it starts to write code for us. Before showing you the final result of the page it created for us, let's do three things. First, I want to confirm that skill creator was used to code the Super Landing Page skill. So I will ask load, did it use it? Second, I can ask load to show what skills I have in my system. By submitting a prompt, show skills. Finally, I can check the markdown file with actual Super Landing Page skill to see what the final skill looks like. And as you can see, it's very detailed. And here is the design of landing page that is skill generated for us. This has many attributes with typically associated with Apple design, such as minimalism and nice, many made of effects. Note that the prompt I submitted in step 4 did not mention Apple's style. Skill creator designed a Super Landing Page skill according to the instructions I provided in the second step. And that's all. Let me know what you think about skill creator in the comments. Thank you.


---


