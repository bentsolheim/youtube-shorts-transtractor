---
title: "SurrealDB in 100 Seconds"
channel: "Fireship"
video_id: "C7WFwgDRStM"
url: "https://www.youtube.com/watch?v=C7WFwgDRStM"
duration: "2:47"
published: "2022-09-15"
liked_at: "2022-09-15"
category: "uncategorized"
subcategory: ""
tags: []
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-01-29T19:59:43"
---

# SurrealDB in 100 Seconds

**Channel**: Fireship
**Duration**: 2:47
**Published**: 2022-09-15

[Watch on YouTube](https://www.youtube.com/watch?v=C7WFwgDRStM)



## Transcripts



### Elevenlabs Api


*Speakers detected: 1*




**Speaker 0** (0.1s): SurrealDB,   an   open-source,   new   SQL   database   that   delivers   every   feature   you've   ever   dreamed   of.   Acid,   scalable,   full-tech   search,   real-time,   graph,   relational,   multi-tenant,   temporal,   schemaless,   schema-full,   serverless,   embedded   are   all   words   that   can   describe   SurrealDB,   a   multi-model   database   that   combines   elements   of   relational   graph   and   document   paradigms   into   a   simple   package   that   can   be   queried   with   an   SQL-like   language.   Development   was   started   by   Jamie   and   Toby   Morgan   Hitchcock   in   2015,   and   it   was   open-sourced   in   July   2022.   The   engine   is   written   in   Rust,   and   can   support   multiple   persistence   layers   like   TiKV   to   scale   horizontally   in   the   cloud   or   as   a   single   node   both   in   memory   or   on   disc.   Most   importantly   though,   it   can   handle   complex   relationships   like   traditional   relational   databases   but   does   so   without   joins.   Instead,   it   uses   techniques   like   record   links   and   graph   connections   that   not   only   handle   complex   data   models   but   also   result   in   concise,   developer-friendly   code.   By   default,   it's   schemaless,   which   means   you   can   implicitly   create   unstructured   data   in   any   table.   However,   you   can   opt   into   schema-full   tables   when   the   data   model   becomes   well-defined.   It's   also   acid   compliant,   allowing   you   to   run   transactions   across   multiple   tables,   which   also   emit   events   when   the   data   changes,   so   you   can   listen   to   real-time   updates   from   a   front-end   application   kind   of   like   Firebase.   And   the   feature   list   goes   on   with   things   like   geospatial   data   and   predefined   analytics   views,   all   of   which   can   be   locked   down   with   permissions   out   of   the   box.   To   get   started,   install   it   on   your   machine   then   run   it   locally   with   the   CLI,   then   execute   code   using   its   REST   API   or   a   client   library   for   your   favorite   language.   Just   like   SQL,   we   can   use   statements   like   create   to   add   a   record   to   the   database.   Every   record   has   a   unique   ID   comprised   of   two   parts:   the   left   side   is   the   table   the   record   belongs   to   and   the   right   side   can   be   whatever   you   want,   or   if   left   out,   it   will   be   automatically   generated.   And   now   you   set   to   define   the   data   for   that   record.   Or   try   content   for   a   more   JSON-like   syntax.   Now   that   we   have   some   data   populated,   we   can   query   it   with   a   select   statement.   It   supports   the   where   clause   to   filter   by   a   condition   and   has   a   variety   of   built-in   functions   like   count   to   fetch   aggregate   data   or   is   to   validate   common   data   formats   like   an   email.   And   if   that's   not   enough,   you   can   even   embed   your   own   JavaScript   logic   directly   into   a   query.   But   remember,   there   are   no   joins   in   the   Surreal   life.   Instead   of   foreign   keys,   record   IDs   can   be   stored   in   any   other   record.   That   makes   it   possible   to   query   that   data   using   a   simple   select   statement   that   uses   dot   notation   to   specify   the   fields   that   should   be   joined   in.   That   takes   care   of   most   relationships,   but   you   could   even   add   graph   edges   between   records   using   the   relate   statement.   You   can   now   query   this   data   efficiently   using   arrows   to   traverse   between   nodes   and   edges.   This   has   been   SurrealDB   in   100   seconds.   If   you   want   to   go   beyond   100   seconds,   check   out   my   new   channel,   Beyond   Fireship,   where   I'll   be   taking   you   on   an   extended   Surreal   journey   Thanks   for   watching,   and   I   will   see   you   in   the   next   one




---


### Whisper Local



Cereal DB, an open-source, new SQL database that delivers every feature you've ever dreamed of, acid, scalable, full-text search, real-time graph, relational, multi-tenant, temporal, schemalist, schema-full, serverless, embedded, are all words that can describe Cereal DB, a multi-model database that combines elements of relational graph and document paradigms into a simple package that can be queried with an SQL-like language. Development was started by Jamie and Toby Morgan Hitchcock in 2015, and it was open-sourced in July 2022. The engine is written and rust, and can support multiple persistence layers, like TIKV2 scale horizontally in the cloud, or as a single node, both in memory or on disk. Most importantly, though, it can handle complex relationships like traditional relational databases, but does so without joints. Instead, it uses techniques like record links and graph connections that not only handle complex data models, but also result in concise developer-friendly code, and by default, it's schemalist, which means you can implicitly create unstructured data in any table. However, you can opt into schema-full tables when the data model becomes well-defined. It's also acid compliant, allowing you to run transactions across multiple tables, which also emit events when the data changes, so you can listen to real-time updates from a front-end application, kind of like Firebase, and the feature list goes on with things like geospatial data and predefined analytics views, all of which can be locked down with permissions out of the box. To get started, install it on your machine, then run it locally with the CLI, then execute code using its REST API, or a client library for your favorite language. Just like SQL, we can use statements like create to add a record to the database. Every record has a unique ID comprised of two parts. The left side is the table the record belongs to, and the right side can be whatever you want, or if left out it will be automatically generated, and now you set to define the data for that record. Or try content for a more JSON-like syntax. Now that we have some data populated, we can query it with a select statement. It supports the wear clause to filter by a condition, and has a variety of built-in functions like count to fetch aggregate data, or is to validate common data formats like an email. And if that's not enough, you can even embed your own JavaScript logic directly into a query. But remember, there are no joins in the surreal life. Instead of foreign keys, record IDs can be stored in any other record. That makes it possible to query that data, using a simple select statement that uses dot notation to specify the fields that should be joined in. That takes care of most relationships, but you can even add graph edges between records using the relate statement. You can now query this data efficiently using arrows to traverse between nodes and edges. This has been surreal DB in 100 seconds. If you want to go beyond 100 seconds, check out my new channel Beyond Fireship, where I'll be taking you on an extended surreal journey. Thanks for watching, and I will see you in the next one.


---


