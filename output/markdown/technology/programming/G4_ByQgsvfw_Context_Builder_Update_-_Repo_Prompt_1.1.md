---
title: "Context Builder Update - Repo Prompt 1.1"
channel: "Eric Provencher"
video_id: "G4_ByQgsvfw"
url: "https://www.youtube.com/watch?v=G4_ByQgsvfw"
duration: "4:06"
published: "2025-04-07"
liked_at: "2025-04-07"
category: "technology"
subcategory: "programming"
tags: ["code analysis", "language models", "context builder", "repo prompt", "file selection", "presets", "codebase parsing", "token usage", "model performance"]
transcript_sources: ["whisper_local"]
processed_at: "2026-01-29T19:59:26"
---

# Context Builder Update - Repo Prompt 1.1

**Channel**: Eric Provencher
**Duration**: 4:06
**Published**: 2025-04-07

[Watch on YouTube](https://www.youtube.com/watch?v=G4_ByQgsvfw)


## Summary

This video demonstrates the context builder update that shipped with the Repo Prompt 1.1 release. It explains how code maps can provide relevant information to language models to prevent hallucinations, and showcases the dynamic file selection process that scales to large repositories.


## Key Takeaways


- Code maps provide information about constants, properties, methods, and enums in code files to give language models a better understanding of the codebase

- The context builder can dynamically select the most relevant files for a given task, balancing token usage to optimize model performance

- The new presets feature allows users to save and reuse custom file selections for different tasks




## Topics


- Code analysis and parsing

- Language model integration with codebases

- Efficient file selection and context management




## Tags


`code analysis` 

`language models` 

`context builder` 

`repo prompt` 

`file selection` 

`presets` 

`codebase parsing` 

`token usage` 

`model performance`




## Transcripts



### Whisper Local



Hi, my name's Eric, and this is a demo of the context builder update that shipped with repo prompt 1.1. So to understand the context builder, we have to explain code maps, and to unexplained code maps, it's best if I just show you what that looks like. So a code map is a parsing of all of the files in your code base that have supported extensions. So we've got TypeScript and JavaScript and Python in this repo, and we're able to surface all of these, and what this does is it will scan each of these files and extract relevant information like constants, properties, methods, inums, so we've got all kinds of information here that is exposed, and what this does then is that it gives an idea to an LLM of what a class can do, and this helps prevent hallucinations. So previously you're able to include these code maps, and if I go ahead and provide complete, you'll see that we've got 1300 maps included, 42 files selected, so if I remove or go to auto, we'll have one map exposed here, but you'll see the context goes way down. But if I go to head and select everything in the repo, this is up to 2 million tokens, which is just far too much. So I went ahead and generated with Gemini 2.5 a list of all of the files that we might find relevant here. This is still quite a lot, and it's probably still too much for what I need here, so I can go ahead and try this again, and just use a smaller model like Gemini Flash, and I've gone ahead and just reenabled these file size limits. So what this will do is it will take each query to 16,000 tokens, and run through and split it up in parallel, so we're able to split this up into different tasks, and it'll run through and analyze all of the files with their code maps, and analyze how relevant each one is to a given task. So dynamically it will load balance, so the scales to even very large repose, and you'll get a very concise list of files at the end, because each one will surface their list, and at the end there's a refinement step that will let us just get the most relevant files. So traditionally the way to select files in repo prompt is that you know the code base well, and then you pick the files that are relevant, but in this repo I don't know it's super well, so it's actually quite a little bit more work to go ahead and try and find everything. So as you can see here, Gemini surfaced quite a lot of files here, and this is a pretty good list, so this will actually let us get to work. I can hit apply, and then all of the files that we found are selected, and this amounts to just 15,000 tokens. So if your alternative was to include the whole code base, you know you're able to get much more work done with just focusing on this, and you'll get much better model results to the more you clamp down on token use, the better results you'll get. Now what's great with this as well, is that you know we get a little name, this is not super descriptive, but I can save that as a preset here, and this is the models preset. So if I go ahead and deselect everything, and then just go ahead and not save a new preset there, so that's preset one, I can go ahead and go back to models, and then all those files are reselected. So this was a new presets feature we shipped recently, this helps you just keep context so you can build basically all the context you need for the different tasks you're working on, use the AI models do that work for you, set up your presets, then you can hop to work, and you can get and parallel your tasks up, just split them up, and you know use whatever tool you want. So you can either copy, use them and chat your PT or whatever, or head to the chat, and see some of our other videos on how you can do that as well. So that's it, that's the context builder update, and this is still the start. This is the first feature we've shipped on top of CodeMaps, and as you can see, CodeMaps are incredibly valuable, and language support will expand over time. But if you want to see what we support now, you can check out the documentation on the river rom website, and hopefully that gives you some insight into how that works. And if you have questions hop in this corridor, just ping me on Twitter, happy to answer. So hope that helps, and hope you go to try and let me know what you think. All right, cheers.


---


