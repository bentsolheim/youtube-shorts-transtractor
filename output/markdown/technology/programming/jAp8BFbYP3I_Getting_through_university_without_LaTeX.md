---
title: "Getting through university without LaTeX"
channel: "samuel åkesson"
video_id: "jAp8BFbYP3I"
url: "https://www.youtube.com/watch?v=jAp8BFbYP3I"
duration: "7:59"
published: "2025-11-24"
liked_at: "2025-12-01"
category: "technology"
subcategory: "programming"
tags: ["Typst", "LaTeX", "academic writing", "university", "productivity", "programming tools", "technical writing", "document preparation", "typesetting"]
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-01-16T10:25:20"
---

# Getting through university without LaTeX

**Channel**: samuel åkesson
**Duration**: 7:59
**Published**: 2025-11-24

[Watch on YouTube](https://www.youtube.com/watch?v=jAp8BFbYP3I)


## Summary

The video demonstrates how the author has used the Typst typesetting system to write various academic documents at the university level, including reports, assignments, and a bachelor's thesis, without relying on LaTeX.


## Key Takeaways


- Typst is a modern, lightweight alternative to LaTeX that can be used for writing academic documents

- Typst allows for fast compilation times, easy customization, and seamless integration with tools like NeoVim and VS Code

- The Typst template system makes it easy to maintain a consistent style across multiple documents

- Typst supports features like math syntax, code listings, and automatic table of contents generation

- The author was able to convince his peers to use Typst for their group project, demonstrating its practicality in a real-world setting




## Topics


- Typesetting systems and alternatives to LaTeX

- Academic writing and document preparation in university settings

- Productivity and workflow improvements for technical writing

- Customization and integration of modern programming tools for academic work




## Tags


`Typst` 

`LaTeX` 

`academic writing` 

`university` 

`productivity` 

`programming tools` 

`technical writing` 

`document preparation` 

`typesetting`




## Transcripts



### Elevenlabs Api


*Speakers detected: 1*




**Speaker 0** (0.1s): The   last   video   really   popped   off.   Uh,   you   know,   that   video   was   kind   of   targeted   towards   the   Typst   community,   like   people   who   are   already   in   this   ecosystem.   So   I   guess,   for   a   lot   of   you,   it   was   kind   of   confusing,   like   how   do   you   use   this   in   the   real   world?   So   today,   I'm   gonna   show   you   how   I've   used   Typst   in   my   university   work   to   write   some   reports   and   do   some   notes.   So   I   have   for   you   today,   uh,   three   examples.   I   have   a   very   boring   answer   sheet,   like   notes   with   math   syntax.   And   I   have   a   little   bigger   project,   like   hand-in   assignments   with   a   single   style   sheet   and   the   multiple,   uh,   output   files.   And   finally,   I   have   an   actual   published   paper.   So   this   is   my   bachelor's   thesis   from   this   spring.   What   do   we   have   here?   So   it's   just   a   Typt   file   and   an   image.   Let's   look   at   the   source   code.   (keyboard clicking)   So   at   the   very   top,   we   just   set   the   font,   and   then   we   get   straight   to   business.   That's   it.   There's   no   more   preamble.   So   if   you   really   want   to   keep   the   document   lean,   it's   very   easy   to   do   so.   And   how   does   this   look   rendered?   Instead   of   using   Typst   preview,   because   some   of   you   guys   were   actually   confused,   "Is   this   like   a   web   framework   or   is   this   a   PDF   compiler?"   No,   this   replaces   LaTeX.   So   it   compiles   to   PDF   and   SVG   actually,   but   there   are   actually   efforts   in   the   pipeline   to   make   Typst   able   to   compile   to   HTML,   but   it's   very   early   stage   right   now,   I   think.   So   this   is   a   command   line   interface   of   Typst.   We   just   type,   "Typst   compile,"   and   then   the   input   file.   And   it   will   default   to   PDF   output,   but   you   can   choose   the   format   with   SVG   or   PNG   or   PDF.   But   we   don't   need   to   specify   that   right   now.   And   there   we   have   a   compiled   PDF.   Uh,   did   you   notice   how   fast   that   was?   That's   really   nice.   (keyboard clicking)   So   under   a   second.   (laughs)   Let's   look   at   it.   I   think   you   would   notice   that   it's   not   made   in   Word   or   Google   Docs,   but   I   don't   think   you   would   notice   that   it's   not   made   in   LaTeX.   So   that's   a   very   simple   example.   Let's   step   it   up   a   notch   with   a   project   that   has   many   figures.   It   actually   has   a   references   file.   We   have   a   references.bib.   That's   a   LaTeX   thing.   That's   because   Typst   doesn't   fully   reinvent   the   wheel.   You   can   actually   use   bib   files   for   your   references,   and   there   is   actually   a   more   minimal   way   to   do   references   using   YAML   files   with   Typst,   but   you   can   pick   and   choose.   Here   I   have   actually   five   reports   written   with   the   same   template.   So   how   do   the   actual   individual   reports   look?   They're   quite   simple.   This   is   the   preamble.   So   we   just   import   the   style   from   this   Typt   file   and   then   we   use   the   style   globally,   and   then   we   get   straight   down   to   business.   So   it's   very   meat   heavy.   And   how   does   this   look?   Oh,   and   you   see,   I'm   actually   missing   a   font,   but   it's   very   nice   in   pointing   it   out   to   me.   So   let's   try   to   install   that   font   first   maybe.   (keyboard clicking)   Maybe   not   that   interesting.   It   has   figures,   it   has   sub-figures,   and   it   has   math.   Do   we   have   anything   more   interesting   in   the   other   hand-ins?   Now,   here's   a   very   quick   way   to   just   compile   all   the   Typst   files   using   FD.   I   love   this   command.   (laughs)   Yeah.   Yeah.   Oh,   yeah.   Maybe   a   bit   interesting.   You   can   do,   uh,   code   listing   with   syntax   highlighting,   just   works.   So   this   is   a   Python   code   embedded   in   a   figure.   These   figures   are   fully   SVG,   so   it's   all   vector   graphics,   no   raster   graphics   used   here.   So   all   of   these,   uh,   hand-ins   are   using   a   common   template.   How   does   that   actually   look?   So   this   template   was   actually   created   by   the   course   examiner   at   Linköping   University,   so   big   shout-out   to   Erik   Frisk.   And   I   believe   the   reason   that   he   started   using   it   was   because   he   heard   it   from   Frans   Skaarman.   And   I   really   recommend   to   read   the,   Frans   Skaarman's   blog   post   about   how   he   wrote   his   own   PhD   thesis   in   Typst.   It's   really   amazing.   (laughs)   Now,   there's   a   link   to   it   in   the   description.   What   is   a   Typst   template   or   a   style?   Well,   it's   just   a   function   where   you   can   declare   any   named   parameters   for   the   user   of   this   template,   and   it   has   to   take   one   positional   argument   that   is   actually   the   body,   like   the   contents   of   the   page.   And   then   inside   the   function   body,   you   just   do   all   the   set   and   show   commands   you   want   to   make   your   style   work.   And   then   finally,   you   need   to   have   the   body   somewhere.   A   lot   of   the   time,   you   just   do   all   the   stuff,   the   set   commands,   maybe   you   want   to   generate   the   title   page,   and   then   you   give   the   body.   That   means   if   you   want   to   generate   the   references   page   or   like   a   footer,   you   can   do   it   here   after   the   body.   Now   finally,   let's   look   at   my   bachelor's   thesis.   And   here   we   have   a   lot   of   documents.   So   it's   actually   just   this   one   that   is   the   actual   bachelor's   thesis.   Uh,   the   other   files   were   just   internal   documents   that   we   used   in   the   group.   I   was   a   big   proponent   of   using   Typst,   but   a   lot   of   people   were   skeptical   about   it   and   wanted   to   use   like   LaTeX   and   Overleaf   of   course,   but   we   did   actually   settle   on   Typst,   and   I   think   people   were   actually   very   happy   with   it.   So   this   is   the   biggest   file   I've   shown   you   yet.   This   is   around   1,051   lines   and   it's   even   more   than   that   because   we   use   an   external   style   document.   So   it's,   yeah,   around   2,000   lines.   If   we   compile   it,   we're   missing   a   font   again.   (keyboard clicking)   Now   we   have   PT   Sans   installed.   So   let's   go.   Okay,   that   took   a   bit   more   time   actually.   Let's   look   at   it.   So   this   actually   takes   around   a   second   to   compile,   but   how   many   pages   is   this?   This   is   50   pages   and   it   has   a   custom   header   there   with   a   logo.   Uh,   it   has,   uh,   lot   of,   bunch   of   references,   figures.   There's   an   abstract.   And   we   automatically   generate   the   table   of   contents.   It   has   hyperlinks.   You   can   press   them   to   jump   to   exactly   the   heading.   And   this   list   of   all   the   figures   and   the   pages   are   also   automatically   generated.   The   same   here   for   all   the   tables.   It   starts   to   add   up.   This   really   can   boost   your   productivity.   Now   I   know   probably   a   lot   of   this   or   maybe   most   of   this   can   be   done   in   LaTeX.   It's   just,   I   just   think   that   the   LaTeX   syntax   is   so   much   uglier   and   it   doesn't   really   inspire   you   to   do   this   stuff.   And   of   course,   it's   a   lot   slower   to   compile.   But   one   second,   that's   not   so   impressive,   is   it?   There's   a   lot   of   LaTeX   documents   that   can   be   compiled   in   like   two   or   one   second,   so   it's   not   a   big   deal.   Well,   check   this   out.   Instead   of   doing   Typst   compile,   which   just   compiles   the   PDF   one   time,   you   can   use   Typst   watch.   It   will   keep   the   compiler   hot   for   you   and   just   recompile   every   time   the   file   changes.   That's   a   lot   faster   than   doing   it   cold   every   time.   Now   I   have   Typst   watch   open   here   and   I   have   a   PDF   opened.   Now   let's   say   we   edit   this,   uh,   abstract   a   bit.   (keyboard clicking)   Boom.   You   see?   It's   still   a   couple   of   milliseconds,   but   if   you   really   want   to   make   this   fast,   then   you   use   something   called   tiny-MST,   which   has   very   nice   connections   to   NeoVim,   VS   Code,   I   think   Helix   too.   But   you   can't   just   use   the   tiny-MST   as   a   command   line   utility   too.   So   if   you   use   the   tiny-MST   previewer,   it's   a   lot   faster.   (keyboard clicking)   But   it's   a   bit   different.   So   the   way   tiny-MST   does   this   is   it   actually   renders,   uh,   to   a   web   page,   which   is   kind   of   weird,   but   my   guess   is   that   it's   easier   to   like   diff   and   patch   the   document   if   it's   a   web   page   instead   of   a   full   PDF   rewrite,   but   don't   quote   me   on   that.   Now,   in   my   experience,   tiny-MST   CLI   has   a   bit   of   a   problem   detecting   when   NeoVim   updates   the   file.   So   it's   much   better   to   use   the   integrated   extension   Typst   preview.   That   really   works   well   for   me.   And   this   NeoVim   plugin   has   a   lot   of   features   too.   Like,   you   can   get   the   same   experience   as   in   Overleaf   where   you   click   text   and   it   actually   jumps   you   to   the   source   code,   and   the   reverse   too.   You   can   jump   to   a   paragraph   here   and   it   will   jump   you   the   render   text   here.   And   you   can   see   now,   it   takes   the   previous,   nearly   instant,   so   that's   awesome.   And   I   think   to   wrap   this   up,   I   just   cannot   understate   how   fast   Typst   is.   I   have   here   a   top   level   Makefile   which   will   just   find   all   the   Typst   files   and   compile   them.   So   now   if   we   do   make   -j,   we   can   do   as   many   jobs   as   possible   in   parallel.   (keyboard clicking)   Dude.   That   was   20   documents   in   like...   How   long   was   that?   That's   20   documents   in   under   two   seconds.   Unheard   of.   I   will   push   this   code   to   my   GitHub,   so   check   out   the   link   in   the   description   and   have   fun.




---


### Whisper Local



The last video really popped off, you know, that video is kind of targeted to watch the types community, like people who are already in this ecosystem. So I guess for a lot of you is kind of confusing, like how do you use this in the real world? So today I'm going to show you how I've used types in my university work to write some reports and do some notes. So I have for you today three examples. I have a very boring answer sheet, like notes with math syntax and I have a little bigger project, like hand in assignments with a single style sheet and the multiple output files. And finally, I have an actual published paper. So this is my batteries thesis from this spring. What do we have here? So it's just a tip file and an image. Let's look at the source code. So at the very top, we just set the font and then we get straight to business. That's it. There's no more preamble. So if you really want to keep the document lean, it's very easy to do so. And how does this look rendered? Instead of using types preview because some of you guys were actually confused. Is this like a web framework or is this a PDF compiler? No, this replaces logic. So it compiles to PDF and SVG actually, but there are actually efforts in the pipeline to make it types able to compile to HTML. But it's very early stage right now, I think. So this is a command line interface of types, just type types, compile, and then the input file. And it will default to PDF output, but you can choose the format with SVG or PNG or PDF. But we don't need to specify that right now. And there we have a compiled PDF. Did you notice how fast that was? That's really nice. So under a second. So let's look at it. I think you would notice that it's not made in word or Google docs, but I don't think you would notice that it's not made in logic. So that's a very simple example. Let's step it up a notch with a project that has many figures. It actually has a references file. We have a references dot bib. That's a lot like thing. That's because types doesn't fully reinvent the wheel. You can actually use bib files for references. And there is actually a more minimal way to do references using YAML files with types. But you can pick and choose. Here I have actually file reports written with the same templates. So how do we actually individual reports look? Although quite simple. This is the preamble. So we just import the style from this tip file. And let me use the style globally. And then we get straight down to business. So it's very meat heavy. And how does this look? Oh, when you see I'm actually missing a font, but it's very nice and putting it out to me. So let's try to install that font first maybe. Maybe not that interesting. It has figures. It has sub figures. And it has math. Do we have anything more interesting in the other handings? Now here's a very quick way to just compile all the types files using FD. I love this command. Yeah, yeah. Oh yeah, maybe a bit interesting. You can do a code listing with syntax highlighting just works. So this is a Python code embedded in a figure. These figures are fully SVG. So it's all vector graphics. No raster graphics used here. So all of these handings are using a common template. How does that actually look? So this template was actually created by the course examiner at Linscherping University. It's a big shout out to Erik Frisk. And I believe the reason that he started using it was because he heard it from Franz Skarmann. And I really recommend to read the Franz Skarmann's blog post about how he wrote his own PhD thesis in types. It's really amazing. Now there's a link to it in the description. What is a type's template or a style? Well, it's just a function where you can declare any name parameters for the user of this template. And it has to take one positional argument that it's actually the body like the contents of the page. And that inside the function body, you just do all the set and show commands you want to make your style work. And then finally you need to have the body somewhere. A lot of the time you just do all the stuff. The set commands may be want to generate the title page and then you give the body. That means if you want to generate a references page or like a footer, you can do it here after the body. Now finally, let's look at my bachelor's thesis. And here we have a lot of documents. So it's actually just this one that is the actual bachelor's thesis. The other files were just internal documents that we used in the group. I was a big proponent of using types, but a lot of people were skeptical about it and wanted to use like logic and overleaf of course. But we did actually settle on types and I think people were actually very happy with it. So this is the biggest file I've shown you yet. This is around 1551 lines. And it's even more than that because we use an external style document. So it's yeah, around 2000 lines. If we compile it, we're missing a font again. Now we have ptSans installed. So let's go. Okay, that took a bit more time actually. Let's look at it. So this actually takes around a second to compile. But how many pages is this? This is 50 pages. And it has a custom header there with a logo. It has a bunch of references, figures. It's an abstract. And we automatically generate the table of contents. It has hyperlinks. You can press them to jump to exactly the heading. And this list of all the figures and the pages are also automatically generated. Same here for all the tables. It starts to add up. This really can boost your productivity. Now I know probably a lot of these or maybe most of these can be done in logic. It's just I just think that the logic syntax is so much uglier and it doesn't really inspire you to do this stuff. And of course, it's a lot slower to compile. But one second, that's not so impressive is it? There's a lot of logic documents that can be compiling like two or one seconds or it's not a big deal. Well, check this out. Instead of doing types compile, which just compiles the PDF one time, you can use types watch. It will keep the compiler hot for you and just recompile every time the file changes. And that's a lot faster than doing it cold every time. Now I have types watch open here and I have the PDF opened. Now let's say we added this abstract a bit. Boom. You see, it's still a couple of milliseconds. But if you really want to make this fast, then you use something called tiny mist, which has very nice connections to NeoVim VS Code. I think Heelix too. But you can just use tiny mist as a command line utility too. So if you use the tiny mist previewer, it's a lot faster. But it's a bit different. So the way tiny mist does this is it actually renders to a web page, which is kind of weird. My guess is that it's easier to like diff and patch the document if it's a web page instead of a full PDF rewrite. But don't quote me on that. Now in my experience, tiny mist CLI has a bit of a problem protecting when NeoVim updates the file. So it's much better to use the integrated extension types preview. That really works well for me. And this NeoVim plugin has a lot of features too. Like you can get the same experience as an overlit we click text. And it actually jumps you to the source code. And the reverse too. You can jump to a paragraph here and it will jump you the render text here. And you see now text the preview is nearly instant. So that's awesome. And I think to wrap this up, I just cannot understate how fast types this. I have here a top level make file, which will just find all the types files and compile them. So now if we do make dash j, we can do as many jobs as possible in parallel. Dude, that was 20 documents. In like, how long was that? That's 20 documents in under two seconds. Unheard of. I will push this code to my GitHub, so check out the link in the description. And have fun!


---


