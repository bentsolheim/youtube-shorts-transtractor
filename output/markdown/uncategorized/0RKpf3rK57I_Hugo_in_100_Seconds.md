---
title: "Hugo in 100 Seconds"
channel: "Fireship"
video_id: "0RKpf3rK57I"
url: "https://www.youtube.com/watch?v=0RKpf3rK57I"
duration: "2:33"
published: "2022-08-12"
liked_at: "2022-08-15"
category: "uncategorized"
subcategory: ""
tags: []
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-01-29T19:59:44"
---

# Hugo in 100 Seconds

**Channel**: Fireship
**Duration**: 2:33
**Published**: 2022-08-12

[Watch on YouTube](https://www.youtube.com/watch?v=0RKpf3rK57I)



## Transcripts



### Elevenlabs Api


*Speakers detected: 1*




**Speaker 0** (0.1s): Hugo,   an   open-source   static   site   generator   famous   for   being   the   fastest   way   to   render   HTML   in   the   world.   It   was   created   in   2015   by   Steve   Francia,   and   is   made   awesome   today   by   Bjorn   Erik   Peterson.   It's   similar   to   tools   like   Jekyll   and   Eleventy,   but   Hugo   is   written   in   Go   and   achieves   sub-millisecond   rendering   times.   It's   fun   to   go   fast,   but   more   importantly,   it's   an   extremely   powerful   content   management   system.   Authors   create   content   by   writing   Markdown,   which   gets   rendered   to   HTML   based   on   the   structure   of   the   file   system.   Developers   use   templates   to   control   how   the   content   is   presented.   Unlike   regular   HTML,   it   uses   Go   templates   to   interpolate   and   transform   dynamic   data   from   your   content.   Templates   can   define   variables,   perform   loops,   fetch   remote   data,   and   all   kinds   of   other   stuff   thanks   to   tons   of   built-in   Hugo   functions.   These   templates   are   organized   into   a   hierarchy   of   layouts   to   minimize   co-duplication   while   maximizing   flexibility,   and   it   can   even   manage   relationships   between   content   types   thanks   to   its   taxonomy   system,   making   it   easy   to   implement   menus,   tags,   and   categories,   all   without   the   need   for   third-party   plug-ins.   It's   used   on   awesome   websites   like   the   CloudFlare   documentation,   Smashing   Magazine,   and   Fireship.io.   To   get   started,   install   it   on   your   machine,   then   generate   a   new   site.   Create   a   new   web   page   by   writing   Markdown   in   the   content   directory.   Or   better   yet,   use   the   CLI   to   generate   it,   which   provides   a   default   schema   that   can   be   customized   in   the   archetypes   directory.   Now,   at   this   point,   you   can   install   a   theme   by   adding   a   get   submodule   to   the   themes   directory,   or   structure   the   HTML   from   scratch   using   layouts.   We   might   start   with   a   default   base   of   template,   which   will   be   rendered   on   every   page,   and   has   access   to   variables   about   the   site,   like   page   has   access   to   the   front   matter   metadata   and   the   Markdown,   and   site   has   access   to   global   data   that   we   might   find   in   that   config.toml   file.   Now,   within   the   template,   blocks   can   be   defined   that   can   be   overridden   by   other   templates.   For   example,   the   main   content   is   entirely   different   on   a   single   post   versus   a   list   of   posts.   The   single   template   can   simply   render   the   HTML   content   from   the   Markdown.   The   list   template,   though,   will   need   to   loop   over   a   range   of   pages   in   that   directory,   then   render   a   truncated   preview   of   the   content.   The   website   will   also   likely   need   a   sidebar   menu,   which   can   be   coded   as   a   partial   template   that   can   be   reused   in   other   layouts.   Hugo   creates   a   tree   of   sections   based   on   your   content   structure   that   can   be   used   to   build   dynamic   menus.   In   addition,   it   has   many   other   built-in   features,   like   syntax   highlighting,   image   processing,   multilingual   support,   and   short   codes.   But   now,   run   Hugo   server   from   the   terminal   to   view   your   site   in   the   browser   and   admire   that   blazingly   fast   build   time.   This   has   been   Hugo   in   100   seconds.   Hit   the   like   button   if   you   want   to   see   more   short   videos   like   this.   Thanks   for   watching,   and   I   will   see   you   in   the   next   one




---


### Whisper Local



Hugo, an open-source static site generator famous for being the fastest way to render HGML in the world. It was created in 2015 by Steve Francia and is made awesome today by Bjorn Eric Peterson. It's similar to tools like Jekyll and 11T, but Hugo is written in Go and achieved sub-millisecond rendering times. It's fun to go fast, but more importantly, it's an extremely powerful content management system. Authors create content by writing Markdown, which gets rendered to HGML based on the structure of the file system. Developers use templates to control how the content is presented. Unlike regular HGML, it uses Go templates to interpolate and transform dynamic data from your content. Templates can define variables, perform loops, fetch remote data, and all kinds of other stuff thanks to tons of built-in Hugo functions. These templates are organized into a hierarchy of layouts, to minimise code duplication while maximizing flexibility. And it can even manage relationships between content types thanks to its taxonomy system, making it easy to implement menus, tags, and categories, all without the need for third-party plugins. It's used on awesome websites like the Cloudflare documentation, Smashing magazine, and FireshipIO. To get started, install it on your machine, then generate a new site, create a new web page by writing Markdown in the content directory, or better yet, use the CLI to generate it, which provides a default schema that can be customized in the archetypes directory. Now at this point, you can install a theme by adding a get sub-module to the themes directory, or structure the HTML from scratch using layouts. We might start with a default base of template, which will be rendered on every page and has access to variables about the site. Like page has access to the front-matter metadata in the Markdown, and site has access to global data that we might find in the config.tomalfile. Now within the template, blocks can be defined that can be overridden by other templates. For example, the main content is entirely different on a single post versus a list of posts. The single template can simply render the HTML content from the Markdown. The list template, though, will need to loop over a range of pages in that directory, then render a truncated preview of the content. The website will also likely need a sidebar menu, which can be coded as a partial template that can be reused in other layouts. Hugo creates a tree of sections based on your content structure that can be used to build dynamic menus. In addition, it has many other built-in features like syntax, highlighting, image processing, multilingual support, and shortcodes. But now run Hugo's server from the terminal to view your site in the browser, and admire that blazingly fast build time. This has been Hugo in 100 seconds. Hit the like button if you want to see more short videos like this. Thanks for watching, and I will see you in the next one.


---


