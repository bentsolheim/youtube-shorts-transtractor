---
title: "Blazor in 100 Seconds"
channel: "Fireship"
video_id: "QXxNlpjnulI"
url: "https://www.youtube.com/watch?v=QXxNlpjnulI"
duration: "2:33"
published: "2022-09-01"
liked_at: "2022-09-02"
category: "uncategorized"
subcategory: ""
tags: []
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-01-29T19:59:44"
---

# Blazor in 100 Seconds

**Channel**: Fireship
**Duration**: 2:33
**Published**: 2022-09-01

[Watch on YouTube](https://www.youtube.com/watch?v=QXxNlpjnulI)



## Transcripts



### Elevenlabs Api


*Speakers detected: 1*




**Speaker 0** (0.3s): Blazor,   a   UI   framework   for   building   front-end   web   applications   with   HTML,   CSS,   and   not   JavaScript,   but   C#.   By   leveraging   the   power   of   WebAssembly,   it's   able   to   eliminate   JavaScript   from   your   front-end   stack.   It   was   created   at   Microsoft   in   2018   by   Steve   Sanderson,   the   developer   famous   for   creating   Knockout.js   years   earlier.   Just   like   React   and   other   modern   UI   libraries,   you   build   components,   called   Razor   Components,   that   encapsulate   parts   of   the   user   interface.   What   makes   Blazor   special   is   its   ability   to   blur   the   lines   between   client   and   server.   Thanks   to   Wasm,   you   can   run   C#   code   with   your   favorite   .NET   libraries   in   the   browser,   or   alternatively,   run   your   client-side   code   on   the   server   and   stream   changes   back   into   the   DOM   via   SignalIR,   a   tool   built   on   top   of   WebSockets   for   real-time   communication.   In   addition,   Blazor   components   are   capable   of   running   on   any   platform.   With   .NET   Maui,   you   can   reuse   your   code   natively   on   iOS,   Android,   or   desktop.   Now,   if   you're   not   convinced   C#   can   get   the   job   done   by   itself,   it   can   easily   interop   with   JavaScript   on   both   the   client   and   server.   To   get   started,   install   Visual   Studio   with   ASP.NET   capabilities,   then   generate   a   new   Blazor   WebAssembly   project.   The   root   of   your   application   contains   a   router   in   the   app.razor   file.   Notice   how   it's   structured   with   a   variety   of   built-in   components,   like   router   and   layout   view,   that   don't   need   to   be   explicitly   imported   like   a   JavaScript   app.   Now,   create   a   new   page   by   adding   a   Razor   component   to   the   pages   directory.   At   the   top   of   that   file,   add   the   page   directive   to   specify   the   URL   pattern.   We   can   then   add   a   title   using   a   built-in   Razor   component,   or   simply   add   some   plain   HTML   here.   But   now   it's   time   to   add   some   reactive   state   to   this   application,   which   can   be   accomplished   with   the   code   directive,   which   allows   us   to   write   logic   with   the   industrial   strength   reliability   of   C#.   Define   a   property   like   count,   then   use   it   in   a   template   with   the   at   symbol.   The   value   is   reactive,   so   any   time   it   changes,   the   template   will   re-render.   We   can   add   a   method   to   the   code   to   increment   the   count,   then   bind   it   to   a   button   as   the   onclick   event   handler.   Now,   to   make   the   component   look   pretty,   add   a   matching   CSS   file,   and   all   the   styles   here   will   be   scoped   to   that   component.   Now,   when   it   comes   to   sharing   logic   and   state   between   components,   Blazor   has   dependency   injection   built   in,   which   allows   you   to   write   a   class   in   one   place,   then   inject   it   into   any   component   using   the   inject   directive.   In   addition,   when   you   add   a   component   to   the   share   directory,   it   can   be   used   instantly   throughout   the   entire   application,   and   not   only   runs   on   the   web,   but   virtually   any   native   platform.   Now   use   .net   run   to   compile   the   WebAssembly   and   view   your   web   app   in   the   browser.   This   has   been   Blazor   in   100   seconds.   Hit   the   like   button   if   you   want   to   see   more   short   videos   like   this.   Thanks   for   watching,   and   I   will   see   you   in   the   next   one.




---


### Whisper Local



Blazer, a UI framework for building front-end web applications with HTML, CSS, and not JavaScript, but C sharp. By leveraging the power of WebAssembly, it's able to eliminate JavaScript from your front-end stack. It was created at Microsoft in 2018 by Steve Sanderson, the developer famous for creating knockout.js years earlier. Just like React and other modern UI libraries, you build components, called razor components that encapsulate parts of the user interface. What makes Blazer special is its ability to blur the lines between client and server. Thanks to Wasm, you can run C sharp code with your favorite .NET libraries in the browser, or alternatively, run your client-side code on the server and stream changes back into the DOM via Signal IR, a tool built on top of Web sockets for real-time communication. In addition, Blazer components are capable of running on any platform. With .NET Maui, you can reuse your code natively on iOS, Android, or Desktop. Now, if you're not convinced C sharp can get the job done by itself, it can easily interrupt with JavaScript on both the client and server. To get started, install Visual Studio with ASP.NET capabilities. Then generate a new Blazer WebAssembly project. The root of your application contains a router in the app.razor file. Notice how it's structured with a variety of built-in components like router and layout view that don't need to be explicitly imported like a JavaScript app. Now create a new page by adding a razor component to the pages directory. At the top of that file, add the page directive to specify the URL pattern. We can then add a title using a built-in razor component or simply add some plain HTML here. But now it's time to add some reactive state to this application, which can be accomplished with the code directive, which allows us to write logic with the industrial strength reliability of C sharp. Define a property like count, then use it in a template with the at symbol. The value is reactive, so anytime it changes, the template will re-render. We can add a method to the code to increment the count, then bind it to a button as the on-click event handler. Now to make the component look pretty, add a matching CSS file, and all the styles here will be scope to that component. Now when it comes to sharing logic and state between components, Blazer has dependency injection built-in, which allows you to write a class in one place, then inject it into any component using the inject directive. In addition, when you add a component to the share directory, it can be used instantly throughout the entire application, and not only runs on the web, but virtually any native platform. Now use .net run to compile the web assembly and view your web app in the browser. This has been Blazer in 100 seconds. Hit the like button if you want to see more short videos like this. Thanks for watching, and I will see you in the next one.


---


