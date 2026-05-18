---
title: "Microsoft Just Solved Document Ingestion for AI Devs (MarkItDown)"
channel: "Better Stack"
video_id: "9ZaiZzp4XcY"
url: "https://www.youtube.com/watch?v=9ZaiZzp4XcY"
duration: "6:17"
published: "2026-04-22"
liked_at: "2026-04-28"
category: "technology"
subcategory: "AI/ML development tools and libraries"
tags: ["MarkItDown", "document ingestion", "AI development", "Python", "RAG pipelines", "LLM", "Microsoft", "open source", "developer tools", "machine learning"]
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-05-02T08:26:46"
---

# Microsoft Just Solved Document Ingestion for AI Devs (MarkItDown)

**Channel**: Better Stack
**Duration**: 6:17
**Published**: 2026-04-22

[Watch on YouTube](https://www.youtube.com/watch?v=9ZaiZzp4XcY)


## Summary

This video introduces MarkItDown, a Microsoft open-source Python tool that simplifies document ingestion for AI applications by converting messy files (PDFs, Word docs, images, etc.) into clean, structured Markdown. The tool addresses a major pain point in AI development where poor document processing leads to degraded LLM outputs, offering a faster and easier alternative to complex multi-library pipelines.


## Key Takeaways


- MarkItDown solves document ingestion in one line of code, eliminating hours of debugging and fragile multi-library pipelines

- Better inputs directly lead to better AI outputs - the real bottleneck in most AI projects is data processing, not model quality

- MarkItDown produces token-efficient, structured Markdown that preserves document formatting (tables, headings, structure) and supports multiple file types including PDFs, images, audio, and Office documents

- While not perfect for extremely complex or scanned documents, MarkItDown offers the optimal speed-to-reliability tradeoff for most AI workflows

- The tool integrates seamlessly into RAG pipelines, agent systems, and fine-tuning datasets with minimal setup required




## Topics


- Document processing and ingestion for AI/ML

- MarkItDown tool features and capabilities

- RAG (Retrieval-Augmented Generation) pipeline optimization

- Comparison with alternative tools (Pandoc, Unstructured, Docling)

- LLM workflow optimization and best practices




## Tags


`MarkItDown` 

`document ingestion` 

`AI development` 

`Python` 

`RAG pipelines` 

`LLM` 

`Microsoft` 

`open source` 

`developer tools` 

`machine learning`




## Transcripts



### Elevenlabs Api


*Speakers detected: 1*




**Speaker 0** (0.3s): We   spend   way   more   time   processing   documents   than   actually   building   our   AI   apps.   We   connect   multiple   libraries,   finally   get   a   PDF   into   the   pipeline,   and   the   LLM   still   gives   bad   answers.   Not   because   the   model   is   bad,   but   because   the   Markdown   is.   This   is   Markdown,   a   tool   by   Microsoft   that's   blown   up   with   over   110,000   stars   on   GitHub   and   it   fixes   the   whole   pipeline   in   basically   one   line   of   code.   (laughs)   I'll   show   you   how   all   this   works   in   just   a   few   minutes.   (instrumental music)   Okay.   Now,   basically   every   AI   project   starts   the   same.   You've   got   files   everywhere,   Word   docs,   slides,   spreadsheets,   PDFs,   screenshots,   maybe   even,   like,   audio   files.   And   then   comes   the   cool   part   which   us   devs   love.   We   can   start   actually   stacking   tools   so   we're   gonna   have   a   tool   for   PDFs,   a   tool   for   Excel,   for   Word,   right?   All   these   libraries   that   we're   linking   together   to   help   us   build   out   this   pipeline.   At   first,   it   feels   fine,   it   works,   sure.   Then   things   start   to   break.   Tables   lose   structure,   headings   are   gonna   disappear,   and   then   token   usage   obviously   starts   to   blow   up.   And   now   the   RAG   pipeline   is   basically   just   pulling   garbage   and   the   agent   is   giving   us   bad   answers.   And   we're   debugging   ingestion   instead   of   actually   shipping   and   really,   what's   this   doing?   It's   just   wasting   time.   Not   minutes,   but   hours   every   single   week.   So   instead   of   fixing   your   model,   you   actually   need   to   fix   your   input.   Let   me   show   you   what   that   actually   looks   like.   If   you   enjoy   tools   to   speed   up   your   workflow,   be   sure   to   subscribe.   We   have   videos   coming   out   all   the   time.   All   right.   Now   let   me   run   through   this   real   quick.   It's   all   Python   so   it's   pretty   simple.   First,   I   pip   install   it   all   in   my   virtual   environment.   I've   got   a   PDF   here,   just   doc.pdf,   and   I   can   run   this   in   my   terminal.   I'm   gonna   run   Markdown   doc.pdf   output.md.   That's   it.   It   makes   me   a   file   automatically.   We   can   open   that   file   and   inside   is   sort   of   what   we're   hoping   to   expect   here.   Headings   are   clean,   tables   actually   look   like   tables,   structure   is   still   here.   And   now   when   we   write   some   code   in   Python   for   this,   we   can   do   even   more   with   it.   So   with   my   imports   and   using   OpenAI,   I   can   make   a   client   and   then   a   Markdown   object.   I'm   gonna   pass   in   my   API   key   and   the   model   that   we   wanna   run.   When   I   run   the   code,   the   output   is   generated   in   my   terminal   so   it's   super   clean.   And   better   yet,   what's   really   cool   is   I   can   get   a   PNG   image.   For   this,   I   got   a   chart   from   NVIDIA.   Here   is   my   image   with   some   data   on   it.   Now   I   can   convert   the   chart   into   Markdown   so   I   can   let   Markdown   do   its   thing   just   by   using   the   convert   function   again.   This   time   we're   giving   it   our   image,   our   PNG.   And   here   now   we   can   get   the   summary   of   what   that   chart   is   and   what   we   could   extract   and   use   for   RAG.   Th-   this   is   huge   as   it   now   allows   us   to   extract   what   we   need   faster   right   here   in   our   code   so   we   can   keep   working   without   jumping   between   a   bunch   of   different   tabs.   So   what   is   Markdown   really?   It's   an   open   source   Python   tool   from   Microsoft   Research.   It's   MIT   licensed,   it's   built   specifically   for   LLM   workflows.   Its   job   is   to   take   messy   files   and   turn   them   into   clean   Markdown   so   models   can   actually   understand   them.   It   supports   a   lot   more   than   we'd   actually   expect,   Word,   PowerPoint,   Excel,   PDF,   audio,   images,   um,   and   also   things   like   links.   Really   anything,   you   name   it.   It   even   has   an   MCP   server   now   so   you   can   plug   it   directly   into   tools   like   Claude   Desktop   or   even   your   own   agent,   plus   the   plug-ins.   So   instead   of   building   ingestion   pipelines,   we   are   now   basically   just   calling   one   tool.   Devs   weren't   struggling   with   models,   they   were   struggling   with   inputs   and   the   expectation   was,   okay,   just   use   better   models.   But   the   whole   reality   of   this   is   better   inputs   is   equal   to   better   outputs.   So   now   instead   of   writing   scripts   that   are   breaking,   people   are   now   using   one   tool   for   everything,   Markdown,   RAG   pipelines,   agents,   fine-tuning   datasets,   knowledge   bases,   document   analysis,   all   of   the   stuff   we're   already   doing.   And   the   key   detail   most   people   miss   is   it   produces   structured,   token-efficient   Markdown.   So   there's   less   noise   going   into   this   but   we're   getting   better   answers,   that   better   output.   But   that   doesn't   mean   it's   perfect.   Now,   let's   compare   this   to   what   you're   probably   already   using   or   you've   seen   around.   Now,   we   do   have   a   tool   called   Pandoc   so   you'd   expect   Pandoc   to   win   here,   all   right?   But   it's   solving   a   different   problem   from   Markdown.   Pandoc   is   for   humans,   so   publishing,   formatting,   LaTeX.   Markdown   is   for   machines,   LLMs,   pipelines,   automation.   It's   kind   of   the   same   idea   but   the   goal   is   different.   And   then   we   have   things   like   Unstructured   or   Docling.   These   are   great   but   also   these   are   really   heavy.   They   use   ML   models,   they   take   more   setup,   and   are   better   for   really   complex   documents.   Markdown   takes   the   opposite   approach   to   all   this.   There's   less   setup,   super   easy,   faster   results,   and   it's   good   enough   for   most   files.   So   here's   the   real   trade-off.   Do   you   want   perfect   extraction   or   do   you   want   something   that   works   really   fast   and   reliably?   For   most   of   us,   speed   is   gonna   win.   Now,   of   course   the   downsides,   complex   PDFs   are   still   gonna   break   it,   right?   Especially   dense   tables   or   weird   layouts.   If   you   deal   with   messy   scanned   documents   every   day,   tools   like   Docling   or   Unstructured   are   gonna   do   way   better.   But   if   you   want   image   descriptions,   you'll   need   to   plug   in   an   LLM.   So   it's   not   perfect   but   it   is   a   pretty   cool   tool   that's   solving   a   real   problem.   (laughs)   So   is   it   worth   using?   Yeah.   For   most   people,   absolutely.   If   you're   building   AI   apps   right   now,   this   is   probably   what   your   ingestion   layer   should   actually   look   like.   You   should   try   and   use   Markdown,   just   try   it,   if   you   want   clean   input   for   RAG   or   agents,   you   deal   with   mixed   file   types,   it's   really   good   for   that   stuff,   and   you   don't   wanna   maintain   a   bunch   of   fragile   scripts   that   could   break,   right?   Skip   it   or   combine   it   if   you're   working   with   extremely   complex   PDFs   every   single   day,   there's   other   tools   out   there.   If   you   enjoy   open   source   tools   and   coding   tips   like   this,   be   sure   to   subscribe   to   the   BetterStack   channel.   We'll   see   you   in   another   video.




---


### Whisper Local



We spend way more time processing documents than actually building our AI apps. We connect multiple libraries, finally get a PDF into the pipeline, and the LLM still gives bad answers. Not because the model is bad, because the markdown is, this is marked down. The tool by Microsoft that's blown up with over 110,000 stars on GitHub, it fixes the whole pipeline in basically one line of code. I'll show you how all this works in just a few minutes. Okay, now basically every AI project starts the same. You've got files everywhere, Word docs, slides, spreadsheets, PDF screenshots, maybe even like audio files. And then comes the cool part, which us devs love. We can start actually stacking tools. So we're going to have a tool for PDF, so tool for Excel, the word, write all these libraries that we're linking together to help us build out this pipeline. At first it feels fine. It works. Sure. Then things start to break. Tables, loose structure, headings are going to disappear. And then token usage obviously starts to blow up. And now the rag pipeline is basically just pulling garbage and the agent is giving us bad answers. And we're debugging ingestion instead of actually shipping. And really, what's this doing? It's just wasting time. Not minutes, but hours every single week. So instead of fixing your model, you actually need to fix your input. Let me show you what that actually looks like. If you enjoy tools to speed up your workflow, be sure to subscribe. We have videos coming out all the time. All right, now let me run through this real quick. It's all Python, so it's pretty simple. First, I pip install it all in my virtual environment. I've got a PDF here, just doc PDF. And I can run this in my terminal. I'm going to run market down doc PDF output MD. That's it. It makes me a file automatically. We can open that file. And inside is sort of what we're hoping to expect here. Heading's our clean tables actually look like table. Structure is still here. And now when we write some code and Python for this, we can do even more with it. So with my imports and using open AI, I can make a client in the name markdown object. I'm going to pass in my API key and the model that we want to run. When I run the code, the output is generated in my terminal. So it's super clean. And better yet, what's really cool is I can get a PNG image. For this, I got a chart from NVIDIA. Here is my image with some data on it. Now I can convert the chart into markdown. So I can let market down to its thing just by using the convert function again. This time, we're giving it our image, our PNG. And here now, we get the summary of what that chart is and what we could extract and use for rack. This is huge. As it now allows us to extract what we need faster, right here in our code so we can keep working without jumping between a bunch of different tabs. So what is market down really? It's an open source Python tool from Microsoft Research. It's MIT license. It's built specifically for LL and workflows. Its job is to take messy files and turn them into clean markdown. So models can actually understand them. It supports a lot more than we'd actually expect. Word, PowerPoint, Excel, PDF, audio images. And also things like links, really anything, you name it. It even has an MCP server now so you could plug it directly into tools like cloud desktop or even your own agent. Plus the plugins. So instead of building ingestion pipelines, we're now basically just calling one tool. Devs weren't struggling with models. They were struggling with inputs. And the expectation was, OK, just use better models. But the whole reality of this is better inputs is equal to better outputs. So now instead of writing scripts that are breaking, people are now using one tool for everything. Market down. Rag pipelines agents, fine-tuning data sets, knowledge basis, document analysis, all of this stuff we're already doing. And the key detail most people miss is it produces structure, token, efficient, markdown. So there's less noise going into this, but we're getting better answers, that better output. But that doesn't mean it's perfect. Now let's compare this to what you're probably already using or you've seen around. Now we do have a tool called Pandoc. So you'd expect Pandoc to win here, all right? But it's solving a different problem from market down. Pandoc is for humans, so publishing, formatting, latex. Market down is for machines, LLMs, pipelines, automation. It's kind of the same idea, but the goal is different. And then we have things like a structure or doc link. These are great, but also these are really heavy. They use ML models, they take more setup and are better for really complex documents. Market down takes the opposite approach to all this. There's less setup, super easy, faster results, and it's good enough for most files. So here's the real trade off. Do you want perfect extraction? Or do you want something that works really fast and reliably? For most of us, speed is going to win. Now of course the downsides, complex PDFs are still going to break it, right? Especially dense tables or weird layouts. If you deal with messy scan documents every day, tools like doc link or unstructured are going to do way better. But if you want image descriptions, you'll need to plug in an LLM. So it's not perfect, but it is a pretty cool tool that's solving a real problem. So is it worth using? Yeah, for most people, absolutely. If you're building AI apps right now, this is probably what your ingestion layer should actually look like. You should try and use Markdown. Just try it if you want clean input for rag or agents. You deal with mixed file types. It's really good for that stuff. And you don't want to maintain a bunch of fragile scripts that could break, right? Skip it or combine it if you're working with extremely complex PDFs every single day. There's other tools out there. If you enjoy open source tools and coding tips like this, be sure to subscribe to the BetterStack channel. We'll see you in another video.


---


