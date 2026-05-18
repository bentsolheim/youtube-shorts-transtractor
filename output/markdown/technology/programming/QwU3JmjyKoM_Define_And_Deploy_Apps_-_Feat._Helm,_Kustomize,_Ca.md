---
title: "Define And Deploy Apps - Feat. Helm, Kustomize, Carvel ytt, and cdk8s (You Choose!, Ch. 1, Ep. 3)"
channel: "DevOps & AI Toolkit"
video_id: "QwU3JmjyKoM"
url: "https://www.youtube.com/watch?v=QwU3JmjyKoM"
duration: "1:01:44"
published: "2023-02-22"
liked_at: "2024-10-20"
category: "technology"
subcategory: "programming"
tags: ["kubernetes", "configuration-management", "deployment", "helm", "kustomize", "carvel", "cdk8s", "application-deployment", "devops", "cloud-native"]
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-01-29T19:59:30"
---

# Define And Deploy Apps - Feat. Helm, Kustomize, Carvel ytt, and cdk8s (You Choose!, Ch. 1, Ep. 3)

**Channel**: DevOps & AI Toolkit
**Duration**: 1:01:44
**Published**: 2023-02-22

[Watch on YouTube](https://www.youtube.com/watch?v=QwU3JmjyKoM)


## Summary

The video discusses various tools and technologies for defining and deploying applications in a Kubernetes environment, including Helm, Kustomize, Carvel ytt, and cdk8s. The host and guests provide an overview of these tools, their use cases, and how they can be leveraged to simplify the process of managing Kubernetes configurations.


## Key Takeaways


- There are many different tools and approaches for defining Kubernetes applications, each with their own strengths and use cases

- Kustomize is a Kubernetes-native tool that helps simplify the management of Kubernetes configurations by allowing overlays and patches to be applied to a base set of manifests

- Carvel ytt and cdk8s are additional tools that can be used to further abstract and templatize Kubernetes configurations




## Topics


- Kubernetes application deployment and management

- Configuration management and templating tools

- Simplifying the complexity of Kubernetes manifests




## Tags


`kubernetes` 

`configuration-management` 

`deployment` 

`helm` 

`kustomize` 

`carvel` 

`cdk8s` 

`application-deployment` 

`devops` 

`cloud-native`




## Transcripts



### Elevenlabs Api


*Speakers detected: 10*




**Speaker 0** (0.9s): Hey.


**Speaker 1** (2.4s): Hello.


**Speaker 0** (2.7s): How   are   you   doing?


**Speaker 1** (4.1s): (laughs)   I'm   so   wonderful.


**Speaker 0** (5.8s): (laughs)


**Speaker 1** (7.2s): (laughs)   Hello,   friends   and   viewers.   Um,   we're...   Uh,   welcome   to   You   Choose.   It's   a   choose   your   own   adventure   style   show   where   we   intend   to   navigate   the   entire   CNCF   landscape.   Uh,   right   now,   we're   in   the   middle   of   chapter   one.   The   chapter   one   is   to   get   to...   The   application   from   a   developer's   laptop   to   a   development   environment.   But   before   we   dig   in   about   where   we've   been   and   where   we   are   and   where   we're   going,   I   have   a,   I   have   a   joke   for   you,   Viktor.   I,   I   think   y-   you   in   particular   will   like   this   joke.   Are   you   ready   for   this?   (clears throat)   Why   did   the   monkey   fall   out   of   the   tree?


**Speaker 0** (43.3s): Say   again.   Sorry,   I,   I   closed   my   ears.   Say   again.


**Speaker 1** (45.6s): (laughs)   Wh-   why   did   the   monkey   fall   out   of   the   tree?


**Speaker 0** (49.4s): Uh,   because   he's   a   clumsy   nerd.


**Speaker 1** (52.9s): (laughs)   Beca-   because   it   was   dead.   (laughs)


**Speaker 0** (59.3s): All   right.   You   need   to   practice   on   those.   Yeah,   yeah.


**Speaker 1** (62.1s): (laughs)   No,   I   didn't   get   it   that   time?   I'll   try-   (laughs)


**Speaker 0** (64.2s): No,   no,   no,   no,   no.   It's,   it's   perfectly   f-   no,   no,   it's   great.


**Speaker 1** (66.9s): (laughs)


**Speaker 0** (66.9s): The   problem...   You   know   what   was   the   problem   with   the   joke?   It,   it   was   too   short,   so   I   did   not   know   when   to   react   to   it.   But   now   I   know   and   it's-


**Speaker 1** (77.2s): (laughs)


**Speaker 0** (78.1s): (laughs)   Oh,   my   god.   Oh,   I   love   it.   (laughs)   Oh,   it's   so   amazing.   Uh-huh.


**Speaker 1** (83.3s): Oh,   my   god.   Wow,   Viktor.   (laughs)


**Speaker 0** (87.1s): But   I,   I'm   sorry.   I,   I   did   not   know   when   to   do   the   reaction,   so.


**Speaker 1** (91.3s): (laughs)   S-   so   just   for   the   record,   you're-


**Speaker 0** (92.3s): You   better   give   me   a   clue.


**Speaker 1** (93.2s): ...   you're   not   super   critical   only   of   tech   that   you   (laughs)   find   but   also   of,   of   pretty   innocent   (laughs)   jokes   that   your   friends   tell   you.   (laughs)


**Speaker 0** (102.8s): I   just   did   not   know   when   to   react.   That's   all.


**Speaker 1** (105.6s): (laughs)   If   it   was   a   funny   joke,   I   don't   think   you   have   to   think   about   it   that   hard.   You   just   react.   (laughs)   Anyway.   (laughs)   So...   (laughs)


**Speaker 0** (115.3s): (laughs)


**Speaker 1** (117.5s): So   let's...   Back   to   business.   So,   so   we're   navigating...   We're   getting   an   application.   I   won't   quit   my,   my   day   job   to,   to   start   a   comedy.   (laughs)   We're   getting   our   application   from   the   developer's   laptop   to   a   development   environment.   In   episode   one,   we   talked   about   container   build   strategy   and   y'all   voted,   and   the   winning   technology   was   Cloud   Native   Buildpacks.   In   episode   two,   that   was   last   week,   we,   we   talked   about,   uh,   Dockerhub   or   really   Distribution   is   the   CNCF   project   in   there,   uh,   Harbor,   and   Dragonfly.   So   let's   recap   those   technologies.   Um,   tell   us   about   Distribution   please,   Viktor.


**Speaker 0** (156.1s): Distribution   is   essentially   not   something   anybody   should   use,   but   a   base   for   building   full-fledged   registries,   right?


**Speaker 1** (164.5s): Gotcha.


**Speaker 0** (164.7s): The   other...   Uh,   Dockerhub   is   based   on   Distribution,   and,   uh,   the   other   one   which   we   are   going   to   explain   in   a   second   is   based   also   on   Distribution.   So   think   of   it   as   a   base   layer   to   build   something   used   by   somebody.


**Speaker 1** (178.7s): So   like   a   toolkit   almost,   maybe?


**Speaker 0** (180.5s): Like   a   toolkit.   Like   almost-


**Speaker 1** (182.0s): Mm-hmm.


**Speaker 0** (182.0s): ...   like   an   SDK.


**Speaker 1** (183.6s): Okay.   Gotcha.   And   then   we   heard   from   Vadim   Bauer,   who   is   a   maintainer,   I   think,   of   the   p-   uh,   Harbor   project,   and   he   talked   about   Harbor.   And   Harbor   is   a,   uh,   technology   where   you   can   host   your   own   container   registry   and   it   has   a   lot   of   additional   features   where   you   can   scan   your   images   for   vulnerabilities,   you   can   sign   images   as   trusted,   you   can   control   access   for   your   images,   so   role-based   access   control.   Um,   you   can   define   image   retention   policies,   so   you   can   have   your   image,   old   images   cleaned   up   for   you-


**Speaker 0** (216.0s): Mm-hmm.


**Speaker 1** (216.0s): ...   saving   you   a   lot   of   time   and   money.   The   other   big   one   that   came   up   a   lot,   I   think,   was   image,   um,   was,   uh,   replication,   which,   um-


**Speaker 0** (224.0s): Yes.


**Speaker 1** (224.7s): Yeah.   And   that's   not   only   like   replicating   instances   of   your   Harbor   registry,   but   like   if   you   have   your   Dockerhub   w-   uh,   registry   and   you   wanna   replicate   that   in   a   Harbor   instance,   you   can   do   something   like   that.   Yeah.   It's,   um-


**Speaker 0** (237.4s): Exactly.


**Speaker 1** (237.4s): Is   there   anything   you   wanna   add   about   Harbor   before   we   talk   about   Dragonfly?


**Speaker 0** (240.2s): No.   Y-   Yeah.


**Speaker 1** (240.8s): All   right.


**Speaker 0** (241.1s): Uh,   y-   you   missed   one   thing.   It's   awesome.


**Speaker 1** (243.2s): Okay.   It's   awesome.   (laughs)   Just   our   completely   unbiased   host   views.   (laughs)   Two   thumbs   up   for   Harbor.   (laughs)   And   then   we   talked   about   Dragonfly.   So   actually,   all   three   of   these   technologies   aren't   direct   competitors.   They   all   can   build   on   one   another.   So,   um,   Dragonfly   can   actually   work   with   Harbor.   It's   not   an   either/or   situation.   And   so   Dragonfly,   I'm   gonna   be   honest   with   you,   Viktor.   Uh,   like   in   preparing   the   show,   I,   for   the   show,   I   like   looked   at   the   Dragonfly   docs   and   it's   like,   okay,   it's   like   a   peer-to-peer   networking   system   for   all   the   nodes   in   your   cluster   so   you   can   move   images   around   more   easily,   but   I   didn't   really   understand   like,   uh,   like   how   much   benefit   that   could   impart,   like   h-   like   whether   it's   worthwhile.   And   so   when   Alan   Sun   came   and   talked   about   Dragonfly,   it   was   actually   great.   Like,   it's   like,   "Oh,   that   makes   so   much   more   sense."   Because...   So   Dragonfly   is   peer-to-peer   networking   for   your   cluster   to   help   move   images   around,   but   then   there's   a   subproject   called   Nidus,   N-Y-D-U-S,   Nidus,   which   is   a   different   way   to   format   your   container   images.   So   it's   not   OCI.   And   i-   there   are   tools   to   convert   your   OCI   images   into   Nidus   images.   But   the   Nidus   image   format   has   a   couple   of   benefits.   One   is   that   the   images   are   stored   in   pieces   and   can   be   stored   across   like   big   images,   can   be   stored   across   multiple-


**Speaker 0** (322.9s): (clears throat)


**Speaker 1** (324.0s): ...   machines.   And   so   that's   where   the,   the   peer-to-peer   networking   model   of   Dragonfly   makes   more   sense   to   me.   And   then   the   second   thing   that   Nidus   does   is   it   can,   um...   It   knows   which   parts   of   the   image   are   necessary   to   start   the   container   and   downloads   that   first   and   gets   the   container   started.   So   between   tho-   to   those   two   things,   you   can   drastically   cut   the   amount   of   time   needed   to   start   an   image.   So   that's   what   I   learned.


**Speaker 0** (347.2s): So   for   all   of   those,   uh,   few   who   cannot   make   decently   sized   images   and   count   it   in   terabytes,   well...


**Speaker 1** (355.9s): (laughs)


**Speaker 0** (355.9s): That's   the   one.


**Speaker 1** (356.6s): (laughs)   Instead   of   fixing   your   images,   if   you   just   wanna...   (laughs)


**Speaker 0** (360.6s): Exactly.   Exactly.   For   all   of,   for   all   of   you   who   are-


**Speaker 1** (364.3s): (laughs)


**Speaker 0** (364.5s): ...   who   are   dedicated   to   not   f-   not   fix   the   cause   of   the   problem   but   to   r-   wh-   have   a   workaround...


**Speaker 1** (369.0s): (laughs)     J-   No,   Viktor   just   shamed   you.   If   you   want   to   use   Dragonfly,   (laughs)   you   have   to   feel   bad   about   it.


**Speaker 0** (377.7s): No,   it's   great.


**Speaker 1** (378.3s): (laughs)


**Speaker 0** (378.4s): Sounds   great.   I   was   not   familiar   with   it-


**Speaker 1** (380.5s): But   actually-


**Speaker 0** (380.6s): ...   but   it   sounds   great.


**Speaker 1** (381.6s): ...   I'm   new   enough,   I'm   new   enough   to,   to   learning   everything.   Like,   what   is   a   use   case   when   you   need   a   super   huge   container   image?


**Speaker 0** (388.9s): (smacks lips)   Uh,   uh,   machine   learning   that   loads   data   into   a   container   image   instead   from   a   volume,   again,   because   you're   lazy.


**Speaker 1** (396.4s): (laughs)


**Speaker 0** (396.5s): Uh,   legacy   applications,   you   know?   People   who-


**Speaker 1** (400.0s): Okay.   That   makes   sense.


**Speaker 0** (400.9s): ...   move   web   logic   to   Kubernetes.


**Speaker 1** (404.3s): Yeah.


**Speaker 0** (404.8s): Oracle   database,   everything   Oracle.


**Speaker 1** (407.5s): (laughs)


**Speaker 0** (409.4s): (laughs)   So,   oh,   Oracle's   not   coming   to   our   show.


**Speaker 1** (411.6s): (laughs)


**Speaker 0** (411.7s): That's   now   decided,   kind   of,   okay.   So   we   lost   one,   one   speaker.   Excellent.


**Speaker 1** (417.9s): (laughs)


**Speaker 0** (419.4s): (laughs)


**Speaker 1** (419.4s): (laughs)   That's   what   we're   really   doing   on   this   show-


**Speaker 0** (421.5s): (laughs)


**Speaker 1** (421.5s): ...   uh,   alienating   every   project   in   the   CNC   landscape   (laughs)   one   at   a   time.   Except   Harbor,   apparently,   which   is   awesome.   (laughs)   Oh,   here   we   have,   Sebastian   says   that   Windows   containers   are   all   huge,   so   there   you   go.   That   helps   answer   my   question.


**Speaker 0** (434.8s): Yeah,   yeah.


**Speaker 1** (434.9s): Thank   you.   Um,   uh,   so   w-   that   said,   I   think   it's   time   to   reveal   who   won.   So   we   put   it   all   to   a   vote   on   Twitter,   like   we   do.


**Speaker 0** (444.2s): (clears throat)


**Speaker 1** (445.2s): And   w-   we've   done   it   twice,   but   that's   now   like   we   do.   Um,   and   the,   the,   (laughs)   the   winning   technology   is,   di-   di-   di-   dun,   Harbor!   Harbor   is   awesome.   So   that   means   that   we're   gonna   implement   Viktor   right   now   is   gonna   implement   Harbor   into   our   ongoing   demo.


**Speaker 0** (463.1s): Oh,   yeah,   exactly.   You   know   how,   how   cool   it   is   that   we   forced   all   people   w-   who   c-   come   to   this   show   to   share   their   window   so   that   we   check   whether   it   works?   But   we-


**Speaker 1** (472.6s): (laughs)   Oh,   you   don't...   (laughs)


**Speaker 0** (474.8s): That's   awesome,   right?


**Speaker 1** (475.9s): That's   how   great   it   is.


**Speaker 0** (476.3s): Uh,   there   we   go.


**Speaker 1** (477.1s): Yeah.


**Speaker 0** (477.3s): Okay.


**Speaker 1** (478.0s): (laughs)


**Speaker 0** (478.1s): Uh,   here's   my   window,   black   window,   right?   You   can   see   it,   I   hope.


**Speaker 1** (482.1s): W-   we   see   a   tunnel   of   shows.


**Speaker 0** (484.4s): Yeah.


**Speaker 1** (484.8s): An   infinity   tunnel,   yeah.


**Speaker 0** (486.1s): Ah,   infinity   tunnel?   No,   not   infin-


**Speaker 1** (488.1s): Mm-mm.


**Speaker 0** (488.2s): Oh.   Okay,   wrong,   wrong   one.   I   don't   know   how   to   share   my   screen.   See?   We   are   prepared,   I'm   telling   you.


**Speaker 1** (495.5s): (laughs)


**Speaker 0** (495.6s): We   are   really-


**Speaker 1** (496.4s): One   of   us   is.


**Speaker 0** (496.9s): ...   entire   screen.   Here   we   go.   Here   we   go.   Uh,   do   you   see,   uh,   black   something?


**Speaker 1** (502.5s): Yes.   A   dollar   sign.


**Speaker 0** (504.0s): Excellent.


**Speaker 1** (504.6s): A   terminal.


**Speaker 0** (505.0s): Dollar   sign.


**Speaker 1** (505.9s): Uh-huh.


**Speaker 0** (505.9s): Exactly,   exactly.   People   who   expect   to   see   pretty   colors   are   going   to   be   disappointed.   Anyways.


**Speaker 1** (511.4s): (laughs)


**Speaker 0** (512.7s): Uh,   so   we   already   built   the   image,   uh,   in   the   previous,   uh,   the   beginning   of   the   previous   episode.   Now   it's   about   pushing   images,   and   we-   it's   about   pushing   images   to   Harbor.   I   installed   Harbor.   I'm   not   going   to   show   that   right   now,   simply   because   it's   a   simple   hell   command,   plus,   uh,   certificates.   So,   uh,   let's   continue   from   there,   right?   I   have   an   environment   variable   with   the   address.   So   this   is   my   domain   where   Harbor   is   running   in   my   cluster,   and   I'm   going   to   push   cncf-demo   image   that   we   built   before.   So   I'm   going   to,   uh,   tag   the   image   we   built   in   the   previous,   uh,   episode,   which   was,   uh,   this   one.   And   I'm   going   to   tag   it   so   that   it   knows   the   address   of   Harbor.   There   we   go.   And   I'm   going   to   tag   it   as   latest   as   well.   There   we   go.   Uh,   and   I'm   going   to   push   it.   So   you   can   use   any,   Docker   or   00000000CUTL   or   anything   you,   you   like   that   you   use   for   building   and   pushing.   Push   image   tag   right   now.   It's   going   to   Harbor.   I   did   not   try   this   in   advance.   It   might   fail.   We'll   see.


**Speaker 1** (579.5s): (laughs)


**Speaker 0** (579.8s): It   work-   it's   working.   Good,   good,   good,   good.   So   I'm   pushing   the   image   to   Harbor.   It's   pushing,   it's   pushing.   It's   still   pushing.   There   we   go.   And   I'm   going   to   push   the   same,   just   with   the   latest...   Ah,   not   last,   latest.   Latest   tag.   There   we   go.   And   if   I   now   go   to   Harbor,   which   I   have   opened   somewhere,   there   we   go.   Uh,   and   I   make   it   bigger   and   I   refresh.   You   should   see   in   library,   right?   Cncf-demo.   There   we   go.   We   have   one   image   right   now,   one   artifact.   This   is   when   it   was   modified   last   time.   And   here   it   is.   That's   the   image.   It's   pushed   there.   I   can   copy   the   command   to   pull   it   if   I   want.   I   can   use   it...   We're   gonna   see   now,   uh,   further   on   in   this,   uh,   episode   how   to,   uh,   how   to   use   it.   Anyways,   two   tags,   not   signed   because   I   was   lazy,   and   not   scanned,   uh,   because   that's   not   the   scope   of   this.   But   you   can   scan   it,   you   can   sign   it,   you   can   do   all   the   funky   stuff   you,   you   should   do,   that   you   do   or   don't   know   that   you   should   do.   (sniffs)   Anyways,   that's   Harbor.   That's   as   easy   as   that.   Once   you   have   it,   it's   just   pushing   it   like   anywhere   else.


**Speaker 1** (656.0s): Di-   di-   di-   dah!


**Speaker 0** (657.6s): Di-   di-   di-   dah!


**Speaker 1** (659.2s): (laughs)   Yes.


**Speaker 0** (659.3s): There   we   go.


**Speaker 1** (659.6s): Harbor.   (laughs)   Sing   with   me,   Viktor.   (laughs)   All   right.


**Speaker 0** (664.1s): No,   no,   no.   We   have,   uh,   we   already   agreed   that   we   have   a   guest   who   will   be   singing   today.


**Speaker 1** (668.1s): (laughs)


**Speaker 0** (668.2s): Uh,   but   that's   a   surprise   for   later.


**Speaker 1** (672.3s): (laughs)   I   hope   you're   ready.


**Speaker 0** (673.4s): Our   singing   guest.


**Speaker 1** (673.5s): You   know   who   you   are.


**Speaker 0** (676.5s): Yes.


**Speaker 1** (677.0s): (laughs)   Um,   so   th-   we...   So   that   takes   care   of   last-


**Speaker 0** (680.6s): (clears throat)


**Speaker 1** (680.8s): ...   episode,   and   that   brings   us   to   episode   three,   chapter   one,   where   we   are   right   now,   where   we   need   to   choose   a   technology-


**Speaker 0** (688.3s): (clears throat)


**Speaker 1** (688.7s): ...   to   define   our   application   so   that   we   can   deploy   it   to   the   development   environment.   (smacks lips)   Now,   I'm   a   relatively   new   learner,   and   I   didn't   know...   There's   like   a   lot   of   vocabulary   that   means   the   same   thing,   and   for   a   long   time   it   took   me...   I   didn't   understand   defining   an   application   is   the   same   as   configuring   an   application   is   the   same   as   configuration   management.   Is   that   true?   It-   it's   all   the   same   thing?


**Speaker 0** (711.0s): (smacks lips)   It's   all   the   same   thing   or   all   different   depending   on   who   you   ask.


**Speaker 1** (715.2s): (laughs)


**Speaker 0** (715.7s): Uh,   anyway,   you   need   to   define   what   an   application   is.   Now,   call   it-


**Speaker 1** (719.4s): Uh-huh.


**Speaker 0** (719.4s): ...   however   you   want.   You   need   to   write-


**Speaker 1** (721.2s): Uh-huh.


**Speaker 0** (721.5s): So   let   me   put   it   this   way.


**Speaker 1** (723.5s): Mm-hmm.


**Speaker 0** (723.8s): It   needs   to   be   or   become,   in   case   of   Kubernetes,   YAML   that   goes   to   Kubernetes   API.


**Speaker 1** (730.6s): Mm-hmm.


**Speaker 0** (731.0s): Now,   how   we   get   to   that   YAML,   that's   the   subject   of   today's   episode.


**Speaker 1** (735.2s): Nice.   And   then,   another   thing   that   was   unclear   to   me   at   this   step   was   like,   what   exactly   is   being   defined?   What   exactly   is   being   configured?   And   I   never,   when   I   would   ask   someone,   I   didn't   really   get   a   straight   answer.   And   now   that   I   have   a   clear,   a   clearer   picture,   I   understand   that   I   didn't   get   a   straight   answer   because   there   are   so,   so,   so   many   concerns.   That-


**Speaker 0** (754.5s): I,   I   have   a   very   short   answer   to,   to-


**Speaker 1** (756.4s): Okay.


**Speaker 0** (756.8s): ...   like,   what's   defined   is   pure   madness.


**Speaker 1** (759.8s): (laughs)   Pure   madness?


**Speaker 0** (761.6s): Yeah.


**Speaker 1** (762.4s): (laughs)


**Speaker 0** (762.4s): Because,   you   know,   in   the   past-


**Speaker 1** (764.7s): (laughs)


**Speaker 0** (764.7s): ...   your   application   would   be   a   JAR   file   for   your   Java   application,   right?


**Speaker 1** (767.8s): Uh-huh.


**Speaker 0** (767.9s): And   you   would   run   it   on   some   server   and   then,   there,   there   you   go,   right?


**Speaker 1** (770.8s): Right,   yeah.


**Speaker 0** (770.9s): Now   you   need   to   define   deployment   or   maybe   stateful   set   service,   virtual   service   ingress   and   57   do-


**Speaker 1** (778.0s): So   a   bunch   of   Kubernetes   objects?   Yeah.


**Speaker 0** (779.9s): Bunch   of   Kubernetes   objects.


**Speaker 1** (781.9s): And   then-


**Speaker 0** (781.9s): Now   one   day,   one   day   we   will   get   to   simplification   of   that   with,   uh,   things   like   KNative   and   things   like   that,   which   is-


**Speaker 1** (788.9s): Mm-hmm.


**Speaker 0** (789.2s): ...   I   see,   I   see   Vidti's   eyes   already   shine   now.


**Speaker 1** (792.4s): (laughs)


**Speaker 0** (792.6s): Uh,   but   right   now   we   are   talking   about   low   level   Kubernetes   objects.   Yes,   resources.


**Speaker 1** (798.0s): So,   so,   so   we,   you   talked,   when   you   did   the   Harbor   demo   just   now,   you   were   like,   "We'll   get   to   the   image   de-   defining,"   so   we're   gonna,   that's   gonna   be   relevant   today,   how   do   we   incorporate   our   container   image,   incorporate   that   container   image.   But   it's   not   just,   like,   getting   it   in   there   in   the   first   place.   You   gotta   be   ready   for   all   the,   all   the   times   you're   gonna   update   it   and   how   are   you   gonna   handle   those   updates   and   how   are   you   gonna   manage?


**Speaker 0** (816.9s): Exactly.


**Speaker 1** (817.5s): Make   sure   you're   running   the   container   image   you   mean   to   run.   And   then   there's,   yeah.


**Speaker 0** (822.3s): That,   that's   ess-   essentially   one   of   the   reasons   why   we   are   not   today   using   the   most   basic   of   all,   which   is   pure   YAML,   right?


**Speaker 1** (829.7s): Mm-hmm.


**Speaker 0** (829.7s): 'Cause   you   can   easily   define   whatever   you   need   in   pure   YAML,   but   later   on   when   you   need,   oh,   new   release,   I   changed   the   image   or   changed   this,   I   changed   that.   Changing   pure   YAML   is   painful   unless   you're-


**Speaker 1** (842.5s): (laughs)


**Speaker 0** (842.6s): ...   very   addicted   to   tools   like   YQ.   We   should   have   YQ   here   in   this   show.


**Speaker 1** (847.2s): (laughs)   Are   there   people   out   there   who   are   addicted   to   tools   like   YQ?


**Speaker 0** (851.1s): I   love   it.


**Speaker 1** (852.6s): 'Cause   they're   like   (laughs) -


**Speaker 0** (852.6s): I   love   it.


**Speaker 1** (852.9s): YQ   anonymous   meetings.   Like   I   just-


**Speaker 0** (855.6s): Yeah.


**Speaker 1** (855.7s): I   just   can't   move   on.   (laughs)


**Speaker 0** (858.4s): Yeah.   Yeah.


**Speaker 1** (858.8s): Everyone's   in   a   circle   (laughs) .


**Speaker 0** (859.4s): All   the   tools   that   you   will   see   today   are,   are   kind   of   insignificant   compared   to   just   write   it   in   YAML   and   use   YQ   like   crazy.


**Speaker 1** (867.0s): (laughs)   Well   how   does,   um,   how   does   infrastructure   ma-   play   in?   Do   you   have   to   define   that   at   this   stage?   Like,   is   that   part   of   what   you're-


**Speaker 0** (877.8s): Uh,   so   the,   we'll,   we'll   get   to   infrastructure   later.   For   now   I   assume-


**Speaker 1** (880.5s): Mm-hmm.


**Speaker 0** (880.5s): ...   we   assume   kind   of   there   is   some   cluster   automagically   somewhere.   It   exists.


**Speaker 1** (886.3s): (laughs)   Okay.


**Speaker 0** (887.0s): Different,   different   sphere   kind   of   thing.


**Speaker 1** (889.2s): But   you   need   to   at   least   know   where   it   is   and   know   how   to   connect   to   it   as   part   of   this-


**Speaker 0** (892.0s): Yes.


**Speaker 1** (892.0s): ...   par-   piece   of   it.   Mm-hmm.   So   what,   so   what   would   you   say,   Viktor,   we're   looking   for   when   we're   evaluating   these   four   technologies   that   we're   about   to   see?   What,   what   scaffold   should   we   have   in   mind   of   what   we're   thinking   evaluating?


**Speaker 0** (904.2s): So   it's   really,   there   are   two   things   that   we   are   looking   to   solve   with   those   tools.   First,   how   to   solve   the   complexity   of   having   infinite   amount   of   YAML   lines,   right?   You   might   have   things   repeated   too   much,   uh,   things   that   are   changing   every   once   in   a   while.   So   some   kind   of,   I   was   about   to   say   templating,   but   templating   is   not   the   right   word,   but   how   to   simplify   the   complexity.   Actually   it's   not   complexity,   but   the   sheer   volume   of-


**Speaker 1** (934.0s): Mm-hmm.


**Speaker 0** (934.5s): ...   things   you   need   to   write   and   how   that   can   be   updated   easily.   Ho-   ho-   how   can   you   change   the   image   tag?   I'm   now   using   one   tag,   how   can   I   change   it   to   some   other   tag   without   going   crazy?


**Speaker 1** (948.1s): So   simplifying   the   experience   of   using   the   YAML   in   the   first   place,   and   then   simplifying   the   experience   of   making   updates   to   the   YAML   as,   as   different   parts   of   your   application   change.


**Speaker 0** (956.7s): Yes.


**Speaker 1** (957.3s): So   that's   what   we're,   that's   what   we're   looking   at.


**Speaker 0** (958.6s): And   what,   what   is   important   for   everybody   to   understand   is   that   ultimately   it   needs   to   be   YAML   or   JSON   when   it   goes   to   Kubernetes   API.   But   how   do   we   get   to   that   beyond   just   writing   thousands   of   lines   of   YAML?


**Speaker 1** (969.9s): (laughs)   It's   all   YAML,   all   YAML   in   the   end.   Um,   do   you   want,   shall   we   bring,   introduce   our   guests   if   you're   ready?


**Speaker 0** (978.3s): Yes.   Yeah,   wait-


**Speaker 1** (979.6s): All   right.


**Speaker 0** (979.6s): ...   now   I'm   not   ready.


**Speaker 1** (982.0s): (laughs)


**Speaker 0** (982.1s): Now   I'm   ready.   I   go   to   task.   Today   I'm   the,   I'm,   I'm   the   time   master.


**Speaker 1** (988.3s): We   have   a-


**Speaker 0** (989.1s): So,   okay,   go.


**Speaker 1** (989.9s): ...   I   purposely   didn't   tell   you   (laughs) .   You   guessed   that   Viktor's   the   one   doing   the   clock   today   (laughs) .   We're   just   gonna   introduce-


**Speaker 0** (997.1s): Five   minutes.


**Speaker 1** (997.1s): ...   everyone   now   though,   so   there's   ex-   um,   we're   gonna   bring-


**Speaker 0** (1000.7s): Ah.


**Speaker 1** (1000.7s): Yeah,   it's   just,   it's   just   saying   hello.


**Speaker 0** (1003.0s): Uh,   can   I   time   that   as   well   now?   As   a   practice?


**Speaker 1** (1004.6s): Yeah,   yeah,   let's   make   sure,   f-   15   seconds.


**Speaker 0** (1008.9s): Ah,   okay,   okay.


**Speaker 1** (1009.6s): (laughs)   All   right.


**Speaker 0** (1009.6s): Okay.   I'm   gonna   count   aloud,   15.


**Speaker 1** (1011.5s): (laughs)


**Speaker 0** (1011.5s): 15,   14,   13-


**Speaker 1** (1013.7s): Wait,   wait.   (laughs)


**Speaker 0** (1015.2s): ...   12,   11,   10,   nine,   eight-


**Speaker 1** (1019.0s): This   is   Scott   Rosenberg.   Hello   Scott,   tell   us   about   yourself.   (laughs)


**Speaker 2** (1023.0s): Hey   everyone,   I'm,   uh,   Scott   Rosenberg,   known   as,   uh,   the   Rabbi   in   the   community,   big   lover   of   Carvel   and   YT,   which   I'll   talk   about   today.   And   yeah,   happy   to   be   here.


**Speaker 1** (1036.4s): So   glad   to   have   you,   Scott.   Thanks   for   coming.   Next   is   Eli.   Welcome,   Eli.


**Speaker 3** (1041.7s): Hi   everyone,   uh,   great   to   be   here.   Uh,   so   I'm   Eli.   I,   uh,   am   the   lead   developer   for   the   CDKs   project,   or   CDK   for   Kubernetes.   And,   um,   yeah,   excited   to   show   you,   uh,   what   it   is   and,   uh,   how   we   can,   uh,   use   it.


**Speaker 1** (1056.8s): Heck   yeah.   And   next   up   is   Thomas.   Hello   Thomas,   welcome.   Tell   us   about   yourself.


**Speaker 4** (1063.2s): Hi   everyone,   uh,   I'm   Thomas.   I   work   as   a   software   architect   in   a   Danish   software   company   called   Systematic.   I'm   the   author   of   Cloud   Native   Spring   in   Action,   and   I'm   a   big   contributor   to   open   source   technologies,   specifically   in   the   cloud   native   space.


**Speaker 1** (1076.2s): Amazing.


**Speaker 4** (1076.8s): Happy   to   be   here.


**Speaker 1** (1078.0s): So   happy   to   have   you.   And   last   but   not   least-


**Speaker 0** (1080.1s): Say   that   at   the   end   of   the   episode.   Don't   say   it   in   advance.


**Speaker 1** (1084.3s): (laughs)   Last   but   not   least,   we   have   Andrew   Block.   Welcome   Andrew.


**Speaker 5** (1089.1s): Hey   everyone,   uh-


**Speaker 1** (1090.1s): Tell   p-


**Speaker 5** (1090.1s): ...   Andrew   Block   distinguished   architect   at   Red   Hat.   I'm   a   maintainer   on   the   Helm   project   and   do   a   lot   of   work   around   a   number   of   open   source   technologies.   Great   to   be   here.


**Speaker 1** (1098.0s): Yay.   Yay.   It's   a   ...   The   gang's   all   here.   Okay,   I'm   gonna   say   goodbye   to   everyone   except   Thomas.   Thomas   is   gonna   teach   us   about   Kustomize   and   Victor   is   so   excited   about   that   clock,   Thomas.   So-   (laughs)


**Speaker 4** (1109.5s): Oh,   so,   so   I'm   gonna   be   the   first   one   being   timed   by   Victor.


**Speaker 1** (1112.6s): (laughs)   Yeah.


**Speaker 0** (1113.8s): And   remember   what   we   agreed   before   the   s-   session,   you're   doing   it   in   poetry.   Go.


**Speaker 1** (1123.3s): (laughs)


**Speaker 4** (1125.0s): (laughs)


**Speaker 0** (1125.0s): You're   wasting   your   time.   You   know   that,   right?


**Speaker 1** (1127.6s): Yeah.   (laughs)


**Speaker 0** (1127.6s): Right   now.


**Speaker 4** (1128.1s): What?   (laughs)


**Speaker 1** (1129.9s): (laughs)   Take   it   away,   Thomas.   Oh,   no,   stop   him,   Victor.   (laughs)


**Speaker 4** (1134.7s): So   Kustomize   is   a   great   tool   to   manage   configuration   for,   uh,   uh,   applications   in   a   Kubernetes   environment.   It   works   with,   uh,   pure   and   standard   YAML.   That's   why   we   call   it   a   Kubernetes-native   solution.   Uh,   it   comes   as   a   CLI   that   you   can   install,   but   it's   already   included   in,   uh,   kube-control,   so   you   can   use   it   directly   from   your   Kubernetes   CLI.   So   what   happens?   We   have   an   application   containerized   and   published   it   to   a   container   registry.   We,   uh,   wrote   some   manifest   in   order   to   deploy   it,   but   now   we   have   two   challenges.   First,   we   want   to   deploy   it   to,   uh,   three   different   environments,   but   customizing   the   configuration   a   bit.   And   second   problem,   we   want   to   handle   all   this   manifest   as   a   single   coherent   unit.   Kustomize   can   help   with   that   because,   uh,   we   want   to   have   one   replica   in   development,   one,   uh,   three   replicas   in   staging,   and   five   replicas   in   production.   So   let,   let's   see   how   we   can   do   that   with   Kustomize.   First   of   all,   we   define   our   original   manifest   as   the   base.   Those   are   the   base   manifest.   On   top   of   those,   we   apply   overlays.   We   create   some   patches   in   order   to   customize   what   needs   to   be   different   across   environments,   and   we   create   an   overlay   for   each   environment,   development,   staging,   and   production.   After   that,   with   Kustomize,   we   can   start   from   a   base.   We   apply   the   overlay   on   top   of   that,   and   finally   deploy   the   result   to   the   specific   target   environment.   Let's   have   a   look   at   how   it   works   in   code.   Uh,   I   have   here   a   folder   structure.   I   have   a   base   folder   where   I   have   my   base   manifest.   I   have   a   deployment   and   the   service,   and   I   use   a   customization   object   provided   by   Kustomize   in   order   to   combine   together   these   resources.   And   then,   uh,   the   exciting   part,   I   can   define   overlays   for   each   environment.   In   development,   you   can   see   that   I   point   to   the   base   manifest.   On   top   of   those,   I   apply   a   patch,   and   this   patch,   uh,   Kustomize   the   number   of   replicas   to   one.   You   can   see   this   is   just   a   fragment   of   a   Kubernetes   manifest.   And   then   I   can   also   apply   a   namespace   so   that   all   the   resources   are   deployed   in   development.   Same   thing   in   staging,   I   have   a   different   namespace   there   and,   uh,   three   replicas,   but   I   can   do   much   more   than   that   with   Kustomize.   If   we   have   a   look   at   production,   you   can   see   that   not   only   I   can   apply   patches   on   top   of   base   manifest,   and   this   base   manifest   can   be   either   locally   available   or   from   a   remote   GitHub   repo,   but   I   can   also   apply   common   labels   and   common   annotations   across   all   my   manifest,   which   is   quite   convenient.   I   can   generate,   uh,   config   maps   or   secrets   from   files   and   have   Kustomize   trigger   a   rolling   update   so   that   my   applications   are   always   using   the   latest   configuration   available.   And   of   course,   every   time   we   release   a   new   container   image,   we   need   to   change   the   tag   on   the   manifest,   and   we   can   do   it   directly   from   here.   We   don't   even   need   to   write   a   patch.   And   finally,   I   can   apply   that   from   kube-control.   Instead   of   saying   apply   dash   F,   which   is   the   standard   Kubernetes   manifest,   I   can   say   dash   K   and   then   point   to   overlays   prod.   And   there   it   is.   I   have   my   application   deployed   in   a   Kubernetes   cluster.   So   to   sum   up   the   main   features   of   Kustomize,   we   can   conf-   Kustomize   it   based   on   overlays.   We   can   apply   common   labels   and   common   annotations   to   all   the   base   manifest.   Uh,   we   can   generate   secrets   and,   uh,   config   maps.   We   can   even   manage   in   a   convenient   way   namespaces   and   images.   And   finally,   we   can   use   Kustomize   in   a   GitOps   flow   because   Kustomize   is   directly   available   out   of   the   box   in   Argo   CD   and   Flux,   so   we   can   make   it   part   of   our   continuous   deployment   strategy.   And   that   was   Kustomize.   Back   to   you   with   me,   Victor.


**Speaker 1** (1346.1s): (clapping)   That   was   amazing,   Victor.   (laughs)   Victor   didn't   get   to,   uh,   give   you   a   hard   time.   He's   so,   he's   so   excited.   (laughs)


**Speaker 0** (1358.3s): There   we   go.   I   was   muted.   It   makes   me   be   in   silence   now   for   a   minute   or   something   until   his   time-


**Speaker 1** (1364.3s): (laughs)


**Speaker 0** (1364.3s): ...   uh,   goes   out   as   a   show   of   respect.   Amazing.


**Speaker 1** (1368.4s): (laughs)   That   was   a-


**Speaker 4** (1368.5s): The   sound   of   silence.   Yes.


**Speaker 0** (1370.2s): Yeah.


**Speaker 1** (1371.5s): Really   great   job.   I'm   gonna   say   goodbye   to   you.   And   next   up   we   have   Andrew.   Andy,   welcome.


**Speaker 5** (1378.7s): Hey.   So   I   don't   have   all   the   fancy   slides,   I'm   sorry,   but   at   least   I   can   talk   about   Helm.   So   Helm   is   a   package   manager   for   Kubernetes.   It   is   the   de   facto   package   manager   for   Kubernetes.   Basically,   it   is   awesome.   Um,   most   products   these   days   have   a   Helm   component.   A   Helm   allows   you   to   create,   uh,   applications   very   easily   by   combining   templates   and   values.   The   combination   of   these   two   allow   you   to   define   Kubernetes   manifests   dynamically.   And   that's   the   best   part   about   that,   is   because   it's   leveraging   a   lot   of   the   same   technologies   that   many   of   you   already   use   today.   These   templates   are   a   combination   of   Golang-based   templates,   so   many   of   our   applications   these   days   are   Golang-based   applications.   So   you're   familiar   with   some   of   the   contexts,   constructs,   pardon   me,   that   come   with   these   type   of   templates.   But   we   also   have   some   supercharged   functions   that   come   out   of   the   box   that   also   come   with   Helm   to   allow   you   to   do   certain   parameters   and   customizations,   like   I   wanna   uppercase   my   characters,   I   wanna   go   ahead   and   create   a   random   number,   I   wanna   go   ahead   and   do   some   simple   math,   all   these   come   out   of   the   box.   You   can   go   ahead   and   easily   and   dynamically   customize   your,   uh,   Kubernetes   manifest.   That's   one   thing   that...   One   of   the   benefits   of   Helm   is   the   complete   dynamic   capabilities   of   Helm.   And   also,   in   addition   to   that,   you   can   also   create   dependencies   on   other   charts.   So   Helm   allows   you   to   release   components   as   charts.Your   charts   allow   you   to   re-   e-   either,   um,   package   as   a,   um,   can   be   stored   on   an   Apache   ser-   or,   pardon   me,   and   HTTP   server,   or   you   could   actually   store   these   charts   in   an   OCI   based   registry.   So   you   can   leverage   a   lot   of   the   same   technologies   that   you're   currently   leveraging   in   other   parts   of   your   Kubernetes   ecosystem   for   Helm.   So   you   don't   have   to   worry   about   finding   a   place   to   store   your   manifest.   You   can   store   them   in   the   same   OCI   registry   that   you   deploy   your,   your,   your   Kubernetes,   um,   uh,   images.   It's   really   easy,   really   simple.   There's   a   lot   of   integrations.   Uh,   there   are   plug-ins   that   allow   you   to   integrate   Helm   with   other   tools.   You   can   integrate   even   Kustomize.   Kustomize   can   go   ahead   and   even   integrate   Helm   itself.   So   you   can   use   Helm   to   do   almost   anything   you   want   and   more.   And   it's   great   (laughs) ,   honestly,   and   that's   about   it.   I,   I   had   to   just   kind   of   give   it   a   quick   elevator   pitch.   It   speaks   for   itself.


**Speaker 0** (1521.2s): Amazing.


**Speaker 1** (1522.5s): Good   job.


**Speaker 0** (1523.0s): Uh,   uh,   Whitney,   you   scared   the   heck   out   of   people-


**Speaker 1** (1526.2s): (laughs)


**Speaker 0** (1526.2s): ...   in   the   last   episode,   kind   of   like-


**Speaker 1** (1528.3s): (laughs)


**Speaker 0** (1528.3s): Now   everybody's   winning   time.   Amazing.


**Speaker 1** (1530.8s): (laughs)   Good   job.   That   was   great   presentation.   Thank   you.   Oops.   I   thought   Ms.-   You   just   got   a   quick   cameo   there   (laughs) .   Scott,   you're   up.


**Speaker 6** (1542.9s): Yeah.


**Speaker 1** (1543.0s): Uh,   welcome.   Welcome,   welcome.   Tell   us   about   Cervi   YTT.


**Speaker 6** (1548.0s): Yeah,   so   Cervi   YTT   is   the   ultimate   YAML   templating   tool.   Um,   so   what   is   YTT?   YTT   is   a   CLI-based   tool   used   to   template   and   patch   YAML   files.   And   what's   really   interesting   here   is   that   we   support   both   the   templating   mechanism   of   data   values   like   Helm   do,   as   well   as   the   overlay,   uh,   com-   um,   ideas   like   we   have   in   Kustomize.   So   instead   of   having   one   or   the   other,   we   can   actually   have   them   both   in   a   single   tool   in   a   really   easy   and   convenient   manner.   Um,   it   also   contains   a   really   powerful   templating   engine   using   Starlark   as   the   language,   uh,   which   is   a   Pythonic   dialect.   It   makes   it   really   easy   to   really   nerd   out   and   add   as   much   code   as   we   need,   but   at   the   same   time,   we   can   also   stay   within   YAML   and   not   need   to   go   out   to   code,   um,   in   many   cases.   And   the   real   nice   thing,   it's   YAML   in,   it's   YAML   out,   and   YAML   all   the   way   through.   It   really...   We   define   everything   in   YAML.   What   we   get   out   is   YAML,   and   it's   really   cool.   So   let's   see   a   few   examples   here   of   how   YTT   really   comes,   uh,   into   play.   So   here   I'm   just   gonna   go   into   one   of   my   folders,   and   let's   see   what   fol-   what   files   we   have   here.   We   have   a   config   directory   with   two   files,   a   config   file   and   a   schema   file.   We   have   a   CA   cert   file   and   four   different   values   files.   Let's   try   our   first   one.   Let's   take   a   look.   This   is   what   our   values   file   looks,   very   similar   to   a   Helm   values   file,   and   we   can   see   here   we   have   an   apps   value   with   an   array   under   it   with   one   application.   We   give   it   the   name,   version,   replicas.   Ingress   is,   uh,   not   enabled   and   the   image   that   we   want.   In   order   to   generate   a   manifest,   we're   gonna   say   YTT   minus   F   on   our   config   file   folder   and   the   values   file,   and   we   can   see   that   we   get   here   a   deployment   and   a   service,   and   we've   templated   out   all   of   the   different   labels   and   everything   we   need.   If   we   take   a   look   at   a   second   example   here,   here   we   can   see   I've   added   in   a   second   application.   Here   we've   added   in   a   few   more   values.   We've   defined   some   different   ports   than   the   defaults,   and   when   we   try   this   out,   what   we're   gonna   see   now   is   we   actually   get   our   first   application   as   well   as   our   second   one,   and   it   automatically   templates   and   replaces   those   defaults   that   we   set   of   8080,   for   example,   for   the   port,   with   80   and   443.   Now   let's   try   a   third   example   here,   and   we   can   see   here   that   it   fails,   and   this   is   one   of   the   cool   things   that   we   get   in   YTT,   which   is   schema   validation.   So   here   we   can   see   that   YTT   failed   on   validating   our   data   values   on   the   first   item   in   our   apps   array   at   the   image   field   in   our   values   file   on   line   nine,   and   the   error   message   we   get   is,   "Only   images   from   internal   registry   are   allowed."   And   this   was   enforced   by   our   schema.YAML   file   on   line   20.   If   we   take   a   look   at   what   we   have   in   our   schema   YAML,   we   can   see   here   that   what   we've   defined   is   schema   validation,   and   we   can   give   it   whatever   message   we   would   like.   And   we   say   here,   "Hey,   check   registry."   And   we   can   see   here,   we   have   a   function.   This   is   just   using   the   s-   simple   regular   expression   match   to   see   that   we're   sitting   in   our   mylocalharbor,   and   if   the   input   image   is   not   starting   with   harborvrabbi.cloud,   then   it   is   going   to   fail.   And   that's   a   really   easy   way   that   we   can   validate   a   schema   to   make   things   work   better.   So...   Oh,   yep.   Uh,   hold   on.   There   we   go.   Uh,   so   when   we   take   a   look   here   at   our   fourth   one,   let's   try   now   to   CA   cert   my   deployment.   And   what   we   can   see   here,   I'm   just   gonna   run   the   YTT   minus   F,   and   what   we   can   see   here   is   that   actually   our   secret   that   gets   generated   automatically   has   the   CA   cert.   Now   notice   that   it's   indented   by   four   spaces,   and   this   is   one   of   the   nice   things   that   is   really   different   about   YTT   versus   Helm,   for   example,   is   that   what   we   have   here   is   YTT   is   YAML   aware.   That   means   that   it   is   structured   where   we   don't   need   to   deal   with   indent   four,   indent   eight,   how   many   indentations.   It   automatically   generates   that   for   us.   So   I'm   not   gonna   go   into   the   second   one   because   I   see   that   I'm   running   up   on   time   here.   Or   actually,   I   will.   I'm   just   gonna   do   it   real   quick.   If   you   go   into   our   Helm   example...   Why   is   my   terminal   completely   broken?   Um,   what   we   can   see   here   is   that   what   I   did   is   I   generated   a   Helm   chart   from   the   base   Helm   chart   create.   It   gives   us   298   lines   of   YAML.   If   I   do   the   same   command   on   my   YTT,   we   can   see   that   we   can   get   the   same   configuration   with   235   lines,   um,   so   we   can   actually   lower   the   amount   of   YAML   that   we   end   up   using.   And   the   real   cool   one   is   that   if   I   run   a   YAML   validator   against   YTT,   it   is   always   valid   YAML.   Versus   Helm,   where   we   go   into   Go   templating,   we   actually   have   issues   where   we......   aren't   valid   YAML   because   we're   using   Go   Templating   as   our   mechanism   there.   So   another   example,   if   we   take   the   crossfade   example   from   Victor,   7,994   lines   of   raw   YAML   turned   into   4,551.   (bell ringing)   And   the   final   thing,   key   takeaways-


**Speaker 1** (1850.4s): That's   a   great   job,   Scott.   Good   job.   Yeah.   (laughs)


**Speaker 7** (1856.0s): (laughs)


**Speaker 6** (1856.1s): (laughs)


**Speaker 1** (1857.2s): That   was   really   amazing.   You're...   Yeah.   That   was-


**Speaker 0** (1860.0s): He   said   Victor   and   he's   cut   off.


**Speaker 1** (1862.1s): (laughs)


**Speaker 0** (1863.3s): The   moment   you   said   Victor,   there   your   time   down.


**Speaker 1** (1865.8s): (laughs)


**Speaker 0** (1865.8s): Your   time   down.   That's   it.   That's   the   rule.


**Speaker 6** (1867.6s): And   I   did   good,   right?   I   got   you,   but   yeah.


**Speaker 1** (1870.3s): That's...   (laughs)   That's   a   really   great   presentation,   Scott.   Thank   you.


**Speaker 0** (1873.6s): (laughs)


**Speaker 1** (1873.6s): We   have   (laughs)   a   lot   of   good   questions,   um,   happening   in   chat.   We're   gonna   address   those   laters   during   the   Q&A   section,   so   don't   think   we   are...   we're   missing   out.   We're...   We   got   you.   But,   uh,   we're   gonna   do   our   last   presentation.   Eli's   coming   on   next.   Teach   us   about...   Hi,   Eli.   Welcome.   Teach   us   about   cdk8s.


**Speaker 8** (1892.5s): All   right.   Um,   so   cdk8s   is   a   software   development   framework   for   defining   Kubernetes   manifests   using,   uh,   general   purpose   programming   languages.   So   you   can   see   kind   of   in   a   nutshell   here   on   the   left   side,   we   write   some   code,   and   on   the   right   side,   we   get   the   corresponding   Kubernetes   manifest.   And   you   might   be   wondering,   "Well,   which   languages   can   we   use?"   There's   a   variety   of   them.   Right   now,   we   support   Python,   Java,   uh,   Golang,   TypeScript,   and   JavaScript.   And   let's   just   go   ahead   and   see   a   quick   demo,   uh,   right   off   the   bat.   So   we're   gonna   use   TypeScript,   uh,   here.   And   on   the   left,   I   have   my,   uh,   TypeScript   code   that   defines   a   Kubernetes   deployment   and   defines   a   Kubernetes   service.   And   on   the   right,   you   can   see   that   it   basically,   uh,   synthesizes...   what   we   call   synthesizes   into   Kubernetes   YAML.   And   I   think   the...   the...   the...   the   big   advantage   of   using,   uh,   this   approach   using   code   is   that   we   get   full,   uh,   schema   validation,   uh,   like,   like   was   mentioned   and   we   get   type   safety.   So   for   example,   if   I   neglect   to   specify   a,   a   container   name,   I'm   gonna   get   a   compile   error   immediately   when   I   type   because   a   name   is   a   required   property   in   the   deployment.   And   if   I   miss,   uh,   specifying   the   selectors,   again,   I'm   gonna   get   a   compile   error.   So   this   thing   is   not   even   gonna   compile   to   a   Kubernetes   manifest   unless   you   satisfy   all   the   requirements.   Uh,   the   other   thing   that   is   nice   about   this   is   that   you   get   dynamic   capabilities   kind   of   by   default,   right?   So   first   of   all,   uh,   you   can   extract,   uh,   common   values   into   constants.   So   if   we   go   ahead   and   extract   this   into   a   labels   constant...   Oops,   sorry.   Right.   So   then   I   can   just   use   these   labels,   uh,   everywhere   in   my   application.   And   you   can   see   that   this   application   actually   requires   these   labels   to   be,   uh,   specified   the   same   thing,   uh,   over   and   over   again   three   times.   You   can   just   extract   that   to   a   labels,   uh,   constant   and   be   done   with   it.   The   other   nice   thing   is   you   get   a   kind   of   a   inline   documentation   in   your   IDE.   You   don't   have   to   go   to   Kubernetes   documentation.   This   is   all   available   from   the   Kubernetes,   uh,   OpenAPI   schema.   And   all   of   this...   all   of   these   classes,   Kubernetes   deployment,   Kubernetes   service,   this   is   all   autogenerated,   right?   So   we   didn't   actually   write   the   code   for   these   classes.   This   is   autogenerated   from   the   Kubernetes   API   schema,   and   there's   this   massive,   massive   TypeScript   file   here   that   basically   defines   all   the   various   Kubernetes   objects   that   you   can   interact   with,   uh,   as   part   of   your   application.   (clicks tongue)   So   that   was...   uh,   that   was   the   first   part.   And   the   nice   part   here   is   also   that   since   this   is   code,   right,   you   can   also   create   kind   of   a   multiple,   uh,   uh,   development   environments   or   multiple   manifests   using   simple   constructor   arguments   or   just   arguments   to   your,   uh...   to   your,   uh,   class,   right?   So   if   we   define...   let's   say   we   define   an   in...   uh,   an   interface   here,   uh,   myChartProps,   so   this   is   gonna   be   an   interface.   (keyboard clacking)   ChartProps.   And   we   can   also...   let's   say   we   define   how   many   replicas   we   want,   uh,   this   application   to   have.   And   we   use   this   instead   of,   uh,   like   this.   (clears throat)   Right?   And   then   we   can   instantiate   multiple...   multiple   charts   and   parsing   different   amounts   of   replicas   def-   depending   on   your   environment.   So   this   could   be   a   prod   that   has   four   replicas.   This   could   be   a   dev   that   has   two   replicas,   and   so   on   and   so   forth.   So   this   is   kind   of   how   you   a-   accomplish   multiple   environments   using   the   same   code   base,   essentially.   Okay.   So   now,   uh,   the   last   thing   I   want   to   show   you   is   another   API   that   cdk8s   has   to   offer.   Let's   just   quickly   get   rid   of   this.   (keyboard clacking)   So   in   addition   to   these   low   level,   we   call   them   layer   one   APIs,   what   you   can   actually   do   is   use   something   called   cdk8s   Plus.   And   cdk8s   Plus   is   another   li-   library   that   is   provided   by   the   cdk8s,   uh,   team   and   by   the   community,   and   it   basically   provides   higher   level   APIs   to   interact   with   the   same   Kubernetes   objects.   So   let's   go   ahead   and   kind   of   rewrite   this   application,   uh,   which   just   has   a   Kubernetes   deployment   and   a   service,   uh,   that   exposes   that   deployment.   Let's   use   this   new,   uh,   library   that's   provided   by   cdk8s.   So   we're   gonna   do   this   import.   The   library   is   called   cdk8s   Plus.   And   let's   go   ahead   and   remove   all   of   this.   (keyboard clacking)   Okay.   So   on   the   right   here,   you   should   see   this   manifest   go   ahe-   go,   go   away   because   right   now   my   application   is   empty.   Let's   see   that   it   actually   works.   I   have   like   a   background   process   that,   uh,   supposed   to   synthesize.   Yeah.   All   right.   You   can   see   this...   this   thing   went   away.   So   now   let's   define   the   same   thing   using   this   new,   uh,   library.   And   we're   gonna   do...   k8   Plus.   We're   gonna   define   a   deployment.


**Speaker 1** (2191.7s): Five,   four,   three,   two-


**Speaker 8** (2193.4s): Oh,   okay.   I   didn't   get   to   this.


**Speaker 1** (2196.2s): One.


**Speaker 6** (2196.2s): (laughs)


**Speaker 8** (2196.3s): (laughs)


**Speaker 1** (2196.6s): (laughs)


**Speaker 0** (2196.9s): Well,   there   you   have   it.


**Speaker 1** (2197.9s): I-   I-   I   really   (bell rings)   appreciate   your   speed   coding   skills,   though.


**Speaker 9** (2201.4s): (laughs)


**Speaker 0** (2202.1s): That   was   impressive,   man.


**Speaker 1** (2203.7s): (laughs)   Yeah.   That   was   super   cool.


**Speaker 9** (2206.8s): All   right.


**Speaker 1** (2207.6s): Thank   you   so   much   for   your   time   and   expertise   and   sharing   it   with   us.


**Speaker 9** (2211.1s): Thank   you.


**Speaker 1** (2211.1s): I'm   gonna   bring   everybody   on   for   a   Q&A   section.   Um,   I'm   gonna   start   actually,   this,   I   think,   was   meant   in   jest,   but   this   is   a   question   I   want   chat   to   answer   actually.   Like,   who   uses   these   tools?   So   if   you're   in   chat   and   you   use   any   of   these   tools,   uh,   please   let   us   know   and   let   u-   tell   us   what   your   experience   is   with   them.   And   then   we   got   a   lot   of   good   questions   while   we   were   going.   Here's,   here's   the,   uh,   the   Easter   egg   of   the   episode.   Thomas,   as   he   revealed,   is   holding   a   ukulele.   So   any   questions   you   ask   about   Kustomize   will   have   some   gentle   ukulele   music   playing   in   the   background.   Right,   Thomas?   (laughs)   He   didn't   know   that.   He's-   I'm-   I'm   saying   something   that   he   didn't   necessarily   agree   to.


**Speaker 9** (2256.5s): (laughs)


**Speaker 0** (2256.6s): Oh,   right?


**Speaker 1** (2257.5s): (laughs)   All   right,   so   our   Kustomize...   Oh,   this   lady   laughs   too   much.   That's   me.   I   laugh   a   lot.   That's,   uh,   that's   just   gonna   be   part   of   the   show,   so   that's   what   you're   signing   up   for   as   a   viewer.   (laughs)   That's-   I'm   gonna   enjoy   my   life.   Um,   all   right,   so   the   question   is,   does   Kustomize   have   a   release   and   publish   concept   like   Helm?


**Speaker 9** (2277.8s): Uh,   oh,   yeah,   so   I   need   to-


**Speaker 1** (2279.6s): (laughs)


**Speaker 9** (2279.6s): ...   do   something   with   this,   but,   uh...


**Speaker 1** (2281.7s): (laughs)


**Speaker 9** (2282.4s): Yeah,   so   not   really.   Uh,   you   can   configure   the,   uh,   manifest   to,   uh,   support   the   new   release,   so   we   have   the   way   to   define   the   new   image,   but   we   don't   have,   uh,   the...   Well,   we   don't   have   the   lifecycle   management   that   Helm,   uh,   has,   uh,   within   Kustomize.   So   Kustomize   is   purely   focused   on,   uh,   applying   configuration,   YAML   in,   YAML   out,   and   then   we   use,   uh,   kube   control   apply   or   a   GitOps   process   like   Inargo   or   Flux   to   handle   the,   uh,   publish,   uh,   cycle.   I   hope   that   answers   the   question.   And   having   the-   the   image   name   and   tag   in   the   customization   object,   uh,   lets   you   o-   override   it   easily,   uh,   when   you   release   a   new   application   as   part   of   your   CI/CD   pipeline.   You   can   set   that   new   image,   and   there's   actually   a   convenient,   um,   command   from   the   Kustomize   CLI,   kustomize   set-image.   You   set   the   new   image   and   then,   uh,   you   probably   trigger   a   continuous   deployment   cycle   there   or   depending   on   your   configuration,   but,   uh,   yeah.


**Speaker 1** (2350.1s): Excellent.   Thank   you.


**Speaker 9** (2351.2s): That's   it,   I   think.


**Speaker 1** (2352.0s): Maybe   a   little,   uh,   a   little   ukulele   riff   real   quick   to   finish   off   the...   A   little   flair.


**Speaker 0** (2358.8s): (ukulele playing)


**Speaker 1** (2358.8s): (laughs)   All   right.


**Speaker 9** (2359.2s): Yeah,   it's   out   of   tune,   but   yeah.


**Speaker 1** (2360.4s): (laughs)   Next   question   is   for   Andrew.   Uh,   what   good   practices   do   you   think   are   important   for   writing   Helm   charts?


**Speaker 5** (2369.0s): Reusability.   Always   emphasize   reusability.   I   can't   think   of   the   number   of   times   that   I've   gone   ahead   and   had   the   same   type   of   action   multiple   times   across   my   charts,   going   ahead   and   creating   partials,   and   then   being   able   to   then   include   them   in   other   areas   of   a   Helm   chart.   So   if   I...   Uh,   it's   very   important.   So   if   I   want   to   be   able   to   have   a   certain   function   that   generates   a   name   from   some   sort,   I   go   ahead   and   I   create   a   partial   and   then   reuse   that   across   multiple   sh-   multiple   resources   in   the   chart.   And   one   of   the   benefits   of,   uh,   reusability   is   a   concept   in   Helm   called   library   charts.   You   can   create   these   reusable   functions   that   can   be   brought   into   multiple   charts   and   then   import   them   as   a   dependency.


**Speaker 1** (2411.5s): Excellent.   Thank   you.   Um,   Scott,   this   one's   for   you.   Can   e-   YTT   integrate   into   the   Helm   ecosystem?   And   I'm   actually   gonna   expand   on   this.   You   said   it   templates   like   Helm   and   it   patches   like   Kustomize.


**Speaker 9** (2425.0s): Right.


**Speaker 1** (2425.1s): So   I...   That...   Uh,   I   had   a   similar   question   in   my   mind   when   you   said   that,   like,   is   it   an   either   or   situation   or   can   it   integrate   with   these   tools?


**Speaker 9** (2432.6s): So   I   n-   I   think,   without   going   too   long   into   this,   but   I-   and   I   think   one   of   the   cool   things   with   the   Carvel   tool   set   overall   and   YTT   in   particular   is   that   they   really   are   composable   and   only   do   one   thing,   right?   So   one   of   the   cool   things   that   I've   seen   done   with   YTT,   and   there's   actually   a   great   video   from   Robusta   on   this,   um,   where   one   of   the   challenges   with   Helm   charts   can   be   that   a   lot   of   times   it   is   the   de   facto   standard   that   vendors,   you   know,   release   software   with.   And   what   happens   when   the   next   day   I   need   to   have   a   value   in   there   that   isn't   there?   So   I   can   fork   the   Helm   chart,   I   can   make   the   change,   and   then   good   luck   rebasing   when   they   release   a   new   version,   or   I   wait   and   create   a   PR   and   wait   for   it   to   be   updated   there.   And   that's   an   issue   that   we   have   overall,   not...   That's   not   a   Helm   issue,   that's   a   issue   of   software   that   we   get   from   vendors.   And   one   of   the   cool   use   cases   that   we've   seen   is   a   lot   of   people   doing   Helm   template   and   then   running   a   YTT   overlay   on   top   of   that.   So   use   Helm   for   your   base,   and   because   YTT   has   that   overlay   functionality,   before   applying   to   the   Kubernetes   cluster,   use   YTT   on   top   of   that.   You   can   use   it   as   a   post   renderer   as   part   of   the   Helm   CLI   itself.   Um,   you   can   use   that   with   KBuild   also   from   the   previous   version   from,   uh,   video   from   Carvel.   Um,   so   it   can   integrate.   There's   no   built-in   integration   between   the   two,   um,   but   it's   very   easy   to   string   them   together,   um,   using   just   pipes   and   CLI   commands.


**Speaker 1** (2519.2s): Excellent.   Thank   you.   And   Andy,   we   got   another   one   from   you.   Does   Helm   really   support   OCI   registries?


**Speaker 5** (2526.2s): It   does.   It   does   support   OCI   registries.   It   was   GA   in,   uh,   3.8.   We   are   adding   a   lot   of   features   to   OCI.   The   OCI   is   an   area   that   a   lot   of   different   tools   are   adding   more   and   more   support   for.   So   I'm   actually   the   lead   for   OCI   integration   in   Helm.   So   any   issues,   go   hunt   me   down,   then   we   can   go   ahead   and   add   it   to   the   feature   set   of   Helm.   But   yes,   does   support   OCI   registries,   so   you   can   sa-   you   can   store   your   charts   in   the   same   location   as   your   container   images   as   long   as   the   image   service,   let's   say   you're   using   a   hosted   service,   supports   storing   OCI   artifacts.   Most   of   them   these   days   do   support   it.


**Speaker 1** (2563.0s): Cool.   And,   Elie,   we   didn't   forget   about   you,   but   (laughs) -


**Speaker 8** (2568.1s): (laughs)


**Speaker 1** (2568.8s): ...   this   question   for   you.   "I   feel   like   having   the   power   of   a   whole   language   to   essentially   generate   YAML   is   at   odds   with   being   declarative   about   things."   Can   you   comment   about   that?


**Speaker 8** (2579.3s): Yeah,   I   think   it's,   uh,   it's   kind   of...   The   fact   that,   the   fact   that   you   have,   uh...   So   at   the   end   of   the   day,   your   infrastructure   is   declarative,   right?   So   the,   the   output   of   cdk8s   is   going   to   be   YAML,   and   you're   gonna   have   a   declarative   definition   of   your   state   that   you   can   co-review   and   you   can   diff   and   all   that.   The   fact   that   you   might   sometimes   need   imperative   facilities   and   imperative   capabilities   to   generate   the   declarative   state   is   not   necessarily   a   bad   thing,   right?   Sometimes,   um,   manifests   become   very   complex   and   become   very   boilerplate-y   and   have   a   lot   of   duplications,   and   that   imperative   capability   of   creating   functions,   calling   methods,   repeating   values   can   be   very   powerful.   Of   course,   you   know,   you   can   kind   of   abuse,   abuse   the   imperative   nature   of   it,   but   you   can   also   go   full   declarative.   Uh,   in   my   demo,   the   first   kind   of,   uh,   uh,   uh,   screenshot   that   I   showed   is   essentially   declarative   code,   right?   So   the   fact   that   you   can   turn   it   into   imperative   is   just,   uh,   to   your   discretion   and   to   your   benefit,   I   feel.


**Speaker 0** (2640.4s): One   thing   I   do   when   cdk8s   is   concerned,   I   don't   know   how   common   that   this   is   with   others,   Elie,   you   might   tell   me,   but   I   do   use   cdk8s   to   generate   YAML   and   then   I   push   that   YAML   to   get   sorted.


**Speaker 8** (2652.2s): Yeah.


**Speaker 0** (2652.4s): It's   processed   by   ArgoCD   and   stuff   like   that.


**Speaker 8** (2654.1s): Yeah,   yeah,   yeah.


**Speaker 0** (2654.3s): So   whoever   is   actually   interested   to   know   the   state,   the   desired   state   is   actually   not   going   through   my   cdk8s   files,   but   through   the   output   of   cdk8s.


**Speaker 8** (2663.6s): Yeah,   yeah.   There's   a,   there's   a   kind   of   multiple-


**Speaker 0** (2665.2s): I   mean,   I   do   similar   thing   with   the   YTT,   so   that   Scott   is   not   left   out.


**Speaker 1** (2671.5s): (laughs)


**Speaker 8** (2671.6s): We've   seen   multiple   patterns.


**Speaker 0** (2673.0s): But   yeah.


**Speaker 8** (2673.1s): Uh,   a   lot   of,   a   lot   of   pushing   the   generated   manifests   to   your   Git   repo   so   that   Argo   can   pick   it   up.   We've   also   seen   integrations   with,   like,   writing   configuration   management   plugins   for   Argo   that   generate   the   template   during,   uh,   during   deployment,   uh,   gen-   generate   the   manifest.   But   it's,   it's,   it's   all   there   for   you   to   use.   The,   the   m-   the   manifest   is   there   and   it's   essentially   what   cdk8s   is   all   about.   It's   creating   the   manifest   and   from   that   point   on,   take   it   and   use   it   however   you,   uh,   you   feel.


**Speaker 1** (2700.0s): Cool.   So   when   I   asked   earlier   what   people   are   using,   I   got   some   answers,   so   I'm   gonna   go   through   those.   Um,   Adya   is   using   Helm   and   cdk8s.   Sebastian   uses   Helm   and   Kustomize   sometimes.   Daniel   says,   "Docker   RMI   and   RMI   (laughs) -"


**Speaker 0** (2716.4s): (laughs)   Remove   images,   yes.   That's   the,   that's   the   one.


**Speaker 1** (2721.4s): (laughs)


**Speaker 8** (2721.4s): (laughs)


**Speaker 1** (2721.6s): Yes.   Vadym   says   that   using   cdk8s,   Helm,   and   rarely   some   Kustomize,   and   that   cdk8s   works   hand-in-hand   with   Helm   and   provides   more   flexibility   and   customization   than   Hu-   Kustomize.   Um,   so   this   is...   Uh,   uh,   this...   These   are...   This   is   a   fighting   question,   but   Lucian   wants   to   know,   "If   I   use   Helm   for   my   deployment..."   And   a   lot   of   these   answers   mentioned   Helm   and   something   else.   So,   "If   I   use   Helm   for   my   deployment,   is   there   any   reason   to   switch   for   something   el-   to   something   else?"   Or...   So   everyone   but   Andrew,   I   went   to   answer   this   question.   So   like,   advocate   for,   for,   like,   a   full   switch   to   your   thing   or,   or   maybe   talk   about   how   well   your...   The   technology   you're   rep-   representing   integrates   with   Helm,   what   that   looks   like.   So,   um,   E-   Elie,   let's   start   with   you.


**Speaker 8** (2765.8s): Yeah,   so   I   think,   uh,   it   depends   on,   I   think,   kind   of   cdk8s   shines,   really   shines   when,   when,   uh,   uh,   things   get   more   complicated.   Um,   and,   and   for   a   long   time   maintainability,   um,   it's,   uh,   it's...   It   can   be   hard   to   kind   of   grasp   the   complexity   of   a,   of   a   Helm   chart   with   all   the,   uh,   all   the   different   kind   of   DSLs   and   Go   templating   and   functions   there.   And   if   you're   more   familiar   and   you're   more   comfortable   with   coding,   right,   because   maybe   you're   a   software   developer,   maybe   you're   using   coding   for   your   other,   uh,   k-   for   your   other   features,   then   I   think,   uh,   creating   complex,   uh,   uh,   manifests   with   cdk8s   or   with   general   purpose   programming   languages   is,   has   its   advantages.   And   you   can   still   use   cdk8s   and   synthesize   the   manifest   and   then   deploy   with   Helm.   Actually,   cdk8s   doesn't   have   any   deployment   capabilities.   There   is   no   cdk8s   deploy   or   install   command,   right?   So   you   still   need   to   deploy   it   somewhe-   sometime   and   you   can   use   Helm   for   that,   and   we're   actually   working   up   on   some,   uh,   thinking   about   and   discussing   with   the   community   about   specific   integrations,   uh,   for   cdk8s   to   generate   and   to   synthesize   into   Helm   charts   so   that   this   can   be   passed   directly   into   Helm,   um,   for,   for   later   installation.   So   yeah,   I   think   the,   the,   the   two   are,   are,   are   well   equipped   to   work   together   and   I   think   it's   just   a   matter   of   what   you're   comfortable   with,   whether   it's   Go   templating   language   or   code   and   the   sh-   the   volume   of   complexity   that   your   application   has.


**Speaker 1** (2854.9s): Excellent.   Scott,   let's   talk   about   YTT   and   Helm.


**Speaker 6** (2859.3s): Yeah,   and   so   I   kind   of   already   covered   in   the   previous-


**Speaker 1** (2861.5s): Yes.


**Speaker 6** (2861.8s): ...   question,   you   know,   how   YTT   and   Helm   can   be   used   together.


**Speaker 1** (2864.6s): Mm-hmm.


**Speaker 6** (2865.1s): Um,   I   think   that   YTT   over   Helm,   again,   if   you're   comfortable   with   Helm,   I'm   the   last   person   to   say   you   should   change   everything   because,   you   know,   some   new   technology   came   around.   The   question   is-


**Speaker 1** (2876.2s): Mm-hmm.


**Speaker 6** (2876.2s): ...   do   you   have   any   pain   points?   I   personally   started   in   Helm   and   found   pain   points   and   found   solutions   in   YTT   for   me.   If   you   aren't   having   issues   with-


**Speaker 1** (2886.6s): Mm-hmm.


**Speaker 6** (2886.9s): ...   Helm   and   you're   happy   with   it,   stay   with   what   it   is.   Don't   go   crazy   and   start   changing   things.   I   don't   think   there's   any   Kubernetes   cluster   that   doesn't   have   a   Helm   chart   deployed,   because-


**Speaker 1** (2897.0s): Mm-hmm.


**Speaker 6** (2897.0s): ...   today,   de   facto,   that   is   the   standard   for   shipping   software.   For   writing   your   own   things,   I   think   YTT   is   easier   to   grasp   for   devs   and   ops.   I   think   that   you   get   the   benefit   of,   like,   cdk8s   type   stuff   from   that   side   and   the   benefit   of   raw   YAML   from   another   side,   and   I   think   that's   where   YTT   brings   a   value   when   you   really   need   dev   and   ops   to   understand   what's   going   on.   Um,   but   if   you're   happy   with   Helm,   stay   with   Helm.


**Speaker 1** (2925.4s): If   it   ain't   broke,   yeah.   Um,   Thomas,   let's   talk   about   Helm   and   Kustomize.


**Speaker 4** (2931.8s): Yes.   Uh,   does   it   count   if   I   say   it   depends?   (laughs)


**Speaker 1** (2935.7s): (laughs)


**Speaker 4** (2937.1s): So   customize   is   very   commonly   used   together   with,   uh,   Helm   because   as   Scott   said   earlier,   uh,   you   always   get   to   a   point   where,   uh,   you   need   to   customize   a   parameter   on   a   Helm   chart,   and   that   parameter   perhaps   is   not   completed   yet,   so   either   you   submit,   uh,   maybe   a   full   request   to   the   project   and   wait   for   that   to   be,   uh,   merged   and   released,   or   you   fork   it   and   then   you   have   some   management   problems.   So   it's   very   common   to   see   customize   used   as   a   post-process,   uh,   operation   after,   uh,   templating   files   with   Helm.   So   doing   Helm   template   and   then   using   customize   to   have   that   additional   customizations   because   sometimes   we   don't   have   all   the,   uh,   options   available   in   a   Helm   chart.   And   yeah.   And   then   it   depends   on   the   use   cases.   Uh,   it's   all   great   tools,   right?   And   it's   great   that   we   can   use   them   together,   so,   uh,   what   works   for   you   depending   on   your   requirements,   uh,   I   think   that's   good   enough.   Yeah.


**Speaker 1** (2994.1s): I   can't   tell   if   you're   finished   with   your   answer   'cause   I   haven't   heard   any   ukulele.


**Speaker 4** (2998.4s): Okay.   (laughs)


**Speaker 1** (3000.8s): (laughs)   There   you   go.   Th-   Thomas   is   done   talking.   (laughs)   Um,   we   have   a   question,   "How   do   these   tools   compare   to   KPT?"   Viktor,   I   have   a   question   for   you.   What   is   KPT?


**Speaker 0** (3011.8s): KPT   is...   I   mean,   from   certain   aspects   it's   definitely   not   the   same,   but   from   certain   aspects   similar   to,   like,   the   tools   we   are   discussing   now,   right?   It,   uh,   transforms   something   into   YAML,   right?


**Speaker 1** (3026.7s): Mm-hmm.


**Speaker 0** (3027.1s): Um,   the   major   difference   is   that   it   uses   functions,   so   it   goes   through   a   series   of   functions.


**Speaker 1** (3032.3s): Mm-hmm.


**Speaker 0** (3032.6s): You   know,   transform   using   function   one,   function   two,   function   three.   Those   functions   are   running   as   containers.   Relatively   new   project,   uh,   not   widely   used,   but   very   potentially   promising.


**Speaker 1** (3044.2s): Um,   do   you,   Viktor,   wanna   say,   do   you   know   how   these   tools   integrate   with   KPT?   I'm,   I'm   reluctant   to   give   everyone   a   turn   to   talk.   Let's   let   Andrew   talk.   (laughs)   I   like


**Speaker 5** (3054.4s): Well,   I'm   not   gonna   talk   about,   I'm   not   gonna   talk   about   KPT,   but   I'll   talk   about   Helm.


**Speaker 1** (3056.8s): Okay.


**Speaker 5** (3057.0s): Helm   is-


**Speaker 1** (3057.7s): Okay.


**Speaker 5** (3057.9s): ...   as   everyone   here   just   said,   is   the   underpinning   behind-


**Speaker 1** (3061.4s): Yeah.


**Speaker 5** (3061.6s): ...   everything.


**Speaker 1** (3063.2s): Mm-hmm.


**Speaker 5** (3063.3s): I   work   with   a   lot   of   organizations,   very   mature   organizations.


**Speaker 1** (3066.6s): Mm-hmm.


**Speaker 5** (3067.8s): They   appreciate   tools   that   have   either   ecosystem   adoption   or   have   been   the   standard   for   a   while.   They're   not   looking-


**Speaker 1** (3075.4s): Mm-hmm.


**Speaker 5** (3076.2s): ...   to   move   to   a   one-off   tool   or   tools   that   are   emerging.   They're   very,   you   know,   shy   to   that.


**Speaker 1** (3081.9s): Mm-hmm.


**Speaker 5** (3082.4s): So   most   of   my   customers   that   I   work   with   across   the   globe   will   go   more   towards   Helm.   And   especially   as   we're   developing   this   type   of   application,   go   with   a   tool   that's,   you   know,   standard,   solid.   Will   be   there   tomorrow.   And   these   tools,   you   know,   open   source   projects   come   and   go.


**Speaker 1** (3097.1s): Mm-hmm.   How   does...   Getting   into   the   next   question,   how   does,   how   does   Helm...   Like,   do   any   of   these   tools   have   features   to   encrypt   secrets,   which   I   can   store   in   Git?


**Speaker 5** (3106.4s): So   Helm   does   not   have   a   feature   directly   to   encrypt   secrets.


**Speaker 1** (3110.6s): Mm-hmm.


**Speaker 5** (3110.6s): You   can   obviously   create...   So   you   can   create   secrets,   you   know,   traditional   basic   T4   secrets   in   Helm.   You   can   use   some   of   the   spring   templating   that   I   mentioned   previously   that   functions.   However,   there   are   a   number   of   different   plugins   that   are   part   of   the   Helm   ecosystem   that   are   now   available   to   assist   with,   um,   encrypting   and   decrypting   values.   So   there's   one   for   SOPs,   there's   one   for   sealed   secrets.   These   are   different   plugins   that   the   community   has   provided   to   it.   It's   one   of   the   benefits   of   Helm,   is   that   ecosystem   of   plugins   that   are   available.


**Speaker 1** (3141.1s): Does   anyone   else   wanna   talk   about   their   tool   and   secrets?


**Speaker 6** (3146.6s): Yeah,   so   YTT   itself   doesn't,   but   the   Carvel   tool   set   does,   which   integrates   with   YTT.   So   if   you   need   it   with   YTT,   you   can   do   thing   with   Mozilla   SOPs-


**Speaker 1** (3158.4s): Mm-hmm.


**Speaker 6** (3158.5s): ...   uh,   within   your   YTT   templates   and   then   cap   controller   knows   how   to   get   rid   of   those.   Or   you   can   use,   uh,   secret   gen   control   or   another   Carvel   tool   that   integrates   with   YTT   to   do   generation   of   secrets.   Um,   but-


**Speaker 1** (3171.4s): Oh.


**Speaker 6** (3171.6s): ...   YTT   itself   doesn't   either.


**Speaker 1** (3173.6s): Got   it.


**Speaker 8** (3173.9s): Yeah.   CDK8s   also   doesn't   have   specific   provisions   for   secrets.   Um-


**Speaker 1** (3178.6s): Mm-hmm.


**Speaker 8** (3179.5s): ...   kind   of   the   same   way   you   would   do   that   in,   in,   in,   in   the   kuber-   in   the   manifest.   But   since   this   is   code,   right,   CDK8s   is   code,   you   can   actually   plug   in   to   the   ecosystem.   Uh,   you   can   run   whatever,   you   know,   uh,   whatever   you   desire   as   part   of   this   kind   of   generation   process   of   the   manifests-


**Speaker 1** (3195.2s): (laughs)


**Speaker 8** (3195.2s): ...   and   you   can   encrypt   secrets   from   a   service.   You   can   fetch   secrets   from   a   service   if   you   want.   You   can   do   system   calls,   network   calls,   whatever   you   wanna   do   from,   from   within   this-


**Speaker 1** (3204.6s): Mm-hmm.


**Speaker 8** (3205.0s): ...   uh,   uh,   CDK8s   application,   which   is   just   general   code.


**Speaker 1** (3208.2s): Oh.


**Speaker 8** (3208.2s): So   you   can   do   whatever   you   need   with   it.


**Speaker 1** (3210.3s): Gotcha.   Um,   I've,   I   think   this   has   a   short   answer.   "Do   all   the   tools   integrate   with   popular   GitOps   tools   like   Argo   or   Flux?"   I   think   that's   just   a   yes,   they   all   do.


**Speaker 5** (3223.2s): (laughs)


**Speaker 1** (3223.7s): Is   that   correct?   Yeah.   Great.   We   knocked   one   out.   We're   running   low   on   time,   so   we   need   to   be   succinct   with   our   answers,   but,   um,   "How   can   I   change   my   image   tag   in   CSED   pipeline?   I'm   wondering   if   the   tools   have   some   out   of   the   box   feature   for   that."   Viktor,   do   you-


**Speaker 0** (3239.1s): All   of   those   do.


**Speaker 1** (3239.9s): All   of   those?   Great.


**Speaker 0** (3240.2s): I   mean,   all   of   those   allow   you   to   change   one   way   or   another-


**Speaker 1** (3244.8s): Mm-hmm.


**Speaker 0** (3245.3s): ...   uh,   the   output,   the   final   output,   right?   The   whether   in   case   of   Helm   would   be   values,   in   case   of,   uh,   CDK8s,   it's,   it's   a   programming   language,   customized   has   even   the   command   customize   edit   image,   if   I   remember   correctly.   Uh,   and   for   ViTT,   again,   you   have,   uh,   you   have   values   files   similar,   in   a   similar   way   as,   uh,   as   Helm.   So,   I   mean,   correct   me   any   of   you   if   I'm   wrong,   right?   But   yes.


**Speaker 1** (3270.9s): Yeah.


**Speaker 0** (3270.9s): I   mean,   I   would   say   that   actually   not   being   able   to   do   that   would   defy   the   purpose   of   all   of   those   tools.


**Speaker 1** (3277.6s): Mm-hmm.   And   then   this   is   our   final   question.   I   think   even   Viktor,   maybe   it,   this   is   a   question   for   you.   Does   it   make   sense   to   keep   infra   def-   definitions   in   the   same   repo   as   your   application   definitions?


**Speaker 0** (3292.2s): I...   Okay.   Yeah,   go   ahead.


**Speaker 1** (3293.9s): Yeah.


**Speaker 5** (3294.3s): Um,   I   always   separate   out   all   my   app-   my   definitions   from   my   application,   either   whe-   whether   it's   gonna   be   for   an   application   configuration   or   infrastructure   configuration.   Keep   everything   separate   because   they   could   have   different   release   cycles.


**Speaker 0** (3308.8s): My   answer   was   actually,   uh,   different   words   but   almost   the   same.   Without   specifying   keep   it   or   not   keep   it,   I   think   you   think   about   release   cycle,   right?   Uh,   what   is   the,   the   frequency   of   releases   of   something?   To,   to   me,   a   good   example   would   be   a   database,   right?   You   can   have   a   database   that   is   dedicated   to   an   application,   then   it   might   or   might   not   make   sense   to   have   it   together   with   the   app,   some   other   manifests   of   the   application   itself,   or   it   could   be   shared   and   then   definitely   should   go   out,   right?   So   think   of   the   cycle.   What   goes   with   what   when   you   progress   towards   production   or   something?


**Speaker 1** (3346.8s): Wonderful.   That's   a   wrap.   Um,   we're   gonna   give   you   each   just   one,   one   sentence,   maybe   two   sentences   to   say   about   your   tool,   and   then   say   goodbye   for   the   day.   So   Eli,   do   you   wanna   go   first?


**Speaker 8** (3359.5s): Uh,   yeah,   I   just   wanna   wrap   up   kind   of   what   I   didn't   get   a   chance   to   in   the   demo,   uh,   with   this,   uh-


**Speaker 1** (3364.1s): That   was   one   sentence.   I'm   kidding.   (laughs)


**Speaker 0** (3367.6s): (laughs)   Okay.   Give   me   (inaudible)   more.


**Speaker 1** (3369.4s): I'm   done.


**Speaker 0** (3369.4s): Okay.   Good.


**Speaker 8** (3370.3s): All   right.   Harsh.   Um,   anyways,   so   cdk8s   has   this,   uh,   cdk8s-plus   library   which   basically   give   you,   uh,   simplified   API   so   you   can   write   the   same   YAML   with   a   lot   less   lines   of   code.   Um,   it's   something   that   we   as   a   team   work   on   and   the   community   works   on.   And   cdk8s   also   can   integrate   with   custom   resources,   which   I   didn't   show.   So   you   can   actually   interact   with   custom   resource   definitions   using   code,   uh,   in   the   same   way   that   you   interact   with   the   core   Kubernetes   manifest.


**Speaker 1** (3397.7s): Excellent.   Great   features.   Goodbye,   Eli.   Thanks   so   much.


**Speaker 8** (3401.6s): Bye.


**Speaker 1** (3403.0s): Oops,   I   cut   him   off.   (laughs)


**Speaker 0** (3404.4s): (laughs)   You   are   mean   today.   Okay.


**Speaker 1** (3406.9s): I   didn't   mean   to.   (laughs)


**Speaker 0** (3407.1s): You   are   mean   today.


**Speaker 1** (3409.2s): Tom-   Thomas,   tell   us...


**Speaker 4** (3411.4s): Yes.


**Speaker 1** (3411.8s): Oh,   go   ahead.


**Speaker 4** (3411.9s): Kustomize   is   a   simple   tool   to   do   configuration   management.   It   comes   built   into   your   kube-control   CLI.   You   can   use   it   in   GitOps.   It   works   with   templates   and   pure   YAML,   so   you   don't   have   to   learn   a   new   language   and   you   don't   have   to   install   additional   tools.   That   is   it.


**Speaker 1** (3429.5s): (laughs)   Yes.


**Speaker 4** (3430.9s): Plot   twist.


**Speaker 0** (3432.9s): (laughs)   That   is   a   twist,   yeah.


**Speaker 1** (3436.5s): Scott,   ta-   what's...   Give   us   a   wrap   on   curl   ytt.


**Speaker 6** (3441.2s): Yeah.   So   I...   ytt   is   really   awesome   'cause   it   really   lets   us   do   coding.   It   lets   us   do   overlaying.   It   lets   us   do   data   value,   so   it   lets   us   real...   It   meets   us   where   we   wanna   be   and   what   level   of   complexity   we   need.   And   the   great   thing   about   ytt   is   it   is   not   a   Kubernetes   tool,   meaning   ytt   can   be   used   for   anything   you   need   YAML   for.   I   use   it   for   GitHub   Actions,   for   Ansible   Playbooks.


**Speaker 1** (3466.5s): Mm-hmm.


**Speaker 6** (3466.5s): For   anything   that's   YAML,   you   can   use   ytt,   and   that's   what   it's   built   for.   So   not   being   tied   to   Kubernetes   actually   gives   it   a   huge   benefit,   I   think,   because   we   really...   Everything   is   YAML   today.   There's   no   such   thing   as   a   DevOps   engineer,   just   YAML   engineers,   and   templating   YAML   is   a   necessity.


**Speaker 1** (3486.5s): (laughs)   Thank   you   so   much,   Scott.   And   Andy.


**Speaker 0** (3493.6s): Andrew.


**Speaker 5** (3494.7s): Yup.   So   Helm   is   a   robust   tool   with   broad   ecosystem   adoption.   It's   built   into   many   tools   that   you   use,   everything   from   GitOps   to,   uh,   VSCode   to   IDEs.   Use   a   tool   that   is   gonna   be   able   to   scale   as   you   need.


**Speaker 1** (3510.5s): Wonderful.   Thanks   so   much.   And   then   there   were   two,   just   you   and   me   again.


**Speaker 0** (3517.2s): Yeah.


**Speaker 1** (3517.6s): What...   I'm   having   so   much   fun.   This   is   the   best.   (laughs)


**Speaker 0** (3521.1s): Good.   Otherwise,   what   would   be   the   point?


**Speaker 1** (3524.1s): (laughs)


**Speaker 0** (3524.1s): We're   not   here   to   be-


**Speaker 1** (3524.4s): All   that   learning   whatever.   Yeah.   (laughs)


**Speaker 0** (3527.9s): Yeah.


**Speaker 1** (3528.7s): So   now   what   we   need   from   everyone   who's   watching   right   now   and   everyone   who's   watching   the   recording,   the   next   thing   to   do   is   to   choose   one   of   these   technologies   that   we're   gonna   build   into   our   demo.   Um,   it's   your   turn-


**Speaker 0** (3542.3s): Exactly.


**Speaker 1** (3542.4s): ...   to   put   the   vote   on   your   Twitter,   but   I   know   you're   busy   right   after   this,   so.


**Speaker 0** (3546.2s): Yeah.   So...   But   soon   there   will   be,   uh,   there   will   be   a   vote   or   if   you   want   to   do   it   right   away,   Whitney,   that's   also   okay.


**Speaker 1** (3555.4s): Okay.


**Speaker 0** (3556.0s): Uh,   we...   Okay.   So   there   we   go.   Whitney-


**Speaker 1** (3558.4s): I'll   just   put   it   down.


**Speaker 0** (3558.5s): ...   is   going   to   put   vote   on   her   Twitter   account,   so   you   need   to   memorize   Wigitty   Whitney.


**Speaker 1** (3564.0s): (laughs)   Yes.   So-


**Speaker 0** (3565.7s): Subs-   follow.


**Speaker 1** (3567.1s): Yeah.


**Speaker 0** (3567.1s): What,   what   do   people   do   in   Twitter?   I   dunno.


**Speaker 1** (3569.9s): (laughs)   Yeah.


**Speaker 0** (3570.5s): Subscribe,   follow,   something.


**Speaker 1** (3570.5s): I   think   you   can   vote   without   following   if,   uh,   if,   if   you   find   my   laugh   annoying,   so   you   don't   wanna   follow   me,   but   you,   uh,   but   you   do   wanna   vote,   you   can   still   do   that.


**Speaker 0** (3577.8s): Are   you   saying   that   you're,   you're   laughing   in   Twitter   as   well?


**Speaker 1** (3580.6s): (laughs)


**Speaker 0** (3580.6s): Kind   of,   you   manage   to   laugh   over   text?


**Speaker 1** (3583.6s): Every   tweet-


**Speaker 0** (3583.8s): Better   do   text   to   speech.


**Speaker 1** (3584.8s): ...   that   I   have   is   just   my   cackle.   (laughs)   Yeah.   But,   um,   please   do   vote.   Make   this   fun,   um,   e-   even,   um,   p-   if   you   think...   H-   honestly   all   the   technologies   today   are   great,   but   if   you   do   think   there's   one   that's   bad,   especially   vote   for   that   one   because   then   Viktor   has   to   implement   it   and   we   can   watch   him   sweat.


**Speaker 0** (3603.1s): Yeah.


**Speaker 1** (3603.6s): And   that's-


**Speaker 0** (3603.7s): So   to   clarify,   I'm   not   sure   whether   I   said   that   in   a   previous   episode,   there   is   a   Git   repository,   there   is   a   des-   link   to   the   Git   repository   in   the   description   of   this   video   and   all   other   videos.   So   you   can   navigate   from   the   beginning   until   where   we   are   through   any,   any,   any,   any   choices,   right?   So   you're   voting   only   what   I'm   going   to   do   in   the   next   episode,   not   limiting   the   options   in   any   form-


**Speaker 1** (3630.1s): Yeah.


**Speaker 0** (3630.4s): ...   or   way.


**Speaker 1** (3631.7s): Yes.   And   I,   I   think   that's   a   wrap.   Is   there   anything   you   got   left   to   say?   D-   do   you   wanna   try   the   monkey   joke   again?


**Speaker 0** (3639.2s): I've...   Yeah.   Okay.   Do   it   again.   Yeah.


**Speaker 1** (3641.1s): (laughs)


**Speaker 0** (3641.6s): Do   it   again.


**Speaker 1** (3641.6s): Hey,   Viktor,   why,   why   did   the   monkey   fall   out   of   the   tree?


**Speaker 0** (3644.8s): I   don't   know.   Why?


**Speaker 1** (3646.1s): Because   it   was   dead.   (laughs)


**Speaker 0** (3651.5s): (laughs)   It   was.   Oh,   ho-ho   boy.


**Speaker 1** (3655.7s): That   was   a   real   laugh.


**Speaker 0** (3657.5s): Oh,   that   was...   Oh,   oh,   that   was   so   funny.   Okay.


**Speaker 1** (3660.4s): (laughs)


**Speaker 0** (3660.5s): Okay.


**Speaker 1** (3661.1s): Perfect.


**Speaker 0** (3661.6s): Yeah,   the-


**Speaker 1** (3661.6s): Thank   you.   That's...   (laughs)   Goodbye   everyone.   It's   been   so   fun.


**Speaker 0** (3666.2s): I   can...   By   the   way,   I   can   also   cry   on   demand.   I,   I   can,   I   can-


**Speaker 1** (3669.8s): Oh,   really?


**Speaker 0** (3669.8s): ...   literally   cry   with   tears   and   smile   on   demand,   so...


**Speaker 1** (3676.0s): (laughs)   I,   uh...   So   next   time   you're   crying,   I'll   just   be   like,   "Oh,   he   doesn't   mean   it."   Forget   about   him.


**Speaker 0** (3680.6s): Yeah,   I   didn't-


**Speaker 1** (3681.3s): (laughs)


**Speaker 0** (3681.3s): I   didn't   wanna   offend   you.   I,   I   thought   k-   uh,   it   can   go...   I   can   laugh   at   the   joke   or   if   I,   I   can   cry,   but   I,   I   want   to   be   a   nice   guy,   a   nice   person.


**Speaker 1** (3689.4s): (laughs)   The   one   instance   it   ever   happened.   (laughs)


**Speaker 0** (3696.0s): (laughs)


**Speaker 1** (3696.0s): All   right.   Goodbye.   Goodbye.   Goodbye.   Thank   you   so   much   everyone   for   coming.




---


### Whisper Local



Hey, how you doing? I'm so wonderful. Hello friends and viewers. Welcome to You Choose. It's a Choose Your Own Adventure style show where we intend to navigate the entire CNCF landscape. Right now we're in the middle of chapter one. The chapter one is to get to the application from a developer's laptop to a development environment. But before we dig in about where we've been and where we are and where we're going, I have a joke for you Victor. I think you in particular will like this joke. Are you ready for this? Why did the monkey fall out of the tree? Say again, sorry, I close my ears. Why did the monkey fall out of the tree? Because he's a clumsy nerd. Because it was dead. Okay, you need to practice on those. No, I didn't get it at all. No, no, no, no, no, it's perfectly... No, no, it's great. The problem... No, it was the problem with the turkey. It was too short, so I did not know when to react to it. But now I know and it's... Oh my God, I love it. It's so amazing. I'm sorry, I did not know when to do the reaction. So just for the record, you're not super critical only of tech that you find, but also of pretty innocent jokes that your friends tell you. I just didn't know when to react at all. If it was a funny joke, I don't think you have to think about it that hard. You just react. So let's back to business. So we're navigating... We're kidding an application. I won't quit my day job to stir a comedy. We're getting our application from the developer's laptop to development environments. In episode one, we talked about container build strategy and y'all voted and the wedding technology was cloud-native build packs. In episode two, that was last week. We talked about Docker Hub or really distribution as the CNTF project in there. Harbor and Dragonfly. So let's recap those technologies. Tell us about distribution. Please, Victor. Distribution is essentially not something anybody should use, but the base for building full-fledged registers. The other Docker Hub is based on distribution, and the other one, which you're going to explain in a second, is based also on distribution. Think of it as a base layer to build something used by somebody. Like a toolkit. Like an SDK. Got you. Then we heard from Madame Bauer, who is a maintainer, I think, of the Harbor project. He talked about Harbor. And Harbor is a technology where you can host your own container registry, and it has a lot of additional features, where you can scan your images for vulnerabilities. You can sign images as trusted. You can control access for your images, so roll-based access control. You can define image retention policies, so you can have your old images cleaned up for you, saving you a lot of time and money. One big one that came up a lot, I think, was an image replication. Yes. That's not only replicating instances of your Harbor registry, but if you have your Docker Hub registry, and you want to replicate that in a Harbor instance, you can do something like that. Is there anything you want to add about Harbor before we talk about Dragonfly? You missed one thing. It's awesome. Just our completely unbiased host views. Two thumbs off for Harbor. And then we talked about Dragonfly, so actually all three of these technologies aren't direct competitors. They all can build on one another. So Dragonfly can actually work with Harbor. It's not an either-or situation. And so Dragonfly, I'm going to be honest with you, Victor. Like, in preparing the show for the show, I looked at the Dragonfly docs, okay, it's like a peer-to-peer networking system for all the nodes in your clusters, so you can move images around more easily. But I didn't really understand how much benefit that could impart, whether it's worthwhile. And so when Owens Sun came and talked about Dragonfly, it was actually great. It was like, oh, that makes so much more sense. Because so Dragonfly is peer-to-peer networking for your cluster to help move images around. But then there's a sub-project called NIDIS, NYDUS NIDIS, which is a different way to format your container images. So it's not OCI. And there are tools to convert your OCI images and NIDIS images. But the NIDIS image format has a couple of benefits. One is that the images are stored in pieces and can be stored across like big images can be stored across multiple machines. And so that's where the peer-to-peer networking model of Dragonfly makes more sense to me. And then the second thing that NIDIS does is it can, it notes which parts of the image are necessary to start the container and downloads that first and gets the container started. So between those two things, you can drastically cut the amount of time needed to start an image. So for all of those of you who cannot make decently sized images and count it in terabytes, well, that's the one. Instead of fixing your images if you just want to... Exactly, exactly. For all of all of you who are dedicated to not fix the cause of the problem but the kind of restaurant... No, Victor just shamed you if you wanted to use Dragonfly. You have to feel bad about it. That is great, sounds great. I was not familiar with it, but it sounds great. I'm new enough to learning everything. Like what is a use case when you need a super huge container image? A machine learning that loads data into a container image instead from a volume again because you're lazy. Legacy applications, you know, people can move web logic to Kubernetes. Oracle Database, everything Oracle. So, Oracle is not coming to our show. That's not decided. So, we lost one speaker actually. That's what we're really doing on this show. Alienating every project in the C&C landscape one at a time. Except Harbor apparently, which is awesome. Oh, here we have Sebastian says that Windows containers are all huge. So, there you go. That helps answer my question. Thank you. So, with that said, I think it's time to reveal who won. So, we put it all to a vote on Twitter like we do. We've done it twice, but that's now like we do. And the winning technology is... Harbor! Harbor is awesome. So, that means we're going to implement Victor right now. It's going to implement Harbor into our ongoing demo. Oh, yeah, exactly. You know how cool it is that we forced all people who can come to this show to share their window. So, we've checked whether it works. That's awesome. That's awesome, right? There we go. Okay. Here's my black window, right? You can see it. I hope. You see a tunnel of shows. Yeah. Infinity tunnel, yeah. Infinity tunnel? No, nothing. Oh, okay. Wrong, wrong one. I don't know how to share my screen. See? We are prepared. I'm telling you. We are really... What about this? Here we go. Here we go. Do you see a black something? Yes. A dollar sign. A dollar sign. A dollar sign. Exactly. People who expect to see pretty colors are going to be disappointed. Anyways. So, we already built the image in the previous... The beginning of the previous episode. Now it's about pushing images. And it's about pushing images to Harbor. I installed Harbor. I'm not going to show that right now. Because it's a simple hill command plus certificates. So, let's continue from there. Right? I have an environment variable with the address. So this is my domain where Harbor is running in my cluster. And I'm going to push since you have demo image that we built before. So I'm going to tag the image we built in the previous episode, which was this one. And I'm going to tag it so that it knows the address of Harbor. There we go. And I'm going to tag it as latest as well. There we go. And I'm going to push it. So you can use any Docker or NerCut or anything you like that you use for building and pushing. Push image tag right now. It's going to Harbor. I did not try this in advance. It might fail. We'll see. It's working. Good, good, good, good. So I'm pushing the image to Harbor. It's pushing. It's pushing. It's still pushing. There we go. And I'm going to push the same just for the latest. Ah, not the last. Latest. Latest tag. There we go. And if I now go to Harbor, which I have opened somewhere, there we go. And I make it bigger and I refresh. You should see in the library, right? CNCF demo. There we go. We have one image right now, one artifact. This is when it was modified last time. And here it is. That's the image it's pushed there. I can copy the command to pull it if I want. I can use it. We're going to see now. I'm pretty rolling this episode how to use it. Anyway, two tags. Not signed because I was lazy and not scanned. Because that's not the scope of this. But you can scan it. You can sign it. You can do all the funky stuff you should do that you do. Or don't know that you should do. Anyways, that's Harvard. That's as easy as that. Once you have it, it's just pushing it like anywhere else. Santana. Santana. Santana. There we go. There we go. Sing with me, Victor. All right. We already agreed that we have a guest who we were singing today. But that's a surprise to later. I hope you're ready. You know who you are. So that takes care of last episode. And that brings us to episode three, chapter one, where we are right now, where we need to choose a technology to define our application so they can deploy it to the development environment. Now, I'm a relatively new learner. And I didn't know there's like a lot of vocabulary that means the same thing. And for a long time, it took me. I didn't understand defining an application is the same as configuring an application is the same as configuration management. Is that true? It's all the same thing. It's all the same thing or all different depending on who you ask. Anyway, you need to define what an application is. Now, call it however you want. You need to write. So let me put it this way. It needs to be or become in case of Kubernetes YAML that goes to Kubernetes API. Now, how we get to that YAML? That's the subject of today's episode. Nice. And then another thing that was unclear to me at this step was like, what exactly is being defined? What exactly is being configured? And I never, when I would ask someone, I didn't really get a straight answer. And now that I have a clearer picture, I understand that I didn't get a straight answer because there are so, so, so many concerns. I have a very short answer to. Okay. What's defined is pure madness. Pure madness. Because, you know, in the past, your application would be a jar file for your job application. Right? And you would write it on some server in there. There you go. Now, you need to define deployment or maybe state-of-set service, virtual service, ingress. To bunch of Kubernetes objects. Yeah. bunch of Kubernetes objects. Now, one day, one day, we will get to simplification of that, which are things like K-native and things like that, which is, I see, I see with these eyes already shine now. But right now, we're talking about low-level Kubernetes objects. Yes. So, so, you talked, when you did the Harvard demo just now, you're like, we'll get to the image defining. So, we're going to, that's going to be relevant today. How do we incorporate our container image, incorporate that container image? But it's not just like getting it in there in the first place. You've got to be ready for all the, all the times you're going to update it. And how are you going to handle those updates? And how are you going to manage? Exactly. Make sure you're running the container image you mean to run. And then there's, yeah. And that, that's essentially, essentially, one of the reasons why we are not today using the most basic of all, which is pure YAML. Right? Because you can easily define whatever you need is pure YAML. But later on, when you need, oh, new release, I changed the image. So, change this, change that change. Changing pure YAML is painful, unless you're very addicted to tools like YQ. We should have YQ here in this show. Are there people out there who are addicted to tools like YQ? I love it. YQ anonymous meetings. I just can't move on. Yeah. All the tools that you will see today are kind of insignificant compared to just fighting YAML and using YQ like crazy. Well, how does infrastructure play in? Do you have to define that at this stage? Like, is that part of what you're... We'll get to infrastructure later. For now, I assume there is some cluster out to magically somewhere. It exists. Different spheres, kind of. You need to at least know where it is and know how to connect to it as part of this part piece of it. So, what would you say Victor, we're looking for when we're evaluating these four technologies that we're about to see? What scaffold should we have in mind and what we're thinking evaluate? So, it's really... There are two things that we're looking to solve in those tools. First, how to solve the complexity of having infinite amount of YAML lines. You might have things repeated too much, things that are changing every month and a while. Some kind of... I was about to say templating, but templating is not the right word. But how to simplify the complexity... Actually, it's not complexity, but the sheer volume of things you need to write. And how that can be updated easily. How can you change the image tag? I'm now using one tag. How can I change it to some other tag without going crazy? So, simplifying the experience of using the YAML in the first place. And then simplifying the experience of making updates to the YAML as different parts of your application changes. Yes. That's what we're... What is important for everybody to understand is that ultimately it needs to be YAML or JSON when it goes to Kubernetes API. But how do we get to that beyond just writing thousands of lines of YAML? It's all YAML. Oh, YAML in the end. Do you want it? Shall we bring, introduce our guests? You feel ready? Yes. Yeah, I'm not ready. No, I'm ready. I've got a task today. I'm the time master. We have a... I purposely didn't tell you. You guessed that Victor is the one doing the clock today. We're just going to introduce everyone now, though. So, there's... Right, it brings... Yeah, it's just saying hello. Can it time that as well? Yeah, yeah. Let's make sure... 15 seconds. Okay. I'm going to count to low. 15, 14, 13, 12, 11, 10, 9. Is this Scott Rosenberg? Hello, Scott. Tell us about yourself. Hey, everyone. I'm Scott Rosenberg, known as the rabbi in the community, the lover of Carvelle and YTT, which I'll talk about today. Yeah. Happy to be here. So glad to have you, Scott. Thanks for coming. Next is Ellie. Welcome, Ellie. Hi, everyone. I'm great to be here. So, I'm Ellie. I'm the lead developer for the CDK's project, or CDK for Kubernetes. And yeah, excited to show you what it is and how we can use it. Heck yeah. And next up is Thomas. Hello, Thomas. Welcome. Tell us about yourself. Hi, everyone. I'm Thomas. I work as a software architect in a Danish software company called Systematic and the other of the cloud native spring in action. And I'm a big contributor to open source technologies, specifically in the cloud native space. Amazing. Happy to be here. So happy to have you. And last but not least... Say that at the end of the episode. Don't say it in advance. Last but not least, we have Andrew Block. Welcome, Andrew. Hey, everyone. Andrew Block, the distinguished architect at Red Hat. I'm a maintainer on the Helm project and do a lot of work around the number of open source technologies. Great to be here. Yay, yay. It's the Gings out here. Okay, I'm going to say goodbye to everyone except Thomas. Thomas is going to teach us about customized and Victor is so excited about that clock, Thomas. So... Oh, so I'm going to be the first one being thanked by Victor. And remember what we agreed before the session. You're doing it in poetry. You're wasting your time, you know that, right? Right now. What? Take it away, Thomas. Oh, no. Stop it, Victor. So customized is a great tool to manage configuration for applications in a Kubernetes environment. It works with pure and standard demo. That's why we call it a Kubernetes native solution. It comes as a CLI that you can install, but it's already included in a control. So you can use it directly from your Kubernetes CLI. So what happens? We have an application containerized and published it to a container registry. We wrote some manifest in order to deploy, but now we have two challenges. First, we want to deploy it to three different environments, but customizing the configuration a bit. And second problem, we want to handle all these manifest as a single coherent unit. So customized can help with that because we want to have one replica in development, three replicas in staging and five replicas in production. So let's see how we can do that with customized. First of all, we define our original manifest as the base. Those are the base manifest. On top of those, we apply overlays. We create some patches in order to customize what needs to be different across environments. And we create an overlay for each environment, development, staging and production. After that, with customized, we can start from a base. We apply the overlay on top of that. And finally, deploy the result to the specific target environment. Let's have a look at how it works in code. I have here a folder structure. I have a base folder where I have my base manifest. I have a deployment and the service. And I use a customization object provided by customized in order to combine together these resources. And then the exciting part, I can define overlays for each environment. In development, you can see that I point to the base manifest. On top of those, I apply a patch and this patch customized the number of replicas to one. You can see this is just a fragment of a Kubernetes manifest. And then I can also apply a namespace so that all resources are deployed in development. Same thing in staging. I have a different namespace there and three replicas. But I can do much more than that with customized. If we have a look at production, you can see that not only I can apply patches on top of base manifest. And this base manifest can be either locally available or from remote GitHub repo. But I can also apply common labels and common annotations across all my manifest, which is quite convenient. I can generate config maps or secrets from files and have customized trigger a rolling update so that my applications are always using the latest configuration available. And of course, every time we release a new container image, we need to change the tag on the manifest. And we can do it directly from here. We don't even need to write a patch. And finally, I can apply that from cool control instead of saying apply dash F, which is the standard Kubernetes manifest. I can say dash K and then point to overlays product and there it is. I have my application deployed in a Kubernetes cluster. So to sum up the main features of customized, we can customize it based on overlays. We can apply common labels and common annotations to all the base manifest. We can generate secrets and config maps. We can even manage in a convenient way namespaces and images. And finally, we can use customized in a GitHub flow because customized is directly available out of the box in our LCD and flux. So we can make it further while our continuous deployment strategy. Back to you with your big door. That was amazing. Victor didn't get to give you a hard time. He's so excited. There we go. I was muted. It makes me be in silence now for a minute or something until his time goes out. As a show of respect. Amazing. The sound of silence. Yes. Really great job. Was they goodbye to you? And next up, we have Andrew. Andy, welcome. Hey, so I don't have a fancy slide. Sorry, but at least I can talk about Helm. So Helm is a package manager for Kubernetes. It is the de facto package manager for Kubernetes. Basically, it is awesome. Most products these days have a Helm component. Helm allows you to create applications very easily by combining templates and values. The combination of these two allow you to define Kubernetes manifest dynamically. And that's the best part about that is because it's leveraging a lot of the same technologies that many of you already used today. These templates are a combination of goal and base templates. So many of our applications these days are goal and base applications. So you're familiar with some of the context constructs part of me that come with these type of templates. But we also have some super charge functions that come out of the box that also come with Helm. So allow you to do certain parameters and customizations like I want to uppercase my characters. I want to go ahead and create a random number. I want to go ahead and do some simple map. All these come out of the box. You can go ahead and easily and dynamically customize your Kubernetes manifest. That's one thing that's one of the benefits of Helm is the complete dynamic abilities of Helm. And also in addition to that, you can also create dependencies on other charts. So Helm allows you to release components as charts. Your charts allow you to be either on package as a can be stored on an Apache sir or a pardon me an HTTP server. Or you can actually store these charts in an OCI based registry. So you can leverage a lot of the same technologies that you're currently leveraging and other parts of your Kubernetes ecosystem for Helm. So you don't have to worry about finding a place to store your manifest. You can store them in the same OCI registry that you deploy your Kubernetes images. It's really easy for these simple. There's a lot of integrations. There are plugins that allow you to integrate Helm with other tools. You can integrate even customize. Customize can go ahead and even integrate Helm itself. So you can use Helm to do almost anything you want and more. And it's great, honestly. And that's about it. I just kind of give it a quick elevator pitch. It speaks for itself. Amazing. Good job. Whitney, you scared the heck out of people in the last episode. Now everybody is really in time. Amazing. Good job. That was a great presentation. Thank you. Oops. I told you. You just got a quick cameo there. Scott, you're up. Welcome. Welcome. Welcome. Tell us about Carval YTT. Carval YTT is the ultimate YAML templating tool. What is YTT? YTT is a CLI based tool used to template and patch YAML files. And what's really interesting here is that we support both the templating mechanism of data values like Helm do, as well as the overlay ideas like we have in customized. So instead of having one or the other, we can actually have them both in a single tool in a really easy and convenient manner. It also contains a really powerful templating engine using StarLark as the language, which is a Pythonic dialect. It makes it really easy to really nerd out and add as much code as we need. But at the same time, we can also stay within YAML and not need to go out to code in many cases. And the real nice thing, it's YAML in, it's YAML out, and YAML all the way through. It really we define everything in YAML, what we get out is YAML and it's really cool. So let's see a few examples here of how YTT really comes into play. So you know, I'm just going to go into one of my folders and let's see what files we have here. We have a config directory with two files, a config file and a schema file. We have a CA cert file and four different values files. Let's try our first one. Let's take a look. This is what our values file looks very similar to Helm values file. And we can see here we have an apps value with an array under it with one application. We give it the name, version, replicas, ingress is not enabled and the image that we want. In order to generate a manifest, we're going to say YTT minus F on our config file folder and the values file. We can see that we get here a deployment to the service and we've templated out all the different labels and everything we need. We take a look at a second example here. Here we can see I've added in a second application. Here we've added in a few more values. We've defined some different ports than the defaults. And when we try this out, what we're going to see now is we actually get our first application as well as our second one. And it automatically templates and replaces those defaults that we set of 8080, for example, for the port with 80 and 443. Now, let's try a third example here. And we can see here that it fails. And this is one of the cool things that we get in YTT, which is schema validation. So here we can see that YTT failed on validating our data values on the first item in our apps array at the image field in our values file on line nine. And the error message we get is only images from internal registry are allowed. And this was enforced by our schema file on line 20. We take a look at what we have in our schema YAML. We can see here that what we've defined is schema validation. And we can give it whatever message we would like. And we say here, hey, check registry. And we can see here we have a function. This is just using the simple regular expression match to see that we're sitting in our my local harbor. And if the input image is not starting with harbor Vrabbi dot cloud, then it is going to fail. And that's a really easy way that we can. That day to make things work better. So. Yeah. There we go. So when we take a look here at our fourth one, let's try not to see assert my deployment. And what we can see here. I'm just going to run the YTT minus F. And what we can see here is that actually our secret that gets generated automatically has the ca cert. Now notice that it's indented by four spaces. And this is one of the nice things that is really different about YTT versus Helm, for example, is that. What we have here is YTT is Yamal aware. That means that it is structure where we don't need to deal with invent for invent eight, how many indentations it automatically generates that for us. So I'm not going to go into the second one because I see they're running up on time here. Actually, I will. We go into our Helm example. Why is my terminal completely broken? What we can see here is that what I did is I generated a Helm chart from the base Helm chart create. It gives us 298 lines of YAML. If I do the same command on my YTT, we can see that we can get the same configuration with 235 lines. So we can actually lower the amount of YAML that we end up using. And the real cool one is that if I run a YAML validator against YTT, it is always valid YAML. Now, where we're going to go templating, we actually have issues where we aren't valid YAML because we're using go templating as our mechanism there. So another example, if we take the crossbiting example from Victor, 7,994 lines of raw YAML turning to 4,551. And the final thing. Great job Scott. Good job. That was really amazing. He said Victor and he's cut off. The moment you said Victor, you're timed out. That's the rule. This is a really great presentation Scott. Thank you. We have a lot of good questions happening in chat. We're going to address those later during the Q&A section so don't think we are missing out. We've got you. But we're going to do our last presentation. Ellie's coming on next. Teach us about Hi, Ellie. Welcome. Teach us about CdKates. All right. So CdKates is a software development framework for defining Kubernetes manifests using general purpose programming languages. So you can seek on it and not show here on the left side, we write some code. And on the right side, we get the corresponding Kubernetes manifest. And you might be wondering, well, which languages can we use? There's a variety of them right now. We support Python, Java, GoLang, TypeScript, and JavaScript. And let's just go ahead and see a quick demo right off the bat. So we're going to use TypeScript here. And on the left, I have my TypeScript code that defines a Kubernetes deployment and defines a Kubernetes service. And on the right, you can see that it basically synthesizes what we call synthesizers into Kubernetes. Yeah, I think the big advantage of using this approach using code is that we get full schema validation, like that was mentioned. And we get type safety. So for example, if I neglect to specify a container name, I'm going to get a compile error immediately when I type because a name is a required property in the deployment. And if I miss specifying the selectors, again, I'm going to get a compiler. So this thing is not even going to compile to a Kubernetes manifest unless you satisfy all the requirements. The other thing that's nice about this is that you get dynamic capabilities kind of by default, right? So first of all, you can extract common values into a constant. So if we go ahead and extract this into a labels constant. Sorry, right? So then I can just use this labels everywhere in my application. And you can see that this application actually requires this labels to be specified the same thing over and over again three times. You can just extract that to a labels constant and be done with it. The other nice thing is you get kind of inline documentation in your IDE. You don't have to go to Kubernetes documentation. This is all available from the Kubernetes open API schema. And all of these all of these classes Kubernetes deployment, Kubernetes service. This is all auto generated, right? So we didn't actually write the code for these classes. This is auto generated from the Kubernetes API schema. And there's this massive massive typescript file here that basically defines all the various Kubernetes objects that you can interact with as part of your application. So that was that was the first part. And the nice part here is also that since this is code, right? You can also create kind of multiple development environment or multiple manifests using simple constructor arguments or just arguments to your to your class, right? So if we define, let's say we define an interface here, my chart props. So this is going to be an interface chart props. And we can also let's say we define how many replicas we want this application to have. And we use this instead of like this, right? And then we can instantiate multiple, multiple charts and passing different amounts of replicas, depending on your environment. So this could be a prod that has four replicas. So this could be a dev that has two replicas and so on and so forth. So this is kind of how you accomplish multiple environments using the same code base essentially. Okay, so now the last thing I want to show you is another API that CDK test to offer. Let's just quickly get rid of this. So in addition to these low level, we call them layer one APIs. What you can actually do is use something called CDK plus and CDK plus is another library that is provided by the CDK team and by the community. And it basically provides higher level APIs to interact with the same Kubernetes object. So let's go ahead and kind of rewrite this application, which just has a Kubernetes deployment and a service that exposes that deployment. Let's use this new library that's provided by CDK. So we're going to do this import libraries called CDK plus. And let's go ahead and remove all of this. Okay, so on the right here, you should see this manifest go go go away because right now my application is empty. Let's see that it actually works. I have like a background process that supposed to synthesize yet. All right, you can see those this thing went away. So now let's define the same thing using this new library. And we're going to do K plus. So we're going to find out deployment. Three, two. Okay, I didn't get to it. I really appreciate your speed coding skills though. You're so fast. That was impressive. Yeah, super cool. All right. Thank you so much for your time and expertise and sharing it with us. I'm going to bring everybody on for a Q&A section. I'm going to start actually this I think was been ingest. But this is a question I want chat to answer actually like who uses these tools. So if you're in chat and you use any of these tools, please let us know and let us tell us what your experiences with them. And then we got a lot of good questions. Well, we were going here's here's the Easter egg of the episode. Thomas as he revealed is holding a ukulele. So any questions you ask about customized will have some gentle ukulele music playing in the background. Right, Thomas? He didn't know that he's I'm saying something that he didn't necessarily agree to. All right. All right. So our customized. Oh, this lady laughs too much. That's me. I laugh a lot. That's just going to be part of the show. So that's what you're signing up for as a viewer. That's I'm going to enjoy my life. All right. So the question is does customized have a release and publish concepts like Helm? Oh, yeah. So I need to do something with this. Yeah. So not really. We can configure the manifest to support the new release. So we have the way to define the new image. But we don't have the. Well, we don't have the lifecycle management that Helm has within customized. So customized is purely focused on applying configuration, Yamalin, Yamal out. And then we use a control apply or a GitHub process like in our ago or flux to handle the published cycle. I hope that answers the question and having the image name and tag in the customization object. Let's you override it easily. When you release a new application as part of your CICD pipeline, you can set the new image. And there's actually a convenient command from the customized CLI customized set image. You set the new image and then. You probably trigger a continuous deployment cycle there or depending on your configuration. But yeah. Excellent. Thank you. Maybe a little, a little ukulele referral quick to finish off the little flare. All right. Next question is for Andrew. What good practices do you think are important for writing Helm charts? Usability always emphasize reusability. I can't think a number of times that I've gone ahead and had the same type of action multiple times across my chart. Going ahead and creating parcels and then being able to then include them in other areas of a Helm chart. So if I is very important. So if I want to be able to have a certain function that generates the name from some sort. I go ahead and I create a partial and then reuse that across multiple multiple resources in the chart. And one of the benefits of reusability is a concept in Helm called library charts. You can create these reusable functions that can be brought into multiple charts and then import them as a dependency. Excellent. Thank you. Scott, this one's for you. Can and why do you integrate into the Helm ecosystem? And I'm actually going to expand on this. You said it templates like Helm and it patches like customized. So I had a similar question in my mind when you said that. Like is it an either or situation or can it integrate with these tools? So I think without going too long into this. But I think one of the cool things with the Carvelle tools set overall in YTT in particular is that they really are composable and only do one thing, right? So one of the cool things that I've seen done with YTT and there's actually a great video from a boost on this. Where one of the challenges with Helm charts can be that a lot of times it is the de facto standard that vendors release software with. And what happens when the next day, I need to have a value in there that isn't there. So I can fork the Helm chart. I can make the change and then good luck rebasing when they release a new version or I wait and create a PR and wait for it to be updated there. And that's an issue that we have overall not that's not a helm issue. That's a issue of software that we get from vendors. And one of the cool use cases that we've seen is a lot of people doing Helm template. And then running a YTT overlay on top of that. So use Helm for your base. And because YTT has that overlay functionality before applying to the Kubernetes cluster, use YTT on top of that. You can use it as a post renderer as part of the Helm CLI itself. You can use that with K build also from the previous version from video from Carvelle. So it can integrate. There's no built in integration between the two. But it's very easy to string them together using just pipes and CLI commands. Excellent. Thank you. And Andy, we got another one from you. Does Helm really support OCI registries? It does. It does support OCI registries. It was GA in 3.8. We are adding a lot of features to OCI. OCI is an area that a lot of different tools are adding more and more support for. So I'm actually the lead for OCI integration in Helm. So any issues go hunt me down. Then we can go ahead and add it to the features set of Helm. But yes, it does support OCI registries. So you can say you can throw your charge from the same location as your container images. It's along as the image service. Let's say you're using a hosted service supports storing OCI artifacts. Most of them these days do support it. And Ellie, we didn't forget about you, but this question for you. I feel like having the power of a whole language to essentially generate YAML is that it rods with being declarative about things. Can you comment about that? Yeah, I think it's kind of the fact that the fact that you have. So at the end of the day, your infrastructure is declarative, right? So the output of CDCates is going to be YAML and you're going to have a declarative definition of your state that you can co-review and you can diff and all that. The fact that you might sometimes need imperative facilities and imperative capabilities to generate the declarative state is not necessarily a bad thing, right? Sometimes manifests become very complex and become very boiler-plady and have a lot of duplications. And that imperative capability of creating functions, calling methods, repeating values, can be very powerful. Of course, you can kind of abuse the imperative nature of it, but you can also go full declarative. In my demo, the first kind of screenshot that I showed is essentially declarative code, right? So the fact that you can turn it into imperative is just to your discretion and to your benefit, actually. One thing I do when CDCates is concerned, I don't know how common this is with others, so you might tell me, but I do use CDCates to generate YAML and then I push that YAML to get sort of this process by ARGO CD and stuff like that. So whoever is actually interested to know the state, the desired state is actually not going through my CDCates files but through the output of CDCates. Yeah, yeah. I mean, I do a similar thing with YTT, so Scott is not left out. We've seen multiple patterns, a lot of pushing the generated manifests to your Git repo so that ARGO can pick it up. We've also seen integrations with like writing configuration management plugins for ARGO that generate the template during deployment, generate the manifest, but it's all there for you to use. The manifest is there, and it's essentially what CDCates is all about. It's creating the manifest and from that point on, take it and use it however you feel. Cool. So when I asked earlier what people are using, I got some answers, so I'm going to go through those. Yes, using Helm and CDCates. Sebastian uses Helm and customize sometimes. Daniel says, Docker RMI and RMI. And he moved me with his chest. That's the one. Yes, that says using CDCates Helm and rarely some customize, and that CDCates works hand in hand with Helm and provides more flexibility and customization than customize. So this is a fighting question, but Lucien wants to know, if I use Helm for my deployment, and a lot of these answers mention Helm and something else. So if I use Helm for my deployment, is there any reason to switch for something else? Or so everyone by Andrew, I want to answer this question. So advocate for a full switch to your thing or maybe talk about how well the technology you're representing integrates with Helm, what that looks like. So Ellie, let's start with you. Yeah, so I think it depends on, I think kind of CDCates shines, really shines when things get more complicated, and for a long time maintainability. It can be hard to kind of grasp the complexity of a Helm chart with all the different kind of DSLs and go-templating and functions there. And if you're more familiar and you're more comfortable with coding, because maybe you're a software developer, maybe you're using coding for your other features, then I think creating complex manifests with CDCates or with general purpose programming languages has its advantages. And you can still use CDCates and synthesize the manifests and then deploy with Helm. Actually, CDCates doesn't have any deployment capabilities. There is no CDCates deploy or install command, right? So you still need to deploy at some time and you can use Helm for that and we're actually working up on some thinking about and discussing with the community about specific integrations for CDCates to generate and to synthesize into Helm charts so that this can be passed directly into Helm for later installation. So yeah, I think the two are well equipped to work together and I think it's just a matter of what you're comfortable with, whether it's go-templating language or code and the volume of complexity that your application has. Excellent. Scott, let's talk about YTT in Helm. Yeah, and so I kind of already covered in the previous question, you know how YTT in Helm can be used together. I think that YTT over Helm, again, if you're comfortable with Helm, I'm the last person to say you should change everything because, you know, some new technology came around. The question is, do you have any pain points? I personally started in Helm and found pain points and found solutions in YTT for me. If you aren't having issues with Helm and you're happy with it, stay with what it is. Don't go crazy and start changing things. I don't think there's any Kubernetes cluster that doesn't have a Helm chart deployed and today, de facto, that is the standard for shaking software. For writing your own things, I think YTT is easier to grasp for devs and ops. I think that you get the benefit of, like, CDKT's type stuff from that side and the benefit of raw YAML from another side. And I think that's where YTT brings a value when you really need dev and ops to understand what's going on. But if you're happy with Helm, stay with Helm. If it ain't broke. Thomas, let's talk about how I'm customized. Yes. Does it count if I say it depends? So customized is very commonly used together with Helm because, as Scott said earlier, you always get to a point where you need to customize a parameter on a Helm chart and that parameter perhaps is not completed yet. So either you submit maybe a full request to the project and wait for that to be merged and released, or you fork it and then you have some management problems. So it's very common to see customized used as a post-process operation after templating files with Helm. So they're in Helm template and then using customized to have that additional customizations because sometimes we don't have all the options available in a Helm chart. And then it depends on the use cases. It's all great tools, right? And it's great that we can use them together. So what works for you depending on your requirements? I think that's good enough. I can't tell if you're finished with your answer because I haven't heard any ukulele. Okay. There you go. Thomas is done talking. So we have a question. How do these tools compare to KPT? Victor, I have a question for you. What is KPT? KPT is... I mean from certain aspects, it's definitely not the same, but from certain aspects similar to like the tools we are discussing now, right? It transforms something into YAMO, right? The major difference is that it uses functions. So it goes through a series of functions, you know, transform using function one, function two, those functions are running its containers, relatively new projects not widely used, but very potentially promising. Do you Victor want to say, do you know how these tools integrate with KPT? I'm reluctant to give everyone a turn to talk. Let's let Andrew talk. I'm not going to talk about KTP, but I'll talk about the hell. Okay. And everyone who had just said is the underpinning behind everything. I work with a lot of organizations, very mature organizations. They appreciate tools that have either ecosystem adoption or have been the standard for a while. They're not looking to move to a one-off tool or tools that are emerging. They're very, you know, shy to that. So most of my customers that I work with across the globe will go more for tell, and especially as we're developing this type of application, go with a tool that's, you know, standard, valid. We'll be there. Wow. Don't lose tools now. We'll be doing projects come and go. Mm-hmm. How does getting into the next question, how does, how does Helm, like, do any of these tools have features to encrypt secrets, which I can store and get? So Helm does not have a feature directly to encrypt secrets. You can obviously create secrets, you know, traditional basicity for secrets in Helm. You can use some of the spring templating that I mentioned previously that functions. However, there are a number of different plugins that are part of the Helm ecosystem that are now available to assist with encrypting and decrypting values. So there's one for SOPS, there's one for sealed secrets. These are different plugins that the community has provided to it. One of the benefits of Helm is that ecosystem of plugins that are available. Does anyone else want to talk about their tools and secrets? Yeah. Yeah. So YTT itself doesn't, but the Carvelle tool set does, which integrates with YTT. So if you need it with YTT, you can do thing with Mozilla SOPS within your YTT templates, and then CapController knows how to get rid of those, or you can use SecretGenController, another Carvelle tool that integrates with YTT to do generation of secrets. But YTT itself doesn't either. Yeah. CDK also doesn't have specific provisions for secrets. Kind of the same way you would do that in the manifest. But since this is code, right? CDK is code you can actually plug in to the ecosystem. You can run whatever you desire as part of this kind of generation process of the manifest. And you can encrypt secrets from a service. You can fetch secrets from a service. If you want, you can do system calls, network calls, whatever you want to do from within this CDK application, which is just general code, so you can do whatever you need with it. Gotcha. I think this has a short answer. Do all the tools integrate with popular get-ups, tools like Argo or Flux. I think that's just a yes, they all do. Is that correct? Yeah. Great. We knocked one out. We're running low on time, so we need to be succinct with our answers. But how can I change my image tag and CICD pipeline? I'm wondering if the tools have some out-of-the-box feature for that, Victor. All of those two. All of those great. I mean, all of those allow you to change one way or another the output, the final output, right? The better in the case of Helm would be. Value, in case of CDK, it's a programming language. Customize has even the command, customize edit image, if I remember correctly. And for VITT, again, you have value files, similar way as the Helm. I mean, correct me if I'm wrong, right? Yes. I would say that actually not being able to do that would divide the purpose of all of those tools. And then this is our final question. I think even Victor, maybe this is a question for you. Does it make sense to keep definitions in the same repo as your application definitions? Okay. Yeah, go ahead. Yeah. I always separate out all my definitions from my application. Either whether it's going to be for an application configuration or an infrastructure configuration. Keep everything separate, because they could have different release cycles. My answer was actually all different words, but almost the same. Without specifying, keep it or not keep it. I think think about release cycle, right? What is the frequency of releases of something? To me, a good example would be a database, right? You can have a database that is dedicated to an application and then it might or might not make sense to have it together with some other manifests of the application itself or it could be shared and then it definitely should go out, right? So think of the cycle. What goes with the bot when you progress towards production or something? Wonderful. That's a wrap. We're going to give you each just one sentence, maybe two sentences to say about your tool and then say goodbye for the day. So Ellie, do you want to go first? Yeah. I just want to wrap up kind of what I didn't get a chance to and the demo with this sentence. That was one sentence. I'm kidding. I'm going to give me one more. I'm going to go. Anyway, so CDCATES has this CDCATES Plus library, which basically give you simplified APIs so you can write the same YAML with a lot less lines of code. It's something that we as a team work on and the community works on. And CDCATES also can integrate with custom resources, which I didn't show, so you can actually interact with custom resource definitions using code in the same way that you interact with the core Kubernetes manifest. Excellent. Great features. Goodbye, Ellie. Thanks so much. Bye. Oops, I cut off. You are mean today. Okay. You are mean. Thomas. Thomas. Yes. Customize is a simple tool to do configuration management. It comes built into your group control CLI. You can use it in gearbox. It works with templates and pure YAML, so you don't have to learn any language and you don't have to install additional tools. That is it. Yes. That is a twist, yeah. Scott. Give us a wrap on Carl YTT. Yeah, so YTT is really awesome, because it really lets us do coding. It lets us do overlaying. It lets us do data value. So it lets us, it meets us where we want to be and what level of complexity we need. And the great thing about YTT is it is not a Kubernetes tool. Meaning YTT can be used for anything you need YAML for. I use it for GitHub actions, for Ansible playbooks, for anything that's YAML, you can use YTT, and that's what it's built for. So not being tied to Kubernetes actually gives it a huge benefit, I think, because we really, everything is YAML today. There's no such thing as a DevOps engineer, just YAML engineers, and templating YAML is a necessity. Thank you so much, Scott. And Andy. So Helm is a robust tool with broad ecosystem adoption. It's built into many tools that you use, everything from getups to VS code, to IVEs, use tool that is going to be able to scale as you need. Wonderful. Thanks so much. And then there were two. Just you and me again. Yeah. I'm having so much fun. This is the best. Good, otherwise what would be the point? You're not studying. All that learning, whatever. Yeah. So now what we need from everyone who's watching right now, and everyone who's watching the recording, the next thing to do is to choose one of these technologies that we're going to build into our demo. It's your turn to put the vote on your Twitter, but I know you're busy right after this. So. Yeah, so but soon there will be there will be a vote, or if you want to do it right away, Whitney, that's also okay. Okay. Okay, so there we go. Whitney is going to put the vote on here, Twitter account, so you need to memorize, so you can vote on your Twitter. Yeah. Yeah. Yeah. Yeah. Yeah. Yeah. I think you can vote without following. If you find my laugh annoying, so you don't want to follow me, but you do want to vote. You can still do that. I'm saying that you're laughing in Twitter as well. You may still laugh over text. Every tweet. Every tweet. It's just my cackle. Yeah. But please do vote. Make this fun. Even if you think, honestly, all the technologies today are great, but if you do think there's one that's bad, especially vote for that one, because then Victor has to implement it and we can watch him sweat. Yeah. So to clarify, I'm not sure whether I said that in a previous episode. There is a Git repository. There is a link to the Git repository in the description of this video and all other videos. So you can navigate from the beginning until where we are through any choices, right? So you're voting only what I'm going to do in the next episode, not limiting the options in any form away. Yes. And I think that's a wrap. Is there anything you got left to say? Do you want to try the monkey joke again? Yeah. Okay, do it again. Hey Victor, why did the monkey fall out of the tree? I don't know. Because it was dead. Oh, that was so funny. Okay. Okay. Perfect. Thank you. That's... Goodbye, everyone. It's been so fun. By the way, I can also cry on demand. I can literally cry with tears and smile on demand. So... So next time you're crying, I'll just be like, oh, he doesn't mean it. Forget about it. I didn't want to offend you. I thought, it can go. I can laugh at the joke or I can cry. But I want to be a nice guy, a nice person. The one instance that ever happened. All right. Goodbye. Goodbye. Goodbye. Thank you so much, everyone. Thank you. Thank you. Thank you. All right. Goodbye. Goodbye. Thank you so much, everyone, for coming.


---


