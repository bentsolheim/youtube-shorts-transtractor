---
title: "How to Learn Anything Faster Using AI (Claude + ElevenLabs MCP + Perplexity MCP)"
channel: "GritAI Studio"
video_id: "z6rQdSjiFxM"
url: "https://www.youtube.com/watch?v=z6rQdSjiFxM"
duration: "12:30"
published: "2025-05-13"
liked_at: "2025-05-13"
category: "technology"
subcategory: "artificial intelligence"
tags: ["AI", "machine learning", "text-to-speech", "web search", "personalized learning", "audio content", "micro-lessons", "on-demand education", "productivity", "lifelong learning"]
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-01-29T19:59:24"
---

# How to Learn Anything Faster Using AI (Claude + ElevenLabs MCP + Perplexity MCP)

**Channel**: GritAI Studio
**Duration**: 12:30
**Published**: 2025-05-13

[Watch on YouTube](https://www.youtube.com/watch?v=z6rQdSjiFxM)


## Summary

The video demonstrates how to use AI tools like Claude, ElevenLabs, and Perplexity to generate custom audio learning content on any topic, creating a personalized 'podcast teacher' experience.


## Key Takeaways


- AI assistants like Claude can be extended with 'Model Context Protocols' (MCPs) to integrate with external services like text-to-speech (ElevenLabs) and web search (Perplexity)

- The combined capabilities allow generating high-quality, up-to-date audio lessons on any topic, which can be listened to on-the-go

- This system enables personalized, on-demand learning content creation for a wide range of use cases, from academic topics to hobbies and industry knowledge




## Topics


- AI-powered learning content creation

- Integrating AI assistants with external tools and services

- Customized audio lessons and micro-learning

- Leveraging text-to-speech and web search capabilities




## Tags


`AI` 

`machine learning` 

`text-to-speech` 

`web search` 

`personalized learning` 

`audio content` 

`micro-lessons` 

`on-demand education` 

`productivity` 

`lifelong learning`




## Transcripts



### Elevenlabs Api


*Speakers detected: 4*




**Speaker 0** (0.4s): Imagine   having   your   own   personal   podcast   teacher   that   can   create   custom   micro   lessons   on   literally   any   topic   you're   interested   in.   And   the   best   part?   You   don't   need   any   technical   skills   to   make   this   happen.   Effective   time   management   techniques?


**Speaker 1** (16.7s): In   our   fast   paced   world   where   demands   seem   endless,   mastering   the   art   of   managing   your   time   isn't   just   helpful,   it's   essential.


**Speaker 0** (24.3s): A   motivational   podcast   to   improve   my   running   technique   while   I'm   running?


**Speaker 2** (29.1s): I'm   your   running   coach   for   the   next   few   minutes,   and   I'm   excited   to   help   you   make   real-time   adjustments   to   run   more   efficiently.


**Speaker 0** (35.8s): How   to   improve   your   public   speaking   skills?


**Speaker 1** (38.7s): In   the   next   few   minutes,   I'll   share   proven   techniques   to   help   you   become   a   more   engaging   and   confident   speaker.


**Speaker 0** (44.1s): The   history   of   rap   music?


**Speaker 2** (46.2s): And   today   we're   diving   into   the   rich   and   vibrant   history   of   rap   music.


**Speaker 0** (50.3s): I've   even   created   book   summaries.


**Speaker 2** (53.4s): I'm   excited   to   share   with   you   one   of   history's   most   influential   texts   on   strategy   and   warfare,   The   Art   of   War   by   Sun   Tzu.


**Speaker 0** (62.3s): That's   right.   With   the   help   of   Claude   and   the   new   ElevenLabs   MCP   server,   you   can   now   generate   high   quality   audio   lessons   that   you   can   listen   to   during   your   commute,   workout,   or   whenever   you   have   some   downtime   about   any   topic   of   your   choice.   Let's   dive   in   and   unlock   your   new   learning   superpower.   Hey   everyone,   welcome   back   to   the   channel.   Today,   I'm   going   to   show   you   something   that's   going   to   completely   change   how   you   learn   new   things.   Before   we   jump   in,   let   me   quickly   explain   what   MCP   is   for   those   of   you   who   might   be   new   to   the   channel.   MCP   stands   for   Model   Context   Protocol,   and   it's   basically   a   way   for   AI   assistants   like   Claude   or   Cursor   to   access   data   or   use   external   tools   and   services.   Think   of   it   as   a   way   to   give   Claude   superpowers   to   go   beyond   just   text   conversations.   Instead   of   being   limited   to   what   Claude   already   knows,   MCPs   let   Claude   connect   to   other   services.   And   in   today's   case,   ElevenLabs'   amazing   voice   technology,   and   as   a   bonus,   we'll   also   give   Claude   access   to   Perplexity   for   up-to-date   research.   All   right.   Let's   start   by   setting   up   ElevenLabs   in   Claude.   This   is   super   straightforward.   First,   you'll   need   an   ElevenLabs   API   key.   You   can   sign   up   using   my   affiliate   link   in   the   description   below.   There's   also   a   free   tier   with   10,000   credits   per   month   to   get   you   started.   If   you've   never   used   ElevenLabs   before,   we   made   a   whole   video   on   getting   started   here.   Okay,   so   let's   now   add   the   ElevenLabs   MCP.   We'll   follow   the   instructions   on   this   page.   Let's   now   open   Claude,   go   to   settings,   and   paste   in   the   ElevenLabs   MCP   in   our   Claude   config   file.   Now   let's   add   our   API   key.   Now   for   convenience,   I'll   also   add   the   file   system   MCP   server,   which   simply   lets   us   access   files   on   our   computer.   This   just   makes   it   a   lot   easier   to   create   and   play   back   our   audio   files.   All   right.   Now   that's   done,   all   we   need   to   do   is   restart   Claude.   Let's   take   it   for   a   spin.   First,   I'll   open   up   a   new   conversation   with   Claude   and   ask   it   to   use   the   ElevenLabs   MCP.   Let's   see   how   this   works   with   a   simple   example.   Please   turn   this   text   into   audio   using   ElevenLabs.   We'll   hit   allow   as   Claude   tries   to   use   the   ElevenLabs   MCP   to   create   audio   from   text.   Now   let's   ask   Claude   to   play   our   audio   file.


**Speaker 1** (230.5s): While   AI   tools   make   development   accessible   to   everyone,   they   become   even   more   powerful   when   combined   with   coding   knowledge.   That's   why   our   course   teaches   you   to   code   alongside   AI,   not   through   dry   computer   science   lectures,   but   through   hands-on   practice   with   AI   assistance.


**Speaker 0** (248.1s): Pretty   cool,   huh?   Let's   try   another   one.   Hey,   can   you   tell   me   what   voices   I   have   access   to   in   ElevenLabs?   Okay,   so   now   let's   make   use   of   my   cloned   voice.   Great.   Please   make   this   text   in   my   voice   using   Alex   full   voice   clone.   While   AI   tools   make   development   accessible   to   everyone,   they   become   even   more   powerful   when   combined   with   coding   knowledge.   Pretty   cool,   right?   The   quality   of   voice   produced   by   ElevenLabs   is   pretty   insane.   I   even   find   it   difficult   to   tell   the   difference,   and   it's   my   cloned   voice.   One   last   example.   To   make   use   of   the   speech-to-speech   functionality   in   ElevenLabs.   Can   you   transcribe   what   I'm   saying   in   the   audio   file   on   my   desktop   and   play   it   back   using   the   Santa   Claus   voice?


**Speaker 3** (314.3s): While   AI   tools   make   development   accessible   to   everyone,   they   become   even   more   powerful   when   combined   with   coding   knowledge.


**Speaker 0** (324.0s): Now   let's   take   this   to   the   next   level   and   create   our   microlearning   system.   So   now   we'll   set   up   a   more   comprehensive   system   that   will   let   us   choose   any   topic,   have   Claude   do   the   research   and   create   a   script,   and   then   convert   that   script   to   audio   using   ElevenLabs,   and   then   save   that   audio   so   that   we   can   listen   to   it   later.   First,   we'll   create   a   new   project   in   Claude.   Then   we'll   set   our   project   instructions   to   something   like   this.   Now,   I   made   these   project   instructions   using   the   Anthropic   console,   which   is   a   great   tool   for   generating   really   powerful   prompts.   We   made   a   whole   video   about   the   Anthropic   console   that   you   can   check   out   in   the   description   below.I'll   also   put   a   link   to   the   prompt   so   you   can   use   it   if   you   like,   but   in   essence,   this   prompt   tells   Claude   to   be   an   expert   teacher   that   will   do   research   on   any   topic   that   the   user   provides   and   generate   a   three-to-five-minute   educational   script   about   the   topic,   structured   as   a   podcast   episode.   It   also   gives   some   instructions   around   the   tone   of   voice,   language   to   use,   and   that   it   will   turn   the   script   into   audio   using   ElevenLabs   at   the   end.   Now,   you   can   of   course   add   to   this,   saying   for   instance   that   it   should   create   a   whole   series   of   episodes   about   this   topic,   breaking   it   down   into   micro   lessons.   You   can   add   a   step   where   you   review   the   script   before   turning   it   into   audio.   It's   all   up   to   you.   But   for   the   purpose   of   this   demonstration,   let's   have   Claude   do   all   the   work   for   us.   Let's   test   this   out   with   our   first   topic.   I'm   interested   in   a   basic   introduction   to   quantum   computing.   Now   we   can   sit   back   and   watch   Claude   do   its   magic.   After   the   research,   it   starts   putting   together   the   script   for   us.   And   now,   finally,   it's   making   use   of   the   ElevenLabs   MCP   to   turn   that   script   into   audio.


**Speaker 3** (445.7s): Hello,   curious   minds.   Welcome   to   today's   micro   lesson,   where   we're   diving   into   the   fascinating   world   of   quantum   computing.   I'm   your   host,   and   today   we're   exploring   a   technology   that   sounds   like   science   fiction,   but   is   rapidly   becoming   science   fact.


**Speaker 0** (475.6s): That's   so   cool.   Our   very   own   micro   lesson   on   quantum   computing.   Now,   I   did   promise   a   bonus   to   take   this   to   the   next   level,   so   let's   add   the   Perplexity   MCP   to   ensure   our   content   is   up-to-date   and   accurate.   When   connected   to   Claude,   the   Perplexity   Ask   MCP   server   enables   it   to   perform   live   web   searches   and   return   highly   relevant,   up-to-date   responses,   enhancing   its   ability   to   provide   real-time   knowledge.   We'll   follow   the   instructions   on   this   page.   Let's   add   the   server   to   our   Claude   config   file.   Now   all   we   need   to   do   is   add   our   Perplexity   API   key   and   restart   Claude.   Let's   check   that   it's   working   properly.   Hey   Claude,   ask   Perplexity   what   the   latest   Bitcoin   price   is.   Okay,   so   now   let's   update   our   project   instruction   to   include   the   Perplexity   MCP.   Let's   simply   add   that   it   should   use   the   Perplexity   MCP   to   research   the   latest   information   on   the   topic   before   making   the   script.   Let's   take   this   for   a   final   spin   with   a   topic   that   would   definitely   require   the   latest   available   research   to   make   sense.   Let's   do   an   introduction   to   the   ongoing   global   trade   conflicts   and   tariff   wars,   make   it   easy   to   understand.


**Speaker 1** (565.3s): Hello,   and   welcome   to   today's   micro   lesson.   I'm   your   host,   and   today   we're   diving   into   a   topic   that   affects   the   price   of   your   smartphone,   your   favorite   imported   foods,   and   even   the   global   economy   as   a   whole,   trade   conflicts   and   tariff   wars.


**Speaker 0** (594.9s): Wow.   You're   of   course   not   limited   to   one   lesson.   Now   that   you've   seen   how   to   create   these   micro   lessons,   the   possibilities   are   really   endless.   You   can,   for   instance,   create   a   series   of   lessons   on   topics   you're   trying   to   learn   and   listen   to   them   during   your   daily   commute.   You   can   generate   explanations   of   complex   concepts   that   you   can   review   before   exams,   or   you   can   make   custom   audio   guides   for   hobbies   or   skills   that   you're   developing.   You   can   also   create   personalized   learning   content   for   kids   or   students,   and   you   can   even   generate   mini   podcasts   about   industry   news   in   your   professional   field.   It's   not   limited   to   learning   either.   You   can   use   this   to   generate   motivational   content,   audio   files   for   meditation   or   workouts.   Just   use   your   imagination.   The   possibilities   are   truly   endless.   You   can   transfer   these   audio   files   to   your   phone   or   any   portable   device   and   learn   on   the   go.   Let   me   quickly   show   you   a   few   more   examples   of   topics   I've   created   lessons   for.   Effective   time   management   techniques.


**Speaker 1** (658.2s): In   our   fast-paced   world,   where   demands   seem   endless,   mastering   the   art   of   managing   your   time   isn't   just   helpful,   it's   essential.


**Speaker 0** (665.8s): A   motivational   podcast   to   improve   my   running   technique   while   I'm   running.


**Speaker 2** (670.6s): I'm   your   running   coach   for   the   next   few   minutes,   and   I'm   excited   to   help   you   make   real-time   adjustments   to   run   more   efficiently.


**Speaker 0** (677.3s): How   to   improve   your   public   speaking   skills.


**Speaker 1** (680.2s): In   the   next   few   minutes,   I'll   share   proven   techniques   to   help   you   become   a   more   engaging   and   confident   speaker.


**Speaker 0** (685.6s): The   history   of   rap   music.


**Speaker 2** (687.7s): And   today   we're   diving   into   the   rich   and   vibrant   history   of   rap   music.


**Speaker 0** (691.8s): I've   even   created   book   summaries.


**Speaker 2** (694.9s): I'm   excited   to   share   with   you   one   of   history's   most   influential   texts   on   strategy   and   warfare,   The   Art   of   War   by   Sun   Tzu.


**Speaker 0** (703.7s): And   there   you   have   it,   your   own   personal   podcast-style   micro   lesson   creator   powered   by   Claude   and   ElevenLabs,   for   literally   any   topic   you   choose.   This   is   just   one   example   of   how   MCPs   are   revolutionizing   what's   possible   with   AI.   The   ability   to   connect   different   services   together   creates   incredible   new   opportunities   for   learning,   productivity,   and   creativity.   If   you   found   this   video   helpful,   please   give   this   video   a   thumbs-up   and   subscribe   to   see   more   ways   you   can   use   MCPs   to   enhance   your   workflow   and   learning   process.   Let   me   know   in   the   comments   what   topics   you're   creating   micro   lessons   about,   or   if   you   have   any   questions   about   the   setup   we   covered   today.   Thanks   a   lot   for   watching,   and   I'll   see   you   in   the   next   video.




---


### Whisper Local



Imagine having your own personal podcast teacher that can create custom micro lessons on literally any topic you're interested in and the best part you don't need any technical skills to make this happen. Effective time management techniques. In our fast paced world where demands seem endless, mastering the art of managing your time isn't just helpful. It's essential. A motivational podcast to improve my running technique while I'm running. I'm your running coach for the next few minutes and I'm excited to help you make real-time adjustments to run more efficiently. How to improve your public speaking skills? In the next few minutes, I'll share proven techniques to help you become a more engaging and confident speaker. The history of rap music. And today we're diving into the rich and vibrant history of rap music. I've even created book summaries. I'm excited to share with you one of history's most influential texts on strategy and warfare. The art of war by Sun Tzu. That's right. With the help of Claude and the new 11 Labs MCP server, you can now generate high quality audio lessons that you can listen to during your commute workout or whenever you have some downtime about any topic of your choice. Let's dive in and unlock your new learning superpower. Hey everyone, welcome back to the channel. Today I'm going to show you something that's going to completely change how you learn new things. Before we jump in, let me quickly explain what MCP is for those of you who might be new to the channel. MCP stands for model context protocol and it's basically a way for AI assistants like Claude or cursor to access data or use external tools and services. Think of it as a way to give Claude superpowers to go beyond just text conversations. Instead of being limited to what Claude already knows, MCPs let Claude connect to other services. And in today's case, 11 Labs amazing voice technology. And as a bonus, we'll also give Claude access to perplexity for up to date research. Alright, let's start by setting up 11 Labs in Claude. This is super straightforward. First you'll need an 11 Labs API key. You can sign up using my affiliate link in the description below. There's also a free tier with 10,000 credits per month to get you started. If you've never used 11 Labs before, we made a whole video on getting started here. Okay, so let's now add the 11 Labs MCP. We'll follow the instructions on this page. Let's now open Claude, go to settings and paste in the 11 Labs MCP in our Claude config file. Now let's add our API key. Now for convenience, I'll also add the file system MCP server, which simply lets us access files on our computer. This just makes it a lot easier to create and playback our audio files. Alright, now that's done, all we need to do is restart Claude. Let's take it first bin. First, I'll open up a new conversation with Claude and ask it to use the 11 Labs MCP. Let's see how this works with a simple example. Please turn this text into audio using 11 Labs. We'll hit allow as Claude tries to use the 11 Labs MCP to create audio from text. Now let's ask Claude to play our audio file. While AI tools make development accessible to everyone, they become even more powerful when combined with coding knowledge. That's why our course teaches you to code alongside AI. Not through dry computer science lectures, but through hands-on practice with AI assistance. Pretty cool, huh? Let's try another one. Hey, can you tell me what voices I have access to in 11 Labs? Okay, so now let's make use of my Claude voice. Great. Please make this text in my voice using Alex Fool Voice Claude. While AI tools make development accessible to everyone, they become even more powerful when combined with coding knowledge. Pretty cool, right? The quality of voice produced by 11 Labs is pretty insane. I even find it difficult to tell the difference, and it's my Claude voice. One last example. To make use of the speech-to-speech functionality in 11 Labs. Can you transcribe what I'm saying in the audio file on my desktop and play it back using the Santa Claus voice? While AI tools make development accessible to everyone, they become even more powerful when combined with coding knowledge. Now let's take this to the next level and create our micro learning system. So now we'll set up a more comprehensive system that will let us choose any topic, have Claude do the research and create a script, and then convert that script to audio using 11 Labs. And then save that audio so that we can listen to it later. First, we'll create a new project in Claude. Then we'll set our project instructions to something like this. Now I made these project instructions using the Anthropic console, which is a great tool for generating really powerful prompts. We made a whole video about the Anthropic console that you can check out in the description below. I'll also put a link to the prompt so you can use it, if you like. But in essence, this prompt tells Claude to be an expert teacher that will do research on any topic that the user provides and generate a three to five minute educational script about a topic structured as a podcast episode. It also gives some instructions around the tone of voice, language to use, and that it will turn the script into audio using 11 Labs at the end. Now you can of course add to this, saying for instance that it should create a whole series of episodes about this topic, breaking it down into micro lessons. You can add a step where you review the script before turning it into audio. It's all up to you. But for the purpose of this demonstration, let's have Claude do all the work for us. Let's test this out with our first topic. I'm interested in a basic introduction to quantum computing. Now we can sit back and watch Claude do its magic. After the research, it starts putting together the script for us. And now finally, it's making use of the 11 Labs MCP to turn that script into audio. Hello curious minds. Welcome to today's micro lesson where we're diving into the fascinating world of quantum computing. I'm your host and today we're exploring a technology that sounds like science fiction but is rapidly becoming science fact. That's so cool. Our very own micro lesson on quantum computing. Now I did promise a bonus to take this to the next level. So let's add the perplexity MCP to ensure our content is up to date and accurate. When connected to Claude, the perplexity ask MCP server enables it to perform live web searches and return highly relevant up to date responses, enhancing its ability to provide real-time knowledge. We'll follow the instructions on this page. Let's add the server to our Claude config file. Now all we need to do is add our perplexity API key and restart Claude. Let's check that it's working properly. Hey Claude, ask perplexity what the latest Bitcoin price is. Okay, so now let's update our project instruction to include the perplexity MCP. Let's simply add that it should use the perplexity MCP to research the latest information on the topic before making the script. Let's take this for a final spin with a topic that would definitely require the latest available research to make sense. Let's do an introduction to the ongoing global trade conflicts and tariff wars, making it easy to understand. Hello and welcome to today's micro lesson. I'm your host and today we're diving into a topic that affects the price of your smartphone, your favorite imported foods, and even the global economy as a whole. Trade conflicts and tariff wars. Wow, you're of course not limited to one lesson. Now that you've seen how to create these micro lessons, the possibilities are really endless. You can, for instance, create a series of lessons on topics you're trying to learn and listen to them during your daily commute. You can generate explanations of complex concepts that you can review before exams, or you can make custom audio guides for hobbies or skills that you're developing. You can also create personalized learning content for kids or students, and you can even generate mini podcasts about industry news in your professional field. It's not limited to learning either. You can use this to generate motivational content, audio files for meditation or workouts, just use your imagination. The possibilities are truly endless. You can transfer these audio files to your phone or any portable device and learn on the go. Let me quickly show you a few more examples of topics I've created lessons for. Effective time management techniques. In our fast paced world where demands seem endless, mastering the art of managing your time isn't just helpful. It's essential. A motivational podcast to improve my running technique while I'm running. I'm your running coach for the next few minutes, and I'm excited to help you make real-time adjustments to run more efficiently. How to improve your public speaking skills? In the next few minutes, I'll share proven techniques to help you become a more engaging and confident speaker. The history of rap music? And today we're diving into the rich and vibrant history of rap music. I've even created book summaries. I'm excited to share with you one of history's most influential texts on strategy and warfare, the art of war by Sun Tzu. And there you have it. Your own personal podcast style micro lesson creator, power by Claude and 11 Labs, for literally any topic you choose. This is just one example of how MCPs are revolutionizing what's possible with AI. The ability to connect different services together creates incredible new opportunities for learning productivity and creativity. If you found this video helpful, please give this video a thumbs up and subscribe to see more ways you can use MCPs to enhance your workflow and learning process. Let me know in the comments what topics you're creating micro lessons about or if you have any questions about the setup we covered today. Thanks a lot for watching and I'll see you in the next video.


---


