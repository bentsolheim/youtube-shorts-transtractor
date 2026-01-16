---
title: "The next step from Markdown"
channel: "samuel åkesson"
video_id: "Yu5lt_q-4fE"
url: "https://www.youtube.com/watch?v=Yu5lt_q-4fE"
duration: "4:57"
published: "2025-12-02"
liked_at: "2025-12-04"
category: "technology"
subcategory: "programming"
tags: ["Typst", "Markdown", "Document formatting", "Report creation", "Figures", "Equations", "References", "Customization", "Markup language", "Programming"]
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-01-16T10:24:16"
---

# The next step from Markdown

**Channel**: samuel åkesson
**Duration**: 4:57
**Published**: 2025-12-02

[Watch on YouTube](https://www.youtube.com/watch?v=Yu5lt_q-4fE)


## Summary

This video provides a quick introduction to Typst, a markup language similar to Markdown, and demonstrates how to create a formatted report with features like a title page, table of contents, figures, equations, and references.


## Key Takeaways


- Typst is a markup language similar to Markdown for creating formatted documents

- Typst allows for advanced formatting features like centered titles, headings with numbering, figures with captions, and math equations

- Typst supports referencing figures, equations, and headings using labels

- Typst integrates with BibLaTeX for adding references and bibliographies

- Typst provides customization options for styling code blocks and other elements




## Topics


- Typst markup language

- Document formatting and layout

- Report creation and structure

- Figures, equations, and references in documents

- Customization and styling in Typst




## Tags


`Typst` 

`Markdown` 

`Document formatting` 

`Report creation` 

`Figures` 

`Equations` 

`References` 

`Customization` 

`Markup language` 

`Programming`




## Transcripts



### Elevenlabs Api


*Speakers detected: 1*




**Speaker 0** (0.1s): What's   up,   gamers?   In   this   video   I   will   do   a   super   quick   report,   so   it   will   be   like   a   quick   crash   course   in   Typst.   So,   a   report   needs   a   title   page,   so   we   can   do   that.   And   you   might   want   the   title   to   be   centered,   so   by   adding   a   horizontal   alignment   within   a   vertical   alignment,   we   get   that   perfectly   centered   alignment.   Now,   this   text   is   kind   of   small,   so   let's   make   it   bigger.   Maybe   like   this.   And   actually,   I   want   it   bold   too,   so   we   can   do   that   with   asterisks.   It's   similar   to   Markdown.   And   now   my   name   here.   But   just   like   Markdown,   doing   a   new   line   doesn't   actually   start   a   new   paragraph.   You   have   to   actually   have   space   between.   Or   if   you   actually   want   a   new   line   within   the   same   paragraph,   you   can   force   it   with   a   backslash,   like   this.   Now,   actually,   I   only   want   the   title   to   be   big,   so   let's   just   use   the   text   function   on   the   title.   But   now   the   name   is   way   too   small.   So   we   could   do   it   like   this,   but   we   could   also...   So   this   title   will   actually   be   three   times   two,   so   six   times   bigger   than   the   normal   font.   Now   let's   start   the   report.   Oh,   wait,   we   want   to   start   a   new   page   first.   So   we   can   do   a   page   break,   and   there   we   go.   Now   maybe   you   have   an   introduction,   and   you   have   a   couple   of   headings.   You   can   fill   that   using   the   lorem   function.   Boom.   Actually,   let's   go   wild   here.   Awesome.   Now   it's   kind   of   hard   to   navigate   this   pace   because   there's   so   much   text,   so   we   need   a   table   of   contents.   Can   do   that   with   an   outline.   Maybe   we   want   the   outline   on   its   own   page,   so   we   can   do   a   page   break   after   it   too.   And   actually,   I   want   these   headings   to   have   numbers.   So   we   can   set   the   numbering   of   headings.   And   you   can   just   give   it,   uh,   a   string,   and   it   will   interpolate   and   understand   what   you   mean.   Maybe   this   text   is   a   bit   meaty,   so   we   actually   need   some   figures   to   space   this   out.   We   can   do   that   with   a   figure   command.   And   what   do   we   want   here?   Maybe   some   image.   And   here   we   have   a   figure.   We   can   add   a   caption   to   it.   Nice.   Now,   we   want   to   reference   this   figure.   So   to   do   that,   we   need   to   add   a,   add   a   label   to   this   figure,   which   you   do   by   opening   angle   braces   and   typing   your   label   here.   And   then   to   reference   this,   you   use   the   at   symbol.   Cat.   Now,   this   labeling   is   a   very   versatile   thing.   You   can   label   your   headings   and   reference   them   later   too.   And   it   will   use   the   heading   numbering   we   set   up   before.   And   in   the   same   way,   we   might   want   some   math.   So   we   can   do   that   here   by   opening   up   a   math   block.   And   we   might   want   to   reference   that   equation   too.   We   do   that   the   same   way.   We   add   the   label.   Now,   actually,   we   get   an   error,   and   it's   telling   us,   oh,   we   actually   need   to   enable   equation   numbering   to   get   this   wo-   to   work.   So   we   do   that.   And   actually,   for   equations,   I   would   like   them   to   have   numberings   with   parentheses.   So   we   do   that   here.   Yep,   that   looks   good.   Now,   I   think   the   problem   with   this   paper   is   that   the   results   are   pulled   out   of   thin   air.   I   think   we   need   some   references   to   some   solid   literature.   So   we   can   actually   just   add   a   BibLaTex   bib   file.   And   then   we   create   the   bibliography.   And   the   references   are   just   available   here   in   the   same   way.   The   reference   style   will   default   to   IEEE.   But   there   are   a   lot   of...   But   there   are   a   lot   of   different   options.   Some   more   features   is   that   you   can   do   code   blocks,   just   like   in   Markdown.   And   if   you   want   to   make   this   out   like   official   code   listing,   we   would   wrap   it   in   a   figure.   Maybe   explain   something.   And   maybe   add   a   label.   Oh,   actually,   we   want   a   background   for   the   code   listing.   So   how   do   we   do   that?   Well,   we   can   globally   change   the   style   of   code   listings   by   doing   a   show   command,   which   actually   changes   how   it   will   be   rendered.   So   here   I'm   doing   a   bit   of   a   gray   background.   Maybe   we   want   a   bit   of   padding,   so   maybe   we   do   an   inset.   And   maybe   a   little   bit   curved   borders.   So   now   we   can   just   send   this   paper   in   and   publish   it.   Awesome.




---


### Whisper Local



What's up gamers, in this video I will do a super quick report so it will be like a quick crash course in types. So a report needs a title page so we can do that and you might want the title be centered so by adding a horizontal alignment within a vertical alignment we get that perfectly centered alignment. Now this text is kind of small so let's make it bigger maybe like this and actually I want it bold too so we can do that with asterisks it's similar to markdown and now my name here but just like markdown doing a new line doesn't actually start a new paragraph you have to actually have a space between or if you actually want a new line within the same paragraph you can force it with a backslash like this. Now actually I only want the title to be big so let's just use the text function on the title but now the name is way too small so we could do it like this but we could also so this title will actually be three times two so six times bigger than the normal font now let's start the report. Oh wait we want to start a new page first so we can do a page break and there we go. Now maybe you have an introduction and you have a couple of headings you can feel that using the lower function boom actually let's go a while here. Awesome. Now it's kind of hard to navigate this page because there's so much text so we need a table of contents. You can do that with an outline maybe we want the outline on its own page so we can do a page break after it too and actually I want these headings to have numbers so we can set the numbering of headings and you can just give it a string and it will interpolate and understand what you mean. Maybe this text is a bit meaty so we actually need some figures to space this out and we can do that with a figure command and what do you want here maybe some image and here we have a figure we can add a caption to it nice. Now we want to reference this figure so to do that we need to add a label to this figure which you do by opening angle braces and typing your label here and then to reference this you use the add symbol cat. Now this labeling is a very versatile thing you can label your headings and reference them later too and it will use the heading number we set up before and in the same way we might want some math so we can do that here by opening up the math block and we might have to learn a reference that equation two we do that the same way we add a label now actually we get an error and it's telling us are we actually need to enable equation numbering to get this work to work so we do that and actually for equations I would like them to have numberings with parentheses so we do that here yeah that looks good now I think a problem with this paper is that the results are pulled out of thin air I think we need some references to some solid literature so we can actually just add a bibliotic bib file and then we create a bibliography and the references are just available here in the same way the reference style will default to i triple E but there are a lot of but there are a lot of different options some more features is that you can do code blocks just like in markdown and if you want to make this like official code listing we'd wrap it in a figure let me explain something and maybe add a label oh actually we want the background for the code listing so how do we do that well we can globally change the style of code listings by doing a show command which actually changes how it will be rendered so here I'm doing a bit of a gray background maybe we want a bit of padding so maybe we do an inset and maybe a little bit curved borders so now we can just send this paper in and publish it also


---


