---
title: "Build a multimodal, multi-agent with ADK in 37 lines of code"
channel: "Google for Developers"
video_id: "eE_aD5QAgN4"
url: "https://www.youtube.com/watch?v=eE_aD5QAgN4"
duration: "1:17"
published: "2025-04-10"
liked_at: "2025-04-11"
category: "technology"
subcategory: "programming, AI/ML"
tags: ["ADK", "multimodal AI", "multi-agent", "conversational AI", "rapid prototyping", "LLM", "programming", "AI/ML", "voice interaction", "video interaction"]
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-01-29T19:59:25"
---

# Build a multimodal, multi-agent with ADK in 37 lines of code

**Channel**: Google for Developers
**Duration**: 1:17
**Published**: 2025-04-10

[Watch on YouTube](https://www.youtube.com/watch?v=eE_aD5QAgN4)


## Summary

This video demonstrates how to build a multimodal, multi-agent system using the ADK (Agent Development Kit) in just 37 lines of code. The agent can hear the user and talk back, making it a conversational AI assistant.


## Key Takeaways


- ADK is a tool that allows for the creation of multimodal, multi-agent systems in a relatively small amount of code (37 lines in this case)

- The video shows how to define multiple agents with different goals and instructions, and how to expose them using an init file and set the LLM (Large Language Model) authentication

- The resulting agent supports voice and video interaction out of the box, demonstrating the capabilities of the ADK framework




## Topics


- Multimodal AI

- Multi-agent systems

- Agent Development Kit (ADK)

- Conversational AI assistants

- Rapid prototyping of AI applications




## Tags


`ADK` 

`multimodal AI` 

`multi-agent` 

`conversational AI` 

`rapid prototyping` 

`LLM` 

`programming` 

`AI/ML` 

`voice interaction` 

`video interaction`




## Transcripts



### Elevenlabs Api


*Speakers detected: 2*




**Speaker 0** (0.1s): (Upbeat music plays)   I'm   going   to   show   you   how   to   build   a   multi-agent   that   can   hear   you   and   talk   back   to   you   in   less   than   37   lines   of   code.   Ready?   Let's   go.   So,   the   first   two   lines   are   import   statement,   one   for   the   agent   class.   Yes,   we   have   classes.   And   the   other   is   for   the   tools   we   are   going   to   use.   Then   we   have   one   line   to   define   our   LLM.   We   are   using   Gemini   2.5   Pro,   but   you   can   define   any   models   you   like.   Okay,   next   seven   lines,   we   define   a   sub-agent   giving   it   the   model,   a   name,   a   description,   which   is   practically   the   agent   ultimate   goal,   instructions,   tools,   and   let's   make   sure   that   the   agent   doesn't   transfer   control   to   any   other   agents.   All   right.   We   are   already   at   line   14.   (chime sounds)   So   next,   eight   lines   will   define   a   second   agent   with   different   goals   and   instruction.   And   then   11   lines   of   code   for   the   root   agent.   Now,   let's   expose   our   agent   using   an   init   file   and   set   the   LLM   authentication.   And   nice,   37   lines.   Now,   let's   run   the   CLI   command   ADK   web   and   ask   our   agent   a   question.   Help   me   plan   a   camping   trip   in   Colorado.


**Speaker 1** (64.7s): I   can   help   with   that.   What's   your   budget   for   the   weekend?


**Speaker 0** (67.3s): Yes,   our   new   agent   support   voice   and   video   right   out   of   the   box,   all   in   37   lines   of   code.   (chime sounds)   ADK   is   free   and   open   source,   so   go   and   try   out.




---


### Whisper Local



I'm going to show you how to build a multi-agent that can heal you and talk back to you in less than 37 lines of code. Ready? Let's go. So, the first two lines are import statement. One for the agent class, yes, we have classes and the other is for the tools we are going to use. Then, we have one line to define our LLM. We are using Gemini 2.5 Pro, but you can define any models you like. Okay, next several lines with the final sub-agent. Giving it the model, a name, a description, which is practically the agent-ultimate-gold, instructions, tools. And let's make sure that the agent doesn't transfer control to any other agents. All right, we are already a line 14. So, next, A lines will define a second agent with different goals and instructions. And then, 11 lines of code for the root agent. Now, let's dispose of our agent using a neat file and set the LLM authentication. And nice, 37 lines. Now, let's run the CLL command ADKWeb. And ask our agent a question. And we plan a camping trip in Colorado. I can help with that. What's your budget for the weekend? Yes, our new agent support voice and video right out of the box. All in 37 lines of code. ADK is free and open source. So, go and try out.


---


