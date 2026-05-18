---
title: "Kubernetes This Month: Releases Galore with Cilium 1.10, Istio 1.10, Terraform 1.0 and more!"
channel: "A Cloud Guru"
video_id: "jM9QvNb4D2k"
url: "https://www.youtube.com/watch?v=jM9QvNb4D2k"
duration: "6:34"
published: "2021-07-06"
liked_at: "2021-07-18"
category: "technology"
subcategory: "kubernetes, containers, cloud computing"
tags: ["kubernetes", "containers", "cloud computing", "networking", "infrastructure as code", "docker", "cilium", "istio", "terraform", "etcd", "dockercon"]
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-01-29T19:59:45"
---

# Kubernetes This Month: Releases Galore with Cilium 1.10, Istio 1.10, Terraform 1.0 and more!

**Channel**: A Cloud Guru
**Duration**: 6:34
**Published**: 2021-07-06

[Watch on YouTube](https://www.youtube.com/watch?v=jM9QvNb4D2k)


## Summary

This video provides a monthly roundup of the latest news and updates in the Kubernetes ecosystem, including new releases of Terraform, etcd, Cilium, and Istio. It also covers highlights from the recent DockerCon event.


## Key Takeaways


- HashiCorp released Terraform 1.0, a major milestone for the widely-used infrastructure as code tool

- etcd 3.5 release includes performance improvements for Kubernetes clusters

- Cilium 1.10 introduces new networking features like egress IP gateways and BGP service announcements

- Docker Verified Publisher program has expanded to include more trusted software providers

- Docker Compose v2 is being integrated directly into the main Docker CLI




## Topics


- Kubernetes platform updates

- Cloud-native networking technologies

- Container ecosystem news and trends

- Infrastructure as code developments

- Cloud computing platforms and services




## Tags


`kubernetes` 

`containers` 

`cloud computing` 

`networking` 

`infrastructure as code` 

`docker` 

`cilium` 

`istio` 

`terraform` 

`etcd` 

`dockercon`




## Transcripts



### Elevenlabs Api


*Speakers detected: 1*




**Speaker 0** (0.3s): Hello,   Cloud   Gurus.   I'm   Nigel   Poulton,   the   author   of   The   Kubernetes   Book,   and   this   is   Kubernetes   This   Month,   the   show   that   keeps   you   right   up   to   date   with   all   things   Kubernetes.   First   up,   here's   my   news   roundup   for   the   month,   and   it   feels   like   there's   been   a   real   rush   of   new   releases   before   most   of   the   industry   goes   into   summer   mode.   Anyway,   first   up,   HashiCorp   released   Terraform   1.0,   which   for   me   seems   crazy.   Like,   I   was   sure   it   was   already   1.0.   I   mean,   it's   so   widely   used.   Either   way,   this   is   a   huge   milestone   for   the   project,   and   I   know   that   they've   taken   the   1.0   moniker   very   seriously.   So   huge   congratulations   to   the   project   and   everyone   involved.   Etcd,   the   distributor   database   backing   just   about   every   Kubernetes   cluster   in   the   world,   announced   version   3.5.   Now,   it's   been   almost   two   years   since   the   previous   release,   so   this   one's   been   a   long   time   in   the   making,   which   for   me   is   a   good   thing   for   something   as   important   as   a   data   store.   But   what   else   is   good   about   it   is   a   bunch   of   the   focus   for   this   release   has   been   on   Kubernetes-related   performance   improvements.   Now,   I'm   not   sure   when   we'll   start   seeing   it   with   Kubernetes.   But   when   we   do,   we   should   see   a   good   performance   uptick,   especially   on   large-scale   clusters.   The   team   at   Cilium   released   1.10   of   the   popular   networking   subsystem   for   Kubernetes,   and   it's   a   pretty   big   release.   So   congrats   to   the   team   involved,   and   we'll   take   a   look   at   some   of   the   interesting   bits   from   the   release   in   the   deeper   dive   section.   A   few   things   on   the   Istio   front.   First   up,   the   project   turned   four,   which   itself   is   reason   for   congratulations.   But   istio.io,   the   project's   website,   also   got   a   fresh   new   look,   and   they   released   version   1.10   with   improvements   to   the   way   Envoy   sidecars   send   traffic   to   applications,   among   other   things.   Speaking   of   Envoy   though,   as   of   version   1.18.3,   it's   now   generally   available   on   Windows.   Now,   this   has   been   another   one   that's   been   a   long   time   coming,   as   it's   been   a   goal   of   the   project   for   a   very   long   time.   And   we   had   an   alpha   release   in   early   2020,   so   a   real   achievement   for   the   project   and   a   good   day   for   the   wider   Windows   community.   And   then   last   but   not   least   for   this   month,   we   had   another   virtual   DockerCon   event,   and   we'll   take   a   closer   look   at   that   in   the   deep   dive   section   as   well.   And   that   wraps   the   news   highlights   for   this   month.   Okay,   so   this   month   we're   gonna   deep   dive   into   Cilium   1.10,   and   we'll   look   at   some   of   the   announcements   from   DockerCon.   Okay,   so   first   things   first,   Cilium   is   a   leading   Kubernetes-focused   network   technology,   and   networking,   especially   integrating   with   the   wider   ecosystem,   is   becoming   a   major   thing   for   serious   production   grade   Kubernetes.   Well,   a   major   focus   of   this   1.10   release   is   integrating   Kubernetes   networks   with   existing   non-Kubernetes   networks.   And   first   off   the   bat   is   the   egress   IP   gateway.   But   let   me   back   up   just   a   second   to   lay   out   the   problem   that   this   solves.   So   I   think   most   of   us   know   that   scaling   operations,   self-healing,   rollouts   and   rollbacks,   all   of   this   stuff   causes   pods   and   containers   to   come   and   go   on   the   network   like   crazy.   And   that   amount   of   dynamism   poses   real   challenges   for   traditional   network   infrastructure   like   firewalls.   So   the   idea   behind   the   egress   IP   gateway   is   to   front   a   set   of   dynamic   pods   with   a   static   IP   address   that   external   systems   can   address   them   by.   And   of   course,   that   static   IP   doesn't   change   even   when   the   containers   and   pods   behind   it   do.   So   instead   of   traffic   from   a   pod   leaving   the   cluster   via   its   node's   IP,   it   actually   gets   routed   via   the   egress   gateway,   where   there's   an   egress   NAT   policy   that   fronts   it   with   a   consistent   IP.   And   believe   me,   this   is   a   huge   deal   for   Kubernetes   services   that   consume   or   are   consumed   by   external   services.   Now,   the   1.10   release   also   introduces   BGP   service   announcements   to   make   it   easier   for   Kubernetes   services   to   be   advertised   on   external   networks,   and   it   also   includes   IPAM   support   for   Alibaba   Cloud.   So   on   the   IPAM   front,   Cilium   now   supports   IPAM   integration   with   AWS,   Azure,   and   Alibaba   Cloud.   And   when   I   say   IPAM   support,   I   mean   pods   can   now   get   IPs   from   the   underlying   cloud   network.   And   of   course,   those   IPs   are   directly   routable   on   the   underlying   cloud   network.   Proper   good   stuff.   So   huge   steps   for   Cilium   and   Kubernetes   networking   in   general,   and   it's   definitely   worth   a   look   if   you're   getting   serious   about   Kubernetes.   Okay,   so   last   month   saw   another   vibrant   DockerCon   with   over   80,000   registrants.   The   Docker   Verified   Publisher   program   has   been   expanded,   and   it   now   includes   Red   Hat   and   VMware   on   the   list   of   over   100   publishers   signed   up   to   the   program.   Now,   the   purpose   of   the   program   is   to   provide   trusted   software   for   developers   and   organizations   to   build   their   applications   from.   Speaking   of   which,   Docker   official   images,   which   set   the   bar   on   things   like   image   freshness   and   implementation   of   good   practices,   well,   they'll   soon   be   available   through   other   container   registries,   including   AWS   and   Mirantis.   Also   from   DockerCon,   Compose   v2   is   taking   big   steps   forward.   So   Compose   has   always   been   a   popular   way   to   deploy   and   manage   multi-container   apps   on   Docker,   but   it's   always   been   a   separate   install   and   it's   had   its   own   command   line.   Well,   going   forward,   Compose   v2   will   be   built   directly   into   the   main   Docker   CLI.   In   fact,   it   already   is   if   you're   using   Docker   Desktop.   Also   though,   it   won't   be   long   before   that   arrives   in   the   various   Docker   Linux   packages.   On   the   topic   of   the   CLI   actually,   docker   scan,   which   is   also   available   actually   for   Docker   Desktop   users,   well,   it'll   soon   be   available   on   Docker   on   Linux   as   well.   And   this   is   all   as   image   scanning   becomes   more   and   more   just   a   part   of   the   platform.   And   you   know   what?   There's   plenty   more   going   on   in   the   Docker   side   of   the   containers   world,   but   I   reckon   that'll   do   for   now.   That's   it   for   this   month's   Kubernetes   This   Month.   If   you   liked   the   show,   be   sure   to   give   the   episode   a   big   thumbs   up.   Have   a   question?   Add   it   into   the   comments.   Well,   stay   safe   and   I'll   be   here   again   next   month,   so   don't   forget   to   subscribe.   Same   kube   time,   same   kube   place.




---


### Whisper Local



Hello Clive Gurus, I'm Nigel Poulton, the author of the Kubernetes book, and this is Kubernetes this month, the show that keeps you right up to date with all things Kubernetes. First up, here's my news round up for the month, and it feels like there's been a real rush of new releases before most of the industry goes into summer mode. Anyway, first up, Hashikop released Terraform 1.0, which for me seems crazy, like I was sure it was already 1.0, I mean it's so widely used. Either way, this is a huge milestone for the project, and I know that they've taken the 1.0 moniker very seriously, so huge congratulations to the project and everyone involved. ETD, the distributor database backing just about every Kubernetes cluster in the world, announced version 3.5. Now it's been almost two years since the previous release, so this one's been a long time in the making, which for me is a good thing for something as important as a data store. But what else has got about it is a bunch of the focus for this release has been on Kubernetes related performance improvements. Now, I'm not sure when we'll start seeing it with Kubernetes, but when we do, we should see a good performance uptick, especially on large-scale clusters. The team at Silicon released 1.10 of the popular networking subsystem for Kubernetes, and it's a pretty big release, so congrats to the team involved, and we'll take a look at some of the interesting bits from the release in the deeper dive section. A few things on the Istio front. First up, the project turned four, which itself is reason for congratulations, but Istio.io, the project's website also got a fresh new look, and they released version 1.10 with improvements to the way on-voice side cars send traffic to applications, among other things. Speaking of on-voice, though, as of version 1.18.3, it's now generally available on Windows. Now, this has been another one that's been a long time coming, as it's been a goal of the project for a very long time, and we had an alpha release in early 2020, so a real achievement for the project, and a good day for the wider Windows community. And then last but not least for this month, we had another virtual DockerCon event, and we'll take a closer look at that in the deep dive section as well. And that wraps the news highlights for this month. Okay, so this month, we're going to deep dive into Silicon 1.10, and we'll look at some of the announcements from DockerCon. Okay, so first things first, Syllium is a leading Kubernetes-focused network technology, and networking, especially integrating with the wider ecosystem, is becoming a major thing for serious production-grade Kubernetes. Well, a major focus of this 1.10 release is integrating Kubernetes networks with existing non- Kubernetes networks. And first off, the bat is the egress IP gateway, but let me back up just a second to lay out the problem that this solves. So, I think most of us know that scaling operations, self-healing, rollouts, and rollbacks, all of this stuff causes pods and containers to come and go on the network like crazy. And that amount of dynamism poses real challenges for traditional network infrastructure like firewalls. So, the idea behind the egress IP gateway is to front a set of dynamic pods where the static IP address the external systems can address them by. And of course, that static IP doesn't change even when the containers and pods behind it do. So, instead of traffic from a pod leaving the cluster via its nodes IP, it actually gets rooted via the egress gateway, where there's an egress nut policy that fronts it with a consistent IP. And believe me, this is a huge deal for Kubernetes services that consume or are consumed by external services. Now, the 1.10 release also introduces BGP service announcements to make it easier for Kubernetes services to be advertised on external networks. And it also includes IPAM support for Alibaba Cloud. So, on the IPAM front, Syllium now supports IPAM integration with AWS, Azure and Alibaba Cloud. And when I say IPAM support, I mean pods can now get IPs from the underlying cloud network. And of course, those IPs are directly rootable on the underlying cloud network, proper good stuff. So, huge steps for Syllium and Kubernetes networking in general. And it's definitely worth getting serious about Kubernetes. Okay, so last month saw another vibrant Docker con with over 80,000 registrants. The Docker verified publisher program has been expanded, and it now includes Red Hat and VMware on the list of over 100 publishers signed up to the program. Now, the purpose of the program is to provide trusted software for developers and organizations to build their applications from, speaking of which, Docker official images which set the bar on things like image freshness and implementation of good practices, will they'll soon be available through other container registries, including AWS and Morantis. Also from DockerCon, Compose V2 is taking big steps forward. So, Compose has always been a popular way to deploy and manage multi-container apps on Docker, but it's always been a separate install and it's had its own command line. While going forward, Compose V2 will be built directly into the main Docker CLI. In fact, it already is if you're using Docker desktop. Also though, it won't belong before that arrives in the various Docker Linux packages. On the topic of the CLI actually, Docker scan, which is also available actually for Docker desktop users, well, it'll soon be available on Docker on Linux as well. And this is all as image scanning becomes more and more just a part of the platform. And you know what, there's plenty more going on on the Docker side of the container world, but I reckon that'll do for now. That's it for this month's Kubernetes this month. If you like the show, be sure to give the episode a big thumbs up. Have a question, add it into the comments. Well, stay safe and I'll be here again next month, so don't forget to subscribe, send cube time, send cube place.


---


