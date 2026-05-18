---
title: "DON’T run this code!!"
channel: "typecraft"
video_id: "OsDweYCQpOI"
url: "https://www.youtube.com/watch?v=OsDweYCQpOI"
duration: "2:34"
published: "2025-03-19"
liked_at: "2025-03-23"
category: "technology"
subcategory: "programming, Linux"
tags: ["fork bomb", "bash", "linux", "system crash", "programming", "computer science", "technology", "tutorial", "tips and tricks"]
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-01-29T19:59:26"
---

# DON’T run this code!!

**Channel**: typecraft
**Duration**: 2:34
**Published**: 2025-03-19

[Watch on YouTube](https://www.youtube.com/watch?v=OsDweYCQpOI)


## Summary

The video discusses a dangerous piece of code called a "fork bomb" that can crash a computer if executed. The host walks through the code and explains how it works to overload the system with recursive processes.


## Key Takeaways


- A fork bomb is a type of code that recursively spawns new processes, eventually crashing the system due to resource exhaustion.

- The fork bomb code shown is a valid Bash script that can be run directly in the shell or as an executable file.

- The host cautions against actually running the fork bomb code, as it will definitely crash the computer.

- The host recommends subscribing for more Linux tips and tricks.




## Topics


- Fork bombs

- Bash scripting

- System crashes

- Linux system administration




## Tags


`fork bomb` 

`bash` 

`linux` 

`system crash` 

`programming` 

`computer science` 

`technology` 

`tutorial` 

`tips and tricks`




## Transcripts



### Elevenlabs Api


*Speakers detected: 1*




**Speaker 0** (0.2s): This   is   one   of   the   most   dangerous   pieces   of   code   you   can   run   on   your   computer.   It's   called   a   fork   bomb,   and   if   you   run   it,   it   will   crash   your   machine   definitely.   So   in   this   video,   I'm   definitely   gonna   run   this   code.   But   first,   let's   talk   about   how   this   works   and   why   it's   so   dangerous.   This   code   is   a   shell   script,   and   it's   valid   bash   syntax,   so   you   could   just   type   it   into   your   shell   like   I   have   here,   or   you   can   make   a   file   that   is   executable   and   execute   it.   Either   way,   it   works   the   same.   Now,   to   break   this   down,   let's   just   talk   about   it   really   quick.   It   starts   by   declaring   a   function   called   colon.   Now,   this   is   a   bit   of   a   trick.   You   see,   this   function   could   be   named   anything,   but   in   this   script,   we're   calling   the   function   colon   because   it   just   looks   cool.   Next   we   have   the   body   of   the   function,   and   you   can   see   it's   denoted   by   the   open   and   close   squiggly   braces   next   to   the   function   definition.   Now,   inside   of   the   body   of   the   function,   we   call   this   function   recursively   with   colon,   which   as   you   can   see,   is   the   name   of   the   function   itself.   Then   we   pipe   the   output   of   the   colon   function   to   itself,   and   then   we   have   an   ampersand   which   pushes   the   execution   of   the   piped   function   call   to   the   background.   Now,   this   is   an   important   detail   because   background   processes   won't   wait   for   the   function   to   complete   before   running   again.   It   will   just   run   immediately   and   indefinitely.   So   what   happens   here   is   we   fork   a   new   process   to   run   the   function   in   the   background   indefinitely,   and   this   is   what   crashes   your   computer.   Eventually   you   get   too   many   processes   taking   up   all   the   resources   of   your   computer   and   eventually   it   just   freezes   and   crashes.   In   fact,   right   here   I   have   a   little   bit   of   a   diagram   of   w-   exactly   what   happens.   You   see   we   have   the   initial   process   which   spawns   more   processes,   spawns   more   processes,   until   eventually   there's   no   more   room   left   on   your   computer   and   no   more   memory   and   it   crashes.   And   then   we   end   the   function   declaration   with   a   semicolon   which   is   typical   in   batch   functions,   and   the   last   character,   of   course,   calls   this   function   colon.   This   starts   off   the   whole   entire   thing   that   will   definitely   crash   our   computer   by   setting   off   the   fork   bomb   processes.   So,   let's   go   ahead   and   run   it   and   see   what   happens.   I   hit   enter   and   then   I   open   up   btop   to   just   check   on   the   resources.   Oh,   looks   like   my   screen's   a   little   too   small.   I   can   make   it   a   little   bit   bigger   here.   Okay,   so   now   I   see   my   resources   and,   yep,   it   looks   like   every   core   of   my   machine   is   now   taken   up.   My   RAM   is   being   used   and,   uh,   yeah.   This   doesn't   look   like   it's   doing   too   well   here.   Um,   let's   see   if   I   can   control   C   out   of   btop   and,   no   I   can't.   Oh   boy.   It's   trying   to   fork   processes   and   it   can't   because   it   looks   like   the   fork   bomb   just   took   up   everything   in   the   computer.   Uh,   yeah.   This   computer   is   definitely   messed   up.   Okay,   I'm   gonna   restart   my   computer,   but   subscribe   for   more   Linux   tips   and   tricks.   And   hey,   thanks   nerds




---


### Whisper Local



This is one of the most dangerous pieces of code you can run on your computer. It's called a fork bomb, and if you run it, it will crash your machine definitely. So in this video, I'm definitely going to run this code. But first, let's talk about how this works and why it's so dangerous. This code is a shell script and it's valid bash syntax. So you could just type it into your shell like I have here, or you could make a file that is executable and executed. Either way, it works the same. Now to break this down, let's just talk about it really quick. It starts by declaring a function called colon. Now, this is a bit of a trick. You see, this function could be named anything, but in this script, we're calling the function colon because it just looks cool. Next, we have the body of the function. And you can see it's denoted by the opening close, squiggly braces, next to the function definition. Now inside of the body of the function, we call this function recursively with colon, which as you can see is the name of the function itself. Then we pipe the output of the colon function to itself. And then we have an ampersand, which pushes the execution of the piped function call to the background. Now, this is an important detail because background processes won't wait for the function to complete before running again. It will just run immediately and indefinitely. So what happens here is we fork a new process to run the function in the background indefinitely. And this is what crashes your computer. Eventually, you get too many processes taking up all the resources of your computer and eventually it just freezes and crashes. In fact, right here, I have a little bit of a diagram of what exactly what happens. You see we have the initial process which spawns more processes, spawns more processes. Until eventually, there's no more room left on your computer and no more memory and it crashes. And then we end the function declaration with a semi colon, which is typical in batch functions. And the last character, of course, calls this function colon. This starts off the whole entire thing that will definitely crash our computer by setting off the fork bomb processes. So let's go ahead and run it and see what happens. I hit enter and then I open a B-top to just check on the resources. Oh, it looks like my screen's a little too small. I can make it a little bit bigger here. Okay, so now I see my resources and yep, it looks like every core of my machine is now taken up. My RAM is being used. And yeah, this doesn't look like it's doing too well here. Um, see if I can control C out of B-top and no, I can't. Oh, boy, it's trying to fork processes and it can't because it looks like the fork bomb just took up everything in the computer. Yeah, this computer is definitely messed up. Okay, I'm going to restart my computer but subscribe for more Linux tips and tricks and hey, thanks nerds.


---


