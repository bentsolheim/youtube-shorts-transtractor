---
title: "RabbitMQ in 100 Seconds"
channel: "Fireship"
video_id: "NQ3fZtyXji0"
url: "https://www.youtube.com/watch?v=NQ3fZtyXji0"
duration: "2:31"
published: "2022-09-06"
liked_at: "2022-09-06"
category: "uncategorized"
subcategory: ""
tags: []
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-01-29T19:59:44"
---

# RabbitMQ in 100 Seconds

**Channel**: Fireship
**Duration**: 2:31
**Published**: 2022-09-06

[Watch on YouTube](https://www.youtube.com/watch?v=NQ3fZtyXji0)



## Transcripts



### Elevenlabs Api


*Speakers detected: 1*




**Speaker 0** (0.1s): RabbitMQ,   an   open-source   distributed   message   broker   that   works   like   a   post   office   in   the   cloud.   It   was   developed   in   2007   and   written   in   the   Erlang   programming   language,   which   itself   is   famous   for   powering   the   Open   Telecom   Platform.   In   the   beginning,   apps   were   built   as   monoliths   with   all   concerns   coupled   together   on   a   single   runtime.   The   problem   is   that   not   everything   scales   in   parallel.   Differing   computational   needs   gave   rise   to   the   microservice   architecture,   where   every   concern   has   its   own   runtime   that   scales   independently.   RabbitMQ   is   a   tool   that   allows   these   microservices   to   communicate   asynchronously   with   a   variety   of   different   protocols.   For   example,   you   may   have   an   app   that   applies   deep   learning   photo   filters.   When   the   user   clicks   a   button,   that   request   goes   to   a   REST   API,   but   instead   of   processing   the   image   there,   it   produces   a   message   with   the   required   data   and   publishes   it   to   an   exchange.   The   exchange   is   then   responsible   for   routing   it   to   one   or   more   queues,   which   are   linked   to   the   exchange   with   a   binding   and   routing   key.   Now,   the   message   sits   in   the   queue   until   it's   handled   by   the   consumer,   which   in   this   case   would   be   the   image   processing   server.   The   exchange   can   route   directly   to   a   specific   queue   or   to   multiple   queues   with   a   shared   pattern   using   topics,   or   to   every   queue   it   knows   about   with   fan-out.   The   end   result   is   an   architecture   that   allows   servers   to   both   publish   and   subscribe   to   data   thanks   to   the   RabbitMQ   middleman.   To   get   started,   install   it   or   run   it   in   a   Docker   container   on   port   5672.   It   also   contains   a   CLI   tool   to   manage   and   inspect   your   broker.   Now,   create   a   file   in   your   favorite   server-side   language   and   bring   in   a   library   that   implements   a   messaging   protocol   like   Advanced   Messaging   Queue   Protocol   0.9.1.   This   file   will   send   a   message   and   first   needs   to   connect   to   RabbitMQ.   On   that   connection,   we   can   use   the   create_channel   method   to   declare   a   queue,   which   can   be   named   whatever   you   want.   Queues   can   be   durable,   where   the   metadata   is   stored   on   disk,   or   transient,   where   it's   only   stored   in   memory.   And   now   produce   a   message   by   sending   a   buffer   to   that   queue.   Go   ahead   and   run   the   file   to   create   the   queue   and   send   the   message,   then   create   another   file   to   receive   the   message.   In   real   life,   this   could   be   a   different   server   on   the   other   side   of   the   world.   Connect   to   RabbitMQ   just   like   we   did   for   the   publisher,   then   reference   the   same   queue   name   on   that   connection.   Now,   use   the   consume   method   to   receive   a   message   and   run   a   callback   function   with   its   data.   Now,   run   that   file   in   a   separate   terminal   to   receive   the   message.   That's   how   a   basic   queue   works,   but   we   could   expand   on   this   code   by   creating   an   exchange   to   manage   multiple   queues   at   the   same   time.   A   fan-out   or   topic   exchange   would   allow   multiple   servers   to   subscribe   to   the   same   messages,   but   consume   them   at   different   times.   This   has   been   RabbitMQ   in   100   seconds.   Hit   the   Like   button   if   you   want   to   see   more   short   videos   like   this.   Thanks   for   watching   and   I   will   see   you   in   the   next   one.




---


### Whisper Local



Rabbit MQ, an open source distributed message broker that works like a post office in the cloud. It was developed in 2007 and written in the Erlang programming language, which itself is famous for powering the Open Telecom platform. In the beginning, apps were built as monoliths with all concerns coupled together on a single runtime. The problem is that not everything scales in parallel. Differing computational needs gave rise to the microservice architecture, where every concern has its own runtime that scales independently. Rabbit MQ is a tool that allows these microservices to communicate asynchronously with a variety of different protocols. For example, you may have an app that applies deep learning photo filters. When the user clicks a button, that request goes to a REST API, but instead of processing the image there, it produces a message with the required data and publishes it to an exchange. The exchange is then responsible for routing it to one or more cues, which are linked to the exchange with a binding and routing key. Now the message sits in the queue until it's handled by the consumer, which in this case would be the image processing server. The exchange can route directly to a specific queue or to multiple cues with a shared pattern using topics, or to every cue it knows about with fan out. The end result is an architecture that allows servers to both publish and subscribe to data, thanks to the Rabbit MQ middleman to get started, install it, or run it in a Docker container on port 5672. It also contains a CLI tool to manage and inspect your broker. Now create a file in your favorite server-side language and bring in a library that implements a messaging protocol like advanced messaging queue protocol 091. This file will send a message and first needs to connect to Rabbit MQ. On that connection, we can use the create channel method to declare a queue, which can be named whatever you want. Cues can be durable, where the metadata is stored on disk, or transient, where it's only stored in memory, and now produce a message by sending a buffer to that queue. Go ahead and run the file to create the queue and send the message, then create another file to receive the message. In real life, this could be a different server on the other side of the world. Connect to Rabbit MQ, just like we did for the publisher, then reference the same queue name on that connection. Now use the consume method to receive a message and run a callback function with its data. Now run that file in a separate terminal to receive the message. That's how a basic queue works, but we could expand on this code by creating an exchange to manage multiple cues at the same time. A fan out or topic exchange would allow multiple servers to subscribe to the same messages, but consume them at different times. This has been Rabbit MQ in 100 seconds. Hit the like button if you want to see more short videos like this. Thanks for watching, and I will see you in the next one.


---


