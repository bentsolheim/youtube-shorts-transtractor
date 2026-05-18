---
title: "Anthropic Just Dropped Remote Control for Claude Code"
channel: "Ray Amjad"
video_id: "y3xzYwxQuHc"
url: "https://www.youtube.com/watch?v=y3xzYwxQuHc"
duration: "9:56"
published: "2026-02-25"
liked_at: "2026-02-25"
category: "technology"
subcategory: "programming, AI/ML"
tags: ["anthropic", "claude", "ai", "remote-control", "programming", "ai-development", "security", "sandboxing", "proxy", "tmux", "tailscale"]
transcript_sources: ["youtube_manual", "youtube_auto", "elevenlabs_api", "whisper_local"]
processed_at: "2026-02-25T18:30:27"
---

# Anthropic Just Dropped Remote Control for Claude Code

**Channel**: Ray Amjad
**Duration**: 9:56
**Published**: 2026-02-25

[Watch on YouTube](https://www.youtube.com/watch?v=y3xzYwxQuHc)


## Summary

This video discusses a new remote control feature for Anthropic's Claude AI assistant, allowing users to control and interact with Claude Code running on their local machine from their mobile devices. The video covers how to set up and use the remote control feature, as well as strategies for securing the remote sessions using sandboxing and proxy configurations.


## Key Takeaways


- Anthropic has released a new remote control feature for their Claude Code AI assistant

- The remote control feature allows users to control and interact with Claude Code running on their local machine from a mobile device

- Users can enable remote control for individual sessions or set it as the default for all future sessions

- Remote sessions can be secured using sandboxing or proxy configurations to limit the actions Claude Code can perform

- The remote control feature provides more flexibility and convenience compared to previous solutions like tmux and Tailscale




## Topics


- Anthropic's Claude AI assistant

- Remote control and interaction with local AI systems

- Securing remote AI sessions using sandboxing and proxy configurations

- Comparison to previous remote control solutions like tmux and Tailscale

- Potential future improvements and developments for the remote control feature




## Tags


`anthropic` 

`claude` 

`ai` 

`remote-control` 

`programming` 

`ai-development` 

`security` 

`sandboxing` 

`proxy` 

`tmux` 

`tailscale`




## Transcripts



### Youtube Manual



Okay, so a few hours ago, Anthropic 
released a brand new feature,   which many people are calling Anthropic's own 
version of OpenClaw, OpenClaw for grownups,   and now saying they don't even need to use 
OpenClaw or ClaudeBot anymore because they   can just replicate the same thing inside of 
Claude Code. And this new feature is being able   to control Claude Code running locally on your 
machine from your phone or another device. Now,   you could have kind of done this before by using 
tmux, Tailscale, and also Terminus on your phone.. And I've covered that before in 
my Claude Code Masterclass. But   that was like kind of a hassle to do. 
And this update makes it much simpler   because now you can just use a Claude 
Code app, kind like a messaging app. Now let's go for an example of how you can use 
this. Now you want to go to a folder. I'm going   to go to my RayOS folder, which contains all 
my life stuff that I manage with Claude Code. And then do claude rc or claude 
remote-control. Press enter. And   then that will spin up an instance of Claude Code. So the very first time you run it, you 
may see something like this where you   have to enable it. And that opens a secure 
connection from your computer to Anthropic   servers. Now I'm actually gonna run this 
in dangerously skip permissions instead. So let me stop that, do Claude dangerously 
skip permissions so it can do more things on   my computer. And what I can do is do /remote 
control to enable it for this session. And   if I want to enable it for every single 
session that I run in the future as well,   I can do /config search for remote control. And it says enable remote control for 
all sessions. I'm going to change this   to yes or true and then press 
Escape. And now remote control   will be available for every session of 
Claude Code that I run in the future. So anyways, let's make sure that we have 
the Claude app installed, open it up,   log into our account, then go to the code tab 
on the left-hand side and then find our session.   Can you go to my Google Drive folder and then 
figure out where the raw MP4 file is and then   edit the video with the, uh, video editor 
skill. So as soon as I send that message,   you can see it now appears on my computer. So it's first going to go to my Google 
Drive, but I should have been a bit   more specific because I have Google Drive 
set up locally. And recently I actually   made a brand new skill for Claude Code to 
edit my videos for me. So this video that   you're watching right now has been edited by 
Claude Code, but it's only like 95% perfect. So I still have to like clean 
up some loose ends myself. Um,   but yeah, now you can see it's now 
downloading the video that I want   edited. And whilst that's happening, 
I'm going to start a brand new session. So I could also be coding 
on projects, for example,   like I have this project right over here 
and then I can remote control this session.   Since I already had it enabled before, 
it's already enabled. So I can go back. Can you make the macOS release bump up the 
minor version? And yeah, that command sends   off to my computer and it will work normally. 
Now the nice thing is that every time there is   a permission that your computer requires because 
you're not in dangerously skip permissions,   for example, you can allow it. And that 
is one of the benefits over using tmux   and Terminus for this because it was like 
quite fiddly to allow it from your phone. Now, one of the benefits about this is that you 
have access to all your Claude Code config from   your phone. So whatever skills you have set up, 
MCP servers and so forth. So if I run claude rc,   then I can trigger plan mode and also the Exa 
MCP server that I have enabled from my phone. So let me go to the session over here. Switch 
over to plan mode. And if I press enter,   you can see it's now using the Exa MCP 
server that I have set up on my computer. Now this means that you can have MCP server set 
up for background research tasks, for example,   and then you can just be triggering the use of 
them from your phone. And now we can see that   planning mode is asking us some questions 
that we can enter in from our phone. So I   can just say like, hello, press submit, and 
I can answer a lot of questions that way. So that can be pretty helpful for just 
making plans on the go because you can go   out for lunch and then continue working on 
your application. And now going back here,   we can see Claude Code is still editing 
that video for us. So let's talk about   the most important thing here, which is security. You don't want to be on bypass permissions 
or dangerously skip permissions all the   time because that can get quite dangerous, 
especially if it's connected to internet.   Now your version of Claude Code, which has 
remote control enabled, is connected securely   via Anthropic's own servers to your phone 
or to another machine. So if I wanted to,   I could go to the Claude AI website from 
another machine And then I can see that   I have this remote session right now, which is 
the same session that is happening on my phone. And the server remote session is the one that 
is editing the video for us. But if I was kind   of worried about it accidentally being prompt 
injected by searching online or deleting a file,   I could either do one of two things, 
either use the Claude Code sandbox   or have Claude Code running on a remote 
server somewhere. So I'll show you how   you can install Claude Code on a remote 
server so you can have it run dangerously   skip permissions over there and do like 
web research for you and stuff like that. Without worrying about it accidentally 
deleting your files or doing unintended   things on your computer. So I'm 
gonna log into my Hetzner account   and then just quickly set up a server for 
myself here. So you can do create server,   choose the cheapest one, which is $3.49 a month. 
Choose— choose Germany over here, create my SSH   key and add to that here. And then call the 
server Claude Code and press create and buy. And now what I can do is SSH into that server 
copy over the install command for Claude code,   go back to the server, press enter. And 
then after it's installed, I can do Claude,   press enter. But I actually have to 
copy over this command to fix the bash,   do Claude, sign in with my Anthropic subscription. And then finally I can run tmux on the 
server, run Claude inside of tmux. Yes,   I accept. Do /remote-control, enable 
remote control for the session.. And then I can detach from this terminal 
session safely and have it running on the   cloud. So if I press Ctrl+B and then 
type in colon detach, press Enter,   then I can go back to my phone's version of Claude 
Code. And then I can see I have this interactive   session and then I can chat with it and say stuff 
like searching online, tell me about Claude Code. So I could install my MCP servers onto this 
server and then have it continuously work   for me in the background on different tasks 
and not have to worry about my computer being   on all the time. So I can do research with 
different MCP servers, make reports for me,   and even if it did get prompt injected, 
any damage that it does would be limited   to the server that it's currently on. Now, 
another way of doing this is you can use   sandboxing in Claude Code and have your remote 
control sessions run through that sandbox. So I cover much more about sandboxing in my 
master Claude Code class that will be linked   down below if you're interested. 
But to give you a brief overview,   if you make a folder like this and inside 
of your settings.local JSON file, you type   in something like this, sandbox enabled 
true, permissions default mode don't ask. I can give it a list of websites I 
can just go to and do research on.   And then I can deny any tools such as 
editing or writing tools, for example,   and bash tools. And if I start a remote 
session of Claude Code here by doing claude rc,   I can go to a session which is in the sandbox 
research environment here and then say,   go on archive and find me the latest AI papers 
and summarize 5 that look interesting to you. You can see it can go and archive and 
not ask me for permissions because that   is allowed over here. And then 
after pulling in the papers,   it gave me some interesting summaries of them. 
So if I told it to fetch masterclaudecode.com,   then you can see that it won't work because that 
URL has been blocked. But one of the problems can   be that it may still decide to go on the website 
via a curl command, which can be dangerous. But   in this case, it does not have access to 
bash tools, so it won't be able to do that. Now, one of the ways to make this stricter and 
more secure is to use a proxy. So for example,   I would want it to be able to do curl requests,   but I want to deny the WebFetch tool and the 
WebSearch tool because those would bypass the   proxy. And then I should set up a network 
port over here. So that is HTTP proxy port.   And then you want to make a proxy that looks 
kind of like this so you can get Claude Code   to write you one. And you want to make sure 
that api.anthropic.com is allowed because   that allows for the remote connection. Because 
if you don't, you may run into some problems. Now if I enable the proxy by doing node 
proxy.js, then do claude rc dangerously   skip permissions. And then I can test out the 
proxy to make sure that it works by trying to   go to my personal domain. So that should fail 
because, like, it's not allowed by the proxy. So you can see on the computer, it says 
HTTP GET blocked. But if I tell it to,   like, do masterclaudecode.com instead,   then that should work just fine 
because that is allowed by the proxy. So you can see, passed successfully via the 
proxy, and then it loaded in the page. So   this is another way that you can make sure 
that you are using remote control securely,   with dangerously skip permissions. So you could 
have like research agents that are only allowed   to go on a set of websites, for example. You 
can also block a lot of permissions to prevent   anything bad happening on your computer. 
And it's like really easy to customize. Now, one of the big differences 
from OpenClaw is that it's more   passive and less proactive. So you can 
get OpenClaw to like search online at a   scheduled interval for you. And then send 
you messages. Here it's more like passive,   so you give it and tell it to do 
something, it does it for a while. But given how popular it's gotten, I imagine that 
Claude Code or the Anthropic team will slowly be   adding them over time because it seems they kind 
of have an interest in the space. One feature that   I would really like to see is basically the 
ability to connect hooks to notifications on   your phone. So currently you can have Claude 
Code send you notifications on your computer   using like Apple Scripts or something, but if 
Anthropic allowed for those notifications to be   sent to your phone if you're remote controlling, 
I think that would make it even more powerful. But yeah, I'm sure they will be adding a lot more 
to it over time to improve it. Now it may be the   case that you no longer need to use OpenClaw 
because this satisfies a lot of use cases for   you. And I know for me personally, because I 
usually manage everything in my RayOS folder,   the fact that I can now use this remotely 
from my phone means that I can just have   it running all the time and then just be giving 
prompts to my RayOS folder to like draft emails,   download files, do some video editing, 
and a bunch of other things as well,   whilst using my Claude Code 
subscription to save on money. Now Claude Code has finished editing that 
video, so I'm going to get it to edit this   video and then finally upload it. Anyways, 
I'm sure Anthropic I think will be making   much more improvements here over time because 
they seem to be shipping a new update like   almost every single day. And if you do want 
to get my own thoughts about it and ways in   which I'm using it, then you can sign up to my 
newsletter, which will be linked down below. You do get access to a bunch 
of bonus free videos as well   that you won't find here on the YouTube channel.


---


### Youtube Auto



Okay, so a few hours ago, Enropic released a brand new feature which many people are calling Enropek's own version of OpenClaw. OpenClaw for grown-ups and now saying they don't even need to use OpenClaw or Cloudbot anymore because they can just replicate the same thing inside of cloud code. And this new feature is being able to control cloud code running locally on your machine from your phone or another device. Now, you could have kind of done this before by using T-mok Toscale and also Terminus on your phone. And I've covered that before in my Cloud Code master class, but that was like kind of a hassle to do. And this update makes it much simpler because now you can just use a cloud code app, kind of like a messaging app. Now, let's go for an example of how you can use this. Now, you want to go to a folder. I'm going to go to my ray OS folder, which contains all my life stuff that I manage with cloud code and then do claude RC or cloud remote control. Press enter and then that will spin up an instance of cloud code. So the very first time you run it, you may see something like this where you have to enable it. And that opens a secure connection from your computer to Anthropic servers. Now I'm actually going to run this in dangerously skip permissions instead. So let me stop that. Do claud dangerously skip permissions so it can do more things on my computer. And what I can do is do / remote control to enable it for this session. And if I want to enable it for every single session that I run in the future as well, I can do /config. Search for remote control and it says enable remote control for all sessions. I'm going to change this to yes or true and then press escape. And now remote control will be available for every session of cloud code that I run in the future. So anyways, let's make sure that we have the cloud app installed. Open it up. Log into our account. Then go to the codes tab on the left hand side and then find our session. Can you go to my Google Drive folder and then figure out where the raw MP4 file is and then edit the video with the uh video editor skill? So, as soon as I send that message, you can see it now appears on my computer. So, it's first going to go to my Google Drive, but I should have been a bit more specific because I have Google Drive set up locally. And recently, I actually made a brand new skill for Cloud Code to edit my videos for me. So, this video that you're watching right now has been edited by Cloud Code, but it's only like 95% perfect. cuz I still have to like clean up some loose ends myself. Um, but yeah, now you can see it's now downloading the video that I want edited. And whilst that's happening, I'm going to start a brand new session. So, I could also be coding on projects, for example, like I have this projects right over here. And then I can remote control this session since I already had it enabled before. It's already enabled. So, I can go back. Can you make the Mac OS release and bump up the minor version? And yeah, that command sends off to my computer and it will work normally. Now the nice thing is that every time there is a permission that your computer requires because you're not in dangerously skip permissions for example you can allow it and that is one of the benefits over using T-Mox and Terminus for this because it was like quite fiddly to allow it from your phone. Now one of the benefits about this is that you have access to all your cloud code config from your phone. So whatever skills you have set up MCP servers and so forth. So if I run claude RC then I can trigger plan mode and also the exit MCP server that I have enabled from my phone. So, let me go to the session over here. Switch over to plan mode. And if I press enter, you can see it's now using the exit MCP server that I have set up on my computer. Now, this means that you can have MCP server set up for background research tasks, for example. And then you can just be triggering the use of them from your phone. And now we can see that planning mode is asking us some questions that we can enter in from our phone. So, I can just say like hello, press submit, and I can answer a lot of questions that way. So that can be pretty helpful for just making plans on the go because you can go out for lunch and then continue working on your application. And now going back here, we can see Claude Code is still editing that video for us. So let's talk about the most important thing here which is security. You don't want to be on bypass permissions or dangerously skip permissions all the time because that can get quite dangerous especially if it's connected to internet. Now your version of cloud code which has remote control enabled is connected securely via Entropic's own servers to your phone or to another machine. So if I wanted to, I could go to the claw AI website from end of a machine and then I can see that I have this remote session right now, which is the same session that is happening on my phone. And this other remote session is the one that is editing the video for us. But if I was kind of worried about it accidentally being prompt injected by searching online or deleting a file, I could either do one of two things. Either use the Cloud Code sandbox or have Claude Code running on a remote server somewhere. So I'll show you how you can install Claude Code on a remote server. So you can have it run dangerously skip permissions over there and do like web research for you and stuff like that without worrying about it accidentally deleting your files or doing unintended things on your computer. So I'm going to log into my Herznet account and then just quickly set up a server for myself here. So you can do create server, choose the cheapest one, which is $349 a month. Choose choose Germany over here. Create my SSH key and add that here. And then call the server cloud code and press create and buy. And now what I can do is SSH into that server. Copy over the install command for cloud code. Go back to server. Press enter. And then after it's installed, I can do claude, press enter. But I actually have to copy over this command to fix the bash. Do claude. Sign in with my Enropic subscription. And then finally, I can run T-Mox on the server. Run claude inside of T-Mo. Yes, I accept. Do/ remote control. Enable remote control for the session. And then I can detach from this terminal session safely and have it running on the cloud. So if I press CtrlB and then type in colon detach, press enter. Then I can go back to my phone's version of cloud code. And then I can see I have this interactive session. And then I can chat with it and say stuff like searching online tell me about cloud code. So I could install my MCP servers onto this server and then have it continuously work for me in the background on different tasks and not have to worry about my computer being on all the time. So I can do research with different MCP servers, make reports for me, and even if it did get prompt injected, any damage that it does would be limited to the server that it's currently on. Now, another way of doing this is you can use sandboxing in cloud code and have your remote control sessions run through that sandbox. So I cover much more about sandboxing in my master cloud code class that will be linked down below if you're interested. But to give you a brief overview, if you make a folder like this and inside of your settings.local local JSON file. You type in something like this. Sandbox enabled, true. Permissions, default mode, don't ask. I can give it a list of websites I can just go to and do research on. And then I can deny any tools such as editing or writing tools for example and bash tools. And if I start a remote session of cloud code here by doing claude RC, I can go to a session which is in the sandbox research environment here and then say go on archive and find me the latest AI papers and summarize five that look interesting to you. You can see it can go on archive and not ask me for permissions because that is allowed over here. And then after pulling in the papers, it gave me some interesting summaries of them. So if I told it to fetch mastercloudcode.com, then you can see that it won't work because that URL has been blocked. But one of the problems can be that it may still decide to go on the website via a curl command, which can be dangerous. But in this case, it does not have access to bash tool. So it won't be able to do that. Now, one of the ways to make this structure and more secure is to use a proxy. So, for example, I would want it to be able to do color requests, but I want to deny the web fetch tool and the web search tool because those would bypass a proxy. And then I should set up a network port over here. So, that is HTTP proxy port. And then you want to make a proxy that looks kind of like this. So, you can get cloud code to write you one. And you want to make sure that api.fropic.com is allowed because that allows for the remote connection because if you don't, you may run into some problems. Now if I enable the proxy by doing node proxy.js then do claude rc dangerously skip permissions and then I can test out the proxy to make sure that it works by trying to go to my personal domain. So that should fail because uh like it's not allowed by the proxy. So you can see on the computer it says http get blocked. But if I tell it to like do mastercloudcode.com instead then that should work just fine because that is allowed by the proxy. So you can see pass successfully via the proxy and then it loaded in the page. So this is another way that you can make sure that you're using remote control securely with dangerously skip permissions. So you could have like research agents that are only allowed to go on a set of websites for example. You can also block a lot of permissions to prevent anything bad happening on your computer. And it's like really easy to customize. Now one of the big differences from OpenClaw is that it's more passive and less proactive. So you can get openclaw to like search online at a scheduled interval for you and then send you messages. Here it's more like passive. So you give it and tell it to do something. It does it for a while. But given how popular it's gotten, I imagine that Claude Code or the Enthropic team will slowly be adding them over time because it seems they kind of have an interest in the space. One feature that I would really like to see is basically the ability to connect hooks to notifications on your phone. So currently you can have cloud code send you notifications on your computer using like Apple script or something. But ifropic allowed for those notifications to be sent to your phone if you're remote controlling I think that would make it even more powerful. But yeah, I'm sure they will be adding a lot more to it over time to improve it. Now it may be the case that you no longer need to use openclaw because this satisfies a lot of use cases for you. And I know for me personally because I usually manage everything in my Ray OS folder. The fact that I can now use this remotely from my phone means that I can just have it running all the time and then just be giving prompts to my ROS folder to like draft emails, download files, do some video editing and a bunch of other things as well whilst using my Cloud Code subscription to save on money. Now, Cloud Code has finished editing that video. So, I'm going to get it to edit this video and then finally upload it. Anyways, I'm sure will be making much more improvements here over time because they seem to be shipping a new update like almost every single day. And if you do want to get my own thoughts about it and ways in which I'm using it, then you can sign up to my newsletter which will be linked down below. You do get access to a bunch of bonus free videos as well that you won't find here on the YouTube


---


### Elevenlabs Api


*Speakers detected: 1*




**Speaker 0** (0.2s): Okay.   So   a   few   hours   ago,   Anthropic   released   a   brand   new   feature,   which   many   people   are   calling   "Anthropic's   own   version   of   OpenCloud,"   "OpenCloud   for   grownups,"   and   now   saying   they   don't   even   need   to   use   OpenCloud   or   Claude   Bot   anymore   because   they   can   just   replicate   the   same   thing   inside   of   Claude   Code.   And   this   new   feature   is   being   able   to   control   Claude   Code   running   locally   on   your   machine   from   your   phone   or   another   device.   Now,   you   could   have   kind   of   done   this   before   by   using   tmux,   Tailscale,   and   also   Terminus   on   your   phone.   And   I've   covered   that   before   in   my   Claude   Code   masterclass.   But   that   was,   like,   kind   of   a   hassle   to   do,   and   this   update   makes   it   much   simpler   because   now   you   can   just   use   a   Claude   Code   app   kind   of   like   a   messaging   app.   Now   let's   go   through   an   example   of   how   you   can   use   this.   Now,   you   wanna   go   to   a   folder.   I'm   going   to   go   to   my   Ray   OS   folder,   which   contains   all   my   life   stuff   that   I   manage   with   Claude   Code,   and   then   do   clauderc   or   claude-remote-control.   Press   enter,   and   then   that   will   spin   up   an   instance   of   Claude   Code.   So   the   very   first   time   you   run   it,   you   may   see   something   like   this   where   you   have   to   enable   it,   and   that   opens   a   secure   connection   from   your   computer   to   your   Anthropic   servers.   Now,   I'm   actually   gonna   run   this   in   dangerously   skip   permissions   instead.   So   let   me   stop   that.   Do   claude   dangerously   skip   permissions,   so   it   can   do   more   things   on   my   computer.   And   what   I   can   do   is   do   /remote-control   to   enable   it   for   this   session.   And   if   I   want   to   enable   it   for   every   single   session   that   I   run   in   the   future   as   well,   I   can   do   /config,   search   for   "remote-control,"   and   it   says,   "Enable   'Remote   Control'   for   all   sessions."   I'm   gonna   change   this   to   "yes"   or   "true,"   and   then   press   escape.   And   now   remote   control   will   be   available   for   every   session   of   Claude   Code   that   I   run   in   the   future.   So   anyways,   let's   make   sure   that   we   have   the   Claude   app   installed.   Open   it   up,   log   in   to   our   account,   then   go   to   the   Codes   tab   on   the   left-hand   side,   and   then   find   our   session.   "Can   you   go   to   my   Google   Drive   folder   and   then   figure   out   where   the   raw   MP4   file   is   and   then   edit   the   video   with   the,   uh,   video   editor   skill?"   So   as   soon   as   I   send   that   message,   you   can   see   it   now   appears   on   my   computer.   So   it's   first   gonna   go   to   my   Google   Drive,   but   I   should   have   been   a   bit   more   specific   because   I   have   Google   Drive   set   up   locally.   And   recently,   I   actually   made   a   brand-new   skill   for   Claude   to   edit   my   videos   for   me.   So   this   video   that   you're   watching   right   now   has   been   edited   by   Claude   Code.   But   it's   only   like   95%   perfect,   so   I   still   have   to,   like,   clean   up   some   loose   ends   myself.   Um,   but   yeah,   now   you   can   see   it's   now   downloading   the   video   that   I   want   edited.   And   whilst   that's   happening,   I'm   gonna   start   a   brand-new   session.   So   I   could   also   be   coding   on   projects,   for   example,   like   I   have   this   project   right   over   here,   and   then   I   can   remote   control   this   session.   Since   I   already   had   it   enabled   before,   it's   already   enabled.   So   I   can   go   back.   "Can   you   make   the   MacOS   release   and   bump   up   the   minor   version?"   And   yeah,   that   command   sends   off   to   my   computer,   and   it   will   work   normally.   Now,   the   nice   thing   is   that   every   time   there   is   a   permission   that   your   computer   requires   because   you're   not   in   "dangerously   skip   permissions,"   for   example,   you   can   allow   it,   and   that   is   one   of   the   benefits   over   using   tmux   and   Terminus   for   this,   because   it   was,   like,   quite   fiddly   to   allow   it   from   your   phone.   Now,   one   of   the   benefits   about   this   is   that   you   have   access   to   all   your   Claude   Code   config   from   your   phone.   So   whatever   skills   you   have   set   up,   MCP   servers   and   so   forth.   So   if   I   run   clauderc,   then   I   can   trigger   plan   mode   and   also   the   exit   MCP   server   that   I   have   enabled   from   my   phone.   So   let   me   go   to   the   session   over   here,   switch   over   to   plan   mode,   and   if   I   press   enter,   you   can   see   it's   now   using   the   exit   MCP   server   that   I   have   set   up   on   my   computer.   Now,   this   means   that   you   can   have   MCP   servers   set   up   for   background   research   tasks,   for   example,   and   then   you   can   just   be   triggering   the   use   of   them   from   your   phone.   And   now   we   can   see   that   planning   mode   is   asking   us   some   questions   that   we   can   enter   in   from   our   phone.   So   I   can   just   say,   like,   "Hello,"   press   submit,   and   I   can   answer   a   lot   of   questions   that   way.   So   that   can   be   pretty   helpful   for   just   making   plans   on   the   go   because   you   can   go   out   for   lunch   and   then   continue   working   on   your   application.   And   now   going   back   here,   we   can   see   Claude   Code   is   still   editing   that   video   for   us.   So   let's   talk   about   the   most   important   thing   here,   which   is   security.   You   don't   want   to   be   on   bypass   permissions   or   dangerously   skipped   permissions   all   the   time,   because   that   can   get   quite   dangerous,   especially   if   it's   connected   to   internet.   Now,   your   version   of   Claude   Code   which   has   remote   control   enabled   is   connected   securely   via   Anthropic's   own   servers   to   your   phone   or   to   another   machine.   So   if   I   wanted   to,   I   could   go   to   the   Claude   AI   website   from   another   machine,   and   then   I   can   see   that   I   have   this   remote   session   right   now,   which   is   the   same   session   that   is   happening   on   my   phone.   And   this   other   remote   session   is   the   one   that   is   editing   the   video   for   us.   But   if   I   was   kind   of   worried   about   it   accidentally   being   prompt   injected   by   searching   online   or   deleting   a   file,   I   could   either   do   one   of   two   things.   Either   use   the   Claude   Code   sandbox   or   have   Claude   Code   running   on   a   remote   server   somewhere.   So   I'll   show   you   how   you   can   install   Claude   Code   on   a   remote   server   so   you   can   have   it   run   dangerously   skipped   permissions   over   there   and   do,   like,   web   research   for   you   and   stuff   like   that   without   worrying   about   it   accidentally   deleting   your   files   or   doing   unintended   things   on   your   computer.   So   I'm   gonna   log   in   to   my   Herdsnet   account   and   then   just   quickly   set   up   a   server   for   myself   here.   So   you   can   do   create   server,   choose   the   cheapest   one   which   is   $3.49   a   month,   choose,   choose   Germany   over   here,   create   my   SSH   key   and   add   that   here,   and   then   call   the   server   "Claude   Code"   and   press   create   and   buy.   And   now   what   I   can   do   is   SSH   into   that   server,   copy   over   the   install   command   for   Claude   Code,   go   back   to   server,   press   enter.   And   then   after   it's   installed   I   can   do   claude,   press   enter.   But   I   actually   have   to   copy   over   this   command   to   fix   the   bash,   do   claude,   sign   in   with   my   Anthropic   subscription,   and   then   finally   I   can   run   tmux   on   the   server,   run   Claude   inside   tmux,   yes   I   accept,   do   /remote-control,   enable   remote   control   for   the   session,   and   then   I   can   detach   from   this   terminal   session   safely   and   have   it   running   on   the   cloud.   So   if   I   press   control   B   and   then   type   in   ":detach,"   press   enter,   then   I   can   go   back   to   my   phone's   version   of   Claude   Code,   and   then   I   can   see   I   have   this   interactive   session,   and   then   I   can   chat   with   it   and   say   stuff   like,   "Searching   online,   tell   me   about   Claude   Code."   So   I   could   install   my   MCP   servers   onto   this   server   and   then   have   it   continuously   work   for   me   in   the   background   on   different   tasks   and   not   have   to   worry   about   my   computer   being   on   all   the   time.   So   it   can   do   research   with   different   MCP   servers,   make   reports   for   me,   and   even   if   it   did   get   prompt   injected,   any   damage   that   it   does   would   be   limited   to   the   server   that   it's   currently   on.   Now,   another   way   of   doing   this   is   you   can   use   sandboxing   in   Claude   Code   and   have   your   remote   control   sessions   run   through   that   sandbox.   So   I   cover   much   more   about   sandboxing   in   my   master   Claude   Code   class.   There   will   be   links   down   below   if   you're   interested.But   to   give   you   a   brief   overview,   if   you   make   a   folder   like   this,   and   inside   of   your   settings.Local   JSON   file,   you   type   in   something   like   this,   "SandboxEnabled   true,   Permissions   defaultMode   DON'T_ASK,"   I   can   give   it   a   list   of   websites   I   can   just   go   to   and   do   research   on.   And   then   I   can   deny   any   tools   such   as   editing   or   writing   tools,   for   example,   and   batch   tools.   And   if   I   start   a   remote   session   of   Claude   Code   here   by   doing   "Claude   RC,"   I   can   go   to   Session,   which   is   in   the   Sandbox   Research   environment   here,   and   then   say,   "Go   and   archive   and   find   me   the   latest   AI   papers,   and   summarize   five   that   look   interesting   to   you."   You   can   see   it   can   go   and   archive   and   not   ask   me   for   permissions   because   that   is   allowed   over   here.   And   then   after   pulling   in   the   papers,   it   gave   me   some   interesting   summaries   of   them.   So   if   I   told   it   to   "Fetch   masterclaudecode.com,"   then   you   can   see   that   it   won't   work   because   that   URL   has   been   blocked.   But   one   of   the   problems   can   be   that   it   may   still   decide   to   go   on   the   website   via   a   curl   command,   which   can   be   dangerous.   But   in   this   case   it   does   not   have   access   to   a   batch   tool,   so   it   won't   be   able   to   do   that.   Now,   one   of   the   ways   to   make   this   stricter   and   more   secure   is   to   use   a   proxy.   So   for   example,   I   would   want   it   to   be   able   to   do   curl   requests,   but   I   want   to   deny   the   web   fetch   tool   and   the   web   search   tool,   because   those   would   bypass   the   proxy.   And   then   I   should   set   up   a   network   port   over   here,   so   that   is   HTTP   proxy   port,   and   then   you   want   to   make   a   proxy   that   looks   kind   of   like   this,   so   you   can   get   Claude   Code   to   write   you   one.   And   you   want   to   make   sure   that   "api.anthropic.com"   is   allowed,   because   that   allows   for   the   remote   connection,   because   if   you   don't,   you   may   run   into   some   problems.   Now,   if   I   enable   the   proxy   by   doing   "Node   proxy.JS,"   then   do   "Claude   RC   dangerously   skip   permissions,"   and   then   I   can   test   out   the   proxy   to   make   sure   that   it   works   by   trying   to   go   to   my   personal   domain.   So   that   should   fail,   because,   uh,   like,   it's   not   allowed   by   the   proxy.   So   you   can   see   on   the   computer   it   says,   "HTTP   GET   blocked."   But   if   I   tell   it   to,   like,   do   "masterclaudecode.com"   instead,   then   that   should   work   just   fine   because   that   is   allowed   by   the   proxy.   So   you   can   see,   "Passed   successfully   by   the   proxy,"   and   then   it   loaded   in   the   page.   So   this   is   another   way   that   you   can   make   sure   that   you're   using   remote   control   securely   with   dangerously   skipped   permissions.   So   you   could   have,   like,   research   agents   that   are   only   allowed   to   go   on   a   set   of   websites,   for   example.   You   can   also   block   a   lot   of   permissions   to   prevent   anything   bad   happening   on   your   computer,   and   it's,   like,   really   easy   to   customize.   Now,   one   of   the   big   differences   from   OpenClaude   is   that   it's   more   passive   and   less   proactive.   So   you   can   get   OpenClaude   to,   like,   search   online   at   a   scheduled   interval   for   you   and   then   send   you   messages.   Here,   it's   more,   like,   passive,   so   you   give   it   and   tell   it   to   do   something,   it   does   it   for   a   while.   But   given   how   popular   it's   gotten,   I   imagine   that   Claude   Code   or   the   Anthropic   team   will   slowly   be   adding   them   over   time,   because   it   seems   they   kind   of   have   an   interest   in   this   space.   One   feature   that   I   would   really   like   to   see   is   basically   the   ability   to   connect   hooks   to   notifications   on   your   phone.   So   currently,   you   can   have   Claude   Code   send   you   notifications   on   your   computer   using,   like,   Apple   Scripts   or   something.   But   if   Anthropic   allowed   for   those   notifications   to   be   sent   to   your   phone   if   you're   remote   controlling,   I   think   that   would   make   it   even   more   powerful.   But   yeah,   I'm   sure   they   will   be   adding   a   lot   more,   too,   over   time   to   improve   it.   And   that   may   be   the   case   that   you   no   longer   need   to   use   OpenClaude   because   this   satisfies   a   lot   of   use   cases   for   you.   And   I   know   for   me   personally,   because   I   usually   manage   everything   in   my   Ray   OS   folder,   the   fact   that   I   can   now   use   this   remotely   from   my   phone   means   that   I   can   just   have   it   running   all   the   time,   and   then   just   be   giving   prompts   to   my   Ray   OS   folder   to,   like,   draft   emails,   download   files,   do   some   video   editing,   and   a   bunch   of   other   things   as   well,   whilst   using   my   Claude   Code   subscription   to   save   on   money   Now,   Claude   Code   has   finished   editing   that   video,   so   I'm   gonna   get   it   to   edit   this   video   and   then   finally   upload   it.   Anyways,   I'm   sure   Anthropic   will   be   making   much   more   improvements   here   over   time,   because   they   seem   to   be   shipping   a   new   update,   like,   almost   every   single   day.   And   if   you   do   want   to   get   my   own   thoughts   about   it   and   ways   in   which   I'm   using   it,   then   you   can   sign   up   to   my   newsletter,   which   will   be   linked   down   below.   You   do   get   access   to   a   bunch   of   bonus   free   videos   as   well   that   you   won't   find   here   on   the   YouTube   channel




---


### Whisper Local



Okay, so a few hours ago, and Frappek released a brand new feature which many people are calling and Frappek's own version of OpenClaw, OpenClaw for grown-ups, and now saying they don't even need to use OpenClaw or Cloudbot anymore because they can just replicate the same thing inside of CloudCode. And this new feature is being able to control CloudCode running locally on your machine from your phone or another device. Now, you could have kind of done this before by using Teamworks, TailScale, and also Terminus on your phone, and I've covered that before in my Cloud Code Masterclass. But that was kind of a hassle to do, and this update makes it much simpler because now you can just use a CloudCode app, kind of like a messaging app. Now, let's go for an example of how you can use this. Now, you want to go to Folder, I'm going to go to my RayOS Folder which contains all my life stuff that I manage with CloudCode, and then do Cloud RC or Cloud Remote Control. Presenter, and then that will spin up an instance of CloudCode. So the very first time you run it, you may see something like this where you have to enable it, and that opens a secure connection from your computer to anthropic servers. Now, I'm actually going to run this in dangerously skip permissions instead. So let me stop that. Do Cloud dangerously skip permissions, so you can do more things on my computer. And what I can do is do slash Remote Control to enable it for this session. And if I want to enable it for every single session that I run in the future as well, I can do slash config search for remote control, and it says enable remote control all sessions. I'm going to change this to yes or true, and then press escape. And now remote control will be available for every session of CloudCode that I run in the future. So anyways, let's make sure that we have the Cloud up installed, open it up, log into our account, then go to the codes tab on the left hand side, and then find our session. Can you go to my Google Drive folder and then figure out where the raw MP4 file is, and then edit the video with the video editor skill. So as soon as I send a message, you can see now appears on my computer. So it's first going to go to my Google Drive, but I should be in a bit more specific because I have Google Drive set up locally. And recently I actually made a brand new skill for CloudCode to edit my videos for me. So this video that you're watching right now has been edited by CloudCode. But it's only like 95% perfect, so I still have to clean up some recents myself. But yeah, now you can see it's now downloading the video that I want edited. And whilst that's happening, I'm going to start a brand new session. So I could also be coding on projects, for example, like I have this project right over here. And then I can remote control this session. Since I already had it enabled before, it's already enabled. So I can go back, can you make the macOS release and bump up the minor version? And yeah, that command sends off to my computer and it will work normally. Now the nice thing is that every time that is a permission that your computer requires because you're not in dangerously skip permissions, for example, you can allow it. And that is one of the benefits over using Teamox and Terminus for this because it was like quite fairly to allow it from your phone. Now one of the benefits about this is that you have access to all your CloudCode config from your phone. So whatever skills you have set up, MCP servers and so forth. So if I run CloudLC, then I can trigger plan mode and also the exit MCP server that I have enabled from my phone. So let me go to the session over here, switch over to plan mode. And if I press enter, you can see it's now using the exit MCP server that I have set up on my computer. Now this means that you can have MCP server set up for background research tasks, for example, and then you can just be triggering the use of them from your phone. And now we can see that planning mode is asking us some questions that we can enter in from our phone. So I can just say like hello, press submit, and I can answer a lot of questions that way. So that can be pretty helpful for just making plans on the go because you can go out for lunch and then continue working on your application. And now going back here, we can see CloudCode is still editing that video for us. So let's talk about the most important thing, hey, which is security. You don't want to be on bypass permissions or dangerously skip permissions all the time because that can get quite dangerous, especially if it's connected to internet. Now your version of CloudCode, which has remote controller enabled is connected securely via and fropex own servers to your phone or to another machine. So if I wanted to, I could go to the cloud AI website from another machine, and then I can see that I have this remote session right now, which is the same session that is happening on my phone. And the server remote session is the one that is editing the video for us. But if I was kind of worried about it accidentally being prompt injected by searching online or deleting a file, I could either do one of two things, either use the CloudCode sandbox or have CloudCode running on a remote server somewhere. So I'll show you how you can install CloudCode on a remote server so you can have it run dangerously skip permissions over there and do web research for you and stuff like that without worrying about it accidentally deleting your files or doing unintended things on your computer. So I'm going to log into my HeadsNet account and then just quickly set up a server for myself here. So you can do create server, choose the cheapest one, which is $3.49 a month, choose Germany over here, create my SSH key and add to that here, and then call the server CloudCode and press create and buy. And then what I can do is SSH and set server, copy it over the install command for CloudCode, go back to server, press enter. And then after it's installed, I can do Cloud, press enter, but I actually have to copy over this command to fix the bash, do Cloud, sign in with my infropic subscription, and then finally I can run T-mux on the server, run Cloud inside T-mux, yes I accept do slash remote control, enable remote control for the session, and then I can detach from this terminal session safely and have it running on the Cloud. So if I press control B and then type in colon, detach press enter. Then I can go back to my phone's version of CloudCode and then I can see I have this interactive session and then I can chat with it and say stuff like searching online tell me about CloudCode. So I could install my MCP servers onto this server and then have it continuously work for me in the background on different tasks and they'll have to worry about my computer being on all the time. So I can do research with different MCP servers, make reports for me, and even if it did get prompt injected, any damage that it does would be limited to the server that is currently on. Now, another way of doing this is you can use sandboxing in CloudCode and have your remote control sessions run through that sandbox. So I cover much more about sandboxing in my master CloudCode class that will be linked down below if you're interested, but to give you a brief overview, if you make a folder like this and inside of your settings.local.json file, you type in something like this, sandbox enabled true permissions default mode, don't ask. I can give a list of websites, I can just go to and do research on and then I can deny any tools such as editing or writing tools for example and bash tools. And if I start a remote session of CloudCode here by doing Cloud RC, I can go to session which is in the sandbox research environment here and then say go on archive and find me the latest AI papers and summarize five that look interesting to you. You can see can go on archive and not ask me for permissions because that is allowed over here. And then after pulling in the papers, it gave me some interesting summaries of them. So if I told it to fetch master CloudCode.com, then you can see that it won't work because that URL has been blocked. But one of the problems can be that it may still decide to go on the website via a killer command which can be dangerous, but in this case, it does not have access to bash tools so it won't be able to do that. Now one of the ways to make this stricter and more secure is to use a proxy. So for example, I would want it to be able to do color requests, but I want to deny the web fetch tool and the web search tool because those would bypass a proxy. And then I should set up a network port over here. So that is HTTP proxy port. And then you want to make a proxy that looks kind of like this. So you can get CloudCode to write you on. And you want to make sure that API dot and project.com is allowed because that allows for the remote connection because if you don't, you may run into some problems. Now if I enable a proxy by doing node proxy.js, then do cloud RC dangerously skip permissions. And then I can test out the proxy to make sure that it works by trying to go to my personal domain. So that should fail because like it's not allowed by the proxy. So you can see on the computer, it says HTTP get blocked. But if I tell it to like do mastercloud code.com instead, then that should work just fine because that is allowed by the proxy. So you can see pass successfully via the proxy and then it loaded in the page. So this is another way that you can make sure that you're using remote control securely. We have dangerously skip permissions. So you could have like research agents that are only allowed to go on a set of websites. For example, you can also block a lot of permissions to prevent anything bad happening on your computer. And it's like really easy to customize. Now one of the big differences from OpenClaw is that it's more passive and less proactive. So you can get OpenClaw to like such a line at a scheduled interval for you and then send you messages here. It's more like passive. So you give it and tell it to do something. It does it for a while. But given how popular it's got. And I imagine that cloud code or the infropic team will slowly be adding them over time because it seems they kind of have an interest in the space. One feature that I would really like to see is basically the ability to connect hooks to notifications on your phone. So currently you can have cloud codes and you notifications on your computer using like Apple script or something. But if my phropic allowed for those notifications to be sent to your phone, if you're remote controlling, I think that would make it even more powerful. But yeah, I'm sure they will be adding a lot more to over time to improve it. Now maybe the case that you no longer need to use OpenClaw because it satisfies a lot of use cases for you. And I know for me personally because I usually manage everything in my RAOS folder. The fact that I can now use this remotely for my phone means that I can just have it running all the time and then just be giving prompts to my RAOS folder to like draft emails, download files, do some video editing and a bunch of other things as well. Whilst using my cloud code subscription to save on money. Now cloud code has finished editing that video so I'm going to get it to edit this video and then finally upload it. Anyways, I'm showing phropic will be making much more improvements here over time because they seem to be shipping a new update like almost every single day. And if you do want to get my own thoughts about it and ways in which I'm using it, then you can sign up to my newsletter which will be linked down below. You do get access to a bunch of bonus free videos as well that you won't find here on the YouTube channel.


---


