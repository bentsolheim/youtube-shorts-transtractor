---
title: "On-the-go coding on an iPad with Blink Shell and VS Code"
channel: "Visual Studio Code"
video_id: "BsbQxSUdUOw"
url: "https://www.youtube.com/watch?v=BsbQxSUdUOw"
duration: "4:32"
published: "2022-03-03"
liked_at: "2022-12-06"
category: "uncategorized"
subcategory: ""
tags: []
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-01-29T19:59:42"
---

# On-the-go coding on an iPad with Blink Shell and VS Code

**Channel**: Visual Studio Code
**Duration**: 4:32
**Published**: 2022-03-03

[Watch on YouTube](https://www.youtube.com/watch?v=BsbQxSUdUOw)



## Transcripts



### Elevenlabs Api


*Speakers detected: 1*




**Speaker 0** (0.2s): Hi.   I'm   Carlos   from   Blink   Shell.   Blink   is   an   app   for   local   and   remote   development   on   iOS.   In   our   last   version,   we   introduced   a   new   Visual   Studio   Code   integration   that   will   boost   your   productivity   when   working   from   phones   or   tablets.   Let   me   show   you   how   it   works.   To   start,   I'm   gonna   run   the   code   command,   passing   a   dot   to   open   the   current   path.   As   you   see,   we're   now   in   a   Visual   Studio   Code   web   session,   but   I   still   have   no   files   yet.   To   complete   the   setup,   let's   install   the   Blink   FS   extension   (keyboard clicking) .   And   easy   as   that,   we   have   now   access   to   all   our   local   file   system,   but   also   to   the   any   remote   files.   I   wanna   point   out   a   few   differences   between   using   VS   Code   inside   a   browser   or   inside   Blink   Shell.   Inside   Blink,   you   will   see   that   we   have   a   full   screen   experience   without   any   browser   bars   or   any   other   interruption.   Blink   also   gives   you   an   integrated   software   keyboard   optimized   for   developers   with   special   keys   like   control,   alt,   or   command,   so   you   can   start   the   command   palette.   And   if   you   cannot   live   without   your   Emacs   or   Vim   shortcuts   like   me,   you   can   also   install   extension   and   use   the   ones   you   know.   Now,   let's   take   a   look   at   remote   development.   I'm   gonna   be   using   this   Raspberry   Pi,   but   the   same   applies   to   any   other   remote   server.   Now,   this   is   the   zero   model   with   very   limited   resources,   and   I   don't   wanna   install   a   desktop   environment   just   so   I   can   code   on   it.   So   let's   see   how   Blink   can   connect   VS   Code   to   it   instead.   First,   I'm   gonna   configure   SSH   access   to   my   Raspberry   Pi.   It's   going   to   host.   I   just   have   it   right   here.   And   then   it's   just   as   easy   as   running   code,   the   host   I'm   connecting   to,   and   the   remote   path   that   I'm   gonna   edit.   And   now,   I   am   connected   to   the   same   VS   Code   web   session   with   all   of   my   settings   there,   but   connected   to   my   Raspberry   Pi   file   system.   So   I   want   to   run   my   code,   but   if   you   remember,   there   is   no   terminal   in   the   web   version.   So   what   I   can   do   is   start   one   on   Blink   instead.   We   connect   to   our   Raspberry   Pi   and   make   the   font   smaller   and   can   open   (keyboard clicking) .   Run   our   code.   Oops.   Looks   like   I   have   small   mistake   here,   line   14.   We   save   it   and   run   again   (keyboard clicking) .   See?   We're   good   to   go.   I   have   one   more   trick   to   show   you.   Blink   can   also   connect   to   your   GitHub   Codespaces   to   give   you   a   better   experience.   So   here   I   have   Blink   documentation,   and   it   looks   like   something   broke   out.   So   let's   fire   up   a   Codespace   and   figure   out   what's   going   on.   Go   here.   And   now,   here   is   the   cool   thing.   Blink   is   registered   as   a   desktop   app,   so   if   we   press   open,   Blink   will   take   it   from   there.   Let's   now   figure   out   what's   going   on.   So   for   that,   I'm   gonna   fire   up   the   terminal   and   run   a   build.   Make   myself   smaller   here.   One   of   the   things   that   I   love   from   Codespaces   is   that   I   do   not   have   to   pollute   one   of   my   systems   with   a   lot   of   extensions   and   thing   that   I'm   never   using   it.   The   issue   seems   to   be   that,   uh,   here   in   this   file,   and   it's   in   image   called   appearance   (keyboard clicking) .   It's   like,   yeah.   The   error   is   that   it   should   be   on   caps.   So   let's   make   it   caps.   We're   gonna   run   the   build   again   (keyboard clicking) .   Now   it's   all   good.   So   we're   not   gonna   go   into   details,   but   you   know   the   drill   from   here.   You   will   commit   and   let   your   continuous   integration   system   take   over.   And   all   of   these   without   harming   any   computers   along   the   way   (sniffs) .   So   this   wraps   up   what   you   can   do   with   VS   Code   plus   Blink   Shell.   So   next   time   you're   on   the   go,   you   know   you   can   focus   on   what   you're   the   best:   code.   Thank   you.




---


### Whisper Local



Hi, I'm Carlos from Linkshell. Link is an app for local and remote development on iOS. In our last version, we introduced a new Visual Studio Code integration that will boost your productivity when working from phones or tablets. Let me show you how it works. To start, I'm going to run the code command passing a dot to open the current path. As you see, we're now in a Visual Studio Code web session, but I still have no files yet. To complete the setup, let's install the BlinkFS extension. And as you see as that, we have now access to all our local file system, but also to the any remote files. I want to point out that a few differences between using BS code inside the browser or inside BlinkShell. Inside Blink, you will see that we have a full screen experience without any browser bars or any other interruptions. Blink also gives you an integrated software keyboard optimized for developers with a special keys like control, alt, or command. So you can start the command player. And if you cannot leave without your EMAX or Beam sure gets like me, you can also install extension and use the ones you know. Now, let's take a look at remote development. I'm going to be using this Raspberry Pi, but the same applies to any other remote server. Now, this is the serial model with very limited resources. And I don't want to install the desktop environment just so I can corner it. So let's see how Blink can connect BS code to it instead. First, I'm going to configure your SSH access to my Raspberry Pi. It's going to host. I just have it right here. And then it's just as easy as rank code, the house I'm connecting to, and the remote path that I'm connected. And now, I am connected to the same BS code web session with all of my settings there, but connected to my Raspberry Pi file system. So I want to run my code. But if you remember, there is no terminal in the web version. So what I can do is start one on Blink it's dead. We connect to our Raspberry Pi. And make it fun, smaller. And you know, open. Run our code. Oops, looks like I have a small mistake. Here, like 14. Save it. Run again. See, we're good to go. I have one more trick to show you. Blink and also connect to your GitHub Go Spaces to give you a better experience. So here I have Blink documentation. And it looks like something broke out. So let's fire up a code space and figure out what's going on. Go here. Now, here is the cool thing. Blink is registered as a desktop app. So if we press open, Blink will take it from there. Let's now figure out what's going on. For that, I'm going to fire up the terminal. I'm going to build. Let me stop this more here. One of the things that I love from code spaces is that I do not have to pollute one of my systems with a lot of extensions and things that I'm going to reduce again. This seems to be that here in this file. And it's an image called a Purse. It's like, yeah, the error is that it should be on Caps. So let me get Caps. I'm going to run the bill again. Now it's all good. So we're not going to go into details, but you know the trail. From here, you will commit a ledger continuous integration system takeover. And all of these without harming any computers along the way. So this wraps up what you can do with BS code plus Blink shell. So the next time you're in the code, you know you can focus on what you're the best code. Thank you.


---


