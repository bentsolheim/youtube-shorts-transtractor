---
title: "This is no joke: the SBC hobby is dying"
channel: "Jeff Geerling"
video_id: "HeX22LnKdFY"
url: "https://www.youtube.com/watch?v=HeX22LnKdFY"
duration: "6:33"
published: "2026-04-01"
liked_at: "2026-04-02"
category: "technology"
subcategory: "hardware"
tags: ["raspberry pi", "single-board computers", "hardware prices", "dram shortage", "microcontrollers", "micropython", "esp home", "hardware hobbies", "tech enthusiasts", "embedded systems"]
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-04-12T12:24:29"
---

# This is no joke: the SBC hobby is dying

**Channel**: Jeff Geerling
**Duration**: 6:33
**Published**: 2026-04-01

[Watch on YouTube](https://www.youtube.com/watch?v=HeX22LnKdFY)


## Summary

The video discusses the rising prices of single-board computers (SBCs) like the Raspberry Pi, which is making them less accessible for hobbyists and small projects. The presenter explores the reasons behind these price increases and provides recommendations for alternative options.


## Key Takeaways


- Prices of Raspberry Pi models and other SBCs have increased significantly, with some models now costing 150% more than their initial launch price

- The primary driver for these price increases is the rising cost of DRAM used in these SBCs, with a reported sevenfold increase in DRAM pricing

- Some SBC projects have been canceled entirely due to the inability to obtain the necessary memory components

- The presenter recommends moving to older, less expensive Raspberry Pi models like the Pi 3 and Zero 2W, which still offer good value

- Turning to microcontrollers and alternative platforms like MicroPython and ESPHome may be viable options for certain projects




## Topics


- Raspberry Pi and single-board computer pricing

- Causes of SBC price increases, including DRAM shortages and supply chain issues

- Impact of rising prices on the SBC hobbyist community

- Alternative hardware options and platforms for small projects and hobbies

- The changing landscape of the SBC market and its implications for enthusiasts




## Tags


`raspberry pi` 

`single-board computers` 

`hardware prices` 

`dram shortage` 

`microcontrollers` 

`micropython` 

`esp home` 

`hardware hobbies` 

`tech enthusiasts` 

`embedded systems`




## Transcripts



### Elevenlabs Api


*Speakers detected: 1*




**Speaker 0** (0.3s): It's   no   joke.   Even   though   Raspberry   Pi   posted   this   on   April   1st,   there's   a   new   three   gigabyte   Raspberry   Pi   4   that   costs   $83.75,   and,   uh,   they've   also   increased   the   price   of   other   Pis.   Like   this   16   gigabyte   Pi   5   is   now   $299.99.   That   is   an   increase   of   150%   over   its   already   pretty   high   price   when   it   was   launched,   and   the   problem   is   that   all   the   RAM,   all   the   DRAM   that   goes   into   these   things   has   been   skyrocketing   in   price.   Eben   Upton,   in   his   blog   post   said   there's   been   a   sevenfold   increase   in   DRAM   pricing,   and   everybody   is   wanting   this   LPDDR4   DRAM   and,   uh,   (sighs)   you   know,   whatever   the   problems   are   that   are   causing   this   shortage,   whether   it's   AI,   uh,   obligations   that   aren't   actually   materializing,   uh,   people   lying   about   the   amount   of,   uh,   DRAM   that   they   need   and   reserve   from   foundries,   whether   it's,   uh,   collusion   or   whatever,   uh,   from   the,   the   DRAM   companies   that   supply   these   things,   I   don't   know.   The   one   thing   that   I   do   know   is   that   all   these   things   kind   of   are   conspiring   together   to,   I   think,   kind   of   kill   off   a   lot   of   things   that,   uh,   people   used   to   love   to   do,   like   buying   SBCs   and   doing   fun   projects   with   them.   If   the   company   that   you   buy   your   SBC   from   is,   uh,   not   already   affected,   they   will   be,   and   I   guarantee   they   are   already,   but   some   people   have   passed   on   the   price   increases   already.   Other   ones   have   yet   to   and   have   some   old   stock   that   they're   still   trying   to   move   out.   Uh,   but   in   talking   with   other   companies   that   make   SBCs   besides   Raspberry   Pi,   there   have   been   SBC   projects   that   have   been   completely   canceled   because   they   can't   get   memory.   Like   this   16   gig   Pi   5,   there's   not   many   people   that   are   gonna   pay   300   bucks   for   one   of   these.   I   only   have   one,   and   that's   because   it   was   already   a   dubious   value   at,   uh,   120   bucks   when   I   bought   it.   At   300   bucks,   there's   no   reason   to   buy   this   unless   you   have,   like,   a   product   that   has   to   have   just   this   and   you're   selling   it   for   a   profit,   and   even   your   profit   would   get,   uh,   cut   into   quite   deeply   by   having   a,   a,   a   price   go   up   150%   of   a   component   in   it.   But   it's   just   crazy.   I,   I   put   together   a   few   charts   here.   So   this   first   chart   is   showing,   showing   the   price   increase   since   launch   of   the   Pi   5   two   gig   and   four   gig   and   16   gig,   and   now   they   have   a   one   gig   and,   of   course,   that   three   gigabyte,   and   you're,   you're   wondering   like,   "Why   three   gigabytes?   That's   a   weird   memory   amount."   Well,   they're   using   two   1.5   gig   chips.   That   saves   cost   because   the   1.5   gig   chips   can   be   had   in   greater   supply   than   the   one   gig,   two   gig,   four   gig,   those   kind   of   things,   uh,   for   various   reasons,   but   that's   why   Raspberry   Pi   is   doing   it.   They   actually   redesigned   the   PCB   of   the   Pi   4   to   allow   for   two   chips   instead   of   one,   which   is   crazy.   Like,   they   haven't   done   that   on   any   Pi   yet,   and   now   they're   doing   it   on   the   Pi   4   because   of   this   unprecedented   rise   in   prices.   Anyway,   that's,   uh,   kind   of   depressing   on   its   own,   but   then   if   you   look   SBCs   overall,   uh,   right   now   there   are   some,   like,   uh,   there   are   some   that   are   very   good   value   if   you   can   pick   them   up.   The   Radxa   Dragon   Q6A,   which   I   haven't   done   a   full   video   on.   I've   done   a   full   set   of   testing   on   it,   and   I,   I   like   the   thing   and   I   want   to   recommend   it,   but   I   just   haven't   had   time   (laughs)   to   make   a   full   video   on   it.   Uh,   that   is   probably   the   best   value   SBC   you   can   get   right   now,   and   it   uses   a   Qualcomm   chip   on   it.   Uh,   the   Rock   5C   is   also   a   good   value,   but   I've   seen   it   going   out   of   stock   a   lot.   Um,   other   than   that,   I've,   I've   tested   the   Orange   Pi   5   and   Pi   5   Pro.   Those   are   both   very   good   boards,   uh,   but   those   are   going   up   (laughs)   in   price   even   more   than   the   Pi,   so   it's   like   th-   those   were   great   values,   but   n-   now   it's   2026   and   that's   just   not   a   thing.   If   I   look   at   the   eight   gig   RAM   models,   again,   the   Q6A   right   now   if   you   can   get   it,   that   is   the   best   value   SBC   you   can   get   right   now.   It's...   Again,   it's   a   Qualcomm   chip,   so   things...   There's   some   caveats   there,   but,   uh,   Radxa   currently   has   enough   stock,   I   guess,   of   their   memory   that   they're   able   to   put   these   things   out   at,   uh,   prices   that   aren't   sky-high,   but   they're   going   up   and   they're   gonna   continue   rising.   The   other   thing   in   all   of   these,   uh,   slides   that   you'll   notice   is   that   the   mini   PCs,   which   used   to   be   a   great   value,   are   now   just   a   good   value.   They're   still   a   better   value,   like   if   you   buy   one,   one   of   these   mini   PCs,   it   comes   with   an   SSD,   it   comes   with   a   case,   all   that   kind   of   stuff.   You   don't   have   to   buy   anything   extra,   uh,   but   it   used   to   be   like   a   scorchingly   good   value   compared   to   most   SBCs,   but   now   they're   just   on   par   basically.   But   again,   like   (laughs)   the   16   gig   Pi   5,   that   is   just...   I,   I   don't,   I   don't   know   who   will   buy   one   of   these   things.   It's,   it's   a   crazy   amount   of,   of   money   to   pay   for   an   SBC   with   the   performance   that   it   has   and   the   features   that   it   has.   And,   you   know,   there,   there's   been   backlash   against   Raspberry   Pi   for   this   stuff   and   it's   like,   yeah,   they   are   a   public   company   now   so   they're   trying   to   turn   a   profit,   and,   um,   I,   I   think   the   biggest   takeaway   from   this   is   for   the   hobbyist,   for   people   who   are   doing   these   things   for   fun   or   open   source   or   little   hardware   projects,   move   to   the   Pi   3,   move   to   the,   the   Zero   2W.   Those   are   the   two   models   that   are   still   a   great   value,   and   apparently   Raspberry   Pi   has   tons   of   supply   of   LPDDR2   RAM,   the   older,   slower   RAM   that's   used   in   those   boards.   So   the   prices   on   those   probably   won't   go   up   so   much.   Um,   the,   the   other   thing   I've   noticed   is,   like   for   m-   myself   included,   I've   been   starting   to   do   more   projects   with   microcontrollers,   which   you   can   still   get   without   paying   a   bazillion   dollars,   and,   uh,   it's   kind   of   fun   and,   and   interesting   to   get   into   something   entirely   new   there.   And,   uh,   some   of   them   are   powerful   enough   to   do   things   that   are...   that   I   would   formerly   do   on   an   SBC.   So   timing   projects   and,   uh,   certain   control   projects   where   I   used   to   need   a   full   Linux   install   and   now   you   can   do   it   in   MicroPython,   almost   just   as   easy,   or,   uh,   building   smart   home   things   with   ESP   Home.   It's   great.   And,   uh,   the   s-   the   sad   thing   is   that   there   is   still   a   lot   of   great   things   that   you   can   do   when   you   have   full   Linux   running   on   an   SBC   with,   you   know,   low-end   desktop   class   performance   that   we're   just   not   gonna   be   able   to   do.   And,   uh,   you   know,   (laughs)   even   if   we're   talking   about   buying   used   hardware   that...   The   prices   on   that   stuff   is   going   up,   especially   if   it   has   a   lot   of   RAM.   So   certain   hobbies   are   just   kind   of   impacted   and,   and   dying   off   right   now,   and   I   don't   see   a   rosy   future   for   it   unless   we   can   find   a   way   to,   uh,   get   these   prices   back   down   at   some   point,   because,   eh,   uh,   my,   my   income   from   YouTube   hasn't   gone   up.   In   fact,   it's   gone   down   a   little   bit   the   past   year   and   a   half   because   YouTube's   viewership   for   long   form   videos   like   these   has   gone   down.   And,   uh,   yeah,   it's,   it's   not,   not   a   great   situation   that   we're   in   for   this,   but,   uh,   maybe   (laughs) ,   maybe   I'll   just   become   a,   uh,   retro   YouTuber   and   do   all   my   fun   Mac   projects,   uh,   until   we   get   back   to   having   (laughs)   reasonable   pricing   for   these   things.   Anyway,   uh,   until   next   time,   I'm   Jeff   Geerling.




---


### Whisper Local



It's no joke, even though Raspberry Pi posted this on April 1st, there's a new 3GB Raspberry Pi 4 that cost $83.75, and they've also increased the price of other pies, like this 16GB Pi 5 is now $299.99. That is an increase of 150% over its already pretty high price when it was launched, and the problem is that all the RAM, all the DRAM that goes into these things, has been skyrocketing in price. Eben Upton in his blog post said there's been a 7-fold increase in DRAM pricing, and everybody is wanting this LPDDR4 DRAM, and you know, whatever the problems are that are causing this shortage, whether it's AI obligations that aren't actually materializing, people lying about the amount of DRAM that they need and reserve from foundries, whether it's collusion or whatever, from the DRAM companies that supply these things. I don't know. The one thing that I do know is that all these things kind of are conspiring together to, I think, kind of kill off a lot of things that people used to love to do, like buying SBCs and doing fun projects with them. If the company that you buy your SBC from is not already affected, they will be, and I guarantee they are already, but some people have passed on the price increases already. Other ones have yet to and have some old stock that they're still trying to move out, but in talking with other companies that make SBCs, besides Raspberry Pi, there have been SBC projects that have been completely canceled because they can't get memory. Like the 16GB Pi5, there's not many people that are going to pay 300 bucks for one of these. I only have one, and that's because it was already a dubious value at 120 bucks when I bought it. At 300 bucks, there's no reason to buy this unless you have like a product that has to have just this, and you're selling it for a profit, and even your profit would get cut into quite deeply by having a price go up 150% of a component in it. But it's just crazy. I put together a few charts here. So this first chart is showing the price increase since launch of the Pi5, 2GB and 4GB and 16GB, and now they have a 1GB, and of course that 3GB, and you're wondering why 3GB, that's a weird memory amount. Well, they're using 2 1.5GB chips. That saves cost because the 1.5GB chips can be had in greater supply than the 1GB, 2GB, 4GB, those kind of things for various reasons, but that's why Raspberry Pi is doing it. They actually redesigned the PCB of the Pi4 to allow for two chips instead of one, which is crazy. They haven't done that on any Pi yet, and now they're doing it on the Pi4 because of this unprecedented rise in prices. Anyway, that's kind of depressing on its own, but then if you look at SBC's overall, right now there are some, like there are some that are very good value if you can pick them up. The RADSA Dragon Q6A, which I haven't done a full video on. I've done a full set of testing on it, and I like the thing, and I want to recommend it, but I just haven't had time to make a full video on it. That is probably the best value SBC you can get right now. It uses a Qualcomm chip on it. The Rock 5C is also a good value, but I've seen it going out of stock a lot. Other than that, I've tested the Orange Pi 5 and Pi 5 Pro. Those are both very good boards, but those are going up in price even more than the Pi, so it's like those were great values, but now it's 2026, and that's just not a thing. If I look at the 8GB RAM models, again, the Q6A right now, if you can get it, that is the best value SBC you can get right now. Again, it's a Qualcomm chip, so things, there's some caveats there, but RADSA currently has enough stock, I guess, of their memory that they're able to put these things out at prices that aren't sky high, but they're going up, and they're going to continue rising. The other thing in all of these slides that you'll notice is that the mini PCs, which used to be a great value, are now just a good value. They're still a better value, like if you buy one of these mini PCs that comes with an SSD, it comes with a case, all that kind of stuff. You don't have to buy anything extra, but it used to be like a scorchingly good value compared to most SBCs, but now they're just on par, basically. But again, the 16GB Pi 5, that is just, I don't know who will buy one of these things. It's a crazy amount of money to pay for an SBC with the performance that it has and the features that it has. There's been backlash against Raspberry Pi for this stuff, and it's like, yeah, they are a public company now, so they're trying to turn a profit, and I think the biggest takeaway from this is for the hobbyist, for people who are doing these things for fun, or open source, or little hardware projects. Move to the Pi 3, move to the zero to W, those are the two models that are still a great value, and apparently Raspberry Pi has tons of supply of LPDDR2 RAM, the older slower RAM that's used in those boards. So the prices on those probably won't go up so much. The other thing I've noticed is like for myself included, I've been starting to do more projects with microcontrollers, which you can still get without paying a bazillion dollars, and it's kind of fun and interesting to get into something entirely new there, and some of them are powerful enough to do things that I would firmly do on SBC. So timing projects and certain control projects where I used to need a full Linux install. Now you can do a micropython almost just as easy, or building smart home things with the ESP home. It's great, and the sad thing is that there is still a lot of great things that you can do when you have full Linux running on an SBC with low-end desktop class performance that we're just not going to be able to do. And even if we're talking about buying used hardware, the prices on that stuff is going up, especially if it has a lot of RAM. So certain hobbies are just kind of impacted and dying off right now, and I don't see a rosy future for it unless we can find a way to get these prices back down at some point, because my income from YouTube hasn't gone up. In fact, it's gone down a little bit the past year and a half because YouTube's viewership for long-form videos like these has gone down. And yeah, it's not a great situation that we're in for this, but maybe I'll just become a Retro YouTuber and do all my fun Mac projects until we get back to having reasonable pricing for these things. Anyway, until next time, I'm Jeff Cureling.


---


