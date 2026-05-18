---
title: "732 bytes of Python just borked every Linux machine on earth…"
channel: "Fireship"
video_id: "lkifbWtxxlk"
url: "https://www.youtube.com/watch?v=lkifbWtxxlk"
duration: "4:47"
published: "2026-05-04"
liked_at: "2026-05-05"
category: "technology"
subcategory: "cybersecurity and software vulnerabilities"
tags: ["Linux", "CVE-2026-31431", "COPPHYFAIL", "vulnerability", "privilege escalation", "kernel exploit", "AI security", "cybersecurity", "patch update", "zero-day"]
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-05-10T21:02:51"
---

# 732 bytes of Python just borked every Linux machine on earth…

**Channel**: Fireship
**Duration**: 4:47
**Published**: 2026-05-04

[Watch on YouTube](https://www.youtube.com/watch?v=lkifbWtxxlk)


## Summary

Fireship discusses COPPHYFAIL (CVE-2026-31431), a critical Linux kernel vulnerability affecting nearly every Linux distribution since 2017. The exploit, a mere 732-byte Python script, was discovered by an AI agent in just one hour and allows unprivileged local users to gain root access. While not remotely exploitable, the vulnerability underscores the importance of immediate patching across all Linux systems.


## Key Takeaways


- A critical privilege escalation vulnerability affects virtually every Linux distribution updated since 2017, requiring immediate patching

- An AI-powered scanning tool discovered the exploit in approximately one hour, demonstrating the speed and capability of AI-driven security research

- The exploit targets the Linux kernel's AF_ALG interface and AuthIncESN, allowing unprivileged users to write to the page cache of read-only files like the 'su' command

- While not remotely exploitable and requiring local access, COPPHYFAIL poses significant risk to multi-user systems and compromised machines

- The discovery highlights the need for continuous kernel updates and the emerging capability of AI agents to identify zero-day vulnerabilities




## Topics


- Linux kernel security vulnerabilities

- Privilege escalation exploits

- AI-powered vulnerability discovery

- Cybersecurity threats and patch management

- Cryptographic interface vulnerabilities




## Tags


`Linux` 

`CVE-2026-31431` 

`COPPHYFAIL` 

`vulnerability` 

`privilege escalation` 

`kernel exploit` 

`AI security` 

`cybersecurity` 

`patch update` 

`zero-day`




## Transcripts



### Elevenlabs Api


*Speakers detected: 1*




**Speaker 0** (0.1s): Ubuntu,   Susa,   Amazon   Linux,   and   Red   Hat   walked   into   a   bar   that   only   Linux   distros   can   get   into.   Th-   they   sat   around   talking   about   the   bulletproof   kernel   code   they   all   shared,   but   then,   out   of   nowhere,   a   732-byte   Python   script   penetrated   the   back   door   and   beat   them   all   to   death   with   a   baseball   bat.   The   last   week,   a   100%   reliable   logic   flaw   was   discovered   in   the   heart   of   the   Linux   kernel.   It   had   been   sitting   there   quietly   since   2017,   until   an   AI   scanning   tool   surfaced   the   issue,   wrote   an   exploit,   and   even   designed   a   fancy   website   for   it,   and   it   affects   basically   every   Linux   machine   on   planet   Earth,   or   at   least   every   machine   updated   since   2017.   That   means   if   you   run   a   Linux   server   or   you're   one   of   the   top   3%   of   absolute   units   who   run   Linux   on   desktop,   you   need   to   update   your   stuff,   like,   yesterday.   Any   script   kiddie   who   watched   this   video   I   made   a   few   weeks   ago,   it   can   easily   take   control   of   your   machine   with   tools   like   Metasploit.   It's   no   joke.   CrowdStrike   has   already   confirmed   that   attackers   are   using   this   script   in   the   wild,   and   CISA   has   already   put   it   on   the   notorious   KEV   list,   known   exploited   vulnerabilities.   In   today's   video,   we'll   look   at   the   technical   details   behind   COPPHYFAIL,   CVE-2026-31431,   and   find   out   why   Linux   sucks   and   you   should   only   ever   use   Microsoft   Windows.   (instrumental music plays)   It   is   May   4th,   2026,   and   you're   watching   The   Code   Report.   Personally,   I   love   Linux,   but   my   private   equity   Illuminati   handlers   want   me   to   tell   you   it   sucks   in   order   to   control   the   narrative   and   sell   more   copies   of   Windows.   What's   kind   of   crazy,   though,   is   that   the   going   rate   for   a   universal   Linux   privilege   escalation   on   the   gray   market   is   somewhere   between   10,000   and   seven   million   US   dollars,   and   that's   based   on   Crowdfence   bounty   pricing.   But   a   few   days   ago,   an   AI   agent   found   one   in   about   an   hour   of   scan   time,   and   Theori,   the   company   behind   this   AI-powered   hacker,   dropped   the   proof   of   concept   on   the   public   internet   for   free.   The   exploit   targets   the   Linux   kernel   directly,   and   it's   such   a   big   deal,   they   gave   it   its   own   fancy   website.   At   first,   people   were   skeptical   that   it   was   just   some   overblown   AI   slop,   but   it   was   later   confirmed   by   the   Linux   kernel   team   and   was   traced   back   to   a   few   normal-looking   commits   from   2015   and   2017.   But   the   scariest   thing   is   that   every   Linux   distro   is   affected.   Debian,   Arch,   Red   Hat,   you   name   it.   If   it   has   kernel   code   after   2017,   it   needs   to   be   updated   right   now.   But   now   let's   find   out   how   it   actually   works.   Well,   to   understand   it,   let's   take   a   look   at   the   raw   exploit   code   in   this   tiny   Python   script.   What   this   code   can   do   is   allow   an   unprivileged   local   user   to   write   four   uncontrolled   bytes   into   the   page   cache   of   any   readable   file   on   a   Linux   system   and   use   it   to   gain   root   access.   What   you'll   notice   is   that   the   code   relies   on   something   in   Linux   called   AuthIncESN,   which   means   authentication   encryption   extended   sequence   numbers.   We   don't   need   to   understand   what   this   thing   does,   but   the   important   part   is   that   it   lives   behind   Linux's   AF_AGL   interface,   which   exposes   kernel   crypto   algorithms   to   user   space.   But   AuthIncESN   has   this   weird   internal   behavior   where   it   writes   four   bytes   of   scratch   data   into   what   it   thinks   is   a   crypto   output   buffer,   but   because   of   a   bug   in   the   AF_Alg   splice   function,   that   output   buffer   can   accidentally   point   into   the   page   cache   of   a   read-only   file.   Like   in   this   Python   script,   it   points   to   the   read-only   SU   file,   and   that's   really   bad   because   SU   is   on   every   Linux   distro   and   allows   you   to   run   a   command   as   a   root   user.   The   good   news,   though,   is   that   COPPHYFAIL   is   not   remotely   exploitable,   which   means   to   run   it,   you   would   have   to   be   a   regular   user   on   a   Linux   machine,   or   the   attacker   would   have   to   gain   a   foothold   on   the   system   through   SSH   or   some   other   compromised   application.   That   means   your   Arch-based   laptop   is   probably   safe,   but   it'd   still   be   a   good   idea   to   patch   it   anyway.   What's   crazier   than   the   exploit   itself,   though,   is   how   it   was   discovered.   Like   I   mentioned,   it   was   discovered   by   an   AI   agent,   and   basically,   they   just   gave   it   a   prompt   that   said,   "Splice   can   deliver   page   cache   references   of   read-only   files   to   crypto   tx/scatter   lists.   Go   look."   And   it   only   took   one   hour   of   scan   time   to   completely   borg   every   Linux   machine   on   planet   Earth.   These   AI   hackers   are   teaching   us   that   now,   more   than   ever,   our   AI   coding   agents   need   to   be   writing   the   best-quality   slop   possible,   and   one   tool   that   can   help   you   do   that   is   CodeRabbit,   the   sponsor   of   today's   video.   They   just   launched   a   CodeRabbit   agent   for   Slack,   which   gives   your   team   an   agent   for   managing   your   entire   development   workflow   right   inside   your   Slack   channels.   You   start   by   connecting   your   team's   tools,   like   GitHub   and   Sentry,   then   bundle   them   into   a   scope   to   provide   operating   context   for   your   agent.   Then,   you   can   @mention   CodeRabbit   in   any   Slack   channel   whenever   something   comes   up,   and   it'll   pull   the   relevant   traces   to   find   the   issue,   open   a   pull   request   with   the   fix,   and   notify   you   when   it's   finished   without   you   ever   needing   to   leave   Slack.   It   also   adds   every   decision   and   pull   request   to   your   team's   knowledge   base,   so   the   agent   can   get   smarter   about   your   team's   workflow   over   time.   Try   it   out   for   free   at   the   link   below,   and   you'll   get   an   extra   $50   in   free   credits.   This   has   been   The   Code   Report,   thanks   for   watching,   and   I   will   see   you   in   the   next   one.




---


### Whisper Local



Ubuntu, Susa, Amazon Linux, and Red Hat walked into a bar that only Linux distros can get into. They sat around talking about the bulletproof kernel code they all shared, but then out of nowhere, a 732 by Python script penetrated the back door and beat them all to death with a baseball bat. The last week, a 100% reliable logic flaw was discovered in the heart of the Linux kernel. It had been sitting there quietly since 2017 until an AI scanning tool service the issue wrote an exploit and even designed a fancy website for it. And it affects basically every Linux machine on planet earth or at least every machine updated since 2017. That means if you run a Linux server or you're one of the top 3% of absolute units who run Linux on desktop, you need to update your stuff like yesterday. In a script kiddie who watched this video I made a few weeks ago, it can easily take control of your machine with tools like MetaSploit. It's no joke. ProudStrike has already confirmed that attackers are using this script in the wild, and CISA has already put it on the notorious kevList, known exploited vulnerabilities. In today's video, we'll look at the technical details behind CopyFail, a CVE-2026-31431, and find out why Linux sucks and you should only ever use Microsoft Windows. It is May 4th, 2026 and you're watching the code report. Personally, I love Linux, but my private equity illuminati handlers want me to tell you it sucks in order to control the narrative and sell more copies of Windows. What's kind of crazy though is that the going rate for Universal Linux privilege escalation on the gray market is somewhere between $10,000 and $7 million US dollars, and that's based on crowd fence bounty pricing. But a few days ago, an AI agent found one in about an hour of scan time, and Theory, the company behind this AI-powered hacker, dropped the proof of concept on the public internet for free. The exploit targets the Linux kernel directly, and at such a big deal, they gave it its own fancy website. At first, people were skeptical that it was just some overblown AI slot, but it was later confirmed by the Linux kernel team and was traced back to a few normal looking commits from 2015 and 2017. But the scariest thing is that every Linux distro is affected. Debian, Arge, Red Hat, you name it. If it has kernel code after 2017, it needs to be updated right now. But now let's find out how it actually works. Well, to understand it, let's take a look at the raw exploit code in this tiny Python script. What this code can do is allow an unprivileged local user to write four uncontrolled bytes into the page cache of any readable file on a Linux system, and use it to gain root access. What you'll notice is that the code relies on something in Linux called Auth Inc. ESN, which means authentication encryption extended sequence numbers. We don't need to understand what this thing does, but the important part is that it lives behind Linux's AF underscore AGL interface, which exposes kernel crypto algorithms to user space. But Auth Inc. ESN has this weird internal behavior where it writes four bytes of scratch data into what it thinks is a crypto output buffer. But because of a bug in the AF-ALG splice function, that output buffer can accidentally point into the page cache of a read-only file. Like in this Python script, it points to the read-only SU file. And that's really bad because SU is on every Linux distro and allows you to run a command as a root user. The good news though is that copy fail is not remotely exploitable, which means to run it, you would have to be a regular user on a Linux machine, or the attacker would have to gain a foothold on the system through SSH or some other compromised application. That means your arch-based laptop is probably safe, but it still be a good idea to patch it anyway. What's crazier than the exploit itself though is how it was discovered. Like I mentioned, it was discovered by an AI agent, and basically they just gave it a prompt that said splice can deliver page cache references of read-only files to crypto TX scatter lists, it'd go look, and it only took one hour of scan time to completely bork every Linux machine on planet earth. These AI hackers are teaching us that now more than ever are AI coding agents need to be writing the best quality slot possible. And one tool that can help you do that is code rabbit, the sponsor of today's video. They just launched a code rabbit agent for Slack, which gives your team an agent for managing your entire development workflow right inside your Slack channels. You start by connecting your team's tools like GitHub and Century, then bundle them into a scope to provide operating context for your agent. Then you can add mention code rabbit in any Slack channel whenever something comes up, and it'll pull the relevant traces to find the issue, open a pull request with the fix, and notify you when it's finished. Without you ever needing to leave Slack, it also adds every decision and pull requests to your team's knowledge base, so the agent can get smarter about your team's workflow over time. Try it out for free at the link below, and you'll get an extra $50 in free credits. If this has been the co-report, thanks for watching, and I will see you in the next one.


---


