---
title: "Deno 2 is here… will it actually kill Node.js this time?"
channel: "Fireship"
video_id: "pcC4Dr6Wj2Q"
url: "https://www.youtube.com/watch?v=pcC4Dr6Wj2Q"
duration: "4:16"
published: "2024-09-24"
liked_at: "2024-10-20"
category: "technology"
subcategory: "programming"
tags: ["deno", "node.js", "javascript", "typescript", "runtime", "programming", "web-development", "npm", "standard-library", "compiled-code"]
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-01-29T19:59:30"
---

# Deno 2 is here… will it actually kill Node.js this time?

**Channel**: Fireship
**Duration**: 4:16
**Published**: 2024-09-24

[Watch on YouTube](https://www.youtube.com/watch?v=pcC4Dr6Wj2Q)


## Summary

The video discusses the release of Deno 2, a new JavaScript runtime that aims to improve upon Node.js by providing better TypeScript support, compatibility with Node.js and NPM, and a more robust standard library.


## Key Takeaways


- Deno 2 is now backwards compatible with Node.js and NPM, making it more accessible for developers with existing Node.js projects.

- Deno 2 has a built-in TypeScript support that allows developers to write and run TypeScript files without a separate compilation step.

- Deno 2 has a more comprehensive standard library, reducing the need for additional packages and tools like Jest, Chalk, and Lodash.

- Deno 2 can compile JavaScript code into standalone binaries that can run on multiple platforms, allowing for a more "compiled language" experience.




## Topics


- Deno 2 runtime

- TypeScript support

- Node.js compatibility

- Standard library improvements

- Compiled JavaScript binaries




## Tags


`deno` 

`node.js` 

`javascript` 

`typescript` 

`runtime` 

`programming` 

`web-development` 

`npm` 

`standard-library` 

`compiled-code`




## Transcripts



### Elevenlabs Api


*Speakers detected: 1*




**Speaker 0** (0.1s): All   the   best   programmers   in   the   world   love   JavaScript,   while   all   the   worst   programmers   in   the   world   love   to   hate   JavaScript.   I   don't   understand   why   that   is   because   I'm   a   hater   myself,   but   today,   the   JavaScript   world   just   leveled   up   big   time   with   the   release   of   Deno   2.   Many   people   thought   Deno   was   about   to   go   extinct   after   it   was   hit   by   an   asteroid   named   Bun,   but   now   it's   back   with   a   vengeance   and   provides   the   most   polished   back-end   JavaScript   experience   in   the   world.   Not   only   is   it   now   backwards   compatible   with   Node.js   and   NPM,   but   most   importantly,   it's   got   a   new   logo   that   can   dramatically   improve   the   quality   of   your   code.   In   today's   video,   we'll   break   down   all   of   its   new   features   and   find   out   if   it's   finally   time   to   take   Node.js   behind   the   barn.   It   is   September   24th,   2024   and   you're   watching   The   Code   Report.   A   lot   of   people   make   fun   of   JavaScript   because   it   has   multiple   competing   server   runtimes   like   Node,   Deno,   and   Bun,   when   really   it   should   have   zero   runtimes   and   only   ever   be   used   in   the   browser   to   trigger   pop-up   ads.   But   competition   is   good,   and   even   languages   like   Python   have   CPython,   PyPy,   and   RussPython,   and   C++   has   multiple   compilers   like   GCC   and   Clang.   For   over   a   decade,   Node.js   was   the   only   game   in   town,   but   then   one   day   its   original   creator,   Ryan   Dahl,   realized   that   its   (beep)   was   all   (beep)   up   and   decided   to   shift   the   letters   around   to   create   a   new   runtime   called   Deno.   The   killer   feature   on   the   first   iteration   was   TypeScript   support   out   of   the   box.   You   could   create   a   TS   file   and   run   it   with   no   TS   config   or   compile   step   required,   but   nowadays   you   can   even   do   that   in   Node.js.   So   why   didn't   everybody   just   drop   Node.js   and   switch   to   Deno   four   years   ago?   The   problem   is   that   it   wasn't   fully   compatible   with   Node.js   and   NPM.   Many   of   your   favorite   packages   just   wouldn't   work.   That   motivated   a   new   runtime   called   Bun   to   come   out   of   nowhere   and   seize   the   opportunity   to   not   only   provide   TypeScript   support,   but   also   NPM   compatibility.   Well,   now   Deno   2   has   thrown   the   gauntlet   down   yet   again   by   providing   full   backwards   compatibility   with   Node   and   NPM.   Like   check   this   out.   I   have   a   basic   API   written   in   Express   JS   in   plain   JavaScript.   One   easy   way   to   take   advantage   of   Deno   right   away   is   to   run   lint,   which   will   have   it   scan   my   code   and   tell   me   what   sucks   about   it.   You   can   forget   about   ESLint   or   run   Deno   format   and   forget   about   Prettier.   Or   better   yet,   I   can   start   writing   better   code   by   switching   to   TypeScript   by   simply   changing   the   file   extension   to   .TS.   Then   instead   of   NPM   run,   I   use   Deno   run   and   the   code   runs   perfectly   without   having   to   mess   around   with   a   TS   config.   And   Deno   also   forces   us   to   give   the   script   proper   permissions   to   access   the   network.   That's   pretty   cool,   but   Deno   2   now   also   fully   understands   the   package   JSON   file,   and   it   can   even   work   with   mono   repos   using   NPM   workspaces,   and   that's   huge   if   you're   someone   who   wants   to   use   Deno,   but   you'll   never   escape   the   technical   debt   of   your   existing   project   because   now   you   can   run   Deno   install   and   it   works   with   every   package   and   meta   framework   like   Next.js,   Svelte,   and   so   on.   But   you   should   also   know   that   Deno   has   its   own   package   registry   called   JSR   where   every   package   on   there   natively   supports   TypeScript.   But   one   of   the   main   goals   of   the   runtime   is   for   you   to   install   fewer   packages   because   you   don't   need   any   more   packages   in   your   node   modules   folder   mining   bitcoin   or   holding   your   machine   for   ransom.   In   Deno   2,   the   standard   library   is   fully   stable   and   eliminates   the   need   for   tools   like   Jest   for   testing,   Chalk   for   CLI   formatting,   or   Lodash   for   utilities,   just   to   name   a   few   of   the   STDs   you   can   get   here.   The   amount   of   mental   boilerplate   you   end   up   removing   with   Deno   is   pretty   staggering,   but   it   also   has   some   more   exotic   commands   that   you'll   want   to   know   about.   Like   Deno   compile   can   take   your   JavaScript   code   and   turn   it   into   a   binary   that   runs   on   Mac   OS,   Windows,   or   Linux,   allowing   you   to   larp   as   a   compiled   language   programmer.   What's   even   cooler   though   is   that   Deno   has   integrated   the   Jupyter   kernel   from   the   Python   ecosystem,   a   tool   that   allows   developers   to   create   interactive   notebooks   where   you   execute   code   block   by   block.   That's   never   really   caught   on   in   the   JavaScript   world,   but   now   that   you   can   just   run   Deno   Jupyter,   that   might   change   in   the   future.   Now,   I   know   I've   been   doing   a   lot   of   schilling   and   this   video   is   not   sponsored,   but   what   are   the   actual   drawbacks   of   switching   from   Node   to   Deno?   Well,   prior   to   version   2,   its   number   one   weakness   was   the   Node   NPM   compatibility,   but   now   that   that's   a   thing   of   the   past,   I'm   having   a   hard   time   coming   up   with   bad   things   to   say   about   it.   It's   free   and   open   source,   although   it's   maintained   by   a   for-profit   company   that   wants   to   sell   you   hosting   and   things   like   that.   In   contrast,   Node   is   part   of   the   Open   JS   Foundation   and   supported   by   tons   of   big   companies,   which   is   essential   if   you're   an   enterprise,   but   Deno   is   just   now   rolling   out   its   own   long-term   support   schedule.   But   if   you   guys   don't   buy   their   hosting,   the   company   might   run   out   of   money   and   Ryan   Dahl   will   have   to   move   on   to   his   next   project,   Odin,   the   Node.js   Deno   killer,   and   then   on   to   Endo   after   that   And   he'll   keep   doing   that   until   he   reaches   the   final   anagram   of   "done".   This   has   been   a   Code   Report.   Thanks   for   watching   and   I   will   see   you   in   the   next   one




---


### Whisper Local



All the best programmers in the world love JavaScript, while all the worst programmers in the world love to hate JavaScript. I don't understand why that is because I'm a hater myself, but today the JavaScript world just leveled up big time with the release of Dino 2. Many people thought Dino was about to go extinct after it was hit by an asteroid named Bun, but now it's back with a vengeance and provides the most polished back-end JavaScript experience in the world. Not only is it now backwards compatible with Node.js and NPM, but most importantly, it's got a new logo that can dramatically improve the quality of your code. In today's video, we'll break down all of its new features and find out if it's finally time to take Node.js behind the barn. It is September 24th, 2024, and you're watching the code report. A lot of people make fun of JavaScript because it has multiple competing server runtimes like Node, Dino, and Bun. When really, it should have zero runtimes and only ever be used in the browser to trigger pop-up ads. But competition is good, and even languages like Python have C Python, PyPy, and Rust Python, and C++ has multiple compilers like GCC and Clang. For over a decade, Node.js was the only game in town, but then one day its original creator, Ryan Dull, realized that it was all f***ed up and decided to ship the letters around to create a new runtime called Dino. The killer feature on the first iteration was TypeScript support out of the box. You could create a TS file and run it with Node.js config or compile step required, but nowadays you can even do that in Node.js. So why didn't everybody just drop Node.js and switch to Dino four years ago? The problem is that it wasn't fully compatible with Node.js and NPM. Many of your favorite packages just wouldn't work. That motivated a new runtime called Bun to come out of nowhere and seize the opportunity to not only provide TypeScript support, but also NPM compatibility. Well now Dino too is thrown the gauntlet down yet again by providing full backwards compatibility with Node and NPM. Like check this out, I have a basic API written and express JS in plain JavaScript. One easy way to take advantage of Dino right away is to run Lint, which will have it scan my code and tell me what sucks about it. You can forget about yes Lint, or run Dino format and forget about prettier. Or better yet I can start writing better code by switching to TypeScript by simply changing the file extension to .ts. Then instead of NPM run, I use Dino run and the code runs perfectly without having to mess around with a TS config. And Dino also forces us to give the script proper permissions to access the network. That's pretty cool, but Dino too now also fully understands the package JSON file and it can even work with Mono repos using NPM work spaces. And that's huge if you're someone who wants to use Dino, but you'll never escape the technical data of your existing project. Because now you can run Dino install and it works with every package and metafram work like next JS spelled and so on. But you should also know that Dino has its own package registry called JSR, where every package on there natively supports TypeScript. But one of the main goals of the runtime is for you to install fewer packages. Because you don't need any more packages in your node modules folder mining bitcoin or holding your machine for ransom. In Dino 2, the standard library is fully stable and eliminates the need for tools like just for testing, chalk for sea life formatting, or load ash for utilities, just to name a few of the STDs you can get here. The amount of mental boilerplate you end up removing with Dino is pretty staggering. But it also has some more exotic commands that you'll want to know about. Like Dino compile can take your JavaScript code and turn it into a binary that runs on macOS windows or Linux, allowing you to learn as a compiled language programmer. What's even cooler though is that Dino has integrated the Jupyter kernel from the Python ecosystem. A tool that allows developers to create interactive notebooks where you execute code block by block. That's never really caught on in the JavaScript world. But now that you can just run Dino Jupyter, that might change in the future. Now I know I've been doing a lot of shilling and this video is not sponsored. But what are the actual drawbacks of switching from node to Dino? Well prior to version 2, its number one weakness was the node and PM compatibility. But now that that's the thing of the past, I'm having a hard time coming up with bad things to say about it. It's free and open source, although it's maintained by a for-profit company that wants to sell you hosting and things like that. In contrast, node is part of the OpenJS foundation and supported by tons of big companies, which is essential if you're an enterprise. But Dino is just now ruling out its own long-term support schedule. But if you guys don't buy their hosting, the company might run out of money, and Ryan Dahl will have to move on to his next project, Odin, the node.js Dino killer. And then on to Endo after that. And he'll keep doing that until he reaches the final anagram of done. This has been the co-report, thanks for watching, and I will see you in the next one.


---


