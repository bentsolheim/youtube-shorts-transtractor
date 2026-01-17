---
title: "Why I use code to do graphic design"
channel: "samuel åkesson"
video_id: "3vLjwWg0KpQ"
url: "https://www.youtube.com/watch?v=3vLjwWg0KpQ"
duration: "3:46"
published: "2025-11-21"
liked_at: "2025-12-01"
category: "creative"
subcategory: "graphic design"
tags: ["graphic design", "types", "typesetting language", "inkscape", "youtube banner", "programming for design", "creative coding", "design workflow", "design tools", "visual design"]
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-01-16T21:10:49"
---

# Why I use code to do graphic design

**Channel**: samuel åkesson
**Duration**: 3:46
**Published**: 2025-11-21

[Watch on YouTube](https://www.youtube.com/watch?v=3vLjwWg0KpQ)


## Summary

The video discusses how the creator uses the typesetting language Types to create graphics and design elements, such as a YouTube banner, without relying on traditional graphic design software.


## Key Takeaways


- Types, a typesetting language, can be used for various graphic design tasks typically done in software like Inkscape

- Types provides precise control over elements like layout, color, and font, similar to LaTeX

- The video demonstrates creating a YouTube banner using Types, including adjusting the background, text, and adding images

- Using a typesetting language for graphic design can be a liberating experience, allowing for exact control over units and alignments




## Topics


- Using programming/typesetting languages for graphic design

- Advantages of using Types over traditional graphic design software

- Practical application of Types for creating YouTube banner designs




## Tags


`graphic design` 

`types` 

`typesetting language` 

`inkscape` 

`youtube banner` 

`programming for design` 

`creative coding` 

`design workflow` 

`design tools` 

`visual design`




## Transcripts



### Elevenlabs Api


*Speakers detected: 1*




**Speaker 0** (0.2s): In   the   past,   I've   used   Inkscape   to   create   graphics,   but   I   recently   discovered   that   Types   can   pretty   much   be   used   for   all   of   the   use   cases   that   I've   discovered.   So,   I'm   gonna   show   you   how   I've   created   my   YouTube   banner.   Uh,   we   start   by   creating   a   .tip   file,   which   is   the   Types   file   extension.   Now,   what   do   you   need   to   get   started   in   that   Types   document?   Basically   nothing.   In   LaTeX,   you   would   need   to   have   like   begin   document   and   all   the   preamble,   while   Types   is   very   similar   to   Markdown.   I'm   using   a   pretty   handy   NeoVim   extension   called   Types   Preview,   link   in   the   description.   It   lets   me   preview   the   document   in   a   web   browser.   This   is   live   updating.   Now,   how   do   we   create   the   banner?   Well,   first   of   all,   we   might   wanna   adjust   the   paper,   so   we   do   that   with   a   set   command.   We   might   want   to   change   the   background   to   black,   but   that's   a   bit   too   black,   so   we   might   want   to   lighten   it.   And   you   notice   the...   it's   kind   of   inspired   by   Rust,   like   this,   um,   functional   syntax   is   very   nice.   Uh,   now   we   might   want   to   set   the   text   color,   and   we   do   that   very   similarly.   And   what   kind   of   color   do   we   want?   Uh,   we   can   actually   also   start   from   black   and   then   lighten   it   a   bit.   So...   but   may-   maybe   that's,   uh,   too   harsh   on   the   eyes,   so   we   can   go   for   80%   instead.   Right.   Uh,   do   we   want   to   change   the   font   maybe?   And   this   one   can   just   read   your   font   cache   and   give   you   completions   if   you   have   the   tinymist   LSP   installed.   So,   do   we   want   to   make   the   dimensions   of   the   page   different   maybe?   We   can   do   that   by   just   typing   the   width   and   height.   Now,   I   happen   to   know   the   exact   aspect   ratio   that   is   needed   on   banners   is   this.   Okay,   and   now   the   text   is   kind   of   small,   so   let's   change   the   size   of   the   text.   Nice.   Uh,   what   if   we   want   the   text   in   the   middle   of   the   screen?   Uh,   we   could   do   an   align   with   the   first   argument   being   the   positioning.   So   maybe   in   the   middle   both   vertically   and   horizontally.   Now,   how   do   we   add   the   images?   You   probably   want   to   use   a   grid   element   because   it   arranges   things   in   a   nice   structure.   And   the   same   here,   the   LSP   will   provide   completions.   Now,   this   doesn't   really   look   good   because   all   the   images   have   different   sizes.   We   can   just   set   the   default   image   size   up   here   to   have   a   height   of   maybe   one   font   unit,   so   we   can   try   a   bit   more.   I   don't   know,   maybe   this   is   fine.   But   now,   how   do   we   have   these   two   things   overlap?   Because   we   actually   want   the   grid   to   take   up   the   full   page   and   then   this   text   is   actually   an   element   on   top   of   everything.   Instead   of   having   this   element   be   an   inline   element,   we   can   make   it,   uh,   hover   and   float   over   everything   by   using   the   place   method,   so   now   it   lives   on   its   own   universe.   Now,   how   do   we   make   this   grid   spread   out   more?   Well,   we   can   actually   just   set   the   gutter   to   be   as   much   as   possible,   a   full   fraction.   Something   that's   weird   is   this   Types,   uh,   SVG   seems   to   have,   like,   a   variable   that's   missing.   So,   what   we   actually   can   do...   and   this   is   crazy,   we   can   actually   read   in   this   SVG   as   a   string   and   replace   that   current   color   with   whatever   we   want.   Boom.   It   might   look   a   little   bit   messy,   but   remember,   this   is   all   inside   Types.   No   external   program   was   used,   so   that's   really,   uh,   neat   and,   uh,   it's   very   self-contained   That's   it.   And   you   might   think   it's   insane   to   use   a   typesetting   language   for   graphical   design,   but   I   actually   find   it   really   liberating   to   have   exact   units   and   alignments.   That's   all




---


### Whisper Local



In the past, I've used Inkscape to create graphics, but I recently discovered that types can pretty much be used for all of the use cases that I've discovered. So I'm going to show you how I've created my YouTube banner. We start by creating a .tip file, which is the types file extension. Now, what do you need to get started in a types document? Basically, nothing. In Lottic, you would need to have like begin, document and all the preamble. Well, Types is very similar to Markdown. I'm using a pretty handy NeoVim extension called Types Preview, link in the description. It lets me preview the document in a web browser. This is live octating. Now, how do we create the banner? Well, first of all, we might want to adjust the papers. So we do that with a set command. We might want to change the background to black, but that's a bit too black, so we might want to lighten it. And you notice that it's kind of inspired by rust. Like, this functional syntax is very nice. Now, we might want to set the text color. And we do that very similarly. And what kind of color do we want? We can actually also start from black and then lighten it a bit. So, but maybe that's a bit too harsh on the eyes, so we can go over 80 percent instead. Right. Do we want to change the font, maybe? And this one can just read your font cache and give you the completions. If you have the tiny missed LSP installed. So, do we want to make the dimensions of the page different, maybe? You can do that by just typing the width and height. Now, I happen to know the exact aspect ratio that is needed on banners. It's this. Okay, and now the text is kind of small. So this changes the size of the text. Nice. What if you want the text in the middle of the screen? Are we going to align with the first argument being the positioning? So, maybe in the middle both vertically and horizontally? Now, how do we add the images? You probably want to use a grid element because it arranges things in a nice structure. And the same here. The LSP will provide completions. Now, this doesn't really look good because all the images have different sizes. We can just set the default image size up here to have a height of maybe one font unit. So, we can try a bit more. I don't know. Maybe this is fine. But now, how do we have these two things overlap? Because we actually want the grid to take up the full page. And then this text is actually an element on top of everything. Instead of having this element be an inline element, we can make it hover a float over everything by using the place method. So now, it lives on its own universe. Now, how do we make this grid spread out more? Well, we can actually just set the gutter to be as much as possible a full fraction. Something that's weird is this types the SVG seems to have like a variable that's missing. So, what we actually can do, this is crazy. We can actually read in this SVG as a string and replace that current color with whatever we want. Boom, a byte look a bit messy. But remember, this is all inside types. No external program was used. So that's really neat and it's very self-contained. And that's it. And you might think it's insane to use a type setting language for graphical design. But I actually find it really liberating to have exact units and alignments. And that's all.


---


